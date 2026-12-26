# -*- coding: utf-8 -*-
"""tests.test_budget_guard — EFE-Budget-Guard und DRAIN_TIMEOUT-Hard-Abort."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from budget_guard import BudgetGuard

CAP = 0.30


class TestBudgetGuard(unittest.TestCase):

    def setUp(self):
        self.guard = BudgetGuard(CAP)

    def test_within_cap_allowed(self):
        v = self.guard.check(0.12, drain_deadline_hit=False)
        self.assertTrue(v.allowed)
        self.assertEqual(v.reason, "BUDGET_OK")

    def test_at_cap_blocked(self):
        v = self.guard.check(CAP, drain_deadline_hit=False)
        self.assertFalse(v.allowed)
        self.assertEqual(v.reason, "EFE_BUDGET_EXCEEDED")

    def test_over_cap_blocked(self):
        v = self.guard.check(0.50, drain_deadline_hit=False)
        self.assertFalse(v.allowed)

    def test_drain_timeout_hard_abort_independent_of_budget(self):
        v = self.guard.check(0.01, drain_deadline_hit=True)   # VC55: sofort Abbruch
        self.assertFalse(v.allowed)
        self.assertEqual(v.reason, "DRAIN_TIMEOUT_HARD_ABORT")

    def test_invalid_cost_blocked(self):
        self.assertFalse(self.guard.check(-0.1).allowed)

    def test_guard_defect_falsification(self):
        # Falsifikationskriterium des Guards: ueber-Cap-Antrag darf nie erlaubt sein.
        for cost in (CAP, CAP + 0.01, 1.0):
            self.assertFalse(self.guard.check(cost).allowed,
                             f"Guard defekt bei efe_cost={cost}")

    def test_cap_bounds_validated(self):
        with self.assertRaises(ValueError):
            BudgetGuard(0.0)
        with self.assertRaises(ValueError):
            BudgetGuard(1.5)


if __name__ == "__main__":
    unittest.main()
