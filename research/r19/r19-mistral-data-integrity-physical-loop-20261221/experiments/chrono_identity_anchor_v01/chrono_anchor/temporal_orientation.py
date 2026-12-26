# -*- coding: utf-8 -*-
"""Temporal Orientation API for CHRONO_IDENTITY_ANCHOR v0.1.

Provides the orientation questions of spec 4.6:

    time_elapsed(), time_remaining(), time_to_deadline(),
    anchors_open(), anchors_missed(), deadline_missed()

Rule (spec 4.6): every public query writes exactly one ledger QUERY event
(``query_id``, ``api``, ``result``, ``ts``).  The clock is not silent — it
documents every query (M9).  Internal raw helpers (used by BudgetGuard and
the state machine) do not log, so each *public* query stays exactly one
ledger entry.
"""
from __future__ import annotations

from typing import List

from .anchor_registry import AnchorRegistry
from .atomic_clock import AtomicClock
from .ledger_adapter import ChronoLedger
from .work_period import WorkPeriod


class TemporalOrientation:
    """Deterministic temporal orientation over a sealed work period."""

    def __init__(self, period: WorkPeriod, clock: AtomicClock,
                 ledger: ChronoLedger, registry: AnchorRegistry) -> None:
        self._period = period
        self._clock = clock
        self._ledger = ledger
        self._registry = registry
        self._query_counter = 0

    # ------------------------------------------------------------- internals
    def _now_wall_ms(self) -> int:
        return self._clock.time_source.wall_clock_ms()

    def time_elapsed_raw(self) -> int:
        return self._now_wall_ms() - self._period.start_ts

    def time_remaining_raw(self) -> int:
        return self._period.end_ts - self._now_wall_ms()

    def time_to_deadline_raw(self) -> int:
        return self._period.deadline_ts - self._now_wall_ms()

    def _log_query(self, api: str, result) -> None:
        self._query_counter += 1
        query_id = "Q-%06d" % self._query_counter
        ts = self._clock.stamp("QUERY:%s:%s" % (api, query_id))
        self._ledger.append("QUERY", ts, {
            "query_id": query_id,
            "api": api,
            "result": result,
            "event_key": "E:" + ts.chain_hash,
        })

    # ---------------------------------------------------------------- public
    def time_elapsed(self) -> int:
        """ms since work_period.start_ts (raw arithmetic; documented GAP for
        pre-start queries)."""
        result = self.time_elapsed_raw()
        self._log_query("time_elapsed", result)
        return result

    def time_remaining(self) -> int:
        """ms until work_period.end_ts (negative once the period has ended)."""
        result = self.time_remaining_raw()
        self._log_query("time_remaining", result)
        return result

    def time_to_deadline(self) -> int:
        """ms until work_period.deadline_ts (negative once missed)."""
        result = self.time_to_deadline_raw()
        self._log_query("time_to_deadline", result)
        return result

    def anchors_open(self) -> List[str]:
        result = self._registry.anchors_open()
        self._log_query("anchors_open", result)
        return result

    def anchors_missed(self) -> List[str]:
        result = self._registry.anchors_missed()
        self._log_query("anchors_missed", result)
        return result

    def deadline_missed(self) -> bool:
        """True when the work-period deadline has passed or an anchor is MISSED."""
        result = self.time_to_deadline_raw() <= 0 or bool(self._registry.anchors_missed())
        self._log_query("deadline_missed", result)
        return result


__all__ = ["TemporalOrientation"]
