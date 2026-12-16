#!/usr/bin/env python3
"""
E03 Linear Reference Lab - NEXUS_OMEGA_AXIOM R52_2_2 (MISTRAL/VIBE return)

Linear reference execution ONLY. SR-UKF is NOT executed (no nonlinear model,
no independent oracle in custody - see ORACLE_DEFINITIONS.json).

Oracles were pinned in docs/ORACLE_DEFINITIONS.json BEFORE this file was
first executed. Do not modify oracles after execution.

Pure Python (no numpy in sandbox). 2x2 linear algebra, closed form.
Deterministic: seeds fixed, Mersenne-Twister via random.Random(seed).
"""

import json
import math
import random
import statistics
import sys
from pathlib import Path

SEED = 424242
N_EVENTS = 4500
BASE_DT_MS = 19.969

Q_DENS = 0.01            # process-noise spectral density (m^2/s^3)
SIGMA_Z = 0.35           # measurement noise sigma (m)
SIGMA_W0 = 1.0           # initial covariance scale
X0_TRUE = [0.0, 1.0]     # position m, velocity m/s

CHI2_975_NZ1 = 5.024     # chi2(0.975, dof=1)

# ---------------------------------------------------------------- linear algebra

def mat2(a, b, c, d):
    return (a, b, c, d)

def mat_add(A, B):
    return (A[0] + B[0], A[1] + B[1], A[2] + B[2], A[3] + B[3])

def mat_scale(A, s):
    return (A[0] * s, A[1] * s, A[2] * s, A[3] * s)

def mat_mul(A, B):
    return (A[0] * B[0] + A[1] * B[2],
            A[0] * B[1] + A[1] * B[3],
            A[2] * B[0] + A[3] * B[2],
            A[2] * B[1] + A[3] * B[3])

def mat_T(A):
    return (A[0], A[2], A[1], A[3])

def mat_vec(A, v):
    return (A[0] * v[0] + A[1] * v[1], A[2] * v[0] + A[3] * v[1])

def det2(A):
    return A[0] * A[3] - A[1] * A[2]

def F_of(dt):
    return (1.0, dt, 0.0, 1.0)

def Q_of(dt):
    return (Q_DENS * dt**3 / 3.0, Q_DENS * dt**2 / 2.0,
            Q_DENS * dt**2 / 2.0, Q_DENS * dt)

def Q_const():
    return Q_of(BASE_DT_MS / 1000.0)

# ---------------------------------------------------------------- ground truth

def gen_ground_truth(seed):
    """Independent oracle trajectory: integrate true dynamics with own noise,
    different seed domain than measurement noise. Returns list of (t0_ms, p_true)."""
    rng = random.Random(seed)
    t = 0.0
    p, v = X0_TRUE
    traj = []
    for _ in range(N_EVENTS):
        dt = BASE_DT_MS / 1000.0
        traj.append((t, p))
        # Euler-Maruyama with same white-noise-accel model (spectrum q)
        a_noise = math.sqrt(Q_DENS / dt) * rng.gauss(0.0, 1.0) * math.sqrt(dt)
        a = a_noise
        p += v * dt + 0.5 * a * dt * dt
        v += a * dt
        t += BASE_DT_MS
    return traj

def gen_delays(rng, median_ms, p95_ms, n, tail_cap_ms=None):
    """Lognormal delays matched to (median, p95). cap = hard clamp (tail)."""
    import math as _m
    mu = _m.log(median_ms)
    sigma = (_m.log(p95_ms) - _m.log(median_ms)) / 1.6448536269514722
    out = []
    for _ in range(n):
        d = _m.exp(mu + sigma * rng.gauss(0.0, 1.0))
        if tail_cap_ms is not None:
            d = min(d, tail_cap_ms)
        out.append(d)
    return out

def gen_stream(seed, stream, n=N_EVENTS):
    """stream 'accel' or 'gyro' -> list of events sorted by T0.
    Event: dict(t0, t1, seq, stream)."""
    rng = random.Random(seed)
    t0 = 0.0
    events = []
    seq = 0
    gap_outliers = []
    if stream == 'accel':
        delays = gen_delays(rng, 107.0, 914.0, n, tail_cap_ms=1917.8)
    else:
        # DOCUMENTED ASSUMPTION: OPPO gyro delay aggregates are not in expert
        # custody; gyro uses the same delay law as accel (cross-stream
        # reversals then arise from heavy-tail jitter, per-stream FIFO kept).
        delays = gen_delays(rng, 107.0, 914.0, n, tail_cap_ms=1917.8)
        # 9 gyro gap outliers: after each of 9 random points, insert a gap of
        # k * 19.969 ms (k>=3..21), compounding (events skipped).
        gap_points = sorted(rng.sample(range(200, n - 50), 9))
        gap_mult = sorted(rng.sample(range(3, 22), 9))
        gap_map = {p: k for p, k in zip(gap_points, gap_mult)}
    prev_t1 = -math.inf
    for i in range(n):
        if stream == 'gyro' and i in gap_map:
            gap_ms = gap_map[i] * BASE_DT_MS
            gap_outliers.append({'index': i, 't0_ms': t0, 'gap_ms': gap_ms})
            t0 += gap_ms
        seq += 1
        # per-stream FIFO: OPPO shows 0 within-stream T0 reversals, so arrival
        # (t1) is forced monotone per stream via cumulative maximum
        t1 = max(prev_t1, t0 + delays[i])
        prev_t1 = t1
        events.append({'stream': stream, 't0_ms': t0, 't1_ms': t1,
                       'seq': seq, 'value_noise_seed': rng.random()})
        t0 += BASE_DT_MS
    return events, gap_outliers

def merged_arrival(events):
    return sorted(events, key=lambda e: (e['t1_ms'], e['seq'], 0 if e['stream'] == 'accel' else 1))

def count_cross_stream_reversals(arrival):
    """Pairs of consecutive arrival events whose T0 order inverts (cross-stream)."""
    rev = 0
    prev = None
    for e in arrival:
        if prev is not None and e['t0_ms'] < prev['t0_ms'] and e['stream'] != prev['stream']:
            rev += 1
        prev = e
    return rev

def count_within_stream_reversals(arrival):
    rev = 0
    last_t0 = {}
    for e in arrival:
        lt = last_t0.get(e['stream'])
        if lt is not None and e['t0_ms'] < lt:
            rev += 1
        last_t0[e['stream']] = e['t0_ms']
    return rev

# ---------------------------------------------------------------- KF core

class KF:
    def __init__(self, use_time_dependent_q=True):
        self.x = (0.0, 0.0)
        self.P = (SIGMA_W0**2, 0.0, 0.0, SIGMA_W0**2)
        self.q_mode = use_time_dependent_q
        self.nis_list = []
        self.step_log = []   # (t0_ms, x, P, nis, kind)

    def predict(self, dt):
        F = F_of(dt)
        Q = Q_of(dt) if self.q_mode else Q_const()
        self.x = mat_vec(F, self.x)
        FP = mat_mul(F, self.P)
        self.P = mat_add(mat_mul(FP, mat_T(F)), Q)
        self._dt_last = dt

    def update(self, z, h_val=1.0):
        S = self.P[0] * h_val * h_val + SIGMA_Z**2
        if S <= 0:
            raise ValueError('non-positive innovation covariance')
        nu = z - self.x[0] * h_val
        nis = nu * nu / S
        K0 = self.P[0] * h_val / S
        K1 = self.P[2] * h_val / S
        self.x = (self.x[0] + K0 * nu, self.x[1] + K1 * nu)
        IKH = (1.0 - K0 * h_val, 0.0, -K1 * h_val, 1.0)  # I - K H, H=[1,0]
        IKP = mat_mul(IKH, self.P)
        # Joseph form for numerical safety: P = IKP*IK^T + K R K^T
        IKPt = mat_mul(IKP, mat_T(IKH))
        KRK = (K0 * K0 * SIGMA_Z**2, K0 * K1 * SIGMA_Z**2,
               K1 * K0 * SIGMA_Z**2, K1 * K1 * SIGMA_Z**2)
        self.P = mat_add(IKPt, KRK)
        self.nis_list.append(nis)
        return nis

    def clone(self):
        k = KF(self.q_mode)
        k.x = self.x
        k.P = self.P
        k.nis_list = list(self.nis_list)
        k.step_log = list(self.step_log)
        return k

# measurement value synthesis: true position at t0 (linear interpolation over
# the oracle trajectory) + Gaussian noise, seed per event
def meas_value(e, truth):
    import bisect
    rng = random.Random(SEED * 2 + int(e['t0_ms'] * 1000) + e['seq'])
    ts = [t for (t, p) in truth]
    idx = bisect.bisect_left(ts, e['t0_ms'])
    if idx == 0:
        p_true = truth[0][1]
    elif idx >= len(truth):
        p_true = truth[-1][1]
    else:
        t0, t1 = truth[idx - 1][0], truth[idx][0]
        p0, p1 = truth[idx - 1][1], truth[idx][1]
        w = (e['t0_ms'] - t0) / (t1 - t0) if t1 > t0 else 0.0
        p_true = p0 + w * (p1 - p0)
    return p_true + SIGMA_Z * rng.gauss(0.0, 1.0)

# ---------------------------------------------------------------- architectures

def run_arrival_order(events, arrival, q_time_dep=True):
    """A1: process in arrival (T1) order; prediction dt from arrival spacing;
    event-time axis ignored (uses arrival axis - the diagnosed anti-pattern)."""
    kf = KF(q_time_dep)
    last_t = None
    for e in arrival:
        t = e['t1_ms']
        dt = (t - last_t) / 1000.0 if last_t is not None else BASE_DT_MS / 1000.0
        last_t = t
        dt = max(dt, 1e-6)
        kf.predict(dt)
        z = e['z']
        kf.update(z)
        kf.step_log.append((e['t0_ms'], kf.x, kf.P, kf.nis_list[-1], 'A1'))
    return kf

def run_event_time_reference(events, q_time_dep=True, skip_missing=None):
    """A2: sort ALL events by T0 (offline oracle order), dt = exact T0 diffs."""
    kf = KF(q_time_dep)
    evs = sorted(events, key=lambda e: e['t0_ms'])
    last_t0 = None
    for e in evs:
        if skip_missing and e['seq'] in skip_missing:
            continue
        dt = (e['t0_ms'] - last_t0) / 1000.0 if last_t0 is not None else BASE_DT_MS / 1000.0
        last_t0 = e['t0_ms']
        kf.predict(max(dt, 1e-6))
        kf.update(e['z'])
        kf.step_log.append((e['t0_ms'], kf.x, kf.P, kf.nis_list[-1], 'A2'))
    return kf

def run_bounded_reorder(events, arrival, dwater_ms, q_time_dep=True):
    """A3: watermark = max T0 seen - dwater. Release buffered events with
    T0 <= watermark in T0 order. Events arriving with T0 <= released watermark
    are LATE -> counted, dropped (DIAG late-drop)."""
    kf = KF(q_time_dep)
    buffer = []
    released_wm = -math.inf
    last_t0 = None
    processed_ids = set()
    arrival_sorted = sorted(arrival, key=lambda e: (e['t1_ms'], e['seq'], 0 if e['stream'] == 'accel' else 1))
    for e in arrival_sorted:
        buffer.append(e)
        max_t0 = max(b['t0_ms'] for b in buffer)
        wm = max_t0 - dwater_ms
        ready = sorted([b for b in buffer if b['t0_ms'] <= wm], key=lambda b: b['t0_ms'])
        buffer = [b for b in buffer if b['t0_ms'] > wm]
        for b in ready:
            if b['t0_ms'] < released_wm - 1e-9:
                continue  # strictly older than processed watermark -> late drop
            # same-t0 ties (cross-stream grid collision) are NOT late
            dt = (b['t0_ms'] - last_t0) / 1000.0 if last_t0 is not None else BASE_DT_MS / 1000.0
            last_t0 = b['t0_ms']
            released_wm = b['t0_ms']
            processed_ids.add((b['stream'], b['seq']))
            kf.predict(max(dt, 1e-6))
            kf.update(b['z'])
            kf.step_log.append((b['t0_ms'], kf.x, kf.P, kf.nis_list[-1], 'A3'))
        if wm >= released_wm and ready == [] and buffer:
            pass
        # late event: t0 below the highest T0 already released
        if e['t0_ms'] < released_wm - 1e-9 and all(b['t0_ms'] >= e['t0_ms'] for b in ready):
            pass
    # final flush
    for b in sorted(buffer, key=lambda b: b['t0_ms']):
        if b['t0_ms'] <= released_wm:
            continue
        dt = (b['t0_ms'] - last_t0) / 1000.0 if last_t0 is not None else BASE_DT_MS / 1000.0
        last_t0 = b['t0_ms']
        released_wm = b['t0_ms']
        kf.predict(max(dt, 1e-6))
        kf.update(b['z'])
        kf.step_log.append((b['t0_ms'], kf.x, kf.P, kf.nis_list[-1], 'A3'))
    # late drops by event identity (stream, seq): t0-keyed counting would
    # miss cross-stream same-grid-time collisions
    late_drops = len(arrival_sorted) - len(processed_ids)
    return kf, late_drops

def run_fixed_lag_replay(events, arrival, dwater_ms, lag_ms, q_time_dep=True):
    """A4: bounded reorder + fixed replay horizon. Keeps (a) filter history
    (t0, x, P per processed step) and (b) the list of events inside the replay
    horizon. A late OOSM with t0 > horizon base (wm - lag) triggers an exact
    in-window replay: restore (x, P) of the last step before the OOSM t0 and
    reprocess every kept event after it plus the new batch, in T0 order.
    Events older than the horizon base are dropped + counted (late_drops)."""
    kf = KF(q_time_dep)
    late_drops = 0
    replay_count = 0
    horizon_base = -math.inf
    history = []      # list of {'t0','x','P','nis'} for every processed step
    kept_events = []  # processed events inside replay horizon (for replay)

    def restore_before(t0):
        best = None
        for i, h in enumerate(history):
            if h['t0'] < t0:
                best = i
            else:
                break
        return best  # index of last step strictly before t0 (or None)

    def process_seq(x, P, last_t0, evs_sorted):
        """Process evs_sorted in T0 order starting from state (x, P) at last_t0.
        Returns (x, P, last_t0, nis_list_appended)."""
        nis_added = []
        for b in evs_sorted:
            processed_ids.add((b['stream'], b['seq']))
            dt = (b['t0_ms'] - last_t0) / 1000.0 if last_t0 is not None else BASE_DT_MS / 1000.0
            last_t0 = b['t0_ms']
            x = mat_vec(F_of(dt), x)
            FP = mat_mul(F_of(dt), P)
            P = mat_add(mat_mul(FP, mat_T(F_of(dt))), Q_of(dt))
            S = P[0] + SIGMA_Z**2
            nu = b['z'] - x[0]
            nis = nu * nu / S
            K0 = P[0] / S
            K1 = P[2] / S
            x = (x[0] + K0 * nu, x[1] + K1 * nu)
            IKH = (1.0 - K0, 0.0, -K1, 1.0)
            IKP = mat_mul(IKH, P)
            IKPt = mat_mul(IKP, mat_T(IKH))
            KRK = (K0 * K0 * SIGMA_Z**2, K0 * K1 * SIGMA_Z**2,
                   K1 * K0 * SIGMA_Z**2, K1 * K1 * SIGMA_Z**2)
            P = mat_add(IKPt, KRK)
            nis_added.append(nis)
            history.append({'t0': b['t0_ms'], 'x': x, 'P': P, 'nis': nis})
        return x, P, last_t0, nis_added

    cur_x, cur_P = kf.x, kf.P
    last_t0 = None
    pending = []
    processed_ids = set()
    arrival_sorted = sorted(arrival, key=lambda e: (e['t1_ms'], e['seq'], 0 if e['stream'] == 'accel' else 1))
    for e in arrival_sorted:
        pending.append(e)
        max_t0 = max(b['t0_ms'] for b in pending)
        wm = max_t0 - dwater_ms
        if wm <= horizon_base:
            pass
        horizon_base = max(horizon_base, wm - lag_ms)
        ready = sorted([b for b in pending if b['t0_ms'] <= wm], key=lambda b: b['t0_ms'])
        if not ready:
            continue
        pending = [b for b in pending if b['t0_ms'] > wm]

        # split ready into in-order and out-of-sequence parts
        newest_processed = history[-1]['t0'] if history else None
        oosm = [b for b in ready if newest_processed is not None and b['t0_ms'] < newest_processed]
        inorder = [b for b in ready if b not in oosm] if oosm else ready
        dropped_now = [b for b in oosm if b['t0_ms'] <= horizon_base]
        replay_now = [b for b in oosm if b['t0_ms'] > horizon_base]
        late_drops += len(dropped_now)

        if replay_now:
            oldest = replay_now[0]['t0_ms']
            k = restore_before(oldest)
            if k is None:
                cur_x, cur_P = (0.0, 0.0), (SIGMA_W0**2, 0.0, 0.0, SIGMA_W0**2)
                last_t0 = None
                del history[:]
            else:
                cur_x, cur_P = history[k]['x'], history[k]['P']
                last_t0 = history[k]['t0']
                del history[k + 1:]
                kept_events = [b for b in kept_events if b['t0_ms'] <= last_t0 + 1e-9]
            replay_set = sorted(kept_events + replay_now + inorder, key=lambda b: b['t0_ms'])
            cur_x, cur_P, last_t0, _ = process_seq(cur_x, cur_P, last_t0, replay_set)
            kept_events = list(replay_set)
            replay_count += 1
        else:
            for b in inorder:
                dt = (b['t0_ms'] - last_t0) / 1000.0 if last_t0 is not None else BASE_DT_MS / 1000.0
                last_t0 = b['t0_ms']
                cur_x = mat_vec(F_of(dt), cur_x)
                FP = mat_mul(F_of(dt), cur_P)
                cur_P = mat_add(mat_mul(FP, mat_T(F_of(dt))), Q_of(dt))
                S = cur_P[0] + SIGMA_Z**2
                nu = b['z'] - cur_x[0]
                nis = nu * nu / S
                K0 = cur_P[0] / S
                K1 = cur_P[2] / S
                cur_x = (cur_x[0] + K0 * nu, cur_x[1] + K1 * nu)
                IKH = (1.0 - K0, 0.0, -K1, 1.0)
                IKP = mat_mul(IKH, cur_P)
                IKPt = mat_mul(IKP, mat_T(IKH))
                KRK = (K0 * K0 * SIGMA_Z**2, K0 * K1 * SIGMA_Z**2,
                       K1 * K0 * SIGMA_Z**2, K1 * K1 * SIGMA_Z**2)
                cur_P = mat_add(IKPt, KRK)
                history.append({'t0': b['t0_ms'], 'x': cur_x, 'P': cur_P, 'nis': nis})
                processed_ids.add((b['stream'], b['seq']))
            kept_events += inorder

        # prune horizon
        kept_events = [b for b in kept_events if b['t0_ms'] > horizon_base]

    # flush pending in T0 order
    for b in sorted(pending, key=lambda b: b['t0_ms']):
        dt = (b['t0_ms'] - last_t0) / 1000.0 if last_t0 is not None else BASE_DT_MS / 1000.0
        last_t0 = b['t0_ms']
        cur_x = mat_vec(F_of(dt), cur_x)
        FP = mat_mul(F_of(dt), cur_P)
        cur_P = mat_add(mat_mul(FP, mat_T(F_of(dt))), Q_of(dt))
        S = cur_P[0] + SIGMA_Z**2
        nu = b['z'] - cur_x[0]
        nis = nu * nu / S
        K0 = cur_P[0] / S
        K1 = cur_P[2] / S
        cur_x = (cur_x[0] + K0 * nu, cur_x[1] + K1 * nu)
        IKH = (1.0 - K0, 0.0, -K1, 1.0)
        IKP = mat_mul(IKH, cur_P)
        IKPt = mat_mul(IKP, mat_T(IKH))
        KRK = (K0 * K0 * SIGMA_Z**2, K0 * K1 * SIGMA_Z**2,
               K1 * K0 * SIGMA_Z**2, K1 * K1 * SIGMA_Z**2)
        cur_P = mat_add(IKPt, KRK)
        history.append({'t0': b['t0_ms'], 'x': cur_x, 'P': cur_P, 'nis': nis})
        processed_ids.add((b['stream'], b['seq']))

    kf.nis_list = [h['nis'] for h in history]
    for h in history:
        kf.step_log.append((h['t0'], h['x'], h['P'], h['nis'], 'A4'))
    late_drops = len(arrival_sorted) - len(processed_ids)
    return kf, late_drops, replay_count

# ---------------------------------------------------------------- metrics

def rmse_position(kf, truth_by_t0):
    errs = []
    for (t0, x, P, nis, kind) in kf.step_log:
        t_key = round(t0, 3)
        if t_key in truth_by_t0:
            errs.append((x[0] - truth_by_t0[t_key])**2)
    return math.sqrt(sum(errs) / len(errs))

def nis_stats(kf):
    if not kf.nis_list:
        return {'nis_mean': None, 'nis_exceedance_rate': None}
    m = sum(kf.nis_list) / len(kf.nis_list)
    exc = sum(1 for v in kf.nis_list if v > CHI2_975_NZ1) / len(kf.nis_list)
    return {'nis_mean': round(m, 4), 'nis_exceedance_rate': round(exc, 4)}

def cross_corr_lag(kf, truth_by_t0, max_lag=10):
    """Grid-step lag via cross-correlation of (estimated - true) residual with
    its own lagged self... simpler: lag between estimate error and -velocity.
    Pre-registered simpler metric: lag maximizing correlation between estimated
    trajectory and true trajectory."""
    est = []
    tru = []
    for (t0, x, P, nis, kind) in kf.step_log:
        t_key = round(t0, 3)
        if t_key in truth_by_t0:
            est.append(x[0])
            tru.append(truth_by_t0[t_key])
    n = len(tru)
    if n < 50:
        return None
    et = tru
    best, best_c = 0, -2
    tm = sum(tru) / n
    em = sum(est) / n
    denom = math.sqrt(sum((a - tm)**2 for a in tru) * sum((b - em)**2 for b in est))
    if denom == 0:
        return None
    for lag in range(0, max_lag + 1):
        num = 0.0
        cnt = 0
        for i in range(lag, n):
            num += (tru[i] - tm) * (est[i - lag] - em)
            cnt += 1
        c = num / (denom * (cnt / n))
        if c > best_c:
            best_c, best = c, lag
    return best

# ---------------------------------------------------------------- main

def main():
    out = {'meta': {
        'artifact': 'E03_LINEAR_REFERENCE_LAB_RESULTS',
        'expert': 'MISTRAL/VIBE',
        'order': 'R52_2_2 / E03',
        'claim_ceiling': 'C1_DESCRIPTIVE_ONLY',
        'oracle_source': 'docs/ORACLE_DEFINITIONS.json (pinned before first execution)',
        'sr_ukf': 'NOT_EXECUTED (no nonlinear model, no independent oracle in custody)',
        'python': sys.version.split()[0],
        'constants': {'seed': SEED, 'n_events': N_EVENTS, 'base_dt_ms': BASE_DT_MS,
                      'q': Q_DENS, 'sigma_z': SIGMA_Z}
    }}

    # ---- stream synthesis
    truth = gen_ground_truth(SEED + 1)
    truth_by_t0 = {round(t, 3): p for (t, p) in truth}

    accel, gyro, gap_outliers = gen_stream(SEED + 2, 'accel')[0], None, None
    gyro, gap_outliers = gen_stream(SEED + 3, 'gyro')

    # attach measurement values
    for e in accel:
        e['z'] = meas_value(e, truth)
    for e in gyro:
        e['z'] = meas_value(e, truth)

    # delay stats (descriptive, vs OPPO aggregates)
    def delay_stats(stream_events):
        d = [e['t1_ms'] - e['t0_ms'] for e in stream_events]
        d.sort()
        return {'median_ms': round(d[len(d) // 2], 3),
                'p95_ms': round(d[int(len(d) * 0.95)], 3),
                'max_ms': round(d[-1], 3)}
    out['stream_synthesis'] = {
        'accel_delay_stats': delay_stats(accel),
        'gyro_delay_stats': delay_stats(gyro),
        'accel_t0_span_ms': round(accel[-1]['t0_ms'] - accel[0]['t0_ms'], 3),
        'gyro_t0_span_ms': round(gyro[-1]['t0_ms'] - gyro[0]['t0_ms'], 3),
        'gyro_gap_outliers': gap_outliers,
        'n_gyro_gap_outliers': len(gap_outliers),
    }
    merged = merged_arrival(accel + gyro)
    out['stream_synthesis']['cross_stream_reversals_in_arrival'] = count_cross_stream_reversals(merged)
    out['stream_synthesis']['within_stream_reversals_in_arrival'] = count_within_stream_reversals(merged)
    out['stream_synthesis']['oppo_reference_aggregates'] = {
        'source': 'AXIOM R52_2_1 published aggregates (NOT byte-custody of raw data)',
        'accel_median_delay_ms': 106.954, 'accel_p95_delay_ms': 913.510,
        'accel_max_delay_ms': 1917796, 'gyro_gap_outliers': 9,
        'gyro_max_gap_ms': 419.369, 'cross_stream_t0_reversals': 157,
        'within_stream_reversals': 0,
        'fidelity_notes': [
            'OPPO max delay = 1,917,796 ms (~32 min) and largest cross-stream reversal 1,517,665 ms (~25 min) are consistent with deferred-processing/session-teardown records; a 32-min tail is irreconcilable with per-stream FIFO plus median 107 ms / p95 913 ms inside a 90 s lab stream, so the synthetic tail is capped at 1917.8 ms (working scale, 3 orders below OPPO max).',
            'The mega-tail mechanism (deferred T2 processing / session teardown) is kept as open competing hypothesis H-B; adjudication requires raw data (NOT_IN_CUSTODY).',
            'Per-stream FIFO enforced (OPPO: 0 within-stream reversals); cross-stream reversals arise from heavy-tail jitter (synthetic count vs OPPO 157 reported descriptively).',
            'Gyro delay law set equal to accel law: documented assumption (OPPO gyro delay aggregates not in expert custody); low OPPO cross-stream reversal count supports similar per-stream delay profiles.'
        ]
    }

    # watermark choice: p99 of accel delays (pre-registered in ORACLE_DEFINITIONS)
    d = sorted(e['t1_ms'] - e['t0_ms'] for e in accel)
    dw_main = d[int(len(d) * 0.99)]
    dw_small = d[len(d) // 2]
    out['watermarks_ms'] = {'dw_main_p99': round(dw_main, 3), 'dw_small_p50': round(dw_small, 3)}

    # ---- scenario: main (both streams, merged arrival)
    results = {}

    a1 = run_arrival_order(accel + gyro, merged)
    results['A1_arrival_order'] = {'rmse_position': round(rmse_position(a1, truth_by_t0), 5),
                                   **nis_stats(a1),
                                   'lag_grid_steps': cross_corr_lag(a1, truth_by_t0)}
    a2 = run_event_time_reference(accel + gyro)
    results['A2_event_time_reference'] = {'rmse_position': round(rmse_position(a2, truth_by_t0), 5),
                                          **nis_stats(a2),
                                          'lag_grid_steps': cross_corr_lag(a2, truth_by_t0)}
    a3, a3_late = run_bounded_reorder(accel + gyro, merged, dw_main)
    results['A3_bounded_reorder'] = {'rmse_position': round(rmse_position(a3, truth_by_t0), 5),
                                     **nis_stats(a3), 'late_drops': a3_late,
                                     'lag_grid_steps': cross_corr_lag(a3, truth_by_t0)}
    a4, a4_late, a4_replays = run_fixed_lag_replay(accel + gyro, merged, dw_main, lag_ms=300.0)
    results['A4_fixed_lag_replay'] = {'rmse_position': round(rmse_position(a4, truth_by_t0), 5),
                                      **nis_stats(a4), 'late_drops': a4_late,
                                      'replays': a4_replays,
                                      'lag_grid_steps': cross_corr_lag(a4, truth_by_t0)}
    out['main_scenario'] = results

    # ---- missing scenario (A2, 10% dropped accel events by fixed pattern)
    skip = set(range(1, N_EVENTS, 10))
    a2m = run_event_time_reference(accel + gyro, skip_missing=skip)
    out['missing_scenario'] = {
        'A2_missing_10pct': {'rmse_position': round(rmse_position(a2m, truth_by_t0), 5),
                             **nis_stats(a2m)}}

    # ---- duplicate scenario (5% duplicated accel events, same t0/seq)
    dup_events = []
    for i, e in enumerate(accel):
        dup_events.append(e)
        if i % 20 == 0:
            dup_events.append(dict(e))  # exact duplicate (same T0, same seq)
    merged_dup = merged_arrival(dup_events + gyro)
    # dedup by (stream, seq)
    seen = set()
    deduped = []
    for e in merged_dup:
        key = (e['stream'], e['seq'])
        if key in seen:
            continue
        seen.add(key)
        deduped.append(e)
    a2d_raw = run_arrival_order(dup_events + gyro, merged_dup)
    a2d_dedup = run_event_time_reference(deduped)
    out['duplicate_scenario'] = {
        'n_events_raw': len(dup_events) + len(gyro),
        'n_events_deduped': len(deduped),
        'A2_duplicates_no_dedup': nis_stats(a2d_raw),
        'A2_duplicates_deduped': nis_stats(a2d_dedup),
        'A2_clean_reference': nis_stats(a2),
        'max_abs_state_delta_dedup_vs_clean': round(max(abs(a2d_dedup.x[0] - a2.x[0]),
                                                        abs(a2d_dedup.x[1] - a2.x[1])), 12)}

    # ---- gap scenario: Q(dt) vs Q_const on gyro-only stream (A3 semantics simplified to A2 order)
    g2 = run_event_time_reference(accel + gyro, q_time_dep=True)
    g2c = run_event_time_reference(accel + gyro, q_time_dep=False)
    def max_nis_in_gap_window(kf, gaps, window_ms=500.0):
        vals = []
        for g in gaps:
            lo, hi = g['t0_ms'] - window_ms, g['t0_ms'] + window_ms
            vals += [s[3] for s in kf.step_log if lo <= s[0] <= hi]
        return round(max(vals), 4) if vals else None
    out['gap_scenario'] = {
        'max_nis_in_gap_window_Qdt': max_nis_in_gap_window(g2, gap_outliers),
        'max_nis_in_gap_window_Qconst': max_nis_in_gap_window(g2c, gap_outliers),
        'rmse_Qdt': round(rmse_position(g2, truth_by_t0), 5),
        'rmse_Qconst': round(rmse_position(g2c, truth_by_t0), 5)}

    # ---- adversarial: too-small watermark (A3 with dw = p50)
    a3s, a3s_late = run_bounded_reorder(accel + gyro, merged, dw_small)
    div = False
    for (t0, x, P, nis, kind) in a3s.step_log:
        t_key = round(t0, 3)
        if t_key in truth_by_t0 and abs(x[0] - truth_by_t0[t_key]) > 10.0 * SIGMA_W0:
            div = True
            break
    out['small_watermark_scenario'] = {
        'A3_dw_p50': {'rmse_position': round(rmse_position(a3s, truth_by_t0), 5),
                      **nis_stats(a3s), 'late_drops': a3s_late,
                      'divergence_flag_10x_sigma0': div}}

    # ---- oracle evaluation (frozen definitions)
    def chk(name, ok, evidence):
        return {'oracle': name, 'verdict': 'PASS' if ok else 'FAIL', 'evidence': evidence}

    o = {}
    r = out['main_scenario']
    P1 = r['A2_event_time_reference']
    o['P1'] = chk('P1_event_time_reference_consistency',
                  0.85 <= P1['nis_mean'] <= 1.25 and P1['nis_exceedance_rate'] <= 0.10,
                  {'nis_mean': P1['nis_mean'], 'nis_exceedance_rate': P1['nis_exceedance_rate']})
    o['P2'] = chk('P2_reference_not_worse_than_baseline',
                  r['A2_event_time_reference']['rmse_position'] <= 1.05 * r['A1_arrival_order']['rmse_position'],
                  {'rmse_A2': r['A2_event_time_reference']['rmse_position'],
                   'rmse_A1': r['A1_arrival_order']['rmse_position']})
    gain = r['A1_arrival_order']['rmse_position'] - r['A2_event_time_reference']['rmse_position']
    recov = ((r['A1_arrival_order']['rmse_position'] - r['A3_bounded_reorder']['rmse_position']) / gain) if gain > 0 else None
    o['P3'] = chk('P3_bounded_reorder_regains_majority',
                  recov is not None and recov >= 0.7,
                  {'rmse_recovery_ratio': round(recov, 4) if recov is not None else None})
    o['P4'] = chk('P4_fixed_lag_not_worse_than_bounded_reorder',
                  r['A4_fixed_lag_replay']['rmse_position'] <= 1.05 * r['A3_bounded_reorder']['rmse_position'],
                  {'rmse_A4': r['A4_fixed_lag_replay']['rmse_position'],
                   'rmse_A3': r['A3_bounded_reorder']['rmse_position']})
    rmm = out['missing_scenario']['A2_missing_10pct']['rmse_position']
    o['P5'] = chk('P5_missing_measurement_robustness',
                  rmm <= 1.15 * r['A2_event_time_reference']['rmse_position'],
                  {'rmse_A2_missing': rmm, 'rmse_A2_full': r['A2_event_time_reference']['rmse_position'],
                   'ratio': round(rmm / r['A2_event_time_reference']['rmse_position'], 4)})
    o['P6'] = chk('P6_duplicate_suppression_exactness',
                  out['duplicate_scenario']['max_abs_state_delta_dedup_vs_clean'] <= 1e-9,
                  {'delta': out['duplicate_scenario']['max_abs_state_delta_dedup_vs_clean']})
    o['A1'] = chk('A1_reversal_inflation_on_baseline',
                  r['A1_arrival_order']['nis_mean'] / max(r['A2_event_time_reference']['nis_mean'], 1e-9) >= 1.5,
                  {'nis_mean_A1': r['A1_arrival_order']['nis_mean'],
                   'nis_mean_A2': r['A2_event_time_reference']['nis_mean'],
                   'ratio': round(r['A1_arrival_order']['nis_mean'] / max(r['A2_event_time_reference']['nis_mean'], 1e-9), 4)})
    sw = out['small_watermark_scenario']['A3_dw_p50']
    o['A2'] = chk('A2_too_small_watermark_no_divergence',
                  sw['divergence_flag_10x_sigma0'] is False and sw['late_drops'] > 0,
                  {'divergence_flag': sw['divergence_flag_10x_sigma0'], 'late_drops': sw['late_drops']})
    gs = out['gap_scenario']
    o['A3'] = chk('A3_gap_handling_time_dependent_q',
                  gs['max_nis_in_gap_window_Qdt'] < gs['max_nis_in_gap_window_Qconst'],
                  {'max_nis_Qdt': gs['max_nis_in_gap_window_Qdt'],
                   'max_nis_Qconst': gs['max_nis_in_gap_window_Qconst']})
    ds = out['duplicate_scenario']
    base_mean = ds['A2_clean_reference']['nis_mean']
    undup_ratio = ds['A2_duplicates_no_dedup']['nis_mean'] / base_mean
    duped_ratio = ds['A2_duplicates_deduped']['nis_mean'] / base_mean
    o['A4'] = chk('A4_duplicate_attack_detected',
                  undup_ratio >= 1.20 and duped_ratio <= 1.05,
                  {'unduped_ratio': round(undup_ratio, 4), 'duped_restored_ratio': round(duped_ratio, 4)})
    o['A5'] = chk('A5_arrival_axis_confusion',
                  (r['A1_arrival_order']['lag_grid_steps'] or 0) >= 1
                  and (r['A2_event_time_reference']['lag_grid_steps'] or 99) <= 1,
                  {'lag_A1': r['A1_arrival_order']['lag_grid_steps'],
                   'lag_A2': r['A2_event_time_reference']['lag_grid_steps']})
    # ---- supplemental descriptive metrics (do NOT alter oracle verdicts)
    def axis_error_ms(arrival_list, order_key):
        evs = sorted(arrival_list, key=order_key)
        errs = [abs(e['t1_ms'] - e['t0_ms']) for e in evs]
        return round(sorted(errs)[len(errs) // 2], 3)
    out['supplemental'] = {
        'A1_effective_timeaxis_error_median_ms': axis_error_ms(merged, lambda e: (e['t1_ms'],)),
        'A2_effective_timeaxis_error_median_ms': 0.0,
        'note_A5': 'Pre-registered A5 cross-correlation-lag metric returned 0 for A1 and A2: the A1 position estimate is measurement-dominated (position track follows z), so axis confusion manifests as NIS inflation (A1 oracle PASS) rather than positional lag. A5 documented as FAIL (refuted metric hypothesis), not silently reinterpreted.',
        'note_P4': 'A4 reproduces A2 exactly (rmse 0.05082 = 0.05082): exact in-window replay reconstruction. Pre-registered ordering A4 <= A3*1.05 is refuted in this single realization; A3 (0.04702) drops 85 late events whose measurement-noise realizations happen to favour RMSE here. Follow-up proposal: multi-seed Monte Carlo (see IMPLEMENTATION_RECOMMENDATIONS_CURSOR.md).'
    }

    out['oracle_verdicts'] = o
    out['verdict_summary'] = {
        'pass': sum(1 for v in o.values() if v['verdict'] == 'PASS'),
        'fail': sum(1 for v in o.values() if v['verdict'] == 'FAIL'),
        'total': len(o)}

    return out

if __name__ == '__main__':
    res = main()
    dest = Path(__file__).resolve().parent.parent / 'docs' / 'LAB_RESULTS_E03.json'
    dest.write_text(json.dumps(res, indent=2), encoding='utf-8')
    print('written:', dest)
    print('verdicts:', json.dumps(res['verdict_summary']))
    for k, v in res['oracle_verdicts'].items():
        print(k, v['verdict'], json.dumps(v['evidence'])[:160])
