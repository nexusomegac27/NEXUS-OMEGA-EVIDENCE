# R47-03 GLM R1 — Irregular-Model Comparison (IID vs OU vs AR(1), dt-aware)

Round: R47-03 · Lane: GLM R1 · 2026-11-29 · Claim ceiling: C1_DESCRIPTIVE_ONLY

## 1. Scope and estimands

Three model families for irregularly sampled IMU streams are compared **as classification, not confirmation**:

1. **IID** (per-sample independent, constant marginal): baseline.
2. **OU** (Ornstein-Uhlenbeck, continuous-time AR(1)): transition exactly dt-aware, φ(dt) = exp(−λ·dt), conditional variance v(dt) = v∞·(1 − φ²), computed with expm1 for stability (witness N-07: limits at dt→1e-6 and dt→1e3 hold; var ≥ 0 always).
3. **AR(1) discrete-time** (fixed-dt assumption): included only to expose the failure mode when dt is not constant (witness N-04).

Selection rule (prereg, N-14): chronological one-step predictive score on a time-ordered split; no random splits (leakage detector N-08 rejects shuffled splits); no forced complexity.

## 2. AXIOM retrospective replay (03_AX_NOISE_REPLAY_SUMMARY.json, BYTE_VERIFIED member; expert classification)

Chronological 15s-fit / 15s-score NLL deltas (IID minus OU; positive = OU wins):

| Stream | S01 | S02 | S03 |
|---|---|---|---|
| ACC-Z | +0.015531 | +2.112254 | **−0.712127** |
| GYRO-Z | +0.000189 | −0.000114 | +0.000268 |

Delta arithmetic recomputed exactly (witness C-1, ≤1e-9). Verdict (C-4): **OU does not win uniformly**; on S03 ACC the simpler IID model wins descriptively. GYRO deltas are practically zero. No model family is established for the device.

## 3. Window sensitivity (separate estimand)

- S01 ACC-Z lag-1: 0.89216459 (full) vs 0.29073898 (equal first-30s): **material** (witness C-3).
- S02: 0.86404270 vs 0.87133761; S03: 0.14575183 vs 0.15350299: not material.
- 5s blocks show strong variation (e.g., S01 ACC block lag-1 0.616 → 0.124). Equal-window constructions (all sessions exactly 3006 ACC events in first 30s, C-2) are **retrospective constructions, not new independent samples**.
- Truncation, internal gaps, and effective rate are treated as **separate estimands**; the 80×dt GYRO gap pattern (~0.7985 s, 3× in S01, 1× in S02, from R47-01) remains a HYPOTHESIS-class batching signature, not established.

## 4. Uncertainty structure (what any model comparison must respect)

- Naive iid SEs under AR(1): empirical/naive SE ratio 3.34 (ρ=0.9, n=1000, seed 47011; N-12); CI coverage 0.9425 (iid) vs 0.34 (AR(1) with naive SE; N-06). **Correlation-aware SEs mandatory.**
- Same mean ≠ same dependence: two series with identical mean/variance have lag-1 +1 vs −0.99 and ESS ≈ 0 vs ≈ 990 (N-5/N-05).
- Selective missingness biases block statistics (N-10); MCAR vs selective must be typed, count conservation observed+removed=produced is exact.
- Block variance ratio 3.76 in the nonstationarity fixture (N-11): typed NONSTATIONARY_SUSPECTED, no stationarity certification from block estimates alone.
- Gap-aware spectral/Allan analysis must refuse unsupported tau windows (N-13: tau=10s refused for 30s duration / 8s max contiguous).
- Drift not identifiable from a single short series (N-09).

## 5. Limits

- No Q/R estimation, no NIS/NEES, no physical calibration (see 06 handoff to R47-04).
- AXIOM replay is a single retrospective pass on 3 short sessions (87.0/32.8/76.0 s); no repetition-based uncertainty.
- Expert did not execute 06_R47_NOISE_REPLAY.py (D-03); all replay numbers are classifications of the BYTE_VERIFIED member, not independent recomputation from raw data.
