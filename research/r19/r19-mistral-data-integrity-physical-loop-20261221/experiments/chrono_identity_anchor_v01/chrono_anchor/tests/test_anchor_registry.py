# -*- coding: utf-8 -*-
"""Unit tests: Anchor Registry — append-only, single-transition status model (M5)."""
import tempfile
import unittest
from pathlib import Path

from _support import GENESIS_KEY

from chrono_anchor.anchor_registry import AnchorRegistry, STATUS_MISSED, STATUS_OPEN, STATUS_RESOLVED
from chrono_anchor.atomic_clock import AtomicClock, ScriptedTimeSource
from chrono_anchor.ledger_adapter import ChronoLedger


def make_parts(wall=1700000100000, mono=1_000_000_000, grace=5000):
    source = ScriptedTimeSource(mono, wall)
    clock = AtomicClock(GENESIS_KEY, source)
    ledger = ChronoLedger(Path(tempfile.mkdtemp()) / "registry.jsonl")
    return source, clock, ledger, AnchorRegistry(clock, ledger, grace)


class TestSetAnchor(unittest.TestCase):
    def test_set_anchor_is_append_only_and_open(self):
        _, _, ledger, registry = make_parts()
        result = registry.set_anchor("A-1", "PHASE", 1700001000000)
        self.assertTrue(result["granted"])
        self.assertEqual(registry.status_of("A-1"), STATUS_OPEN)
        self.assertEqual(ledger.count_events("ANCHOR_SET"), 1)
        payload = ledger.entries()[0]["payload"]
        self.assertEqual(payload["expected_completion_ms"], 1700001000000)
        self.assertEqual(payload["label"], "PHASE")

    def test_duplicate_anchor_id_is_refused(self):
        _, _, _, registry = make_parts()
        registry.set_anchor("A-1", "PHASE")
        refused = registry.set_anchor("A-1", "PHASE")
        self.assertFalse(refused["granted"])
        self.assertEqual(refused["reason"], "ANCHOR_ID_ALREADY_SET")
        self.assertEqual(refused["outcome"], "REFUSED")

    def test_invalid_inputs_are_refused(self):
        _, _, _, registry = make_parts()
        cases = [
            (("", "L", None), "ANCHOR_ID_INVALID"),
            (("A", "", None), "ANCHOR_LABEL_INVALID"),
            (("A", "L", -5), "EXPECTED_COMPLETION_INVALID"),
            (("A", "L", True), "EXPECTED_COMPLETION_INVALID"),
            (("A", "L", "2023-11-14T22:13:20"), "EXPECTED_COMPLETION_INVALID"),
            (("A", "L", 1.5), "EXPECTED_COMPLETION_INVALID"),
        ]
        for args, reason in cases:
            with self.subTest(args=args):
                self.assertEqual(registry.set_anchor(*args)["reason"], reason)

    def test_iso8601_utc_expected_completion_is_accepted(self):
        _, _, _, registry = make_parts()
        result = registry.set_anchor("A-ISO", "PHASE", "2023-11-14T22:13:20Z")
        self.assertTrue(result["granted"])
        self.assertEqual(registry.all_anchors()["A-ISO"]["expected_completion_ms"],
                         1700000000000)


class TestSingleTransitionM5(unittest.TestCase):
    def test_resolve_once_then_refused(self):
        _, _, ledger, registry = make_parts()
        registry.set_anchor("A-1", "PHASE")
        resolved = registry.resolve_anchor("A-1")
        self.assertTrue(resolved["granted"])
        self.assertEqual(registry.status_of("A-1"), STATUS_RESOLVED)
        self.assertEqual(ledger.count_events("ANCHOR_RESOLVED"), 1)
        refused = registry.resolve_anchor("A-1")
        self.assertFalse(refused["granted"])
        self.assertEqual(refused["reason"], "ANCHOR_TRANSITION_REFUSED")
        self.assertEqual(ledger.count_events("ANCHOR_RESOLVED"), 1)

    def test_unknown_anchor_resolve_is_refused(self):
        _, _, _, registry = make_parts()
        self.assertEqual(registry.resolve_anchor("GHOST")["reason"], "ANCHOR_UNKNOWN")

    def test_missed_then_resolve_is_refused(self):
        source, _, _, registry = make_parts(wall=1700000100000)
        registry.set_anchor("A-1", "PHASE", 1700000100000)
        source.set(wall_clock_ms=1700000100000 + 5000 + 1)
        self.assertEqual(registry.evaluate_deadlines(), ["A-1"])
        self.assertEqual(registry.status_of("A-1"), STATUS_MISSED)
        refused = registry.resolve_anchor("A-1")
        self.assertEqual(refused["reason"], "ANCHOR_TRANSITION_REFUSED")


class TestDeadlineEvaluationM6Source(unittest.TestCase):
    def test_grace_boundary_is_respected(self):
        source, _, _, registry = make_parts(wall=1700000100000, grace=5000)
        registry.set_anchor("A-EARLY", "L", 1700000100000)
        registry.set_anchor("A-LATE", "L", 1700000100000 + 4000)
        source.set(wall_clock_ms=1700000100000 + 4000)  # below EARLY grace
        self.assertEqual(registry.evaluate_deadlines(), [])
        source.set(wall_clock_ms=1700000100000 + 5000)  # exactly EARLY grace
        self.assertEqual(registry.evaluate_deadlines(), ["A-EARLY"])
        source.set(wall_clock_ms=1700000100000 + 9000)  # exactly LATE grace
        self.assertEqual(registry.evaluate_deadlines(), ["A-LATE"])
        self.assertEqual(registry.anchors_missed(), ["A-EARLY", "A-LATE"])
        self.assertEqual(registry.anchors_open(), [])

    def test_anchor_without_expected_completion_never_misses(self):
        source, _, _, registry = make_parts(wall=1700000100000)
        registry.set_anchor("A-FLOAT", "L")
        source.set(wall_clock_ms=1700000100000 + 999999)
        self.assertEqual(registry.evaluate_deadlines(), [])
        self.assertEqual(registry.status_of("A-FLOAT"), STATUS_OPEN)

    def test_evaluation_order_is_sorted_and_deterministic(self):
        source, _, _, registry = make_parts(wall=1700000100000)
        for anchor_id in ("B", "A", "C"):
            registry.set_anchor(anchor_id, "L", 1700000100000)
        source.set(wall_clock_ms=1700000100000 + 5001)
        self.assertEqual(registry.evaluate_deadlines(), ["A", "B", "C"])


class TestReplayPersistence(unittest.TestCase):
    def test_replay_reconstructs_status_from_ledger(self):
        source, clock, ledger, registry = make_parts(wall=1700000100000)
        registry.set_anchor("A-1", "L")
        registry.set_anchor("A-2", "L", 1700000100000)
        registry.resolve_anchor("A-1")
        source.set(wall_clock_ms=1700000100000 + 5001)
        registry.evaluate_deadlines()  # A-2 -> MISSED (grace exceeded)
        replayed = AnchorRegistry(clock, ledger, 5000)
        self.assertEqual(replayed.status_of("A-1"), STATUS_RESOLVED)
        self.assertEqual(replayed.status_of("A-2"), STATUS_MISSED)
        self.assertEqual(replayed.anchors_open(), [])
        self.assertEqual(replayed.all_anchors(), registry.all_anchors())

    def test_continued_use_after_replay_stays_consistent(self):
        source, clock, ledger, _ = make_parts(wall=1700000100000)
        registry = AnchorRegistry(clock, ledger, 5000)
        registry.set_anchor("A-1", "L")
        registry.resolve_anchor("A-1")
        again = AnchorRegistry(clock, ledger, 5000)
        result = again.set_anchor("A-1", "L")  # replay knows A-1 exists
        self.assertFalse(result["granted"])
        result = again.set_anchor("A-2", "L")
        self.assertTrue(result["granted"])
        self.assertTrue(ledger.verify_chain())


if __name__ == "__main__":
    unittest.main()
