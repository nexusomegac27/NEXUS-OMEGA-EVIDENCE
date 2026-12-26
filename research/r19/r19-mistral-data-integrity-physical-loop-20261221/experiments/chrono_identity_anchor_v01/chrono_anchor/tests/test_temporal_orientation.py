# -*- coding: utf-8 -*-
"""Unit tests: Temporal Orientation API and the exactly-one-ledger-entry rule (M9)."""
import tempfile
import unittest

from _support import make_stack


class TestArithmetic(unittest.TestCase):
    def test_elapsed_remaining_deadline_at_known_now(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        values = (stack.orientation.time_elapsed(),
                  stack.orientation.time_remaining(),
                  stack.orientation.time_to_deadline())
        self.assertEqual(values, (100000, 3500000, 2900000))

    def test_values_track_scripted_time(self):
        stack, source = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        source.set(wall_clock_ms=1700001099000)
        self.assertEqual(stack.orientation.time_to_deadline(), 1901000)
        source.set(wall_clock_ms=1700003600001)
        self.assertEqual(stack.orientation.time_remaining(), -1)
        self.assertEqual(stack.orientation.time_to_deadline(), -600001)

    def test_deadline_missed_flag_flips(self):
        stack, source = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        self.assertFalse(stack.orientation.deadline_missed())
        source.set(wall_clock_ms=1700003000001)
        self.assertTrue(stack.orientation.deadline_missed())


class TestLedgerAccountingM9(unittest.TestCase):
    def test_every_public_query_writes_exactly_one_entry(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        queries = [
            stack.orientation.time_elapsed,
            stack.orientation.time_remaining,
            stack.orientation.time_to_deadline,
            stack.orientation.anchors_open,
            stack.orientation.anchors_missed,
            stack.orientation.deadline_missed,
        ]
        for call in queries:
            before = stack.ledger.count_events("QUERY")
            call()
            self.assertEqual(stack.ledger.count_events("QUERY"), before + 1,
                             "query %s must log exactly one entry" % call.__name__)

    def test_query_ids_are_sequential_and_stable(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        stack.orientation.time_elapsed()
        stack.orientation.time_remaining()
        entries = [e for e in stack.ledger.entries()
                   if e["payload"].get("query_id", "").startswith("Q-")]
        self.assertEqual([e["payload"]["query_id"] for e in entries],
                         ["Q-000001", "Q-000002"])
        self.assertEqual(entries[0]["payload"]["api"], "time_elapsed")
        self.assertEqual(entries[1]["payload"]["result"], 3500000)

    def test_raw_helpers_do_not_log(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        before = stack.ledger.count_events("QUERY")
        stack.orientation.time_elapsed_raw()
        stack.orientation.time_remaining_raw()
        stack.orientation.time_to_deadline_raw()
        self.assertEqual(stack.ledger.count_events("QUERY"), before)

    def test_anchors_lists_are_sorted_and_logged(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        stack.registry.set_anchor("B-1", "L")
        stack.registry.set_anchor("A-1", "L")
        self.assertEqual(stack.orientation.anchors_open(), ["A-1", "B-1"])
        stack.registry.resolve_anchor("A-1")
        self.assertEqual(stack.orientation.anchors_missed(), [])
        apis = [e["payload"]["api"] for e in stack.ledger.entries()
                if e["event_type"] == "QUERY"]
        self.assertIn("anchors_open", apis)
        self.assertIn("anchors_missed", apis)


if __name__ == "__main__":
    unittest.main()
