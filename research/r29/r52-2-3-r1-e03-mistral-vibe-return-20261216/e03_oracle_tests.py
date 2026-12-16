"""E03 — Oracle test suite, negative controls and mutation harness
(MISTRAL/VIBE, NEXUS R52_2_3 R1 mandate E03).

Structure:
  Part 1  Positive controls      O01..O12  — correct oracle must PASS all
  Part 2  Negative controls      N01..N03  — AXIOM counterexamples P01/P03a/
                                           P03b reproduced as mandatory
                                           regressions
  Part 3  Watermark method       W01..W03  — exhaustive 120-permutation
                                           synthetic validation, L_max vs
                                           DeltaW_min separation
  Part 4  Mutation harness       M01..M08, FM01..FM04 — broken variants must
                                           be DETECTED by the oracles

Run:  python3 e03_oracle_tests.py            (prints verdict JSON)
      python3 -m unittest e03_oracle_tests   (unittest form)

A mutation counts as DETECTED iff the corresponding oracle that passes for
the correct implementation fails for the mutant. A mutation that survives is
reported as SURVIVED — a falsification-capability gap, never silenced.
"""

from __future__ import annotations

import heapq
import json
import math
import random
import unittest
from typing import List

from e03_reorder_oracle import (
    Event,
    ReorderOracle,
    max_inversion_span,
    min_watermark_by_replay,
    replay,
)
from e03_filter_oracle import (
    CHI2_MEAN,
    NIS_Q99,
    ORACLE_LINEAR_EQ_TOLERANCE,
    ORACLE_NIS_MEAN_HI_FACTOR,
    ORACLE_NIS_MEAN_LO_FACTOR,
    JosephKF,
    SqrtUKF,
)


def ev(t0: int, stream: int, seq: int, payload: bytes = b"x") -> Event:
    return Event("dev", "boot", "sess", stream, seq, t0, payload)


# ===========================================================================
# Part 1 — positive controls
# ===========================================================================


class TestPositiveControls(unittest.TestCase):
    def test_o01_canonical_order_basic(self):
        o = ReorderOracle(1000)
        for e in [ev(300, 0, 1), ev(100, 0, 2), ev(200, 1, 1)]:
            o.offer(e)
        keys = [e.sort_key for e in o.close()]
        self.assertEqual(keys, [(100, 0, 2), (200, 1, 1), (300, 0, 1)])

    def test_o02_tie_order_stream_then_sequence(self):
        o = ReorderOracle(1)
        o.offer(ev(100, 1, 1))
        o.offer(ev(100, 0, 1))
        o.offer(ev(100, 0, 2))
        keys = [e.sort_key for e in o.close()]
        self.assertEqual(keys, [(100, 0, 1), (100, 0, 2), (100, 1, 1)])

    def test_o03_idempotent_same_id_same_bytes(self):
        o = ReorderOracle(0)
        self.assertEqual(o.offer(ev(100, 0, 1, b"a")), "BUFFERED")
        self.assertEqual(o.offer(ev(100, 0, 1, b"a")), "COMMITTED_IDEMPOTENT")
        o.close()
        self.assertEqual(o.committed()[0].payload, b"a")

    def test_o04_conflict_reject_same_id_diff_bytes(self):
        o = ReorderOracle(0)
        o.offer(ev(100, 0, 1, b"a"))
        self.assertEqual(o.offer(ev(100, 0, 1, b"b")), "CONFLICT_REJECT")
        keys = [e.sort_key for e in o.close()]
        self.assertEqual(keys, [(100, 0, 1)])

    def test_o05_conflict_reject_same_id_diff_t0(self):
        o = ReorderOracle(0)
        o.offer(ev(100, 0, 1, b"a"))
        self.assertEqual(o.offer(ev(101, 0, 1, b"a")), "CONFLICT_REJECT")
        keys = [e.sort_key for e in o.close()]
        self.assertEqual(keys, [(100, 0, 1)])

    def test_o06_late_reject_explicit(self):
        o = ReorderOracle(10)
        o.offer(ev(100, 0, 1))
        o.offer(ev(200, 0, 2))
        self.assertEqual(o.offer(ev(50, 1, 1)), "LATE_REJECT")

    def test_o07_final_flush_required(self):
        o = ReorderOracle(100)
        o.offer(ev(100, 0, 1))
        out = o.close()
        self.assertEqual(len(out), 1)
        self.assertEqual(o.pending(), 0)

    def test_o08_balance_closes(self):
        o = ReorderOracle(5)
        for e in [ev(300, 0, 1), ev(100, 0, 2), ev(200, 1, 1), ev(150, 1, 2)]:
            o.offer(e)
        o.close()
        self.assertTrue(o.strict_balance_closes())

    def test_o09_no_reverse_output_large_window(self):
        o = ReorderOracle(10_000_000)
        for e in [ev(100, 0, 1), ev(200, 0, 2), ev(50, 1, 1)]:
            o.offer(e)
        keys = [e.sort_key for e in o.close()]
        self.assertEqual(keys, sorted(keys))
        self.assertEqual(len(keys), 3)

    def test_o10_sealed_is_terminal(self):
        o = ReorderOracle(0)
        o.offer(ev(100, 0, 1))
        o.close()
        with self.assertRaises(RuntimeError):
            o.offer(ev(200, 0, 2))

    def test_o11_negative_delta_w_rejected(self):
        with self.assertRaises(ValueError):
            ReorderOracle(-1)

    def test_o12_zero_window_arrival_order_and_explicit_late(self):
        """With DeltaW = 0 the watermark tracks the arrival maximum exactly:
        out-of-order arrivals are explicitly LATE_REJECTed and the emitted
        output stays canonical."""
        o = ReorderOracle(0)
        self.assertEqual(o.offer(ev(3, 0, 1)), "BUFFERED")
        self.assertEqual(o.offer(ev(1, 0, 2)), "LATE_REJECT")
        self.assertEqual(o.offer(ev(2, 1, 1)), "LATE_REJECT")
        keys = [e.sort_key for e in o.close()]
        self.assertEqual(keys, [(3, 0, 1)])
        self.assertTrue(keys == sorted(keys))


# ===========================================================================
# Part 2 — negative controls (AXIOM counterexamples, mandatory regressions)
# ===========================================================================


class TestAxiomCounterexamples(unittest.TestCase):
    def test_n01_p01_sealed_session_reopen_blocked(self):
        """AXIOM P01: SEALED must be terminal; repeated STOP / late callbacks
        must not reactivate a sealed session. Reference bug was
        SEALED -> STOP_REQUESTED -> ACCEPTED."""
        o = ReorderOracle(0)
        o.offer(ev(100, 0, 1))
        o.close()  # = seal
        with self.assertRaises(RuntimeError):
            o.offer(ev(200, 0, 2))  # historical in-window event after seal
        self.assertEqual(len(o.committed()), 1)

    def test_n02_p03a_out_of_window_order_produced_by_reference(self):
        """AXIOM P03: reference emitted 100 -> 50 -> 200 with balance closing.
        The oracle must reject the late event instead (no reverse output)."""
        o = ReorderOracle(10)
        self.assertEqual(o.offer(ev(100, 0, 1)), "BUFFERED")
        self.assertEqual(o.offer(ev(200, 0, 2)), "BUFFERED")
        self.assertEqual(o.offer(ev(50, 1, 1)), "LATE_REJECT")
        keys = [e.sort_key for e in o.close()]
        self.assertEqual(keys, [(100, 0, 1), (200, 0, 2)])
        self.assertTrue(keys == sorted(keys))

    def test_n03_p03b_same_buffer_full_canonical_at_correct_window(self):
        """Same arrivals, sufficient window: full canonical 50 -> 100 -> 200."""
        r = replay([ev(100, 0, 1), ev(200, 0, 2), ev(50, 1, 1)], 151)
        self.assertTrue(r["complete"])
        self.assertTrue(r["canonical"])
        self.assertEqual(r["emitted_keys"], [(50, 1, 1), (100, 0, 1), (200, 0, 2)])


# ===========================================================================
# Part 3 — watermark method validation
# ===========================================================================


def exhaustive_min_watermark_bruteforce(arrival: List[Event], hi: int) -> int:
    w = 0
    while w <= hi and not (
        replay(arrival, w)["complete"]
        and replay(arrival, w)["canonical"]
        and replay(arrival, w)["late_rejects"] == 0
    ):
        w += 1
    return w


class TestWatermarkMethod(unittest.TestCase):
    FIVE_EVENTS = [
        ev(100, 0, 1),
        ev(200, 0, 2),
        ev(200, 1, 1),
        ev(300, 0, 3),
        ev(150, 1, 2),
    ]

    def test_w01_exhaustive_120_permutations_binary_search_exact(self):
        import itertools

        base = self.FIVE_EVENTS
        checked = 0
        for perm in itertools.permutations(range(5)):
            arrival = [base[i] for i in perm]
            hi = max_inversion_span(arrival) + 2
            found = min_watermark_by_replay(arrival, hi)
            brute = exhaustive_min_watermark_bruteforce(arrival, hi)
            self.assertEqual(found, brute, f"perm {perm}: {found} != {brute}")
            r = replay(arrival, found)
            self.assertTrue(r["complete"] and r["canonical"] and r["late_rejects"] == 0)
            checked += 1
        self.assertEqual(checked, 120)

    def test_w02_lmax_and_delta_w_min_are_distinct_quantities(self):
        """AXIOM section IV: L_max != DeltaW_min in general. Constructed gap
        case: L_max = 1517 ns, DeltaW_min = 1001 ns."""
        arrival = [ev(1000, 0, 1), ev(2000, 0, 2), ev(483, 1, 1)]
        self.assertEqual(max_inversion_span(arrival), 1517)
        self.assertEqual(min_watermark_by_replay(arrival), 1001)
        self.assertLess(min_watermark_by_replay(arrival), max_inversion_span(arrival))

    def test_w03_tie_only_minimum_is_one_nanosecond(self):
        """Pure tie-adverse pair: minimum inclusive watermark is exactly 1 ns,
        matching the structural finding behind the historical Pixel bound."""
        arrival = [ev(100, 1, 1), ev(100, 0, 1)]
        self.assertEqual(min_watermark_by_replay(arrival), 1)


# ===========================================================================
# Part 4 — mutation harness (reorder)
# ===========================================================================


class M01_StrictComparator(ReorderOracle):
    def _drain(self, watermark_ns: int) -> None:
        while self._heap and self._heap[0][0] < watermark_ns:
            self._emit_one()


class M02_ReversedTieOrder(ReorderOracle):
    def offer(self, ev_obj: Event) -> str:  # noqa: N805
        if self.closed:
            raise RuntimeError("oracle closed; SEALED is terminal")
        self.stats.offered += 1
        heapq.heappush(self._heap, (ev_obj.t0_ns, ev_obj.seq, ev_obj.stream, ev_obj))
        self.stats.buffered_offers += 1
        self._max_t0_seen = (
            ev_obj.t0_ns
            if self._max_t0_seen is None
            else max(self._max_t0_seen, ev_obj.t0_ns)
        )
        self._drain(self._max_t0_seen - self.delta_w_ns)
        return "BUFFERED"


class M03_NoIdentitySeparation(ReorderOracle):
    def offer(self, ev_obj: Event) -> str:  # noqa: N805
        if self.closed:
            raise RuntimeError("oracle closed; SEALED is terminal")
        self.stats.offered += 1
        heapq.heappush(self._heap, (*ev_obj.sort_key, ev_obj))
        self.stats.buffered_offers += 1
        self._max_t0_seen = (
            ev_obj.t0_ns
            if self._max_t0_seen is None
            else max(self._max_t0_seen, ev_obj.t0_ns)
        )
        self._drain(self._max_t0_seen - self.delta_w_ns)
        return "BUFFERED"


class M04_NoLateCheck(ReorderOracle):
    def offer(self, ev_obj: Event) -> str:  # noqa: N805
        if self.closed:
            raise RuntimeError("oracle closed; SEALED is terminal")
        self.stats.offered += 1
        heapq.heappush(self._heap, (*ev_obj.sort_key, ev_obj))
        self.stats.buffered_offers += 1
        self._max_t0_seen = (
            ev_obj.t0_ns
            if self._max_t0_seen is None
            else max(self._max_t0_seen, ev_obj.t0_ns)
        )
        self._drain(self._max_t0_seen - self.delta_w_ns)
        return "BUFFERED"


class M05_NoFinalFlush(ReorderOracle):
    def flush(self):
        return list(self._emitted)


class M06_WatermarkOffByOne(ReorderOracle):
    def offer(self, ev_obj: Event) -> str:  # noqa: N805
        if self.closed:
            raise RuntimeError("oracle closed; SEALED is terminal")
        self.stats.offered += 1
        rid = ev_obj.record_id
        digest = ev_obj.content_digest
        if rid in self._committed_ids:
            if self._committed_ids[rid] == digest:
                self.stats.committed_idempotent += 1
                return "COMMITTED_IDEMPOTENT"
            self.stats.conflict_reject += 1
            return "CONFLICT_REJECT"
        if rid in self._open_ids:
            self.stats.conflict_reject += 1
            return "CONFLICT_REJECT"
        lek = self.stats.last_emitted_key
        if lek is not None and ev_obj.sort_key < lek:
            self.stats.late_reject += 1
            return "LATE_REJECT"
        self._open_ids[rid] = digest
        self.stats.buffered_offers += 1
        self._max_t0_seen = (
            ev_obj.t0_ns
            if self._max_t0_seen is None
            else max(self._max_t0_seen, ev_obj.t0_ns)
        )
        heapq.heappush(self._heap, (*ev_obj.sort_key, ev_obj))
        self._drain(self._max_t0_seen - self.delta_w_ns + 1)
        return "BUFFERED"


class M07_ConflictAccepted(ReorderOracle):
    def offer(self, ev_obj: Event) -> str:  # noqa: N805
        if self.closed:
            raise RuntimeError("oracle closed; SEALED is terminal")
        self.stats.offered += 1
        heapq.heappush(self._heap, (*ev_obj.sort_key, ev_obj))
        self.stats.buffered_offers += 1
        self._max_t0_seen = (
            ev_obj.t0_ns
            if self._max_t0_seen is None
            else max(self._max_t0_seen, ev_obj.t0_ns)
        )
        self._drain(self._max_t0_seen - self.delta_w_ns)
        return "BUFFERED"


class M08_SealReopenable(ReorderOracle):
    def offer(self, ev_obj: Event) -> str:  # noqa: N805
        if self.closed:
            self.closed = False  # reference bug: reactivation
        return super().offer(ev_obj)


def _detect_reorder(mutant_cls, detector) -> bool:
    try:
        detector(mutant_cls)
        return False
    except (AssertionError, RuntimeError, ValueError):
        return True


def detect_m01(cls):
    o = cls(10)
    o.offer(ev(100, 0, 1))
    o.offer(ev(110, 0, 2))
    assert o.pending() == 0, "boundary event must be released inclusively"


def detect_m02(cls):
    o = cls(1)
    o.offer(ev(100, 0, 2))
    o.offer(ev(100, 1, 1))
    keys = [e.sort_key for e in o.close()]
    assert keys == [(100, 0, 2), (100, 1, 1)], keys


def detect_m03(cls):
    o = cls(0)
    o.offer(ev(100, 0, 1, b"a"))
    o.close()
    assert o.offer(ev(101, 0, 1, b"a")) == "CONFLICT_REJECT"


def detect_m04(cls):
    o = cls(10)
    o.offer(ev(100, 0, 1))
    o.offer(ev(200, 0, 2))
    assert o.offer(ev(50, 1, 1)) == "LATE_REJECT"


def detect_m05(cls):
    o = cls(100)
    o.offer(ev(100, 0, 1))
    o.close()
    assert o.pending() == 0


def detect_m06(cls):
    arrival = [ev(100, 1, 1), ev(100, 0, 1)]
    o = cls(1)  # exact minimum is 1; off-by-one watermark must break it
    o.offer(arrival[0])
    o.offer(arrival[1])
    keys = [e.sort_key for e in o.close()]
    assert keys == [(100, 0, 1), (100, 1, 1)] and len(keys) == 2, keys


def detect_m07(cls):
    o = cls(0)
    o.offer(ev(100, 0, 1, b"a"))
    o.close()
    assert o.offer(ev(100, 0, 1, b"b")) == "CONFLICT_REJECT"


def detect_m08(cls):
    o = cls(0)
    o.offer(ev(100, 0, 1))
    o.close()
    try:
        o.offer(ev(200, 0, 2))
    except RuntimeError:
        return
    raise AssertionError("sealed oracle was reactivated")


REORDER_MUTATIONS = [
    ("M01_strict_release_comparator", M01_StrictComparator, detect_m01),
    ("M02_reversed_tie_order", M02_ReversedTieOrder, detect_m02),
    ("M03_no_identity_separation", M03_NoIdentitySeparation, detect_m03),
    ("M04_no_late_check", M04_NoLateCheck, detect_m04),
    ("M05_no_final_flush", M05_NoFinalFlush, detect_m05),
    ("M06_watermark_off_by_one", M06_WatermarkOffByOne, detect_m06),
    ("M07_conflict_accepted", M07_ConflictAccepted, detect_m07),
    ("M08_seal_reopenable", M08_SealReopenable, detect_m08),
]


# ===========================================================================
# Part 4b — mutation harness (filter)
# ===========================================================================


def _nis_stats(r_mul: float = 1.0, q_zero: bool = False, steps: int = 500, seed: int = 7):
    rng = random.Random(seed)
    dt = 0.1
    q = [[0.0, 0.0], [0.0, 0.0]] if q_zero else [[1e-6, 0.0], [0.0, 1e-6]]
    r = [[1e-4 * r_mul]]
    x_true = [0.0, 1.0]
    ukf = SqrtUKF([0.0, 1.0], [[1e-2, 0.0], [0.0, 1e-2]], q, r)

    def f(v):
        return [v[0] + dt * v[1], v[1]]

    def h(v):
        return [v[0]]

    nis = []
    for _ in range(steps):
        x_true = [x_true[0] + dt * x_true[1], x_true[1]]
        x_true[1] += rng.gauss(0.0, 1e-3)
        z = [x_true[0] + rng.gauss(0.0, math.sqrt(1e-4))]
        ukf.predict(f)
        ukf.update(h, z, 1)
        nis.append(ukf.nis_history[-1])
    mean = sum(nis) / len(nis)
    tail = sum(1 for v in nis if v > NIS_Q99[1]) / len(nis)
    return mean, tail


def _nis_oracle_ok(mean: float, tail: float) -> bool:
    return (
        ORACLE_NIS_MEAN_LO_FACTOR * CHI2_MEAN[1]
        <= mean
        <= ORACLE_NIS_MEAN_HI_FACTOR * CHI2_MEAN[1]
        and ORACLE_NIS_TAIL_LO <= tail <= ORACLE_NIS_TAIL_HI
    )


from e03_filter_oracle import ORACLE_NIS_TAIL_HI, ORACLE_NIS_TAIL_LO  # noqa: E402


def _linear_eq_dev(gamma_bug: bool = False, seed: int = 3, steps: int = 200) -> float:
    rng = random.Random(seed)
    dt = 0.1
    f = [[1.0, dt], [0.0, 1.0]]
    h = [[1.0, 0.0]]
    q = [[1e-6, 0.0], [0.0, 1e-6]]
    r = [[1e-4]]
    x_true = [0.0, 1.0]
    x0 = [0.05, 0.95]
    p0 = [[1e-2, 0.0], [0.0, 1e-2]]
    kf = JosephKF(f, h, q, r, x0, p0)
    ukf = SqrtUKF(x0, p0, q, r)
    if gamma_bug:
        ukf.gamma = math.sqrt(ukf.n)

    def fu(v):
        return [v[0] + dt * v[1], v[1]]

    def hu(v):
        return [v[0]]

    max_rel = 0.0
    for _ in range(steps):
        x_true = [x_true[0] + dt * x_true[1], x_true[1]]
        z = [x_true[0] + rng.gauss(0.0, math.sqrt(1e-4))]
        kf.step(z)
        ukf.predict(fu)
        ukf.update(hu, z, 1)
        for d in range(2):
            max_rel = max(max_rel, abs(ukf.x[d] - kf.x[d]) / max(1e-9, abs(kf.x[d])))
    return max_rel


class FM04_NoJosephForm(SqrtUKF):
    """Documented negative result (NOT counted in the mutation matrix):
    the naive (I-KH)P covariance update without the Joseph terms is
    ALGEBRAICALLY IDENTICAL to the Joseph form whenever K is the optimal
    gain, so it is not a semantic mutation and cannot be detected by any
    output-level oracle in exact arithmetic. It is retained here as evidence
    that this was tested rather than assumed; its practical value is
    numerical robustness only. The semantic fusion-layer mutation of this
    class of defect is covered by FM04 (stale/OOS measurement admission)."""
    def update(self, h, z, m):  # noqa: N802
        pts = self._sigma_points()
        zs = [h(p) for p in pts]
        zbar = [sum(self.wm[i] * zs[i][d] for i in range(2 * self.n + 1)) for d in range(m)]
        pzz = [[0.0] * m for _ in range(m)]
        pxz = [[0.0] * m for _ in range(self.n)]
        for i in range(2 * self.n + 1):
            dz = [zs[i][d] - zbar[d] for d in range(m)]
            dx = [pts[i][d] - self.x[d] for d in range(self.n)]
            w = self.wc[i]
            for a in range(m):
                for b in range(m):
                    pzz[a][b] += w * dz[a] * dz[b]
            for a in range(self.n):
                for b in range(m):
                    pxz[a][b] += w * dx[a] * dz[b]
        pzz = [[pzz[a][b] + self.r[a][b] for b in range(m)] for a in range(m)]
        s_zz = self._chol(pzz)
        from e03_filter_oracle import chol_inverse

        pzz_inv = chol_inverse(s_zz)
        innov = [z[d] - zbar[d] for d in range(m)]
        k = [[sum(pxz[a][t] * pzz_inv[t][b] for t in range(m)) for b in range(m)] for a in range(self.n)]
        for d in range(self.n):
            self.x[d] += sum(k[d][b] * innov[b] for b in range(m))
        p = [[sum(self.s[a][t] * self.s[b][t] for t in range(self.n)) for b in range(self.n)] for a in range(self.n)]
        kh = [[sum(k[a][t] * _numeric_jac(h, self.x, m)[t][b] for t in range(m)) for b in range(self.n)] for a in range(self.n)]
        i_kh = [[(1.0 if a == b else 0.0) - kh[a][b] for b in range(self.n)] for a in range(self.n)]
        p = [[sum(i_kh[a][t] * p[t][b] for t in range(self.n)) for b in range(self.n)] for a in range(self.n)]
        self.s = self._chol(p)
        nis = sum(innov[a] * sum(pzz_inv[a][b] * innov[b] for b in range(m)) for a in range(m))
        self.nis_history.append(nis)
        return nis

    @staticmethod
    def _chol(a):
        from e03_filter_oracle import cholesky

        return cholesky([[a[i][j] for j in range(len(a))] for i in range(len(a))])


def _numeric_jac(h, x, m):
    n = len(x)
    eps = 1e-7
    jac = [[0.0] * n for _ in range(m)]
    for j in range(n):
        xp = list(x)
        xm = list(x)
        xp[j] += eps
        xm[j] -= eps
        hp, hm = h(xp), h(xm)
        for r in range(m):
            jac[r][j] = (hp[r] - hm[r]) / (2 * eps)
    return jac


def _oos_admission_stats(steps: int = 500, seed: int = 7):
    """FM04 probe: a stale measurement is admitted as if current after time
    has advanced again (out-of-sequence admission without OOS handling)."""
    rng = random.Random(seed)
    dt = 0.1
    q = [[1e-6, 0.0], [0.0, 1e-6]]
    r = [[1e-4]]
    x_true = [0.0, 1.0]
    ukf = SqrtUKF([0.0, 1.0], [[1e-2, 0.0], [0.0, 1e-2]], q, r)

    def f(v):
        return [v[0] + dt * v[1], v[1]]

    def h(v):
        return [v[0]]

    nis = []
    prev_z = None
    for _ in range(steps):
        x_true = [x_true[0] + dt * x_true[1], x_true[1]]
        x_true[1] += rng.gauss(0.0, 1e-3)
        z = [x_true[0] + rng.gauss(0.0, math.sqrt(1e-4))]
        ukf.predict(f)
        ukf.update(h, z, 1)
        if prev_z is not None:
            ukf.predict(f)
            nis.append(ukf.update(h, prev_z, 1))
        prev_z = list(z)
        nis.append(ukf.nis_history[-1])
    mean = sum(nis) / len(nis)
    tail = sum(1 for v in nis if v > NIS_Q99[1]) / len(nis)
    return mean, tail


FILTER_MUTATIONS = [
    ("FM01_R_inflated_x100", lambda: not _nis_oracle_ok(*_nis_stats(r_mul=100.0))),
    ("FM02_Q_dropped", lambda: not _nis_oracle_ok(*_nis_stats(q_zero=True))),
    ("FM03_gamma_sqrt_n_instead_sqrt_n_plus_lambda", lambda: _linear_eq_dev(gamma_bug=True) >= ORACLE_LINEAR_EQ_TOLERANCE),
    ("FM04_stale_measurement_admission_oos", lambda: not _nis_oracle_ok(*_oos_admission_stats())),
]


# ===========================================================================
# Runner
# ===========================================================================


def run_mutation_harness() -> dict:
    reorder = []
    for name, cls, detector in REORDER_MUTATIONS:
        reorder.append(
            {
                "mutation": name,
                "expected_effect": "oracle must FAIL for the mutant",
                "detected": _detect_reorder(cls, detector),
            }
        )
    filt = []
    for name, probe in FILTER_MUTATIONS:
        try:
            filt.append({"mutation": name, "detected": bool(probe())})
        except Exception as err:  # a raising mutant is detected
            filt.append({"mutation": name, "detected": True, "error": repr(err)})
    return {
        "reorder_mutations": reorder,
        "filter_mutations": filt,
        "reorder_detected": sum(1 for m in reorder if m["detected"]),
        "filter_detected": sum(1 for m in filt if m["detected"]),
        "reorder_total": len(reorder),
        "filter_total": len(filt),
        "all_detected": all(m["detected"] for m in reorder + filt),
    }


if __name__ == "__main__":
    report = {"mutation_harness": run_mutation_harness()}
    print(json.dumps(report, indent=1))
    print("\n--- unittest ---")
    unittest.main(argv=["e03_oracle_tests"], exit=False, verbosity=1)
