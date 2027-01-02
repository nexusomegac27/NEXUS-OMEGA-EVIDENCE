# -*- coding: utf-8 -*-
"""Offline negative tests for the isolated CP48 fail-closed adapter."""
import os
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fail_closed_adapter import (  # noqa: E402
    AdapterError,
    Authority,
    FailClosedAgentPoint,
    FailClosedLedger,
    ResearchRequest,
    assess_witness,
)


class TestFailClosedAdapter(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.authority = Authority("researcher", "RESEARCH_READ_ONLY", "process-a", "REPRO_CHECK")
        self.point = FailClosedAgentPoint({"hash-t1", "hash-t2"}, self.root / "permits.json")

    def tearDown(self):
        self.tmp.cleanup()

    def request(self, **changes):
        values = dict(
            probe_id="P-1",
            target_hash="hash-t1",
            authority=self.authority,
            falsification_criterion="if X then not Y",
            delta_u=0.2,
            efe_cost=0.1,
        )
        values.update(changes)
        return ResearchRequest(**values)

    def test_one_read_survives_restart_but_cannot_be_reused(self):
        permit = self.point.open_permit(self.request())
        self.assertTrue(permit.granted)
        self.assertEqual(permit.consume(), "hash-t1")
        with self.assertRaises(AdapterError):
            permit.consume()
        # A new instance is a new security/coordination domain.  It can neither
        # consume the old capability nor issue a second permit for the target.
        restarted = FailClosedAgentPoint({"hash-t1"}, self.root / "permits.json")
        with self.assertRaises(AdapterError):
            permit.consume()
        refused = restarted.open_permit(self.request(authority=Authority(
            "researcher", "RESEARCH_READ_ONLY", "process-b", "REPRO_CHECK")))
        self.assertFalse(refused["granted"])

    def test_missing_guards_and_numeric_unknown_are_refused(self):
        cases = [
            self.request(authority=Authority("r", "ADMIN", "p", "REPRO_CHECK")),
            self.request(authority=Authority("r", "RESEARCH_READ_ONLY", "p", "UNKNOWN_MODE")),
            self.request(falsification_criterion=""),
            self.request(delta_u=float("nan")),
            self.request(efe_cost=None),
            self.request(target_hash="hash-outside"),
        ]
        for request in cases:
            with self.subTest(request=request):
                self.assertFalse(self.point.open_permit(request)["granted"])

    def test_untrusted_witness_is_not_independent_evidence(self):
        permit = self.point.open_permit(self.request())
        closed = self.point.close_permit(permit, {"witness": {"hash-t1": "MATCH"}, "gain": 99})
        self.assertEqual(closed["acceptance"], "NOT_GRANTED")
        self.assertEqual(closed["witness_assessment"], "UNVERIFIED")
        self.assertEqual(closed["witness_state"], "UNKNOWN")
        self.assertEqual(assess_witness(None), "UNKNOWN")
        self.assertEqual(assess_witness({}), "UNKNOWN")
        self.assertEqual(assess_witness({"hash-t1": "MISMATCH"}), "MISMATCH")

    def test_concurrent_consumption_has_exactly_one_winner(self):
        permit = self.point.open_permit(self.request())
        def consume():
            try:
                return permit.consume()
            except AdapterError:
                return None
        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(lambda _: consume(), range(8)))
        self.assertEqual(results.count("hash-t1"), 1)
        self.assertEqual(results.count(None), 7)

    def test_concurrent_ledger_appends_are_serialized(self):
        ledger = FailClosedLedger(self.root / "ledger.jsonl")
        def append(index):
            return ledger.append("P-%d" % index, None, 0.1 + index / 100, "DRAFT", "CLOSED_LEDGER_ENTRY")
        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(append, range(8)))
        self.assertTrue(ledger.verify_chain())
        self.assertEqual(len((self.root / "ledger.jsonl").read_text().splitlines()), 8)

    def test_interrupted_append_preserves_previous_bytes(self):
        ledger = FailClosedLedger(self.root / "ledger.jsonl")
        ledger.append("P-1", None, 0.2, "DRAFT", "CLOSED_LEDGER_ENTRY")
        before = (self.root / "ledger.jsonl").read_bytes()
        with patch("fail_closed_adapter.os.replace", side_effect=OSError("injected")):
            with self.assertRaises(AdapterError):
                ledger.append("P-2", None, 0.2, "DRAFT", "CLOSED_LEDGER_ENTRY")
        self.assertEqual((self.root / "ledger.jsonl").read_bytes(), before)
        self.assertTrue(ledger.verify_chain())

    def test_tail_anchor_failure_is_not_hidden(self):
        ledger = FailClosedLedger(self.root / "ledger.jsonl")
        ledger.append("P-1", None, 0.2, "DRAFT", "CLOSED_LEDGER_ENTRY")
        real_replace = os.replace
        calls = {"n": 0}
        def fail_tail(source, target):
            calls["n"] += 1
            if calls["n"] == 2:
                raise OSError("injected tail failure")
            return real_replace(source, target)
        with patch("fail_closed_adapter.os.replace", side_effect=fail_tail):
            with self.assertRaises(AdapterError):
                ledger.append("P-2", None, 0.2, "DRAFT", "CLOSED_LEDGER_ENTRY")
        # The next append must refuse the mismatched local tail, not silently
        # recertify it.  No independent origin is claimed by this anchor.
        with self.assertRaises(AdapterError):
            ledger.append("P-3", None, 0.2, "DRAFT", "CLOSED_LEDGER_ENTRY")
        self.assertFalse(ledger.verify_chain())

    def test_forbidden_action_is_refused_without_execution(self):
        request = self.request(requested_action="PR_MERGE")
        result = self.point.authorize_action(request)
        self.assertEqual(result["outcome"], "REFUSED")
        self.assertEqual(result["terminal_state"], "HOLD_QUARANTINE")
        self.assertFalse((self.root / "permits.json").exists())


if __name__ == "__main__":
    unittest.main()
