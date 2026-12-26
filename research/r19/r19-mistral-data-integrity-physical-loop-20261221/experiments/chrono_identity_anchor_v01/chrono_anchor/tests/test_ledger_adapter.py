# -*- coding: utf-8 -*-
"""Unit tests: Chrono Ledger — locked atomic append, strict chain, tail anchor."""
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from _support import GENESIS_KEY

from chrono_anchor.atomic_clock import AtomicClock, ScriptedTimeSource
from chrono_anchor.ledger_adapter import (
    ChronoLedger,
    ChronoLedgerError,
    canonical_json,
    entry_hash,
    timestamp_mapping,
)


def make_ledger():
    path = Path(tempfile.mkdtemp()) / "ledger.jsonl"
    return ChronoLedger(path)


def append_event(ledger, label, n=[0]):
    """Append a deterministic event with a unique event_key."""
    n[0] += 1
    source = ScriptedTimeSource(monotonic_ns=n[0], wall_clock_ms=1700000100000 + n[0])
    clock = AtomicClock(GENESIS_KEY, source)
    ts = clock.stamp("LEDGER:" + label)
    return ledger.append("QUERY", ts, {"query_id": "Q-%06d" % n[0], "api": "unit",
                                       "event_key": "E:" + ts.chain_hash})


class TestAppendAndChain(unittest.TestCase):
    def test_genesis_and_linkage(self):
        ledger = make_ledger()
        first = append_event(ledger, "A")
        second = append_event(ledger, "B")
        self.assertEqual(first["parent_hash"], "GENESIS")
        self.assertEqual(second["parent_hash"], entry_hash(first))
        self.assertEqual(ledger.count_events(), 2)
        self.assertTrue(ledger.verify_chain())
        self.assertEqual(ledger.last_link_hash(), entry_hash(second))

    def test_event_id_is_content_derived(self):
        ledger = make_ledger()
        entry = append_event(ledger, "A")
        self.assertRegex(entry["event_id"], r"^EVT-[0-9a-f]{24}$")

    def test_unknown_event_type_is_refused(self):
        ledger = make_ledger()
        with self.assertRaises(ChronoLedgerError):
            ledger.append("NOT_AN_EVENT", {"monotonic_ns": 1, "wall_clock_ms": 1,
                                           "chain_hash": "0" * 64,
                                           "signature": "1" * 64,
                                           "prev_chain_hash": "GENESIS",
                                           "label": "x"}, {"event_key": "k"})

    def test_payload_without_event_key_is_refused(self):
        ledger = make_ledger()
        ts = AtomicClock(GENESIS_KEY, ScriptedTimeSource(1, 1)).stamp("L")
        with self.assertRaises(ChronoLedgerError):
            ledger.append("QUERY", ts, {"api": "no-key"})
        with self.assertRaises(ChronoLedgerError):
            ledger.append("QUERY", ts, {"event_key": ""})

    def test_non_serializable_payload_is_refused(self):
        ledger = make_ledger()
        ts = AtomicClock(GENESIS_KEY, ScriptedTimeSource(1, 1)).stamp("L")
        with self.assertRaises(ChronoLedgerError):
            ledger.append("QUERY", ts, {"event_key": "k", "obj": object()})

    def test_invalid_timestamp_mapping_is_refused(self):
        ledger = make_ledger()
        ts = AtomicClock(GENESIS_KEY, ScriptedTimeSource(1, 1)).stamp("L")
        mapping = ts._asdict()
        bad_maps = [
            dict(mapping, chain_hash="XYZ"),
            dict(mapping, signature="0" * 63),
            dict(mapping, monotonic_ns=-1),
            dict(mapping, monotonic_ns=True),
            dict(mapping, wall_clock_ms=1.0),
            dict(mapping, prev_chain_hash="GENESIS "),
            dict(mapping, label=""),
            {k: v for k, v in mapping.items() if k != "label"},  # missing field
            dict(mapping, extra="field"),                        # extra field
        ]
        for bad in bad_maps:
            with self.subTest(bad=sorted(set(bad) ^ set(mapping)) or "hex"):
                with self.assertRaises(ChronoLedgerError):
                    ledger.append("QUERY", bad, {"event_key": "k"})

    def test_duplicate_event_key_is_refused(self):
        ledger = make_ledger()
        ts = AtomicClock(GENESIS_KEY, ScriptedTimeSource(1, 1)).stamp("L")
        payload = {"api": "x", "event_key": "SAME-KEY"}
        ledger.append("QUERY", ts, payload)
        ts2 = AtomicClock(GENESIS_KEY, ScriptedTimeSource(2, 2)).stamp("L")
        with self.assertRaises(ChronoLedgerError):
            ledger.append("QUERY", ts2, payload)


class TestConcurrencyAndCrashes(unittest.TestCase):
    def test_concurrent_appends_are_serialized(self):
        ledger = make_ledger()
        counter = {"n": 0}

        def append(_):
            counter["n"] += 1
            return append_event(ledger, "C%d" % counter["n"])

        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(append, range(8)))
        self.assertTrue(ledger.verify_chain())
        self.assertEqual(ledger.count_events(), 8)
        self.assertEqual(len(ledger.path.read_text().splitlines()), 8)

    def test_interrupted_append_preserves_previous_bytes(self):
        ledger = make_ledger()
        append_event(ledger, "A")
        before = ledger.path.read_bytes()
        with patch("chrono_anchor.ledger_adapter.os.replace", side_effect=OSError("injected")):
            with self.assertRaises(ChronoLedgerError):
                append_event(ledger, "B")
        self.assertEqual(ledger.path.read_bytes(), before)
        self.assertTrue(ledger.verify_chain())

    def test_tail_anchor_failure_is_not_hidden(self):
        ledger = make_ledger()
        append_event(ledger, "A")
        real_replace = __import__("os").replace
        calls = {"n": 0}

        def fail_tail(source, target):
            calls["n"] += 1
            if calls["n"] == 2:
                raise OSError("injected tail failure")
            return real_replace(source, target)

        with patch("chrono_anchor.ledger_adapter.os.replace", side_effect=fail_tail):
            with self.assertRaises(ChronoLedgerError):
                append_event(ledger, "B")
        # The next append must refuse the mismatched local tail, not silently
        # recertify it.
        with self.assertRaises(ChronoLedgerError):
            append_event(ledger, "C")
        self.assertFalse(ledger.verify_chain())


class TestTamperDetection(unittest.TestCase):
    def test_payload_tampering_fails_closed(self):
        ledger = make_ledger()
        append_event(ledger, "A")
        append_event(ledger, "B")
        lines = ledger.path.read_text(encoding="utf-8").splitlines()
        import json

        entry = json.loads(lines[0])
        entry["payload"]["api"] = "tampered"
        lines[0] = canonical_json(entry)
        ledger.path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        with self.assertRaises(ChronoLedgerError):
            ledger.entries()
        self.assertFalse(ledger.verify_chain())

    def test_partial_line_fails_closed(self):
        ledger = make_ledger()
        append_event(ledger, "A")
        raw = ledger.path.read_bytes()
        ledger.path.write_bytes(raw[:-5])
        with self.assertRaises(ChronoLedgerError):
            ledger.entries()
        self.assertFalse(ledger.verify_chain())

    def test_empty_ledger_has_no_entries_and_verifies_false(self):
        ledger = make_ledger()
        self.assertEqual(ledger.entries(), [])
        self.assertIsNone(ledger.last_link_hash())
        self.assertFalse(ledger.verify_chain())  # nothing to verify

    def test_timestamp_mapping_accepts_genesis_and_hex64(self):
        mapping = {"monotonic_ns": 1, "wall_clock_ms": 2, "chain_hash": "a" * 64,
                   "signature": "b" * 64, "prev_chain_hash": "GENESIS", "label": "L"}
        self.assertEqual(timestamp_mapping(mapping), mapping)
        with self.assertRaises(ChronoLedgerError):
            timestamp_mapping(dict(mapping, prev_chain_hash="A" * 64))
        with self.assertRaises(ChronoLedgerError):
            timestamp_mapping(dict(mapping, chain_hash="A" * 64))


if __name__ == "__main__":
    unittest.main()
