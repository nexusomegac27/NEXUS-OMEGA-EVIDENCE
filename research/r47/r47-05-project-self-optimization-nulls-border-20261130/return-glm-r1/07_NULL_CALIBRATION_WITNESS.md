# R47-05 GLM-R1 · 07_NULL_CALIBRATION_WITNESS — 2026-11-30

C1_DESCRIPTIVE_ONLY · DESIGN_OR_SYNTHETIC_ONLY. NULLS/calibration lane of the GLM-R1 lane for R47-05, executed as preregistered (02_PREREGISTRATION.md, frozen). No physical Q/R/NIS/NEES, no calibration hardware, no new physical acquisition. All witnesses executed by 16_R47_05_WITNESSES_RUNNER.js (sha256 4e5aee7f221bda92d16d497e53b31af39e3c226abd9e7bdfc1b467022da5d575) with the seeds and tolerances frozen there; full numeric details in 15_RESULTS.json.

## NULL05-01 — T0005 source-mechanism replica (seed 47051, 4000 reps)

Independent reproduction of the T0005 defect mechanism (X-0004) with our own LCG+Box-Muller generator (NOT numpy default_rng), n1=n2=5, u_r=0.2, u_b=1:

| Variant | Formula | Coverage | Preregistered target |
|---------|---------|----------|----------------------|
| naive (no bias) | sigma/sqrt(n) | 0.0915 | 0.102 +/- 0.015 |
| original | 0.5*sqrt(v + 2*u_b^2) | 0.8305 | 0.83825 +/- 0.02 |
| corrected | 0.5*sqrt(v + 4*u_b^2) | 0.9505 | 0.94975 +/- 0.02 |
| known variance | exact | 0.95025 | reference |

All tolerances met; strict ordering naive < original < corrected < 0.97 holds. Mechanism: the original formula omits the marginal common-bias variance contributions (2 covariance terms of the coefficient-4 form). The correction is ACCEPT_SCOPED for simulation (following R47-04-A-0001 X-0004); no physical uncertainty estimate.

## NULL05-02 — Covariance identity grid

Var(w^T y) = w^T Sigma w, analytic vs Monte-Carlo (relative deviation, tolerance 0.02 per cell):

| Cell | Analytic | MC | rel dev |
|------|----------|----|---------|
| shared lambda=1 | 1.00000 | 0.99419 | 0.0058 |
| partial lambda=0.5 | 0.25300 | 0.25437 | 0.0054 |
| independent lambda=0 | 0.00400 | 0.00406 | 0.0149 |
| anticorrelated lambda=-0.5 | 0.25300 | 0.25454 | 0.0061 |
| unequal weights lambda=0.5 | 0.25348 | 0.25306 | 0.0017 |
| unequal n lambda=0.5 | 0.25271 | 0.25080 | 0.0075 |

Key demonstration: the shared-bias cell variance stays bounded away from 0 — a common error is NOT averaged away by averaging measurements. Differential cancellation and absolute-bias non-identifiability are covered by the shared/anticorrelated cells.

## NULL05-03 — Rank / gauge / gyro identifiability null (exact)

- Single pose [[0.3,0.4,0.5,1]]: rank 1 — orientation non-identifiable, exact integer-representable construction.
- Six +/-basis-vector poses: rank 4 per axis (known ideal pose class).
- Orthogonal left-gauge transform: predicted norms exactly invariant (max abs diff 0) — a norm-only observable cannot distinguish rotation gauge.
- Static-rate gyro: gain and bias exactly non-identifiable from a single constant true rate (exact family equality).

Consequence: design, not data volume, decides identifiability.

## NULL05-04 — Stationary vs drift nulls, correlation-aware coverage

- Fixtures IID / AR(1) / OU + drift + heteroskedasticity.
- Naive iid CI coverage under AR(1) rho=0.9: 0.3615 (collapse, preregistered ceiling 0.60).
- Exact finite-variance CI: 0.9485 (within +/-0.02 of nominal 0.95); finite variance 0.0905.
- Drift fixture: stat 6.8308 vs iid 0.0366 — flagged descriptively only; nonstationarity is not automatically drift; no causal attribution (R47-OBS-0001 stays NOT_ESTABLISHED).

## NULL05-05 — Irregular missingness + typed spectral refusal

- 494-slot conditional grid, MCAR deletion processed as conditioning on observed grid slots (NOT hardware loss); chronological order enforced.
- Typed refusal: tau=50 with T=100 yields only 2 non-overlapping clusters (< 3) -> UNSUPPORTED_TAU. No universal tau law; typed refusal over silent extrapolation.

## NULL05-06 — Design comparison under same reference budget

| Design | Conditioning (Jacobi on Gram) | Rank | Holdout error |
|--------|-------------------------------|------|---------------|
| fixed 6 poses | 13.8233 | 4/4 | 0.009010 |
| optimized selection | 3.1489 | 4/4 | 0.004032 |

Both designs draw 6 poses from the same 16-candidate pool (same reference budget); the optimized design is strictly better conditioned and its synthetic holdout error is lower by ~55%. DESIGN_OR_SYNTHETIC_ONLY — no physical credit, no new physical activity.

## Skills for NEXUS (offline only)

Common-bias correction (NS-001), finite ESS/covariance (NS-002), rank/gauge preflight (NS-003), typed spectral refusal (NS-004), missingness-as-conditioning (NS-005), design optimization (NS-006) — carried to R47-06 fusion as explicitly labeled model-dependent prerequisites with no physical parameter transfer.

## Standing refusals

No NIS/NEES computation (physical), no Allan universal-tau claims, no causal drift attribution, no substitution of the AXIOM source program for the replica (independent synthetic model instead, as preregistered).
