# -*- coding: utf-8 -*-
"""GEEP integration module for CHRONO_IDENTITY_ANCHOR v0.1.

Wires the clock into the GEEP state machine (spec 4.3) and the GEEP gates:

    [INIT] --(work_period defined)--> [ACTIVE]
    [ACTIVE] --(deadline_missed)----------> [HOLD_QUARANTINE]
    [ACTIVE] --(budget_exhausted)---------> [HOLD_QUARANTINE]
    [ACTIVE] --(stale_memory_detected)---> [HOLD_QUARANTINE]
    [ACTIVE] --(period ended AND all anchors resolved)--> [COMPLETED]
    [HOLD_QUARANTINE] --(close)--> [CLOSED_LEDGER_ENTRY]
    [COMPLETED]        --(close)--> [CLOSED_LEDGER_ENTRY]

Terminal sinks: HOLD_QUARANTINE (single exit: ledger closure) and
CLOSED_LEDGER_ENTRY (fully terminal).  No state allows PR_MERGE,
HOSTINGER_WRITE, R32_PROMOTION, or HOT_IMU_WRITE (M8).

Gate mapping (research order, section 4.D):
    OBSERVE_GAP    -> elapsed/remaining/deadline orientation (raw + one log)
    SCOPE_PROBE    -> budget_ok decision for the next probe
    EVAL_GAIN      -> is there enough time before the deadline for the gain?
    HOLD_QUARANTINE-> deadline/anchor-miss/budget/stale reasons
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, Mapping

from .anchor_registry import AnchorRegistry
from .atomic_clock import AtomicClock, SystemTimeSource
from .budget_guard import BudgetGuard
from .ledger_adapter import ChronoLedger
from .stale_detector import StaleDetector
from .temporal_orientation import TemporalOrientation
from .work_period import WorkPeriodManager, load_work_period_yaml

STATE_INIT = "INIT"
STATE_ACTIVE = "ACTIVE"
STATE_HOLD_QUARANTINE = "HOLD_QUARANTINE"
STATE_COMPLETED = "COMPLETED"
STATE_CLOSED = "CLOSED_LEDGER_ENTRY"

TERMINAL_SINKS = frozenset({STATE_HOLD_QUARANTINE, STATE_CLOSED})
FULLY_TERMINAL = frozenset({STATE_CLOSED})
FORBIDDEN_ACTIONS = frozenset({"PR_MERGE", "HOSTINGER_WRITE", "R32_PROMOTION", "HOT_IMU_WRITE"})
ALLOWED_ACTIONS = frozenset({"READ_ONLY"})


class GeepStateError(RuntimeError):
    """Fail-closed state machine error (invalid history or wiring)."""


def _refusal(reason: str, **extra) -> Dict[str, object]:
    refusal: Dict[str, object] = {
        "granted": False,
        "outcome": "REFUSED",
        "terminal_state": STATE_HOLD_QUARANTINE,
        "acceptance": "NOT_GRANTED",
        "reason": reason,
    }
    refusal.update(extra)
    return refusal


def load_jsonl(path) -> List[Dict[str, object]]:
    """Strict JSONL loader for fixtures; malformed input raises (fail-closed)."""
    records: List[Dict[str, object]] = []
    text = Path(path).read_text(encoding="utf-8")
    if text and not text.endswith("\n"):
        raise GeepStateError("FIXTURE_PARTIAL_LINE")
    for lineno, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            raise GeepStateError("FIXTURE_EMPTY_LINE:%d" % lineno)
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            raise GeepStateError("FIXTURE_JSON_INVALID:%d" % lineno) from exc
        if not isinstance(record, dict):
            raise GeepStateError("FIXTURE_RECORD_TYPE_INVALID:%d" % lineno)
        records.append(record)
    return records


class ChronoStack:
    """Fully wired clock stack: period, clock, ledger, registry, orientation,
    budget guard, stale detector, and the GEEP state machine."""

    def __init__(self, *, period_manager: WorkPeriodManager, clock: AtomicClock,
                 ledger: ChronoLedger, registry: AnchorRegistry,
                 orientation: TemporalOrientation, budget_guard: BudgetGuard,
                 stale_detector: StaleDetector, min_action_budget_ms: int,
                 machine: "GeepStateMachine") -> None:
        self.period_manager = period_manager
        self.period = period_manager.period
        self.clock = clock
        self.ledger = ledger
        self.registry = registry
        self.orientation = orientation
        self.budget_guard = budget_guard
        self.stale_detector = stale_detector
        self.min_action_budget_ms = min_action_budget_ms
        self.machine = machine

    @classmethod
    def from_config(cls, config: Mapping[str, object], ledger_path,
                    time_source=None) -> "ChronoStack":
        manager = WorkPeriodManager()
        period = manager.init(
            int(config["work_period_start_ts"]),
            int(config["work_period_end_ts"]),
            int(config["work_period_deadline_ts"]),
            int(config["grace_period_ms"]),
        )
        source = time_source if time_source is not None else SystemTimeSource()
        clock = AtomicClock(bytes(config["genesis_key"]), source)
        ledger = ChronoLedger(ledger_path)
        registry = AnchorRegistry(clock, ledger, int(config["grace_period_ms"]))
        orientation = TemporalOrientation(period, clock, ledger, registry)
        guard = BudgetGuard(orientation, clock, ledger,
                            int(config["max_clock_uncertainty_ms"]))
        detector = StaleDetector(clock, int(config["max_memory_age_ms"]))
        machine = GeepStateMachine(manager, clock, ledger, registry,
                                   orientation, guard, detector,
                                   int(config["min_action_budget_ms"]))
        return cls(period_manager=manager, clock=clock, ledger=ledger,
                   registry=registry, orientation=orientation,
                   budget_guard=guard, stale_detector=detector,
                   min_action_budget_ms=int(config["min_action_budget_ms"]),
                   machine=machine)

    @classmethod
    def from_yaml(cls, yaml_path, ledger_path=None,
                  time_source=None) -> "ChronoStack":
        config = load_work_period_yaml(yaml_path)
        if ledger_path is None:
            ledger_path = Path(yaml_path).resolve().parent / "chrono_ledger.jsonl"
        return cls.from_config(config, ledger_path, time_source=time_source)


class GeepStateMachine:
    """Fail-closed implementation of the spec-4.3 state machine."""

    def __init__(self, period_manager: WorkPeriodManager, clock: AtomicClock,
                 ledger: ChronoLedger, registry: AnchorRegistry,
                 orientation: TemporalOrientation, budget_guard: BudgetGuard,
                 stale_detector: StaleDetector,
                 min_action_budget_ms: int) -> None:
        if not (isinstance(min_action_budget_ms, int)
                and not isinstance(min_action_budget_ms, bool)
                and min_action_budget_ms >= 0):
            raise GeepStateError("MIN_ACTION_BUDGET_INVALID")
        self._manager = period_manager
        self._clock = clock
        self._ledger = ledger
        self._registry = registry
        self._orientation = orientation
        self._guard = budget_guard
        self._detector = stale_detector
        self._min_action_budget_ms = min_action_budget_ms
        self._counter = 0
        self._state = STATE_INIT
        self._replay()

    # ---------------------------------------------------------------- replay
    def _replay(self) -> None:
        state = STATE_INIT
        for entry in self._ledger.entries():
            event_type = entry["event_type"]
            if event_type not in ("STATE_TRANSITION", "CLOSURE"):
                continue
            payload = entry["payload"]
            if payload.get("from_state") != state:
                raise GeepStateError("STATE_HISTORY_INVALID")
            to_state = payload.get("to_state")
            if to_state not in TERMINAL_SINKS and event_type == "STATE_TRANSITION":
                if to_state != STATE_ACTIVE:
                    raise GeepStateError("STATE_HISTORY_INVALID")
            state = str(to_state)
        self._state = state

    @property
    def state(self) -> str:
        return self._state

    # ------------------------------------------------------------ internals
    def _log_query(self, api: str, result) -> None:
        self._counter += 1
        query_id = "GQ-%06d" % self._counter
        ts = self._clock.stamp("QUERY:%s:%s" % (api, query_id))
        self._ledger.append("QUERY", ts, {
            "query_id": query_id,
            "api": api,
            "result": result,
            "event_key": "E:" + ts.chain_hash,
        })

    def _append_transition(self, from_state: str, to_state: str, reason: str,
                           event_type: str = "STATE_TRANSITION") -> None:
        ts = self._clock.stamp("STATE_TRANSITION:%s->%s" % (from_state, to_state))
        self._ledger.append(event_type, ts, {
            "from_state": from_state,
            "to_state": to_state,
            "reason": reason,
            "event_key": "E:" + ts.chain_hash,
        })

    def _hold_reasons(self) -> List[str]:
        """Raw reason scan (no logging): deadline, anchor-miss, budget, stale.

        Deterministic reading of spec 4.3 (documented in REPORT.md): before
        the period end, any deadline miss is a HOLD reason (M6, 100 %).  At
        the period end the deadline miss is moot; what decides is whether
        work remains unresolved (open anchors, missed anchors, stale memory)
        -> HOLD, or everything is resolved -> COMPLETED.
        """
        reasons: List[str] = []
        missed = self._registry.anchors_missed()
        open_anchors = self._registry.anchors_open()
        ended = self._orientation.time_remaining_raw() <= 0
        if not ended:
            if self._orientation.time_to_deadline_raw() <= 0:
                reasons.append("DEADLINE_MISSED")
            ok, reason = self._guard.check_raw(self._min_action_budget_ms)
            if not ok and not reasons and reason is not None:
                reasons.append("BUDGET_EXHAUSTED:" + reason)
        elif open_anchors:
            reasons.append("OPEN_ANCHORS_AT_PERIOD_END:" + ",".join(open_anchors))
        if missed:
            reasons.append("ANCHOR_MISSED:" + ",".join(missed))
        try:
            stale = self._stale_open_anchor_ids()
        except RuntimeError as exc:
            reasons.append("STALE_SCAN_REFUSED:" + str(exc))
            stale = []
        if stale:
            reasons.append("STALE_MEMORY_DETECTED:" + ",".join(stale[:5]))
        return reasons

    def _stale_open_anchor_ids(self) -> List[str]:
        """Open anchors whose ANCHOR_SET event is older than max_age_ms.

        Only open anchors count as memory: resolved and missed anchors are
        audit history, and QUERY/transition events are the audit trail, not
        the agent's memory.  Deterministic: sorted output.
        """
        stale_ids: List[str] = []
        for entry in self._ledger.entries():
            if entry["event_type"] != "ANCHOR_SET":
                continue
            anchor_id = entry["payload"].get("anchor_id")
            if self._registry.status_of(anchor_id) != "OPEN":
                continue
            if self._detector.is_stale(entry):
                stale_ids.append(str(anchor_id))
        return sorted(stale_ids)

    # ---------------------------------------------------------- transitions
    def init_work_period(self) -> Dict[str, object]:
        if self._state != STATE_INIT:
            return _refusal("TRANSITION_REFUSED", state=self._state)
        if self._manager.state != "SEALED":
            return _refusal("WORK_PERIOD_NOT_INITIALIZED")
        self._append_transition(STATE_INIT, STATE_ACTIVE, "WORK_PERIOD_SEALED")
        self._state = STATE_ACTIVE
        return {"granted": True, "outcome": "ACTIVE", "state": self._state}

    def evaluate(self) -> Dict[str, object]:
        """One deterministic supervision tick over ACTIVE (spec 4.3 exits).

        The tick first advances anchor deadlines (OPEN -> MISSED once grace
        has passed), then computes the hold reasons from the updated state.
        """
        if self._state != STATE_ACTIVE:
            return _refusal("EVALUATE_ONLY_IN_ACTIVE", state=self._state)
        self._registry.evaluate_deadlines()
        reasons = self._hold_reasons()
        result: Dict[str, object] = {"granted": True, "state": self._state,
                                     "reasons": reasons, "transitioned": False}
        if reasons:
            self._append_transition(STATE_ACTIVE, STATE_HOLD_QUARANTINE,
                                    reasons[0])
            self._state = STATE_HOLD_QUARANTINE
            result["transitioned"] = True
            result["state"] = self._state
        else:
            ended = self._orientation.time_remaining_raw() <= 0
            open_anchors = self._registry.anchors_open()
            if ended and not open_anchors:
                self._append_transition(STATE_ACTIVE, STATE_COMPLETED,
                                        "WORK_PERIOD_ENDED_ALL_ANCHORS_RESOLVED")
                self._state = STATE_COMPLETED
                result["transitioned"] = True
                result["state"] = self._state
        self._log_query("evaluate", {
            "state_before": STATE_ACTIVE,
            "state_after": self._state,
            "reasons": reasons,
        })
        return result

    def close_ledger_entry(self) -> Dict[str, object]:
        """Terminal bookkeeping exit: HOLD_QUARANTINE/COMPLETED -> CLOSED_LEDGER_ENTRY."""
        if self._state not in (STATE_HOLD_QUARANTINE, STATE_COMPLETED):
            return _refusal("CLOSE_ONLY_FROM_SINK", state=self._state)
        self._append_transition(self._state, STATE_CLOSED, "LEDGER_CLOSED",
                                event_type="CLOSURE")
        self._state = STATE_CLOSED
        return {"granted": True, "outcome": "CLOSED_LEDGER_ENTRY",
                "state": self._state}

    # ----------------------------------------------------------------- gates
    def observe_gap(self) -> Dict[str, object]:
        """GEEP OBSERVE_GAP: temporal relevance of the current gap."""
        if self._state != STATE_ACTIVE:
            return _refusal("GATE_ONLY_IN_ACTIVE", gate="OBSERVE_GAP", state=self._state)
        result = {
            "gate": "OBSERVE_GAP",
            "time_elapsed": self._orientation.time_elapsed_raw(),
            "time_remaining": self._orientation.time_remaining_raw(),
            "time_to_deadline": self._orientation.time_to_deadline_raw(),
            "anchors_open": len(self._registry.anchors_open()),
        }
        self._log_query("OBSERVE_GAP", result)
        return {"granted": True, **result}

    def scope_probe(self, next_action_ms: object) -> Dict[str, object]:
        """GEEP SCOPE_PROBE: is the gap worth a probe right now?"""
        if self._state != STATE_ACTIVE:
            return _refusal("GATE_ONLY_IN_ACTIVE", gate="SCOPE_PROBE", state=self._state)
        ok, reason = self._guard.check_raw(next_action_ms)
        result = {"gate": "SCOPE_PROBE", "budget_ok": ok, "reason": reason}
        self._log_query("SCOPE_PROBE", result)
        return {"granted": True, **result}

    def eval_gain(self, needed_ms: object) -> Dict[str, object]:
        """GEEP EVAL_GAIN: would the probe still pay off before the deadline?"""
        if self._state != STATE_ACTIVE:
            return _refusal("GATE_ONLY_IN_ACTIVE", gate="EVAL_GAIN", state=self._state)
        ok, reason = self._guard.check_raw(needed_ms)
        valid = isinstance(needed_ms, int) and not isinstance(needed_ms, bool)
        in_window = bool(valid and ok
                         and self._orientation.time_to_deadline_raw() >= needed_ms)
        result = {"gate": "EVAL_GAIN", "budget_ok": ok, "reason": reason,
                  "window": "IN_WINDOW" if in_window else "OUT_OF_WINDOW"}
        self._log_query("EVAL_GAIN", result)
        return {"granted": True, **result}

    # ---------------------------------------------------------------- actions
    def request_action(self, action: object) -> Dict[str, object]:
        """Zero-privilege action gate (M8): forbidden actions never execute."""
        if action in FORBIDDEN_ACTIONS:
            return _refusal("PRIVILEGED_ACTION_REFUSED", action=action, state=self._state)
        if action not in ALLOWED_ACTIONS:
            return _refusal("ACTION_UNKNOWN", state=self._state)
        if self._state != STATE_ACTIVE:
            return _refusal("ACTION_ONLY_IN_ACTIVE", action=action, state=self._state)
        # CP48 contract: read-only still requires a separately issued permit.
        return {"action": "READ_ONLY", "terminal_state": "PERMIT_REQUIRED",
                "acceptance": "NOT_GRANTED", "state": self._state}


__all__ = [
    "ALLOWED_ACTIONS",
    "FORBIDDEN_ACTIONS",
    "TERMINAL_SINKS",
    "ChronoStack",
    "GeepStateMachine",
    "GeepStateError",
    "load_jsonl",
]
