"""E03 R52_2_5 — Independent Event-Time Reorder Contract Oracle (MISTRAL/VIBE).

Independent reference oracle for the R52_2_5 E03 mandate keywords:
persistent high-water/last-key, ONE-TIME ADMISSION, bounded heap, chunk
invariance, equality-tie handling, overflow disposition, idempotent retry,
full flush, and the component-spanning balance equation.

Contract (normative for the repair spec, derived from the R52_2_5 order and
the prior qualified R52_2_2/R52_2_3 contracts):

  Identity separation:
    Record-ID        (session, stream, seq)
    Sort key         (t0, stream, seq)   [canonical emission order]
    Content identity digest of the exact record bytes (incl. t0)

  Dispositions of admit():
    EMITTED                  released to persistence in canonical order
    BUFFERED                 held inside the bounded window
    DUPLICATE_IDEMPOTENT     same Record-ID + same content digest (retry)
    CONFLICT_REJECT          same Record-ID, different content digest
    LATE_REJECT              sort key <= last emitted canonical key
    OVERFLOW_REJECT          bounded heap cap exceeded (explicit, counted)

  Lateness: canonical lateness ONLY (sort key <= last emitted). The watermark
  governs RELEASE, never ADMISSION. A key that sorts after the last emitted
  key is always insertable, because after each drain all pending keys have
  t0 > releaseAt, so any key with t0 <= releaseAt sorts strictly before all
  pending keys. This invariant is what the VC29 isLate clause (b)
  (key.t0 <= highwater - windowNs) violates.

  One-time admission: a Record-ID enters the reorder exactly once. Callers
  must not re-pass buffered records; chunk invariance follows from this.

  Balance (component-spanning, checked after every operation):
    N_offered_unique == N_committed + N_rejected + N_pending + N_unresolved
    with all four sets disjoint and identified by Record-ID. Unresolved is
    explicit and non-silent (persistence refusals land here, never vanish).

No external dependencies. Python >= 3.10.
"""

from __future__ import annotations

import heapq
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

DISPOSITIONS = (
    "EMITTED",
    "BUFFERED",
    "DUPLICATE_IDEMPOTENT",
    "CONFLICT_REJECT",
    "LATE_REJECT",
    "OVERFLOW_REJECT",
)


@dataclass(frozen=True)
class Record:
    session: str
    stream: int
    seq: int
    t0_ns: int
    payload: bytes

    @property
    def record_id(self) -> Tuple[str, int, int]:
        return (self.session, self.stream, self.seq)

    @property
    def sort_key(self) -> Tuple[int, int, int]:
        return (self.t0_ns, self.stream, self.seq)

    @property
    def content_digest(self) -> bytes:
        import hashlib

        h = hashlib.sha256()
        h.update(str(self.t0_ns).encode())
        h.update(b"|")
        h.update(str(self.stream).encode())
        h.update(b"|")
        h.update(str(self.seq).encode())
        h.update(b"|")
        h.update(self.payload)
        return h.digest()


@dataclass
class BalanceLedger:
    offered_unique: int = 0
    committed: int = 0
    rejected: int = 0
    pending: int = 0
    unresolved: int = 0
    duplicates_idempotent: int = 0
    conflict_rejects: int = 0
    by_disposition: Dict[str, int] = field(default_factory=dict)

    def counts(self, pending_now: int) -> Dict[str, int]:
        return {
            "offered_unique": self.offered_unique,
            "committed": self.committed,
            "rejected": self.rejected,
            "pending": pending_now,
            "unresolved": self.unresolved,
            "duplicates_idempotent": self.duplicates_idempotent,
            "conflict_rejects": self.conflict_rejects,
            "by_disposition": dict(self.by_disposition),
        }

    def closes(self, pending_now: int) -> bool:
        return (
            self.offered_unique
            == self.committed + self.rejected + pending_now + self.unresolved
        )


class ReorderContractOracle:
    """Stateful reorder with one-time admission and explicit dispositions."""

    def __init__(self, window_ns: int, heap_cap: int = 4096) -> None:
        if window_ns < 0:
            raise ValueError("window_ns must be >= 0")
        self.window_ns = int(window_ns)
        self.heap_cap = int(heap_cap)
        self._heap: List[Tuple[int, int, int, Record]] = []
        self._open: Dict[Tuple[str, int, int], bytes] = {}
        self._committed_ids: Dict[Tuple[str, int, int], bytes] = {}
        self._last_emitted: Optional[Tuple[int, int, int]] = None
        self._highwater: Optional[int] = None
        self.emitted: List[Record] = []
        self.balance = BalanceLedger()
        self.closed = False

    def admit(self, rec: Record) -> str:
        if self.closed:
            raise RuntimeError("oracle sealed; terminal")
        rid = rec.record_id
        digest = rec.content_digest

        if rid in self._committed_ids:
            if self._committed_ids[rid] == digest:
                self.balance.duplicates_idempotent += 1
                self._tally("DUPLICATE_IDEMPOTENT")
                return "DUPLICATE_IDEMPOTENT"
            self.balance.conflict_rejects += 1
            self._tally("CONFLICT_REJECT")
            return "CONFLICT_REJECT"
        if rid in self._open:
            if self._open[rid] == digest:
                self.balance.duplicates_idempotent += 1
                self._tally("DUPLICATE_IDEMPOTENT")
                return "DUPLICATE_IDEMPOTENT"
            self.balance.conflict_rejects += 1
            self._tally("CONFLICT_REJECT")
            return "CONFLICT_REJECT"

        self.balance.offered_unique += 1
        if self._last_emitted is not None and rec.sort_key <= self._last_emitted:
            self.balance.rejected += 1
            self._tally("LATE_REJECT")
            return "LATE_REJECT"

        if len(self._heap) >= self.heap_cap:
            self.balance.rejected += 1
            self._tally("OVERFLOW_REJECT")
            return "OVERFLOW_REJECT"

        self._open[rid] = digest
        self._highwater = (
            rec.t0_ns if self._highwater is None else max(self._highwater, rec.t0_ns)
        )
        heapq.heappush(self._heap, self._heap_entry(rec))
        before = len(self.emitted)
        self._drain()
        if len(self.emitted) > before and any(
            r.record_id == rid for r in self.emitted[before:]
        ):
            return "EMITTED"
        return "BUFFERED"

    def _tally(self, disp: str) -> None:
        self.balance.by_disposition[disp] = self.balance.by_disposition.get(disp, 0) + 1

    def _heap_entry(self, rec: Record) -> Tuple[int, int, int, Record]:
        return (*rec.sort_key, rec)

    def _drain(self) -> None:
        if self._highwater is None:
            return
        release_at = self._highwater - self.window_ns
        while self._heap and self._heap[0][0] <= release_at:
            self._emit_one()

    def _emit_one(self) -> None:
        t0, stream, seq, rec = heapq.heappop(self._heap)
        self._open.pop(rec.record_id, None)
        self._committed_ids[rec.record_id] = rec.content_digest
        self.balance.committed += 1
        self._last_emitted = (t0, stream, seq)
        self._tally("EMITTED")
        self.emitted.append(rec)

    def flush(self) -> List[Record]:
        while self._heap:
            self._emit_one()
        return list(self.emitted)

    def seal(self) -> List[Record]:
        self.flush()
        self.closed = True
        return list(self.emitted)

    def pending_count(self) -> int:
        return len(self._heap)

    def balance_closes(self) -> bool:
        return self.balance.closes(self.pending_count())


def admit_chunked(
    records: List[Record],
    window_ns: int,
    chunks: Optional[List[List[int]]] = None,
    heap_cap: int = 4096,
) -> ReorderContractOracle:
    """Feed records through the oracle in one or several chunks. Chunk
    invariance: the emitted sequence must not depend on the chunking."""
    oracle = ReorderContractOracle(window_ns, heap_cap)
    if chunks is None:
        chunks = [list(range(len(records)))]
    for chunk in chunks:
        for i in chunk:
            oracle.admit(records[i])
    oracle.seal()
    return oracle
