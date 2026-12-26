# -*- coding: utf-8 -*-
"""Unit tests: Stale Memory Detector — strict boundary and fail-closed input handling (M7)."""
import unittest

from _support import GENESIS_KEY

from chrono_anchor.atomic_clock import AtomicClock, ScriptedTimeSource
from chrono_anchor.stale_detector import StaleDetector, StaleDetectorError


def entry(wall, mono=1_000_000_000, entry_id="E-1"):
    return {"entry_id": entry_id, "ts": {"monotonic_ns": mono, "wall_clock_ms": wall,
                                         "chain_hash": "0" * 64,
                                         "signature": "1" * 64,
                                         "prev_chain_hash": "GENESIS",
                                         "label": "MEMORY_WRITE"}}


class TestBoundarySemantics(unittest.TestCase):
    def setUp(self):
        self.source = ScriptedTimeSource(1_000_000_000, 1700001200000)
        self.detector = StaleDetector(AtomicClock(GENESIS_KEY, self.source), 60000)

    def test_fresh_entry_is_not_stale(self):
        self.assertFalse(self.detector.is_stale(entry(1700001190000)))

    def test_old_entry_is_stale(self):
        self.assertTrue(self.detector.is_stale(entry(1700001000000)))

    def test_boundary_exactly_max_age_is_not_stale(self):
        self.assertFalse(self.detector.is_stale(entry(1700001140000)))  # age == 60000

    def test_boundary_plus_one_is_stale(self):
        self.assertTrue(self.detector.is_stale(entry(1700001139999)))

    def test_staleness_tracks_time_advancement(self):
        self.assertFalse(self.detector.is_stale(entry(1700001190000)))
        self.source.set(wall_clock_ms=1700001790010)
        self.assertTrue(self.detector.is_stale(entry(1700001190000)))

    def test_scan_returns_stale_ids(self):
        entries = [entry(1700001000000, entry_id="OLD-1"),
                   entry(1700001190000, entry_id="NEW-1"),
                   entry(1700001059000, entry_id="OLD-2")]
        self.assertEqual(self.detector.scan_entries(entries), ["OLD-1", "OLD-2"])


class TestFailClosedInputs(unittest.TestCase):
    def setUp(self):
        self.source = ScriptedTimeSource(1_000_000_000, 1700001200000)
        self.detector = StaleDetector(AtomicClock(GENESIS_KEY, self.source), 60000)

    def test_malformed_entries_raise(self):
        bad_entries = [
            None,
            "text",
            42,
            {},
            {"ts": None},
            {"ts": "x"},
            {"ts": {}},
            {"ts": {"wall_clock_ms": None}},
            {"ts": {"wall_clock_ms": "1700001000000"}},
            {"ts": {"wall_clock_ms": True}},
            {"ts": {"wall_clock_ms": 1700001000000.5}},
            {"ts": {"wall_clock_ms": -1}},
        ]
        for bad in bad_entries:
            with self.subTest(bad=bad):
                with self.assertRaises(StaleDetectorError):
                    self.detector.is_stale(bad)

    def test_scan_refuses_malformed_entry_instead_of_skipping(self):
        entries = [entry(1700001000000, entry_id="OK-1"), {"broken": True}]
        with self.assertRaises(StaleDetectorError):
            self.detector.scan_entries(entries)

    def test_invalid_configuration_is_refused(self):
        source = ScriptedTimeSource()
        for bad_age in (0, -1, True, "60000", 1.5, None):
            with self.subTest(bad_age=bad_age):
                with self.assertRaises(StaleDetectorError):
                    StaleDetector(AtomicClock(GENESIS_KEY, source), bad_age)


if __name__ == "__main__":
    unittest.main()
