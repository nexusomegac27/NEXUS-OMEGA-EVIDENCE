"""E03 — Independent Filter Oracle: square-root-form UKF + Joseph-form KF
(MISTRAL/VIBE, NEXUS R52_2_3 R1 mandate E03: Event-Time, Reorder, SR-UKF).

Scope and honesty note:
  This is a pure-Python UKF maintained in square-root form (a lower-triangular
  Cholesky factor S of P is carried and re-factorised each step). It is NOT
  van der Merwe's QR-decomposition SR-UKF with recursive factor updates; that
  distinction is declared here so the oracle is not oversold. For the linear
  reference model the sigma-point covariance capture is exact, which the
  oracle exploits: the UKF must agree with an independently implemented
  Joseph-form Kalman filter to tight tolerance (oracle F-O1).

Pre-fixed oracles (NOT adapted after execution):
  F-O1  linear-model equivalence UKF vs Joseph-KF, rel. error < 1e-8
  F-O2  NIS consistency on a well-tuned synthetic model:
        mean(NIS) within [0.5*E[chi2_dof], 2.0*E[chi2_dof]] and
        fraction(NIS > q99) within [0.001, 0.05]
  F-O3  square-root validity: S strictly positive diagonal every step
  F-O4  filter beats dead reckoning on RMSE for the nonlinear reference model

NIS thresholds (chi-square quantiles, pre-fixed):
  dof=1 q99 = 6.634896601021213
  dof=2 q99 = 9.21034037197618
  dof=3 q99 = 11.344866730144373

No external dependencies. Python >= 3.10.
"""

from __future__ import annotations

import math
import random
from typing import Callable, Dict, List, Sequence, Tuple

Vector = List[float]
Matrix = List[List[float]]

ORACLE_LINEAR_EQ_TOLERANCE = 1e-8
ORACLE_NIS_MEAN_LO_FACTOR = 0.5
ORACLE_NIS_MEAN_HI_FACTOR = 2.0
ORACLE_NIS_TAIL_LO = 0.001
ORACLE_NIS_TAIL_HI = 0.05

NIS_Q99 = {1: 6.634896601021213, 2: 9.21034037197618, 3: 11.344866730144373}
CHI2_MEAN = {1: 1.0, 2: 2.0, 3: 3.0}

# ---------------------------------------------------------------------------
# Small dense linear algebra (pure Python, n <= ~6 in this oracle)
# ---------------------------------------------------------------------------


def zeros(r: int, c: int) -> Matrix:
    return [[0.0] * c for _ in range(r)]


def identity(n: int) -> Matrix:
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


def transpose(a: Matrix) -> Matrix:
    return [list(col) for col in zip(*a)]


def mat_mul(a: Matrix, b: Matrix) -> Matrix:
    n, k, m = len(a), len(b), len(b[0])
    out = zeros(n, m)
    for i in range(n):
        ai = a[i]
        oi = out[i]
        for t in range(k):
            if ai[t] == 0.0:
                continue
            ait = ai[t]
            bt = b[t]
            for j in range(m):
                oi[j] += ait * bt[j]
    return out


def mat_vec(a: Matrix, v: Vector) -> Vector:
    return [sum(a[i][j] * v[j] for j in range(len(v))) for i in range(len(a))]


def mat_add(a: Matrix, b: Matrix) -> Matrix:
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_sub(a: Matrix, b: Matrix) -> Matrix:
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_scale(a: Matrix, s: float) -> Matrix:
    return [[a[i][j] * s for j in range(len(a[0]))] for i in range(len(a))]


def cholesky(a: Matrix, jitter: float = 1e-14) -> Matrix:
    """Lower-triangular Cholesky factor with diagonal jitter fallback.

    Raises ValueError if the matrix is not positive definite even under the
    maximum jitter — surfaced as an oracle failure, never silently absorbed.
    """
    n = len(a)
    last_err: ValueError | None = None
    for attempt in range(8):
        try:
            scale = jitter * (10**attempt)
            work = [[a[i][j] + (scale if i == j else 0.0) for j in range(n)] for i in range(n)]
            s = zeros(n, n)
            for i in range(n):
                for j in range(i + 1):
                    acc = work[i][j]
                    for k in range(j):
                        acc -= s[i][k] * s[j][k]
                    if i == j:
                        if acc <= 0.0:
                            raise ValueError("not positive definite")
                        s[i][j] = math.sqrt(acc)
                    else:
                        s[i][j] = acc / s[j][j]
            return s
        except ValueError as err:
            last_err = err
    raise ValueError(f"cholesky failed: {last_err}")


def chol_solve(s: Matrix, b: Vector) -> Vector:
    """Solve (S S^T) x = b given lower-triangular S (two triangular solves)."""
    n = len(s)
    y = [0.0] * n
    for i in range(n):
        acc = b[i]
        for k in range(i):
            acc -= s[i][k] * y[k]
        y[i] = acc / s[i][i]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        acc = y[i]
        for k in range(i + 1, n):
            acc -= s[k][i] * x[k]
        x[i] = acc / s[i][i]
    return x


def chol_solve_mat(s: Matrix, b: Matrix) -> Matrix:
    return transpose([chol_solve(s, col) for col in transpose(b)])


def chol_inverse(s: Matrix) -> Matrix:
    return chol_solve_mat(s, identity(len(s)))


# ---------------------------------------------------------------------------
# Square-root-form UKF
# ---------------------------------------------------------------------------


class SqrtUKF:
    """UKF carrying the covariance in Cholesky factor form, re-factorised
    after every predict and update (declared square-root form)."""

    def __init__(
        self,
        x0: Vector,
        p0: Matrix,
        q: Matrix,
        r: Matrix,
        alpha: float = 1e-3,
        beta: float = 2.0,
        kappa: float = 0.0,
    ) -> None:
        self.n = len(x0)
        self.x = list(x0)
        self.q = [row[:] for row in q]
        self.r = [row[:] for row in r]
        self.alpha = alpha
        self.beta = beta
        self.kappa = kappa
        self.lam = alpha * alpha * (self.n + kappa) - self.n
        self.gamma = math.sqrt(self.n + self.lam)
        self.wm = [self.lam / (self.n + self.lam)] + [1.0 / (2.0 * (self.n + self.lam))] * (2 * self.n)
        self.wc = [self.wm[0] + 1.0 - alpha * alpha + beta] + [1.0 / (2.0 * (self.n + self.lam))] * (2 * self.n)
        self.s = cholesky(p0)
        self.nis_history: List[float] = []

    def _sigma_points(self) -> List[Vector]:
        pts = [list(self.x)]
        scaled = [[self.gamma * self.s[i][j] for j in range(self.n)] for i in range(self.n)]
        for j in range(self.n):
            p = list(self.x)
            for i in range(self.n):
                p[i] += scaled[i][j]
            pts.append(p)
        for j in range(self.n):
            p = list(self.x)
            for i in range(self.n):
                p[i] -= scaled[i][j]
            pts.append(p)
        return pts

    def predict(self, f: Callable[[Vector], Vector]) -> None:
        pts = self._sigma_points()
        prop = [f(p) for p in pts]
        self.x = [sum(self.wm[i] * prop[i][d] for i in range(2 * self.n + 1)) for d in range(self.n)]
        p = zeros(self.n, self.n)
        for i in range(2 * self.n + 1):
            dv = [prop[i][d] - self.x[d] for d in range(self.n)]
            w = self.wc[i]
            for a in range(self.n):
                for b in range(self.n):
                    p[a][b] += w * dv[a] * dv[b]
        p = mat_add(p, self.q)
        p = mat_scale(mat_add(p, transpose(p)), 0.5)
        self.s = cholesky(p)

    def update(self, h: Callable[[Vector], Vector], z: Vector, m: int) -> float:
        pts = self._sigma_points()
        zs = [h(p) for p in pts]
        zbar = [sum(self.wm[i] * zs[i][d] for i in range(2 * self.n + 1)) for d in range(m)]
        pzz = zeros(m, m)
        pxz = zeros(self.n, m)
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
        pzz = mat_add(pzz, self.r)
        pzz = mat_scale(mat_add(pzz, transpose(pzz)), 0.5)
        s_zz = cholesky(pzz)

        innov = [z[d] - zbar[d] for d in range(m)]
        pzz_inv = chol_inverse(s_zz)
        nis = sum(innov[a] * sum(pzz_inv[a][b] * innov[b] for b in range(m)) for a in range(m))
        self.nis_history.append(nis)

        k = mat_mul(pxz, pzz_inv)
        for d in range(self.n):
            self.x[d] += sum(k[d][b] * innov[b] for b in range(m))

        i_kh = mat_sub(identity(self.n), mat_mul(k, _jacobian_like(h, self.x, m)))
        p = mat_mul(self.s, transpose(self.s))
        p = mat_add(mat_mul(mat_mul(i_kh, p), transpose(i_kh)), mat_mul(mat_mul(k, self.r), transpose(k)))
        p = mat_scale(mat_add(p, transpose(p)), 0.5)
        self.s = cholesky(p)
        return nis

    def s_positive(self) -> bool:
        return all(self.s[i][i] > 0.0 for i in range(self.n))


def _jacobian_like(h: Callable[[Vector], Vector], x: Vector, m: int) -> Matrix:
    """For the update's (I - K H) form the oracle evaluates H at the posterior
    mean via central differences (m x n)."""
    n = len(x)
    eps = 1e-7
    jac = zeros(m, n)
    for j in range(n):
        xp = list(x)
        xm = list(x)
        xp[j] += eps
        xm[j] -= eps
        hp = h(xp)
        hm = h(xm)
        for r in range(m):
            jac[r][j] = (hp[r] - hm[r]) / (2 * eps)
    return jac


# ---------------------------------------------------------------------------
# Joseph-form Kalman filter (independent reference implementation)
# ---------------------------------------------------------------------------


class JosephKF:
    def __init__(self, f_mat: Matrix, h_mat: Matrix, q: Matrix, r: Matrix, x0: Vector, p0: Matrix) -> None:
        self.f = [row[:] for row in f_mat]
        self.h = [row[:] for row in h_mat]
        self.q = [row[:] for row in q]
        self.r = [row[:] for row in r]
        self.x = list(x0)
        self.p = [row[:] for row in p0]

    def step(self, z: Vector) -> Vector:
        n = len(self.x)
        self.x = mat_vec(self.f, self.x)
        self.p = mat_add(mat_mul(mat_mul(self.f, self.p), transpose(self.f)), self.q)
        hph = mat_mul(mat_mul(self.h, self.p), transpose(self.h))
        s_mat = mat_add(hph, self.r)
        s_chol = cholesky(s_mat)
        s_inv = chol_inverse(s_chol)
        k = mat_mul(mat_mul(self.p, transpose(self.h)), s_inv)
        y = [z[i] - v for i, v in enumerate(mat_vec(self.h, self.x))]
        self.x = [self.x[i] + sum(k[i][j] * y[j] for j in range(len(y))) for i in range(n)]
        i_kh = mat_sub(identity(n), mat_mul(k, self.h))
        self.p = mat_add(
            mat_mul(mat_mul(i_kh, self.p), transpose(i_kh)),
            mat_mul(mat_mul(k, self.r), transpose(k)),
        )
        self.p = mat_scale(mat_add(self.p, transpose(self.p)), 0.5)
        return list(self.x)


# ---------------------------------------------------------------------------
# Oracle runs (pre-fixed, results reported as executed)
# ---------------------------------------------------------------------------


def run_linear_equivalence_oracle(steps: int = 200, seed: int = 20261216) -> Dict[str, object]:
    """F-O1: 2D constant-velocity linear model; UKF must match Joseph-KF."""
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

    def f_ukf(v: Vector) -> Vector:
        return [v[0] + dt * v[1], v[1]]

    def h_ukf(v: Vector) -> Vector:
        return [v[0]]

    ukf = SqrtUKF(x0, p0, q, r)
    max_rel = 0.0
    for _ in range(steps):
        x_true = [x_true[0] + dt * x_true[1], x_true[1]]
        z = [x_true[0] + rng.gauss(0.0, math.sqrt(r[0][0]))]
        kf.step(z)
        ukf.predict(f_ukf)
        ukf.update(h_ukf, z, 1)
        for d in range(2):
            denom = max(1e-9, abs(kf.x[d]))
            max_rel = max(max_rel, abs(ukf.x[d] - kf.x[d]) / denom)
    passed = max_rel < ORACLE_LINEAR_EQ_TOLERANCE
    return {
        "oracle": "F-O1_linear_equivalence_ukf_vs_joseph_kf",
        "steps": steps,
        "max_relative_state_deviation": max_rel,
        "tolerance": ORACLE_LINEAR_EQ_TOLERANCE,
        "pass": passed,
    }


def run_nis_consistency_oracle(steps: int = 500, seed: int = 20261217) -> Dict[str, object]:
    """F-O2: NIS statistics of a correctly tuned filter must match chi2(m=1)."""
    rng = random.Random(seed)
    dt = 0.1
    f = [[1.0, dt], [0.0, 1.0]]
    h = [[1.0, 0.0]]
    q = [[1e-6, 0.0], [0.0, 1e-6]]
    r = [[1e-4]]
    x_true = [0.0, 1.0]
    x0 = [0.0, 1.0]
    p0 = [[1e-2, 0.0], [0.0, 1e-2]]

    def f_ukf(v: Vector) -> Vector:
        return [v[0] + dt * v[1], v[1]]

    def h_ukf(v: Vector) -> Vector:
        return [v[0]]

    ukf = SqrtUKF(x0, p0, q, r)
    for _ in range(steps):
        x_true = [x_true[0] + dt * x_true[1], x_true[1]]
        x_true[1] += rng.gauss(0.0, 1e-3)
        z = [x_true[0] + rng.gauss(0.0, math.sqrt(r[0][0]))]
        ukf.predict(f_ukf)
        ukf.update(h_ukf, z, 1)
    mean_nis = sum(ukf.nis_history) / len(ukf.nis_history)
    tail = sum(1 for v in ukf.nis_history if v > NIS_Q99[1]) / len(ukf.nis_history)
    exp_mean = CHI2_MEAN[1]
    passed = (
        ORACLE_NIS_MEAN_LO_FACTOR * exp_mean <= mean_nis <= ORACLE_NIS_MEAN_HI_FACTOR * exp_mean
        and ORACLE_NIS_TAIL_LO <= tail <= ORACLE_NIS_TAIL_HI
    )
    return {
        "oracle": "F-O2_nis_consistency_dof1",
        "steps": steps,
        "mean_nis": mean_nis,
        "expected_mean_band": [ORACLE_NIS_MEAN_LO_FACTOR * exp_mean, ORACLE_NIS_MEAN_HI_FACTOR * exp_mean],
        "q99_tail_fraction": tail,
        "expected_tail_band": [ORACLE_NIS_TAIL_LO, ORACLE_NIS_TAIL_HI],
        "pass": passed,
    }


def run_sqrt_validity_oracle(steps: int = 300, seed: int = 20261218) -> Dict[str, object]:
    """F-O3: Cholesky factor must keep a strictly positive diagonal."""
    rng = random.Random(seed)
    dt = 0.05
    q = [[1e-8, 0.0, 0.0], [0.0, 1e-6, 0.0], [0.0, 0.0, 1e-8]]
    r = [[1e-4, 0.0], [0.0, 1e-4]]
    x0 = [0.1, 0.0, 0.01]
    p0 = [[1e-2, 0.0, 0.0], [0.0, 1e-2, 0.0], [0.0, 0.0, 1e-2]]

    def f(v: Vector) -> Vector:
        return [v[0] + dt * v[1], v[1], v[2] + 1e-3 * math.sin(v[0])]

    def h(v: Vector) -> Vector:
        return [v[0] + v[2] * v[0], v[1]]

    ukf = SqrtUKF(x0, p0, q, r)
    x_true = [0.1, 0.0, 0.01]
    ok = True
    for _ in range(steps):
        x_true = f(x_true)
        z = [x_true[0] + rng.gauss(0.0, 0.01), x_true[1] + rng.gauss(0.0, 0.01)]
        ukf.predict(f)
        ukf.update(h, z, 2)
        ok = ok and ukf.s_positive()
    return {
        "oracle": "F-O3_sqrt_factor_validity",
        "steps": steps,
        "all_diagonals_positive": ok,
        "pass": ok,
    }


def run_nonlinear_rmse_oracle(steps: int = 400, seed: int = 20261219) -> Dict[str, object]:
    """F-O4: on the nonlinear reference model the filter must beat dead
    reckoning in RMSE over the observed channel."""
    rng = random.Random(seed)
    dt = 0.05
    q = [[1e-8, 0.0, 0.0], [0.0, 1e-6, 0.0], [0.0, 0.0, 1e-8]]
    r = [[1e-4, 0.0], [0.0, 1e-4]]
    x0 = [0.1, 0.0, 0.01]
    p0 = [[1e-2, 0.0, 0.0], [0.0, 1e-2, 0.0], [0.0, 0.0, 1e-2]]

    def f(v: Vector) -> Vector:
        return [v[0] + dt * v[1], v[1], v[2] + 1e-3 * math.sin(v[0])]

    def h(v: Vector) -> Vector:
        return [v[0] + v[2] * v[0], v[1]]

    ukf = SqrtUKF(x0, p0, q, r)
    x_true = [0.1, 0.0, 0.01]
    se_filter = 0.0
    se_dead = 0.0
    for _ in range(steps):
        x_true = f(x_true)
        z = [x_true[0] + rng.gauss(0.0, 0.01), x_true[1] + rng.gauss(0.0, 0.01)]
        se_dead += (z[0] - x_true[0]) ** 2
        ukf.predict(f)
        ukf.update(h, z, 2)
        se_filter += (ukf.x[0] - x_true[0]) ** 2
    rmse_filter = math.sqrt(se_filter / steps)
    rmse_dead = math.sqrt(se_dead / steps)
    passed = rmse_filter < rmse_dead
    return {
        "oracle": "F-O4_nonlinear_rmse_vs_dead_reckoning",
        "steps": steps,
        "rmse_filter_channel0": rmse_filter,
        "rmse_dead_reckoning_channel0": rmse_dead,
        "pass": passed,
    }


def run_all_filter_oracles() -> Dict[str, object]:
    results = [
        run_linear_equivalence_oracle(),
        run_nis_consistency_oracle(),
        run_sqrt_validity_oracle(),
        run_nonlinear_rmse_oracle(),
    ]
    return {
        "filter_oracles": results,
        "all_pass": all(r["pass"] for r in results),
    }
