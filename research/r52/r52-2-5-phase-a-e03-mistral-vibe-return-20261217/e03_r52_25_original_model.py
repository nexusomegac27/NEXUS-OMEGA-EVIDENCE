"""E03 R52_2_5 — Exact semantic port of the VC29 originals (MISTRAL/VIBE).

FAITHFUL SEMANTIC PORT, NOT A JVM EXECUTION.
Ported line-for-line from the exact unmodified originals in the authorized
private source capsule (SHA-256 per SOURCE_BINDING.json):

  R52ReorderGate.kt             f00db27b3ba5093e72ee7dbb715edc969a501ac746ca28aaa2bc3367cea70f7c
  R52AuthoritativeSamplePath.kt 33cbe0c3ea9865237a8e4e6981789ccc1d89d87a5767142010beedf12af0f0e7
  R52SessionOwner.kt            e82205b17c7c082e60e0baf5f09c66c7501c1a0b445174a51bc1d57d3459f593
  R52TransactionalWriter.kt     cdd0fd9adc9f6ab2ef0781fcdc5ea10babc8cb8ec4ed662ffc9b6a54550a0084

Deviations from JVM execution (declared, none semantic for the sequential
paths exercised):
  - The writer background thread is modelled synchronously (onWriter executes
    inline); the sequential admit/drain/seal order is preserved.
  - Kotlin data-class equality/compareBy semantics are reproduced exactly
    (R52Key ordering: t0, stream, seq; equality on all three fields).
  - The injected mirror failure hook reproduces AXIOM's controlled mirror
    test implementation (commit failure injection at the mirror boundary).

Kotlin semantics preserved exactly:
  - pending.removeAll(ready.toSet()): removes ALL occurrences of each member.
  - held.count{..} / held.removeAll{..}: count / remove ALL matches.
  - held.associateBy{..}: LAST occurrence wins.
  - owner.releaseCommitted(clamp, remove first n).
  - isLate: (a) key <= lastEmitted canonical compare, OR
            (b) key.t0 <= highwater - windowNs   [the disputed clause].
  - release(): filter pending t0 <= releaseAt, sorted; optional flush of the
    remainder; lastEmitted = max emitted.
  - drain(): re-passes ALL held keys into the stateful gate on EVERY admit
    (dual-state ownership: gate.pending vs path.held).
  - drain(): owner.releaseCommitted(emitted.toSet().size) after commit —
    keyed on emitted count, not on committed row count.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

MIN_LONG = -(2**63)


@dataclass(frozen=True)
class R52Key:
    t0: int
    stream: int
    seq: int

    def _tup(self) -> Tuple[int, int, int]:
        return (self.t0, self.stream, self.seq)

    def __lt__(self, other: "R52Key") -> bool:
        return self._tup() < other._tup()

    def __le__(self, other: "R52Key") -> bool:
        return self._tup() <= other._tup()


@dataclass
class R52PathSample:
    stream: int
    seq: int
    eventNs: int
    arrivalNs: int
    xBits: int = 0
    yBits: int = 0
    zBits: int = 0


class R52ReorderGate:
    """Exact port of the stateful R52ReorderGate."""

    def __init__(self) -> None:
        self.pending: List[R52Key] = []
        self.late_ledger: List[R52Key] = []
        self.highwater: int = MIN_LONG
        self.last_emitted: Optional[R52Key] = None

    def release(
        self,
        keys: List[R52Key],
        window_ns: int,
        flush_remainder: bool = True,
    ) -> Tuple[List[R52Key], List[R52Key]]:
        emitted: List[R52Key] = []
        fresh_late: List[R52Key] = []
        for key in keys:
            if self._is_late(key, window_ns):
                self.late_ledger.append(key)
                fresh_late.append(key)
            else:
                self.pending.append(key)
                if key.t0 > self.highwater:
                    self.highwater = key.t0
        release_at = MIN_LONG if self.highwater == MIN_LONG else self.highwater - window_ns
        ready = sorted([k for k in self.pending if k.t0 <= release_at])
        ready_set = set(ready)
        self.pending = [k for k in self.pending if k not in ready_set]
        emitted.extend(ready)
        if flush_remainder:
            rest = sorted(self.pending)
            self.pending = []
            emitted.extend(rest)
        if emitted:
            self.last_emitted = max(emitted)
        return emitted, fresh_late

    def late_count(self) -> int:
        return len(self.late_ledger)

    def _is_late(self, key: R52Key, window_ns: int) -> bool:
        prior = self.last_emitted
        if prior is not None and key <= prior:
            return True
        if self.highwater != MIN_LONG and key.t0 <= self.highwater - window_ns:
            return True
        return False


class R52SessionOwner:
    """Exact port of the admission-relevant subset of R52SessionOwner."""

    def __init__(self, start_ns: int, duration_ns: int, drain_deadline_ns: int, queue_cap: int = 64) -> None:
        self.phase = "OPEN"
        self.start_ns = start_ns
        self.duration_ns = duration_ns
        self.drain_deadline_ns = drain_deadline_ns
        self.queue_cap = queue_cap
        self.stop_cutoff_ns: Optional[int] = None
        self.admitted: List[int] = []

    def _terminal(self) -> bool:
        return self.phase in ("SEALED_SUCCESS", "SEALED_FAILED", "SEALED_INCOMPLETE")

    def release_committed(self, count: int) -> None:
        if self._terminal():
            return
        n = max(0, min(count, len(self.admitted)))
        for _ in range(n):
            self.admitted.pop(0)

    @property
    def event_deadline_ns(self) -> Optional[int]:
        total = self.start_ns + self.duration_ns
        if self.duration_ns < 0 or total < self.start_ns:
            return None
        return total

    def offer(self, event_ns: int, arrival_ns: int) -> str:
        if self._terminal():
            return "REJECT_NO_MUTATION"
        if self.phase in ("DRAINING", "STOP_REQUESTED"):
            if arrival_ns >= self.drain_deadline_ns:
                return "REJECT_TIMEOUT"
        end = self.event_deadline_ns
        if end is None:
            return "REJECT_OVERFLOW"
        cutoff = self.stop_cutoff_ns if self.stop_cutoff_ns is not None else end
        window_end = min(end, cutoff)
        if event_ns < self.start_ns or event_ns >= window_end:
            return "REJECT_OUTSIDE_WINDOW"
        if len(self.admitted) >= self.queue_cap:
            self.phase = "SEALED_INCOMPLETE"
            return "REJECT_QUEUE_CAP"
        self.admitted.append(event_ns)
        return "ADMIT_IF_DRAIN_OPEN" if self.phase == "DRAINING" else "ADMIT"

    def request_stop(self, stop_ns: int) -> str:
        if self._terminal():
            return self.phase
        if self.stop_cutoff_ns is None or stop_ns < self.stop_cutoff_ns:
            if self.stop_cutoff_ns is None:
                self.stop_cutoff_ns = stop_ns
        self.phase = "DRAINING"
        return self.phase

    def seal(self, success: bool = True) -> str:
        if self._terminal():
            return self.phase
        self.phase = "SEALED_SUCCESS" if success else "SEALED_FAILED"
        return self.phase


class R52TransactionalWriter:
    """Exact port of the transaction-relevant subset of R52TransactionalWriter
    (synchronous onWriter; mirror failure injection at the mirror boundary)."""

    def __init__(self, session_id: str, fail_nth_commit: Optional[int] = None) -> None:
        self.session_id: Optional[str] = None
        self.staged: List[dict] = []
        self.keys = set()
        self.in_transaction = False
        self.sealed = False
        self.stop_kind: Optional[str] = None
        self.committed = 0
        self.last_status = "EMPTY"
        self.durable: List[dict] = []
        self._fail_nth_commit = fail_nth_commit
        self._commit_calls = 0

    def open(self, session_id: str, _duration_ns: int) -> str:
        self.session_id = session_id
        self.last_status = "HEADER"
        return self.last_status

    def begin(self) -> str:
        if self.sealed:
            self.last_status = "CLOSED"
            return self.last_status
        self.in_transaction = True
        self.last_status = "BEGIN"
        return self.last_status

    def stage(self, row: dict) -> str:
        if not self.in_transaction or self.sealed:
            self.last_status = "STAGE_REFUSED"
            return self.last_status
        if self.session_id is None or row["sessionId"] != self.session_id:
            self.last_status = "FOREIGN_SESSION"
            return self.last_status
        if row["eventNs"] < 0:
            self.last_status = "REJECT_TIME"
            return self.last_status
        key = (row["sessionId"], row["stream"], row["seq"])
        if key in self.keys:
            self.last_status = "DUPLICATE_KEY"
            return self.last_status
        self.keys.add(key)
        self.staged.append(row)
        self.last_status = "STAGED"
        return self.last_status

    def commit(self) -> str:
        self._commit_calls += 1
        if not self.in_transaction:
            self.last_status = "NO_TRANSACTION"
            return self.last_status
        if not self.staged:
            self.in_transaction = False
            self.last_status = "EMPTY_COMMIT"
            return self.last_status
        if self._fail_nth_commit is not None and self._commit_calls == self._fail_nth_commit:
            for row in self.staged:
                self.keys.discard((row["sessionId"], row["stream"], row["seq"]))
            self.staged = []
            self.in_transaction = False
            self.last_status = "TRANSACTION_INTERRUPTION"
            return self.last_status
        accepted = list(self.staged)
        self.durable.extend(accepted)
        self.committed += len(accepted)
        self.staged = []
        self.in_transaction = False
        self.last_status = "COMMITTED"
        return self.last_status

    def bind_stop(self, kind: str) -> str:
        if self.in_transaction or self.committed <= 0:
            self.last_status = "STOP_WITHOUT_COMMIT"
            return self.last_status
        self.stop_kind = kind
        self.last_status = "STOP_BOUND"
        return self.last_status

    def seal(self) -> str:
        if self.stop_kind is None or self.in_transaction or self.staged or self.committed <= 0:
            self.last_status = "SEAL_REFUSED"
            return self.last_status
        self.sealed = True
        self.last_status = "SEALED"
        return self.last_status

    def export_readback(self) -> List[dict]:
        return list(self.durable)


class R52AuthoritativeSamplePath:
    """Exact port of the VC29 authoritative sample path (dual-state re-offer
    preserved: every admit re-passes ALL held keys into the stateful gate)."""

    def __init__(self, owner: R52SessionOwner, session_id: str, reorder_window_ns: int, writer: R52TransactionalWriter) -> None:
        self.owner = owner
        self.session_id = session_id
        self.reorder_window_ns = reorder_window_ns
        self.writer = writer
        self.held: List[R52PathSample] = []
        self.reorder = R52ReorderGate()
        self.admitted_count = 0

    def admit(self, sample: R52PathSample) -> str:
        decision = self.owner.offer(sample.eventNs, sample.arrivalNs)
        if not decision.startswith("ADMIT"):
            return decision
        self.admitted_count += 1
        self.held.append(sample)
        self._drain(flush_remainder=False)
        return decision

    def request_stop(self, stop_ns: int) -> str:
        return self.owner.request_stop(stop_ns)

    def seal(self) -> str:
        self._drain(flush_remainder=True)
        self.writer.bind_stop("SAMPLE_PATH_SEAL")
        sealed = self.writer.seal()
        self.owner.seal(sealed == "SEALED")
        return sealed

    def export_readback(self) -> List[dict]:
        return self.writer.export_readback()

    def _key(self, s: R52PathSample) -> R52Key:
        return R52Key(s.eventNs, s.stream, s.seq)

    def _drain(self, flush_remainder: bool) -> None:
        if not self.held:
            return
        keys = [self._key(s) for s in self.held]
        emitted, late = self.reorder.release(keys, self.reorder_window_ns, flush_remainder)
        late_set = set(late)
        if late_set:
            removed = sum(1 for s in self.held if self._key(s) in late_set)
            self.held = [s for s in self.held if self._key(s) not in late_set]
            self.owner.release_committed(removed)
        if not emitted:
            return
        by_key: Dict[R52Key, R52PathSample] = {}
        for s in self.held:
            by_key[self._key(s)] = s
        self.writer.begin()
        for key in emitted:
            sample = by_key.get(key)
            if sample is None:
                continue
            self.writer.stage(
                {
                    "sessionId": self.session_id,
                    "stream": sample.stream,
                    "seq": sample.seq,
                    "eventNs": sample.eventNs,
                    "arrivalNs": sample.arrivalNs,
                    "xBits": sample.xBits,
                    "yBits": sample.yBits,
                    "zBits": sample.zBits,
                }
            )
        committed = self.writer.commit()
        if committed != "COMMITTED":
            return
        emitted_set = set(emitted)
        self.held = [s for s in self.held if self._key(s) not in emitted_set]
        self.owner.release_committed(len(emitted_set))
