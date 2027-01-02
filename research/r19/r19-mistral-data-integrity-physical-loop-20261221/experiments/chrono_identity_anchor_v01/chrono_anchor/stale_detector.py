# -*- coding: utf-8 -*-
"""Stale Memory Detector for CHRONO_IDENTITY_ANCHOR v0.1.

``is_stale(entry)`` decides whether a ledger-style entry is older than
``max_age_ms`` (GEEP HOLD_QUARANTINE input, temporal memory decay):

    stale  <=>  now_wall_clock_ms - entry.ts.wall_clock_ms  >  max_age_ms

Fail-closed: a malformed entry (missing/invalid ``ts``) raises instead of
guessing.  The boundary is strict: an entry exactly ``max_age_ms`` old is
not stale.
"""
from __future__ import annotations

from typing import Iterable, List

from .atomic_clock import AtomicClock


class StaleDetectorError(RuntimeError):
    """Fail-closed stale detection error (malformed entry, invalid config)."""


def _valid_int(value: object) -> bool:
    return (isinstance(value, int) and not isinstance(value, bool) and value >= 0)


class StaleDetector:
    """Deterministic staleness decision over atomic timestamps."""

    def __init__(self, clock: AtomicClock, max_age_ms: int) -> None:
        if not _valid_int(max_age_ms) or max_age_ms <= 0:
            raise StaleDetectorError("MAX_AGE_MS_INVALID")
        self._clock = clock
        self._max_age_ms = max_age_ms

    @property
    def max_age_ms(self) -> int:
        return self._max_age_ms

    def is_stale(self, entry: object) -> bool:
        """True iff the entry is strictly older than max_age_ms; malformed
        entries raise (fail-closed)."""
        if not isinstance(entry, dict):
            raise StaleDetectorError("ENTRY_TYPE_INVALID")
        ts = entry.get("ts")
        if not isinstance(ts, dict):
            raise StaleDetectorError("ENTRY_TS_INVALID")
        wall = ts.get("wall_clock_ms")
        if not _valid_int(wall):
            raise StaleDetectorError("ENTRY_TS_INVALID")
        return (self._clock.time_source.wall_clock_ms() - wall) > self._max_age_ms

    def scan_entries(self, entries: Iterable[object]) -> List[str]:
        """Return the entry ids of all stale entries; first malformed entry
        raises (no silent skipping).  Entries without an id are identified
        by their list position."""
        stale: List[str] = []
        for index, entry in enumerate(entries):
            if self.is_stale(entry):
                entry_id = entry.get("entry_id", entry.get("event_id"))
                stale.append(str(entry_id) if entry_id is not None else "index:%d" % index)
        return stale


__all__ = ["StaleDetector", "StaleDetectorError"]
