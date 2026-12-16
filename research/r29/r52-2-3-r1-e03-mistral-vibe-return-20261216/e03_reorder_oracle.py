"""E03 — Independent Event-Time Reorder Oracle (MISTRAL/VIBE).

Pure-Python reference oracle for the NEXUS R52_2_3 R1 mandate E03
(Event-Time, Reorder). Implements the contract deltas fixed by AXIOM:

  DELTA03  Record identity and sort key are separated.
  DELTA04  Late rejection against the last emitted canonical key.
  DELTA05  Watermark semantics (inclusive release) and mandatory final flush.

Identity model (separation of identities):
  Record-ID         (device, boot, session, stream, seq)
  Sort key          (t0_ns, stream, seq)   [canonical emission order]
  Content identity  digest of the exact record bytes

Dispositions of offer():
  COMMITTED_IDEMPOTENT   same Record-ID + same content digest already committed
  CONFLICT_REJECT        same Record-ID, different content digest (or in-window duplicate)
  LATE_REJECT            canonical sort key older than the last emitted canonical key
  BUFFERED               held in the bound window (normal case; never an error)

Release semantics:
  canonical key k = (t0, stream, seq) is released iff k[0] <= watermark
  (LESS_THAN_OR_EQUAL, inclusive), emitted in ascending canonical key order.
  REVERSE_OUTPUT: PROHIBITED — the emitted sequence of sort keys is strictly
  ascending by construction; this oracle's tests enforce it.

Balance invariant (checked by strict_balance_closes()):
  offered == committed + committed_idempotent + conflict_reject + late_reject
             + len(buffer)     (after close(): len(buffer) == 0)

No external dependencies. Python >= 3.10.
"""

from __future__ import annotations

import hashlib
import heapq
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

# ---------------------------------------------------------------------------
# Pre-fixed oracles (NOT to be adapted after execution)
# ---------------------------------------------------------------------------

ORACLE_RELEASE_COMPARATOR = "LESS_THAN_OR_EQUAL"
ORACLE_CANONICAL_TIE_ORDER = "STREAM_THEN_SEQUENCE"
ORACLE_FINAL_FLUSH = "REQUIRED"
ORACLE_REVERSE_OUTPUT = "PROHIBITED"
ORACLE_SAME_ID_SAME_BYTES = "IDEMPOTENT"
ORACLE_SAME_ID_DIFFERENT_BYTES = "CONFLICT_REJECT"
ORACLE_OLDER_THAN_LAST_EMITTED = "EXPLICIT_LATE_DISPOSITION"

DISPOSITIONS = (
    "COMMITTED_IDEMPOTENT",
    "CONFLICT_REJECT",
    "LATE_REJECT",
    "BUFFERED",
)


@dataclass(frozen=True)
class Event:
    """An immutable event record with separated identities."""

    device: str
    boot: str
    session: str
    stream: int
    seq: int
    t0_ns: int
    payload: bytes

    @property
    def record_id(self) -> Tuple[str, str, str, int, int]:
        return (self.device, self.boot, self.session, self.stream, self.seq)

    @property
    def sort_key(self) -> Tuple[int, int, int]:
        return (self.t0_ns, self.stream, self.seq)

    @property
    def content_digest(self) -> str:
        """Digest over the exact record bytes: the canonical serialization of
        the FULL record (t0, stream, seq, payload) — not the payload alone.
        Content identity follows AXIOM's contract: the record bytes include
        the event time, so the same Record-ID with a different T0 is a
        content conflict, not an idempotent replay."""
        h = hashlib.sha256()
        h.update(str(self.t0_ns).encode())
        h.update(b"|")
        h.update(str(self.stream).encode())
        h.update(b"|")
        h.update(str(self.seq).encode())
        h.update(b"|")
        h.update(self.payload)
        return h.hexdigest()


@dataclass
class ReorderStats:
    offered: int = 0
    buffered_offers: int = 0
    committed: int = 0
    committed_idempotent: int = 0
    conflict_reject: int = 0
    late_reject: int = 0
    last_emitted_key: Optional[Tuple[int, int, int]] = None

    def as_dict(self) -> Dict[str, object]:
        return dict(self.__dict__)


class ReorderOracle:
    """Canonical event-time reorder buffer with inclusive watermark release."""

    def __init__(self, delta_w_ns: int) -> None:
        if delta_w_ns < 0:
            raise ValueError("delta_w_ns must be >= 0")
        self.delta_w_ns = int(delta_w_ns)
        self._heap: List[Tuple[int, int, int, Event]] = []
        self._open_ids: Dict[Tuple[str, str, str, int, int], str] = {}
        self._committed_ids: Dict[Tuple[str, str, str, int, int], str] = {}
        self._emitted: List[Event] = []
        self._max_t0_seen: Optional[int] = None
        self.stats = ReorderStats()
        self.closed = False

    # -- public API ---------------------------------------------------------

    def offer(self, ev: Event) -> str:
        """Offer one event. Returns the disposition; never raises on data."""
        if self.closed:
            raise RuntimeError("oracle closed; SEALED is terminal")
        self.stats.offered += 1

        rid = ev.record_id
        digest = ev.content_digest

        # --- identity handling (DELTA03) -----------------------------------
        if rid in self._committed_ids:
            if self._committed_ids[rid] == digest:
                self.stats.committed_idempotent += 1
                return "COMMITTED_IDEMPOTENT"
            self.stats.conflict_reject += 1
            return "CONFLICT_REJECT"
        if rid in self._open_ids:
            if self._open_ids[rid] == digest:
                self.stats.committed_idempotent += 1
                return "COMMITTED_IDEMPOTENT"
            self.stats.conflict_reject += 1
            return "CONFLICT_REJECT"

        # --- late handling (DELTA04) ----------------------------------------
        lek = self.stats.last_emitted_key
        if lek is not None and ev.sort_key < lek:
            self.stats.late_reject += 1
            return "LATE_REJECT"

        # --- buffer ----------------------------------------------------------
        self._open_ids[rid] = digest
        self.stats.buffered_offers += 1
        t0 = ev.t0_ns
        self._max_t0_seen = t0 if self._max_t0_seen is None else max(self._max_t0_seen, t0)
        heapq.heappush(self._heap, (*ev.sort_key, ev))
        self._drain(self._max_t0_seen - self.delta_w_ns)
        return "BUFFERED"

    def flush(self) -> List[Event]:
        """Mandatory final flush (DELTA05): release everything, in order."""
        if self.closed:
            return list(self._emitted)
        while self._heap:
            self._emit_one()
        return list(self._emitted)

    def close(self) -> List[Event]:
        self.flush()
        self.closed = True
        return list(self._emitted)

    def committed(self) -> List[Event]:
        return list(self._emitted)

    def pending(self) -> int:
        return len(self._heap)

    def strict_balance_closes(self) -> bool:
        s = self.stats
        return (
            s.offered
            == s.committed
            + s.committed_idempotent
            + s.conflict_reject
            + s.late_reject
            + len(self._heap)
        )

    # -- internals ----------------------------------------------------------

    def _drain(self, watermark_ns: int) -> None:
        while self._heap and self._heap[0][0] <= watermark_ns:
            self._emit_one()

    def _emit_one(self) -> Event:
        t0, stream, seq, ev = heapq.heappop(self._heap)
        self._open_ids.pop(ev.record_id, None)
        self._committed_ids[ev.record_id] = ev.content_digest
        self.stats.committed += 1
        self.stats.last_emitted_key = (t0, stream, seq)
        self._emitted.append(ev)
        return ev


def max_inversion_span(arrival: List[Event]) -> int:
    """L_max in ns: the maximal event lateness against the prior T0 maximum.

        L_max = max_i ( max_{j<=i} T0_j - T0_i )

    This is a DELAY quantity. It is recorded separately from the algorithmic
    minimum watermark; in general  L_max != DeltaW_min  (AXIOM R52_2_3,
    section IV — definition caveat ACCEPTED_WITH_DEFINITION_CAVEAT).
    """
    if not arrival:
        return 0
    l_max = 0
    running_max = arrival[0].t0_ns
    for ev in arrival[1:]:
        l_max = max(l_max, running_max - ev.t0_ns)
        running_max = max(running_max, ev.t0_ns)
    return max(l_max, 0)


def replay(arrival: List[Event], delta_w_ns: int) -> Dict[str, object]:
    """Heap replay of `arrival` with inclusive watermark max_seen - delta_w.

    Returns output keys, late rejections and a canonical-order verdict.
    Definition caveat: this is the exhaustive per-arrival replay semantics
    (release every key k with k.t0 <= max_seen - delta_w, LESS_THAN_OR_EQUAL,
    canonical tie order STREAM_THEN_SEQUENCE, mandatory final flush).
    """
    oracle = ReorderOracle(delta_w_ns)
    for ev in arrival:
        oracle.offer(ev)
    oracle.flush()
    keys = [e.sort_key for e in oracle._emitted]
    canon = sorted(keys)
    return {
        "delta_w_ns": delta_w_ns,
        "emitted_keys": keys,
        "canonical": keys == canon,
        "complete": len(keys) == len(arrival),
        "late_rejects": oracle.stats.late_reject,
        "conflict_rejects": oracle.stats.conflict_reject,
        "balance_closes": oracle.strict_balance_closes(),
    }


def _replay_complete(arrival: List[Event], delta_w_ns: int) -> bool:
    r = replay(arrival, delta_w_ns)
    return bool(r["complete"]) and bool(r["canonical"]) and r["late_rejects"] == 0


def min_watermark_by_replay(arrival: List[Event], hi: Optional[int] = None) -> int:
    """Exact algorithmic minimum inclusive watermark for the arrival order.

    Monotone search: if delta_w reproduces the canonical output completely
    (no late rejections), any larger delta_w does as well, so the predicate
    is monotone and binary search over [0, hi] is exact. The returned value
    is the smallest admissible delta_w (>= 0). It is a replay-defined
    algorithmic quantity and is generally SMALLER THAN OR EQUAL TO L_max
    (see max_inversion_span) — the two sizes must not be conflated.
    """
    if not arrival:
        return 0
    if hi is None:
        hi = max_inversion_span(arrival) + 2
    if _replay_complete(arrival, hi) is False:
        raise ValueError("upper bound does not close the replay; increase hi")
    lo = 0
    while lo < hi:
        mid = (lo + hi) // 2
        if _replay_complete(arrival, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
