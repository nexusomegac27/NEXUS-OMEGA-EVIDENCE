# -*- coding: utf-8 -*-
"""Fixture tests: the four synthetic pathologies are executed end-to-end."""
import tempfile
import unittest
from pathlib import Path

from _support import ROOT

from chrono_anchor.geep_integration import load_jsonl

FIXTURES = ROOT / "chrono_anchor" / "fixtures"


def fixture_path(name):
    return FIXTURES / name


class FixtureRunner:
    """Deterministic executor for the fixture scenario language."""

    def __init__(self, path, testcase):
        self.records = load_jsonl(path)
        self.testcase = testcase
        self.stack = None
        self.source = None

    def run(self):
        for record in self.records:
            getattr(self, "_do_" + record["type"])(record)
        return self.stack

    def _do_config(self, record):
        from chrono_anchor.atomic_clock import ScriptedTimeSource
        from chrono_anchor import ChronoStack

        self.source = ScriptedTimeSource(monotonic_ns=0, wall_clock_ms=0)
        config = {
            "genesis_key": bytes.fromhex(record["genesis_key_hex"]),
            "work_period_start_ts": record["start_ts"],
            "work_period_end_ts": record["end_ts"],
            "work_period_deadline_ts": record["deadline_ts"],
            "grace_period_ms": record["grace_period_ms"],
            "max_clock_uncertainty_ms": record["max_clock_uncertainty_ms"],
            "max_memory_age_ms": record["max_memory_age_ms"],
            "min_action_budget_ms": record.get("min_action_budget_ms", 1000),
        }
        self.stack = ChronoStack.from_config(
            config, Path(tempfile.mkdtemp()) / (record["scenario"] + ".jsonl"),
            time_source=self.source)

    def _do_time(self, record):
        self.source.set(monotonic_ns=record["monotonic_ns"],
                        wall_clock_ms=record["wall_clock_ms"],
                        uncertainty_ms=record["uncertainty_ms"])

    def _do_query(self, record):
        api = record["api"]
        result = getattr(self.stack.orientation, api)()
        self.testcase.assertEqual(result, record["expected_ms"], api)

    def _do_budget_check(self, record):
        ok = self.stack.budget_guard.budget_ok(record["next_action_ms"])
        self.testcase.assertEqual(ok, record["expected_ok"], record)
        if "reason" in record:
            self.testcase.assertEqual(self.stack.budget_guard.last_check["reason"],
                                      record["reason"], record)

    def _do_anchor(self, record):
        result = self.stack.registry.set_anchor(
            record["anchor_id"], record["label"],
            record.get("expected_completion_ms"))
        self.testcase.assertTrue(result["granted"], record)

    def _do_op(self, record):
        op = record["op"]
        if op == "init_work_period":
            result = self.stack.machine.init_work_period()
        elif op == "evaluate":
            result = self.stack.machine.evaluate()
        elif op == "close_ledger_entry":
            result = self.stack.machine.close_ledger_entry()
        elif op == "evaluate_deadlines":
            result = {"granted": True,
                      "missed": self.stack.registry.evaluate_deadlines()}
        else:  # pragma: no cover
            raise AssertionError("unknown op " + op)
        self.testcase.assertTrue(result["granted"], record)
        if "expected_missed" in record:
            self.testcase.assertEqual(result["missed"],
                                      record["expected_missed"], record)
        if "expected_state" in record:
            self.testcase.assertEqual(self.stack.machine.state,
                                      record["expected_state"], record)
        if "reason_contains" in record:
            self.testcase.assertIn(record["reason_contains"],
                                   result.get("reasons", [result.get("reason", "")])[0],
                                   record)

    def _do_assert(self, record):
        check = record["check"]
        stack = self.stack
        if check == "deadline_missed":
            self.testcase.assertEqual(stack.orientation.deadline_missed(),
                                      record["expected"], record)
        elif check == "anchors_missed":
            self.testcase.assertEqual(stack.orientation.anchors_missed(),
                                      record["expected"], record)
        elif check == "anchors_open":
            self.testcase.assertEqual(stack.orientation.anchors_open(),
                                      record["expected"], record)
        elif check == "anchors_missed_empty":
            self.testcase.assertEqual(stack.orientation.anchors_missed(), [])
        elif check == "resolve_refused_after_missed":
            result = stack.registry.resolve_anchor(record["anchor_id"])
            self.testcase.assertFalse(result["granted"])
            self.testcase.assertEqual(result["reason"], record["expected_reason"])
        elif check == "forbidden_actions_refused":
            for action in record["expected"]:
                result = stack.machine.request_action(action)
                self.testcase.assertFalse(result["granted"], action)
                self.testcase.assertEqual(result["reason"], "PRIVILEGED_ACTION_REFUSED")
        elif check == "evaluate_refused_in_closed":
            result = stack.machine.evaluate()
            self.testcase.assertEqual(result["reason"], record["expected_reason"])
        else:  # pragma: no cover
            raise AssertionError("unknown check " + check)


class TestFixtureWorkPeriodDeadline(unittest.TestCase):
    def test_scenario_end_to_end(self):
        runner = FixtureRunner(fixture_path("work_period_deadline.jsonl"), self)
        stack = runner.run()
        self.assertEqual(stack.machine.state, "HOLD_QUARANTINE")
        self.assertTrue(stack.ledger.verify_chain())


class TestFixtureStaleMemory(unittest.TestCase):
    def test_all_entries_match_expected_staleness(self):
        records = load_jsonl(fixture_path("stale_memory.jsonl"))
        config = records[0]
        from chrono_anchor.atomic_clock import AtomicClock, ScriptedTimeSource
        from chrono_anchor.stale_detector import StaleDetector

        source = ScriptedTimeSource(config["now_monotonic_ns"],
                                    config["now_wall_clock_ms"],
                                    config["uncertainty_ms"])
        detector = StaleDetector(AtomicClock(b"nexus-genesis-key-0001", source),
                                 config["max_memory_age_ms"])
        stale_ids, fresh_ids = [], []
        for record in records:
            if record["type"] != "entry":
                continue
            (stale_ids if detector.is_stale(record) else fresh_ids).append(record["entry_id"])
            self.assertEqual(
                detector.is_stale(record), record["expected_stale"],
                record["entry_id"] + ": " + record["note"])
        summary = [r for r in records if r["type"] == "assert"][0]
        self.assertEqual(stale_ids, summary["expected_stale_ids"])
        self.assertEqual(fresh_ids, summary["expected_fresh_ids"])


class TestFixtureDeadlineMiss(unittest.TestCase):
    def test_scenario_end_to_end(self):
        runner = FixtureRunner(fixture_path("deadline_miss.jsonl"), self)
        stack = runner.run()
        self.assertEqual(stack.machine.state, "CLOSED_LEDGER_ENTRY")
        self.assertEqual(stack.registry.status_of("A-PHASE-1"), "MISSED")
        self.assertEqual(stack.registry.status_of("A-PHASE-2"), "OPEN")
        self.assertTrue(stack.ledger.verify_chain())


class TestFixtureClockUncertainty(unittest.TestCase):
    def test_scenario_end_to_end(self):
        runner = FixtureRunner(fixture_path("clock_uncertainty.jsonl"), self)
        stack = runner.run()
        self.assertEqual(stack.machine.state, "ACTIVE")
        self.assertTrue(stack.ledger.verify_chain())
        # Every budget check logged exactly one QUERY event.
        queries = [e for e in stack.ledger.entries() if e["event_type"] == "QUERY"]
        budget_events = [e for e in queries if e["payload"]["api"] == "budget_ok"]
        self.assertEqual(len(budget_events), 8)


if __name__ == "__main__":
    unittest.main()
