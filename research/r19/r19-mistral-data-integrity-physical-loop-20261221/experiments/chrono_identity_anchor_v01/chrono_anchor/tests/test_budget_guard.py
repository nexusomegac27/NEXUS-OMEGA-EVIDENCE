# -*- coding: utf-8 -*-
"""Unit tests: Budget Guard — fail-closed temporal budget decisions (clock uncertainty)."""
import tempfile
import unittest

from _support import make_stack


class TestRefusalReasons(unittest.TestCase):
    def _guard(self, **overrides):
        stack, source = make_stack(tempfile.mkdtemp(), **overrides)
        stack.machine.init_work_period()
        return stack, source

    def test_valid_action_is_approved(self):
        stack, _ = self._guard()
        self.assertTrue(stack.budget_guard.budget_ok(100000))
        self.assertEqual(stack.budget_guard.last_check["reason"], None)

    def test_invalid_action_inputs_fail_closed(self):
        stack, _ = self._guard()
        for value in (-1, True, False, 1.5, "100", None, float("nan")):
            with self.subTest(value=value):
                self.assertFalse(stack.budget_guard.budget_ok(value))
                self.assertEqual(stack.budget_guard.last_check["reason"],
                                 "NEXT_ACTION_MS_INVALID")

    def test_uncertainty_above_maximum_fails_closed(self):
        stack, source = self._guard(max_clock_uncertainty_ms=500)
        source.set(uncertainty_ms=600)
        self.assertFalse(stack.budget_guard.budget_ok(100000))
        self.assertEqual(stack.budget_guard.last_check["reason"],
                         "CLOCK_UNCERTAINTY_EXCEEDS_MAX")

    def test_uncertainty_swallowing_deadline_fails_closed(self):
        stack, source = self._guard(max_clock_uncertainty_ms=500)
        source.set(wall_clock_ms=1700002999700)  # ttd = 300 ms
        source.set(uncertainty_ms=400)
        self.assertFalse(stack.budget_guard.budget_ok(0))
        self.assertEqual(stack.budget_guard.last_check["reason"],
                         "CLOCK_UNCERTAINTY_SWALLOWS_DEADLINE")

    def test_action_beyond_deadline_is_refused(self):
        stack, source = self._guard()
        source.set(wall_clock_ms=1700002999700)  # ttd = 300 ms
        source.set(uncertainty_ms=100)
        self.assertFalse(stack.budget_guard.budget_ok(301))
        self.assertEqual(stack.budget_guard.last_check["reason"],
                         "INSUFFICIENT_TIME_TO_DEADLINE")
        self.assertTrue(stack.budget_guard.budget_ok(300))

    def test_deadline_passed_fails_first(self):
        stack, source = self._guard()
        source.set(wall_clock_ms=1700003000001)
        self.assertFalse(stack.budget_guard.budget_ok(0))
        self.assertEqual(stack.budget_guard.last_check["reason"], "DEADLINE_PASSED")

    def test_zero_max_uncertainty_rejects_any_uncertainty(self):
        stack, source = self._guard(max_clock_uncertainty_ms=0)
        source.set(uncertainty_ms=1)
        self.assertFalse(stack.budget_guard.budget_ok(0))
        self.assertEqual(stack.budget_guard.last_check["reason"],
                         "CLOCK_UNCERTAINTY_EXCEEDS_MAX")


class TestLedgerAccountingM9(unittest.TestCase):
    def test_each_budget_ok_writes_exactly_one_query(self):
        stack, source = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        before = stack.ledger.count_events("QUERY")
        self.assertTrue(stack.budget_guard.budget_ok(1000))
        self.assertFalse(stack.budget_guard.budget_ok(-1))
        self.assertEqual(stack.ledger.count_events("QUERY"), before + 2)
        ids = [e["payload"]["query_id"] for e in stack.ledger.entries()
               if e["payload"].get("query_id", "").startswith("BQ-")]
        self.assertEqual(ids, ["BQ-000001", "BQ-000002"])

    def test_check_raw_does_not_log(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        before = stack.ledger.count_events("QUERY")
        ok, reason = stack.budget_guard.check_raw(1000)
        self.assertTrue(ok)
        self.assertIsNone(reason)
        self.assertEqual(stack.ledger.count_events("QUERY"), before)

    def test_constructor_rejects_invalid_maximum(self):
        from chrono_anchor.budget_guard import BudgetGuard

        stack, _ = make_stack(tempfile.mkdtemp())
        for bad in (-1, True, 1.5, "500", None):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    BudgetGuard(stack.orientation, stack.clock, stack.ledger, bad)


if __name__ == "__main__":
    unittest.main()
