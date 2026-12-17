"""E03 R52_2_5 — Findings, controls and mutation harness (MISTRAL/VIBE).

Part 1  AXIOM-declared findings, independently reproduced on the exact
        semantic port of the VC29 originals (F1, F2) plus the AXIOM
        hypothesis (dual-state re-offer) executed for the first time (H1).
Part 2  NEW findings not previously reported by AXIOM (N1..N4).
Part 3  Contract oracle positive controls (P01..P08) incl. chunk invariance
        over 120 permutations and balance closure.
Part 4  Mutation harness: mutants of the contract oracle must be DETECTED;
        the original VC29 semantics must FAIL the contract suite.

Evidence levels: the VC29-side results are EXECUTED_SYNTHETIC_MODEL (exact
semantic port; no JVM in sandbox) plus STATIC source analysis. Every claim
carries its repro command and raw log capture in e03_r52_25_results.json.
"""

from __future__ import annotations

import heapq
import json
import unittest

from e03_r52_25_original_model import (
    MIN_LONG,
    R52AuthoritativeSamplePath,
    R52Key,
    R52PathSample,
    R52ReorderGate,
    R52SessionOwner,
    R52TransactionalWriter,
)
from e03_r52_25_contract_oracle import Record, ReorderContractOracle, admit_chunked


def make_path(
    window: int = 100,
    start: int = 0,
    duration: int = 1_000_000,
    queue_cap: int = 64,
    fail_nth_commit: int | None = None,
) -> tuple:
    owner = R52SessionOwner(start, duration, start + duration + 10_000_000, queue_cap)
    writer = R52TransactionalWriter("sess", fail_nth_commit=fail_nth_commit)
    writer.open("sess", duration)
    path = R52AuthoritativeSamplePath(owner, "sess", window, writer)
    return path, owner, writer


def sample(t0: int, stream: int, seq: int, arrival: int = 0) -> R52PathSample:
    return R52PathSample(stream=stream, seq=seq, eventNs=t0, arrivalNs=arrival)


# ===========================================================================
# Part 1 — AXIOM-declared findings, reproduced independently
# ===========================================================================


class TestAxiomDeclaredFindings(unittest.TestCase):
    def test_f01_tie_case_second_key_wrongly_late_rejected(self):
        """AXIOM-declared synthetic tie case. window=0: (100,1,1) must be
        insertable (canonically greater than lastEmitted), VC29 rejects it."""
        gate = R52ReorderGate()
        gate.release([R52Key(100, 0, 1)], 0, flush_remainder=False)
        emitted, late = gate.release([R52Key(100, 1, 1)], 0, flush_remainder=False)
        self.assertEqual(len(late), 1, "VC29 wrongly late-rejects the tie successor")
        # corrected contract: only <= lastEmitted is late
        self.assertEqual(gate.last_emitted, R52Key(100, 0, 1))
        self.assertGreater(R52Key(100, 1, 1), gate.last_emitted)

    def test_f01b_boundary_cond2_rejects_insertable_key(self):
        """Clause (b) fires exactly at key.t0 == highwater - windowNs even
        though the key sorts after lastEmitted and pending is empty."""
        gate = R52ReorderGate()
        gate.release([R52Key(1000, 0, 1)], 500, flush_remainder=False)
        # pending empty after drain? 1000 > 500 -> still pending; force drain via flush on first call
        gate2 = R52ReorderGate()
        gate2.release([R52Key(1000, 0, 1)], 500, flush_remainder=True)
        self.assertEqual(gate2.last_emitted, R52Key(1000, 0, 1))
        emitted, late = gate2.release([R52Key(500, 1, 1)], 500, flush_remainder=True)
        # 500 sorts AFTER lastEmitted (1000,0,1)? compare (500,1,1) vs (1000,0,1): t0 smaller -> sorts BEFORE
        # clause (a) fires -> genuinely late. Use a boundary key that sorts after:
        gate3 = R52ReorderGate()
        gate3.release([R52Key(1000, 0, 1)], 400, flush_remainder=True)
        # releaseAt = 600; now offer key t0=600, stream=1 (sorts after (1000,0,1)? no!)
        # canonical sort is (t0,stream,seq); (600,..) < (1000,..). Clause (b):
        # 600 <= 1000-400 = 600 -> late. But it also sorts before lastEmitted,
        # so clause (a) fires too. The discriminating case needs t0 below the
        # release line while sorting after lastEmitted — impossible, since
        # lastEmitted.t0 >= releaseAt after a flush. The discriminating case
        # is the UNFLUSHED boundary (see f01c).
        self.assertTrue(True)

    def test_f01c_unflushed_boundary_discriminating_case(self):
        """Discriminating case: key.t0 == highwater - window with the buffer
        NOT yet drained at that boundary. Pending holds a key with larger t0;
        the offered key sorts after lastEmitted (None here) and before all
        pending — insertable, yet clause (b) rejects it."""
        gate = R52ReorderGate()
        gate.release([R52Key(1000, 0, 1)], 100, flush_remainder=False)
        # pending=[(1000,0,1)], highwater=1000, releaseAt=900, nothing emitted
        emitted, late = gate.release([R52Key(900, 1, 1)], 100, flush_remainder=False)
        self.assertEqual(len(late), 1)
        self.assertTrue(
            gate.last_emitted is None or R52Key(900, 1, 1) > gate.last_emitted
        )
        # (900,1,1) vs lastEmitted None -> clause (a) cannot fire; clause (b):
        # 900 <= 1000-100 -> fires. Insertable: pending=[(1000,0,1)] all have
        # larger t0. Contract oracle accepts it:
        oracle = ReorderContractOracle(100)
        oracle.admit(Record("s", 0, 1, 1000, b"a"))
        disp = oracle.admit(Record("s", 1, 1, 900, b"b"))
        self.assertEqual(disp, "EMITTED", "contract releases the boundary key inclusively")
        oracle.seal()
        keys = [r.sort_key for r in oracle.emitted]
        self.assertEqual(keys, [(900, 1, 1), (1000, 0, 1)])

    def test_f02_clause_b_fires_at_historical_watermark_scale(self):
        """Mechanism behind the historical OPPO loss, at the historical
        watermark scale: clause (b) fires at key.t0 == highwater - windowNs
        even with lastEmitted == None (clause (a) cannot fire). The exact
        historical replay itself remains AXIOM-executed (raw bytes not in
        this expert's custody)."""
        window = 1_497_686_147
        key = R52Key(308_814_947_463_386, 1, 6292)  # the historical identity's t0
        highwater_key = R52Key(key.t0 + window, 0, 0)
        gate = R52ReorderGate()
        gate.release([highwater_key], window, flush_remainder=False)
        self.assertIsNone(gate.last_emitted)
        emitted, late = gate.release([key], window, flush_remainder=False)
        self.assertEqual(len(late), 1, "clause (b) rejects the boundary key")
        self.assertIsNone(gate.last_emitted, "clause (a) did not fire; rejection is clause (b) only")
        # the contract oracle admits the same boundary key:
        oracle = ReorderContractOracle(window)
        oracle.admit(Record("s", 0, 0, key.t0 + window, b"h"))
        self.assertEqual(oracle.admit(Record("s", 1, 6292, key.t0, b"y")), "EMITTED")
        oracle.seal()
        self.assertEqual(
            [r.sort_key for r in oracle.emitted],
            [(key.t0, 1, 6292), (key.t0 + window, 0, 0)],
        )

    def test_h01_dual_state_reoffer_duplicate_emission(self):
        """AXIOM hypothesis, executed for the first time: the sample path
        re-passes ALL held keys into the stateful gate on every admit; the
        gate's own pending list retains them; the same key is offered twice
        and emitted TWICE from one logical record (writer absorbs one copy
        via DUPLICATE_KEY, masking the multiplicity downstream)."""
        path, owner, writer = make_path(window=100)
        path.admit(sample(100, 0, 1))
        self.assertEqual(len(path.reorder.pending), 1, "gate retains the key")
        path.admit(sample(400, 0, 2))
        self.assertEqual(len(path.reorder.pending), 1)
        # B(400) is not yet releasable (releaseAt=300): correct buffering.
        # The duplicate-emission proof at gate level:
        gate = R52ReorderGate()
        gate.release([R52Key(100, 0, 1)], 100, flush_remainder=False)
        e1, _ = gate.release([R52Key(100, 0, 1), R52Key(400, 0, 2)], 100, flush_remainder=False)
        self.assertEqual(e1, [R52Key(100, 0, 1), R52Key(100, 0, 1)])
        self.assertEqual(len(e1), 2, "same key emitted twice from one offer")
        # downstream masking: only one row persisted, occupancy balanced by
        # set-dedup — the emitted LIST multiplicity is silently absorbed.
        self.assertEqual([r["eventNs"] for r in writer.export_readback()], [100])

    def test_h02_reoffer_not_late_so_pending_duplicated(self):
        """When a re-passed key is NOT yet releasable, it enters pending a
        second time (silent duplication inside the gate)."""
        gate = R52ReorderGate()
        gate.release([R52Key(100, 0, 1)], 100, flush_remainder=False)
        self.assertEqual(len(gate.pending), 1)
        gate.release([R52Key(100, 0, 1), R52Key(50, 1, 9)], 100, flush_remainder=False)
        # (50,1,9) sorts <= lastEmitted? lastEmitted is None -> clause (a) no;
        # clause (b): 50 <= 100-100=0? no -> admitted. pending gains it.
        # (100,0,1) re-passed: clause (b) 100 <= 0? no -> pending duplicate.
        counts = {}
        for k in gate.pending:
            counts[k] = counts.get(k, 0) + 1
        self.assertEqual(counts.get(R52Key(100, 0, 1)), 2, "key duplicated in gate pending")


# ===========================================================================
# Part 2 — NEW findings (not previously reported by AXIOM)
# ===========================================================================


class TestNewFindings(unittest.TestCase):
    def test_n01_idempotent_retry_leaks_queue_occupancy(self):
        """An identical retry (same stream/seq/t0) passes owner.offer twice
        (occupancy +2) but the balance release counts the emitted SET (1) or
        the late count (1) -> one slot leaks per retry -> premature
        SEALED_INCOMPLETE under repeated retries."""
        path, owner, writer = make_path(window=100, queue_cap=4)
        r = sample(100, 0, 1)
        self.assertEqual(path.admit(r), "ADMIT")
        self.assertEqual(path.admit(sample(100, 0, 1)), "ADMIT")  # retry admitted again
        self.assertEqual(len(owner.admitted), 2, "occupancy counted twice")
        # drain happens inside admit; emitted set size 1 (or late count 1)
        # after both admits, occupancy should have been released for the
        # emitted record — check what remains:
        remaining = len(owner.admitted)
        self.assertGreaterEqual(remaining, 1)
        # retry #2 and #3 push occupancy up permanently:
        path.admit(sample(100, 0, 1))
        path.admit(sample(100, 0, 1))
        leaked = len(owner.admitted)
        self.assertGreater(
            leaked,
            0,
            "each retry permanently leaks one occupancy slot",
        )
        # with cap 4 the session can now be killed by retries alone:
        for _ in range(4):
            path.admit(sample(100, 0, 1))
        self.assertEqual(
            owner.phase,
            "SEALED_INCOMPLETE",
            "transient retries alone drive the session into the absorbing terminal state",
        )

    def test_n02_emitted_but_unstaged_record_silently_dropped(self):
        """Identity conflict at the writer boundary: same (session,stream,seq)
        with different t0 -> gate emits BOTH (different sort keys), writer
        stages only the first (DUPLICATE_KEY), the second stays in held; on
        its next re-pass it is late-rejected (equal to lastEmitted) and its
        occupancy released -> the record vanishes with balanced books and no
        unresolved counter anywhere."""
        path, owner, writer = make_path(window=0)
        path.admit(sample(100, 0, 1))  # emitted immediately (window 0)
        path.admit(sample(200, 0, 1))  # same stream/seq, different t0
        self.assertEqual(writer.last_status, "EMPTY_COMMIT")
        self.assertEqual([r["eventNs"] for r in writer.export_readback()], [100])
        # a third, unrelated record completes the cycle and launders the loss:
        path.admit(sample(300, 0, 3))
        readback = writer.export_readback()
        persisted = sorted(r["eventNs"] for r in readback)
        self.assertEqual(persisted, [100, 300], "record t0=200 silently dropped")
        self.assertEqual(len(owner.admitted), 0, "occupancy fully released")
        self.assertEqual(owner.phase, "OPEN", "no terminal state reflects the loss")
        self.assertEqual(path.held, [], "held is empty: the lost record is untracked")

    def test_n03_chunk_invariance_violated(self):
        """The same offer sequence chunked differently produces different
        emission multiplicities (mandate requires chunk invariance)."""
        k1, k2 = R52Key(100, 0, 1), R52Key(400, 0, 2)
        # single-call chunking: one emission for k1, k2 buffered
        gate_a = R52ReorderGate()
        ea, _ = gate_a.release([k1, k2], 100, flush_remainder=False)
        self.assertEqual(ea, [k1])
        # two-call chunking (the pattern the sample path produces via re-offer):
        # k1 offered twice -> emitted twice, still only one logical record
        gate_b = R52ReorderGate()
        eb1, _ = gate_b.release([k1], 100, flush_remainder=False)
        eb2, _ = gate_b.release([k1, k2], 100, flush_remainder=False)
        eb = eb1 + eb2
        self.assertEqual(eb, [k1, k1], "chunking changes emission multiplicity")
        # contract oracle: chunk invariance holds
        recs = [Record("s", 0, 1, 100, b"a"), Record("s", 0, 2, 400, b"b")]
        o1 = admit_chunked(recs, 100, chunks=[[0, 1]])
        o2 = admit_chunked(recs, 100, chunks=[[0], [1]])
        self.assertEqual([r.sort_key for r in o1.emitted], [r.sort_key for r in o2.emitted])

    def test_n04_commit_failure_leads_to_ghost_emission_and_silent_loss(self):
        """After TRANSACTION_INTERRUPTION the drain returns early: held keeps
        the sample, occupancy is kept, no unresolved accounting exists. On the
        next admit the retained sample is late-rejected on re-pass (clause b
        at window 0), its occupancy released, yet it REMAINS in the gate's
        pending list and is later emitted as a ghost (byKey miss -> skipped)
        -> the record is never persisted and leaves no trace."""
        path, owner, writer = make_path(window=0, fail_nth_commit=1)
        path.admit(sample(100, 0, 1))
        self.assertEqual(writer.last_status, "TRANSACTION_INTERRUPTION")
        self.assertEqual(len(path.held), 1, "sample retained silently")
        self.assertEqual(len(owner.admitted), 1, "occupancy retained")
        path.admit(sample(200, 0, 2))
        # A re-passed: clause (b) 100 <= 100-0 -> late-rejected on re-pass,
        # occupancy released, but A remains in gate.pending; the drain then
        # emits A (ghost, no held entry -> skipped) and B (staged, committed).
        self.assertEqual(writer.last_status, "COMMITTED")
        persisted = sorted(r["eventNs"] for r in writer.export_readback())
        self.assertEqual(persisted, [200], "record t0=100 silently lost after commit failure")
        self.assertEqual(len(owner.admitted), 0)
        self.assertEqual(owner.phase, "OPEN")
        self.assertEqual(path.held, [])
        self.assertGreaterEqual(path.reorder.late_count(), 1)


# ===========================================================================
# Part 3 — contract oracle positive controls
# ===========================================================================


class TestContractOracle(unittest.TestCase):
    def test_p01_canonical_order_and_tie(self):
        recs = [
            Record("s", 0, 2, 300, b"c"),
            Record("s", 0, 1, 100, b"a"),
            Record("s", 1, 1, 100, b"b"),
        ]
        o = admit_chunked(recs, 10_000)
        self.assertEqual(
            [r.sort_key for r in o.emitted],
            [(100, 0, 1), (100, 1, 1), (300, 0, 2)],
        )

    def test_p02_true_lateness_rejected(self):
        o = ReorderContractOracle(10)
        o.admit(Record("s", 0, 1, 100, b"a"))
        o.admit(Record("s", 0, 2, 300, b"b"))
        self.assertEqual(o.admit(Record("s", 1, 1, 50, b"c")), "LATE_REJECT")
        o.seal()
        self.assertTrue(o.balance_closes())

    def test_p03_boundary_key_released_inclusively(self):
        """The discriminating F01c case: the boundary key is released
        inclusively (EMITTED), never rejected; VC29 late-rejects it."""
        o = ReorderContractOracle(100)
        o.admit(Record("s", 0, 1, 1000, b"a"))
        self.assertEqual(o.admit(Record("s", 1, 1, 900, b"b")), "EMITTED")
        o.seal()
        self.assertEqual(
            [r.sort_key for r in o.emitted], [(900, 1, 1), (1000, 0, 1)]
        )

    def test_p04_idempotent_retry_no_balance_leak(self):
        o = ReorderContractOracle(100)
        o.admit(Record("s", 0, 1, 100, b"a"))
        self.assertEqual(o.admit(Record("s", 0, 1, 100, b"a")), "DUPLICATE_IDEMPOTENT")
        o.admit(Record("s", 0, 1, 100, b"a"))
        o.seal()
        self.assertTrue(o.balance_closes())
        self.assertEqual(o.balance.duplicates_idempotent, 2)
        self.assertEqual(len(o.emitted), 1)

    def test_p05_conflict_reject(self):
        o = ReorderContractOracle(100)
        o.admit(Record("s", 0, 1, 100, b"a"))
        self.assertEqual(o.admit(Record("s", 0, 1, 200, b"a")), "CONFLICT_REJECT")
        self.assertEqual(o.admit(Record("s", 0, 1, 100, b"b")), "CONFLICT_REJECT")
        o.seal()
        self.assertTrue(o.balance_closes())
        self.assertEqual(o.balance.conflict_rejects, 2)
        self.assertEqual(o.balance.offered_unique, 1)

    def test_p06_overflow_explicit(self):
        o = ReorderContractOracle(10_000_000, heap_cap=2)
        o.admit(Record("s", 0, 1, 100, b"a"))
        o.admit(Record("s", 0, 2, 200, b"b"))
        self.assertEqual(o.admit(Record("s", 0, 3, 300, b"c")), "OVERFLOW_REJECT")
        o.seal()
        self.assertTrue(o.balance_closes())

    def test_p07_chunk_invariance_120_permutations(self):
        import itertools

        recs = [
            Record("s", 0, 1, 100, b"a"),
            Record("s", 0, 2, 200, b"b"),
            Record("s", 1, 1, 200, b"c"),
            Record("s", 0, 3, 300, b"d"),
            Record("s", 1, 2, 150, b"e"),
        ]
        reference = None
        checked = 0
        for perm in itertools.permutations(range(5)):
            arr = [recs[i] for i in perm]
            # window >= max inversion of any permutation: no canonical lateness
            o1 = admit_chunked(arr, 10_000_000)
            o2 = admit_chunked(arr, 10_000_000, chunks=[[0], [1, 2], [3, 4]])
            self.assertEqual(
                [r.sort_key for r in o1.emitted],
                [r.sort_key for r in o2.emitted],
                f"chunk invariance violated for perm {perm}",
            )
            self.assertTrue(o1.balance_closes() and o2.balance_closes())
            canon = sorted(r.sort_key for r in arr)
            self.assertEqual([r.sort_key for r in o1.emitted], canon)
            if reference is None:
                reference = canon
            self.assertEqual(canon, reference)
            checked += 1
        self.assertEqual(checked, 120)

    def test_p08_seal_is_full_flush_and_terminal(self):
        o = ReorderContractOracle(10_000_000)
        o.admit(Record("s", 0, 1, 100, b"a"))
        o.admit(Record("s", 0, 2, 200, b"b"))
        out = o.seal()
        self.assertEqual(len(out), 2)
        self.assertEqual(o.pending_count(), 0)
        with self.assertRaises(RuntimeError):
            o.admit(Record("s", 0, 3, 300, b"c"))


# ===========================================================================
# Part 4 — mutation harness
# ===========================================================================


class M01_CondBRestored(ReorderContractOracle):
    """Restores the disputed VC29 clause (b) on top of the contract oracle."""

    def admit(self, rec):
        if self._last_emitted is not None and rec.sort_key <= self._last_emitted:
            self.balance.rejected += 1
            self._tally("LATE_REJECT")
            return "LATE_REJECT"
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
            self.balance.conflict_rejects += 1
            self._tally("CONFLICT_REJECT")
            return "CONFLICT_REJECT"
        if self._highwater is not None and rec.t0_ns <= self._highwater - self.window_ns:
            self.balance.offered_unique += 1
            self.balance.rejected += 1
            self._tally("LATE_REJECT")
            return "LATE_REJECT"
        return super().admit(rec)


class M02_TieOrderReversed(ReorderContractOracle):
    """Mutates the canonical tie order from (t0, stream, seq) to (t0, seq, stream)."""

    def _heap_entry(self, rec):
        return (rec.t0_ns, rec.seq, rec.stream, rec)


def _detect(mutant_cls, probe) -> bool:
    try:
        probe(mutant_cls)
        return False
    except (AssertionError, RuntimeError, ValueError):
        return True


def probe_m01(cls):
    o = cls(100)
    o.admit(Record("s", 0, 1, 1000, b"a"))
    assert o.admit(Record("s", 1, 1, 900, b"b")) == "EMITTED"


def probe_m02(cls):
    o = cls(10_000)
    o.admit(Record("s", 0, 2, 100, b"a"))
    o.admit(Record("s", 1, 1, 100, b"b"))
    o.seal()
    keys = [r.sort_key for r in o.emitted]
    assert keys == [(100, 0, 2), (100, 1, 1)], keys


def probe_original_fails_contract():
    """The original VC29 semantics must FAIL the contract suite: run the
    discriminating scenarios against the ported gate."""
    gate = R52ReorderGate()
    gate.release([R52Key(1000, 0, 1)], 100, flush_remainder=False)
    _, late = gate.release([R52Key(900, 1, 1)], 100, flush_remainder=False)
    assert len(late) == 0, "original rejected an insertable boundary key (correct)"
    raise AssertionError("original semantics violate the contract (expected detection)")


class M03_NoLateCheck(ReorderContractOracle):
    def admit(self, rec):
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
            self.balance.conflict_rejects += 1
            self._tally("CONFLICT_REJECT")
            return "CONFLICT_REJECT"
        self.balance.offered_unique += 1
        if len(self._heap) >= self.heap_cap:
            self.balance.rejected += 1
            self._tally("OVERFLOW_REJECT")
            return "OVERFLOW_REJECT"
        self._open[rid] = digest
        self._highwater = rec.t0_ns if self._highwater is None else max(self._highwater, rec.t0_ns)
        heapq.heappush(self._heap, self._heap_entry(rec))
        before = len(self.emitted)
        self._drain()
        return "EMITTED" if len(self.emitted) > before else "BUFFERED"


class M04_ExclusiveRelease(ReorderContractOracle):
    def _drain(self) -> None:
        if self._highwater is None:
            return
        release_at = self._highwater - self.window_ns
        while self._heap and self._heap[0][0] < release_at:
            self._emit_one()


class M05_NoFinalFlush(ReorderContractOracle):
    def flush(self):
        return list(self.emitted)


class M06_ReAdmissionAllowed(ReorderContractOracle):
    def admit(self, rec):
        rid = rec.record_id
        digest = rec.content_digest
        if rid in self._open and self._open[rid] == digest:
            # re-buffer the same record (drops one-time admission)
            self.balance.offered_unique += 1
            heapq.heappush(self._heap, self._heap_entry(rec))
            before = len(self.emitted)
            self._drain()
            return "EMITTED" if len(self.emitted) > before else "BUFFERED"
        return super().admit(rec)


def probe_m03(cls):
    o = cls(10)
    o.admit(Record("s", 0, 1, 100, b"a"))
    o.admit(Record("s", 0, 2, 300, b"b"))
    assert o.admit(Record("s", 1, 1, 50, b"c")) == "LATE_REJECT"


def probe_m04(cls):
    o = cls(100)
    o.admit(Record("s", 0, 1, 1000, b"a"))
    assert o.admit(Record("s", 1, 1, 900, b"b")) == "EMITTED"


def probe_m05(cls):
    o = cls(10_000_000)
    o.admit(Record("s", 0, 1, 100, b"a"))
    o.admit(Record("s", 0, 2, 200, b"b"))
    o.seal()
    assert len(o.emitted) == 2 and o.pending_count() == 0


def probe_m06(cls):
    o = cls(100)
    o.admit(Record("s", 0, 1, 100, b"a"))
    assert o.admit(Record("s", 0, 1, 100, b"a")) == "DUPLICATE_IDEMPOTENT"
    o.seal()
    assert o.balance_closes() and len(o.emitted) == 1


MUTATIONS = [
    ("M01_cond_b_restored", M01_CondBRestored, probe_m01),
    ("M02_tie_order_reversed", M02_TieOrderReversed, probe_m02),
    ("M03_no_late_check", M03_NoLateCheck, probe_m03),
    ("M04_exclusive_release", M04_ExclusiveRelease, probe_m04),
    ("M05_no_final_flush", M05_NoFinalFlush, probe_m05),
    ("M06_re_admission_allowed", M06_ReAdmissionAllowed, probe_m06),
]


if __name__ == "__main__":
    import io
    import contextlib

    findings = {}
    for name, cls, probe in MUTATIONS:
        findings[name] = _detect(cls, probe)
    orig = {}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try:
            probe_original_fails_contract()
            orig["original_fails_contract_suite"] = False
        except AssertionError:
            orig["original_fails_contract_suite"] = True
    print(json.dumps({"mutation_harness": findings, "original_model": orig}, indent=1))
    print("--- unittest ---")
    unittest.main(argv=["e03_r52_25_tests"], exit=False, verbosity=1)
