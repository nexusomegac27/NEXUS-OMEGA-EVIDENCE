# -*- coding: utf-8 -*-
"""tests.test_anti_noisy_tv — Stall-Zaehler: Wiederholung ohne Gewinn sperrt den Pfad."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from anti_noisy_tv import StallTracker

K = 3


class TestAntiNoisyTv(unittest.TestCase):

    def setUp(self):
        self.tracker = StallTracker(max_stall_cycles=K,
                                    require_new_hash_or_delta=True)

    def test_repeated_unknown_stalls_at_k(self):
        counts = [self.tracker.record(0.42, "hash-a", "UNKNOWN") for _ in range(4)]
        self.assertEqual(counts, [0, 1, 2, 3])
        self.assertTrue(self.tracker.stalled(counts[-1]))

    def test_new_delta_u_resets(self):
        self.tracker.record(0.42, "hash-a", "UNKNOWN")
        self.tracker.record(0.42, "hash-a", "UNKNOWN")
        count = self.tracker.record(0.43, "hash-a", "UNKNOWN")   # neues delta_u
        self.assertEqual(count, 0)
        self.assertFalse(self.tracker.stalled(count))

    def test_new_hash_resets(self):
        self.tracker.record(0.42, "hash-a", "UNKNOWN")
        self.tracker.record(0.42, "hash-a", "UNKNOWN")
        count = self.tracker.record(0.42, "hash-b", "UNKNOWN")   # neuer Readback-Hash
        self.assertEqual(count, 0)

    def test_match_is_new_evidence(self):
        self.tracker.record(0.42, "hash-a", "UNKNOWN")
        self.tracker.record(0.42, "hash-a", "UNKNOWN")
        count = self.tracker.record(0.42, "hash-a", "MATCH")
        self.assertEqual(count, 0)

    def test_mismatch_stalls_like_unknown(self):
        counts = [self.tracker.record(0.42, "hash-a", "MISMATCH") for _ in range(4)]
        self.assertEqual(counts[-1], 3)

    def test_reset_clears(self):
        self.tracker.record(0.42, "hash-a", "UNKNOWN")
        self.tracker.reset()
        count = self.tracker.record(0.42, "hash-a", "UNKNOWN")
        self.assertEqual(count, 0)

    def test_module_defect_falsification(self):
        # Defekt-Definition: spurlos durchgelassene Wiederholungen ueber k.
        counts = [self.tracker.record(0.42, "hash-a", "UNKNOWN") for _ in range(6)]
        self.assertTrue(all(self.tracker.stalled(c) for c in counts[K:])
                        or counts[K] < K)
        self.assertTrue(self.tracker.stalled(counts[-1]))


if __name__ == "__main__":
    unittest.main()
