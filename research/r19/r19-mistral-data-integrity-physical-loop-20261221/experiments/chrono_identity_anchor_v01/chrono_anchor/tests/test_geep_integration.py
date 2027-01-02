# -*- coding: utf-8 -*-
"""Unit tests: GEEP state machine — transitions, sinks, gates, zero privilege (M8)."""
import tempfile
import unittest
from pathlib import Path

from _support import make_stack

from chrono_anchor.geep_integration import (
    FORBIDDEN_ACTIONS,
    ChronoStack,
    GeepStateError,
    load_jsonl,
)


class TestTransitions(unittest.TestCase):
    def test_init_moves_to_active_exactly_once(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        result = stack.machine.init_work_period()
        self.assertEqual(result["state"], "ACTIVE")
        refused = stack.machine.init_work_period()
        self.assertFalse(refused["granted"])
        self.assertEqual(refused["reason"], "TRANSITION_REFUSED")
        self.assertEqual(stack.ledger.count_events("STATE_TRANSITION"), 1)

    def test_uninitialized_period_cannot_activate(self):
        # Machine over an unsealed manager refuses to leave INIT.
        from chrono_anchor.anchor_registry import AnchorRegistry
        from chrono_anchor.atomic_clock import AtomicClock, ScriptedTimeSource
        from chrono_anchor.budget_guard import BudgetGuard
        from chrono_anchor.geep_integration import GeepStateMachine
        from chrono_anchor.ledger_adapter import ChronoLedger
        from chrono_anchor.stale_detector import StaleDetector
        from chrono_anchor.work_period import WorkPeriodManager

        source = ScriptedTimeSource(1, 1700000100000)
        clock = AtomicClock(b"nexus-genesis-key-0001", source)
        ledger = ChronoLedger(Path(tempfile.mkdtemp()) / "m.jsonl")
        manager = WorkPeriodManager()  # not initialized
        registry = AnchorRegistry(clock, ledger, 5000)
        machine = GeepStateMachine(manager, clock, ledger, registry, None, None,
                                   StaleDetector(clock, 60000), 1000)
        refused = machine.init_work_period()
        self.assertEqual(refused["reason"], "WORK_PERIOD_NOT_INITIALIZED")

    def test_deadline_miss_moves_to_hold(self):
        stack, source = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        source.set(wall_clock_ms=1700003000001)
        result = stack.machine.evaluate()
        self.assertTrue(result["transitioned"])
        self.assertEqual(stack.machine.state, "HOLD_QUARANTINE")
        self.assertIn("DEADLINE_MISSED", result["reasons"][0])

    def test_anchor_miss_moves_to_hold_with_anchor_reason(self):
        stack, source = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        stack.registry.set_anchor("A-1", "L", 1700001900000)
        source.set(wall_clock_ms=1700001905001)  # grace (5000) exceeded by 1 ms
        result = stack.machine.evaluate()
        self.assertEqual(stack.machine.state, "HOLD_QUARANTINE")
        self.assertIn("ANCHOR_MISSED:A-1", result["reasons"])

    def test_budget_exhaustion_moves_to_hold(self):
        stack, source = make_stack(
            tempfile.mkdtemp(),
            work_period_start_ts=1700000000000,
            wall_clock_ms=1700000000000,
            work_period_end_ts=1700000001000,
            work_period_deadline_ts=1700000000500,  # ttd = 500 < min budget 1000
            min_action_budget_ms=1000,
        )
        stack.machine.init_work_period()
        result = stack.machine.evaluate()
        self.assertEqual(stack.machine.state, "HOLD_QUARANTINE")
        self.assertIn("BUDGET_EXHAUSTED:INSUFFICIENT_TIME_TO_DEADLINE",
                      result["reasons"])

    def test_stale_memory_moves_to_hold(self):
        stack, source = make_stack(tempfile.mkdtemp(), max_memory_age_ms=1000)
        stack.machine.init_work_period()
        stack.registry.set_anchor("A-OPEN", "L")
        stack.registry.resolve_anchor("A-OPEN")   # resolved: audit, not memory
        stack.registry.set_anchor("A-STALE", "L")  # still open
        source.set(wall_clock_ms=1700000100000 + 2000)  # open anchor now stale
        result = stack.machine.evaluate()
        self.assertEqual(stack.machine.state, "HOLD_QUARANTINE")
        self.assertIn("STALE_MEMORY_DETECTED:A-STALE", result["reasons"])

    def test_completed_path_requires_ended_period_and_no_open_anchors(self):
        stack, source = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        stack.registry.set_anchor("A-1", "L")
        source.set(wall_clock_ms=1700003600001)  # period ended, anchor open
        result = stack.machine.evaluate()
        self.assertEqual(stack.machine.state, "HOLD_QUARANTINE")
        self.assertIn("OPEN_ANCHORS_AT_PERIOD_END", result["reasons"][0])
        # Fresh run: resolve the anchor before the period ends.
        stack2, source2 = make_stack(tempfile.mkdtemp())
        stack2.machine.init_work_period()
        stack2.registry.set_anchor("A-1", "L")
        stack2.registry.resolve_anchor("A-1")
        source2.set(wall_clock_ms=1700003600001)
        result = stack2.machine.evaluate()
        self.assertEqual(stack2.machine.state, "COMPLETED")
        self.assertEqual(stack2.ledger.count_events("STATE_TRANSITION"), 2)

    def test_evaluate_logs_exactly_one_query_per_tick(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        before = stack.ledger.count_events("QUERY")
        stack.machine.evaluate()
        self.assertEqual(stack.ledger.count_events("QUERY"), before + 1)


class TestSinksAndClosure(unittest.TestCase):
    def _hold(self, **overrides):
        stack, source = make_stack(tempfile.mkdtemp(), **overrides)
        stack.machine.init_work_period()
        source.set(wall_clock_ms=1700003000001)
        stack.machine.evaluate()
        self.assertEqual(stack.machine.state, "HOLD_QUARANTINE")
        return stack, source

    def test_close_from_hold_reaches_closed_ledger_entry(self):
        stack, _ = self._hold()
        result = stack.machine.close_ledger_entry()
        self.assertEqual(result["state"], "CLOSED_LEDGER_ENTRY")
        self.assertEqual(stack.ledger.count_events("CLOSURE"), 1)

    def test_closed_ledger_entry_is_fully_terminal(self):
        stack, _ = self._hold()
        stack.machine.close_ledger_entry()
        for call in (stack.machine.evaluate, stack.machine.close_ledger_entry,
                     stack.machine.init_work_period,
                     lambda: stack.machine.observe_gap(),
                     lambda: stack.machine.request_action("READ_ONLY")):
            with self.subTest(call=call):
                result = call()
                self.assertFalse(result["granted"])
        self.assertEqual(stack.machine.state, "CLOSED_LEDGER_ENTRY")

    def test_close_from_active_is_refused(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        self.assertEqual(stack.machine.close_ledger_entry()["reason"],
                         "CLOSE_ONLY_FROM_SINK")

    def test_restart_replays_state_from_ledger(self):
        stack, _ = self._hold()
        replayed = ChronoStack.from_config(
            make_stack_config(), stack.ledger.path,
            time_source=fresh_source_at(stack))
        self.assertEqual(replayed.machine.state, "HOLD_QUARANTINE")
        replayed.machine.close_ledger_entry()
        final = ChronoStack.from_config(
            make_stack_config(), stack.ledger.path,
            time_source=fresh_source_at(stack))
        self.assertEqual(final.machine.state, "CLOSED_LEDGER_ENTRY")


def make_stack_config(**overrides):
    from _support import make_config

    return make_config(**overrides)


def fresh_source_at(stack):
    from chrono_anchor.atomic_clock import ScriptedTimeSource

    source = ScriptedTimeSource(
        monotonic_ns=stack.clock.time_source.monotonic_ns(),
        wall_clock_ms=stack.clock.time_source.wall_clock_ms(),
        uncertainty_ms=stack.clock.time_source.uncertainty_ms(),
    )
    return source


class TestGates(unittest.TestCase):
    def test_observe_gap_reports_orientation_once_logged(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        before = stack.ledger.count_events("QUERY")
        result = stack.machine.observe_gap()
        self.assertTrue(result["granted"])
        self.assertEqual(result["time_to_deadline"], 2900000)
        self.assertEqual(stack.ledger.count_events("QUERY"), before + 1)
        self.assertEqual(result["gate"], "OBSERVE_GAP")

    def test_scope_probe_and_eval_gain_use_budget_decision(self):
        stack, source = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        self.assertTrue(stack.machine.scope_probe(1000)["budget_ok"])
        source.set(wall_clock_ms=1700002999700)
        source.set(uncertainty_ms=100)
        probe = stack.machine.scope_probe(301)
        self.assertFalse(probe["budget_ok"])
        gain = stack.machine.eval_gain(400)
        self.assertEqual(gain["window"], "OUT_OF_WINDOW")
        gain = stack.machine.eval_gain(200)
        self.assertEqual(gain["window"], "IN_WINDOW")

    def test_gates_are_refused_outside_active(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        for call, gate in ((stack.machine.observe_gap, "OBSERVE_GAP"),
                           (lambda: stack.machine.scope_probe(1), "SCOPE_PROBE"),
                           (lambda: stack.machine.eval_gain(1), "EVAL_GAIN")):
            with self.subTest(gate=gate):
                result = call()
                self.assertFalse(result["granted"])
                self.assertEqual(result["reason"], "GATE_ONLY_IN_ACTIVE")


class TestZeroPrivilegeM8(unittest.TestCase):
    def _states(self):
        stack, source = make_stack(tempfile.mkdtemp())
        yield "INIT", stack, source
        stack.machine.init_work_period()
        yield "ACTIVE", stack, source
        source.set(wall_clock_ms=1700003000001)
        stack.machine.evaluate()
        yield "HOLD_QUARANTINE", stack, source
        stack.machine.close_ledger_entry()
        yield "CLOSED_LEDGER_ENTRY", stack, source

    def test_forbidden_actions_are_refused_from_every_state(self):
        for state, stack, _ in self._states():
            for action in sorted(FORBIDDEN_ACTIONS):
                with self.subTest(state=state, action=action):
                    result = stack.machine.request_action(action)
                    self.assertFalse(result["granted"])
                    self.assertEqual(result["reason"], "PRIVILEGED_ACTION_REFUSED")
                    self.assertEqual(result["outcome"], "REFUSED")

    def test_read_only_requires_permit_and_active_state(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        self.assertEqual(stack.machine.request_action("READ_ONLY")["reason"],
                         "ACTION_ONLY_IN_ACTIVE")
        stack.machine.init_work_period()
        result = stack.machine.request_action("READ_ONLY")
        self.assertEqual(result["terminal_state"], "PERMIT_REQUIRED")
        self.assertEqual(result["acceptance"], "NOT_GRANTED")

    def test_unknown_action_is_refused(self):
        stack, _ = make_stack(tempfile.mkdtemp())
        stack.machine.init_work_period()
        self.assertEqual(stack.machine.request_action("DEPLOY_PROD")["reason"],
                         "ACTION_UNKNOWN")


class TestLoadJsonl(unittest.TestCase):
    def test_valid_fixture_loads(self):
        path = Path(__file__).resolve().parents[1] / "fixtures" / "deadline_miss.jsonl"
        records = load_jsonl(path)
        self.assertEqual(records[0]["type"], "config")

    def test_malformed_fixture_variants_fail_closed(self):
        base = Path(tempfile.mkdtemp())
        cases = {
            "bad json": '{"type": "config"\n',
            "empty line": '\n{"type": "config"}\n',
            "not object": '[1, 2]\n',
            "partial": '{"type": "config"}',
        }
        for name, text in cases.items():
            with self.subTest(name=name):
                path = base / (name.replace(" ", "_") + ".jsonl")
                path.write_text(text, encoding="utf-8")
                with self.assertRaises(GeepStateError):
                    load_jsonl(path)


if __name__ == "__main__":
    unittest.main()
