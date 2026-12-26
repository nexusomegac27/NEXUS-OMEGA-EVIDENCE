# -*- coding: utf-8 -*-
"""Temporal Budget Guard for CHRONO_IDENTITY_ANCHOR v0.1.

``budget_ok(next_action_ms)`` decides fail-closed whether the remaining time
suffices for the next action (spec 4.6 / GEEP SCOPE_PROBE):

1. invalid or negative action input          -> False (NEXT_ACTION_MS_INVALID)
2. deadline already passed                   -> False (DEADLINE_PASSED)
3. clock uncertainty > configured maximum    -> False (CLOCK_UNCERTAINTY_EXCEEDS_MAX)
4. clock uncertainty >= time to deadline     -> False (CLOCK_UNCERTAINTY_SWALLOWS_DEADLINE)
5. next action needs more than the deadline  -> False (INSUFFICIENT_TIME_TO_DEADLINE)
6. next action needs more than period end    -> False (INSUFFICIENT_TIME_TO_PERIOD_END)
7. otherwise                                 -> True

Each ``budget_ok`` call logs exactly one QUERY event (M9).  ``check_raw``
performs the same decision without logging (used by EVAL_GAIN/evaluate).
"""
from __future__ import annotations

from typing import Optional, Tuple

from .atomic_clock import AtomicClock
from .ledger_adapter import ChronoLedger
from .temporal_orientation import TemporalOrientation


def _valid_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


class BudgetGuard:
    """Fail-closed temporal budget check for the next agent action."""

    def __init__(self, orientation: TemporalOrientation, clock: AtomicClock,
                 ledger: ChronoLedger, max_clock_uncertainty_ms: int) -> None:
        if not _valid_int(max_clock_uncertainty_ms) or max_clock_uncertainty_ms < 0:
            raise ValueError("MAX_CLOCK_UNCERTAINTY_INVALID")
        self._orientation = orientation
        self._clock = clock
        self._ledger = ledger
        self._max_uncertainty = max_clock_uncertainty_ms
        self._counter = 0
        self.last_check: Optional[dict] = None

    def check_raw(self, next_action_ms: object) -> Tuple[bool, Optional[str]]:
        """Decision without ledger logging; returns (ok, refusal_reason)."""
        if not _valid_int(next_action_ms) or next_action_ms < 0:
            return False, "NEXT_ACTION_MS_INVALID"
        ttd = self._orientation.time_to_deadline_raw()
        if ttd <= 0:
            return False, "DEADLINE_PASSED"
        uncertainty = self._clock.time_source.uncertainty_ms()
        if not _valid_int(uncertainty):
            return False, "CLOCK_UNCERTAINTY_INVALID"
        if uncertainty > self._max_uncertainty:
            return False, "CLOCK_UNCERTAINTY_EXCEEDS_MAX"
        if uncertainty >= ttd:
            return False, "CLOCK_UNCERTAINTY_SWALLOWS_DEADLINE"
        if next_action_ms > ttd:
            return False, "INSUFFICIENT_TIME_TO_DEADLINE"
        if next_action_ms > self._orientation.time_remaining_raw():
            return False, "INSUFFICIENT_TIME_TO_PERIOD_END"
        return True, None

    def budget_ok(self, next_action_ms: object) -> bool:
        """Public API: decision + exactly one QUERY ledger entry."""
        ok, reason = self.check_raw(next_action_ms)
        self._counter += 1
        query_id = "BQ-%06d" % self._counter
        ts = self._clock.stamp("QUERY:budget_ok:%s" % query_id)
        self._ledger.append("QUERY", ts, {
            "query_id": query_id,
            "api": "budget_ok",
            "result": {"next_action_ms": next_action_ms if isinstance(next_action_ms, int)
                       and not isinstance(next_action_ms, bool) else str(next_action_ms),
                       "ok": ok,
                       "reason": reason},
            "event_key": "E:" + ts.chain_hash,
        })
        self.last_check = {"ok": ok, "reason": reason, "next_action_ms": next_action_ms,
                           "query_id": query_id}
        return ok


__all__ = ["BudgetGuard"]
