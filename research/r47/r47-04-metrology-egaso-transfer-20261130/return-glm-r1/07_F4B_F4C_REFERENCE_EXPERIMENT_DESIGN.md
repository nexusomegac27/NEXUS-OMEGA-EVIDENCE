# R47-04_F4B_F4C_REFERENCE_EXPERIMENT_DESIGN (GLM-R1, 2026-11-30, DESIGN_ONLY — execution NOT_AUTHORIZED)

Status: F4b/F4c/F5 remain NOT_AUTHORIZED. This file is a falsifiable design only; no hardware, no capture, no ADB, no APK, no phone interaction.

## Stage 0 — repair evidence capture (precondition)
STOP/clock/sequence/drop/build+units audit of the capture pipeline; 38734 historical events, 3 truncated sessions, 110 prolonged gyro intervals (494 model-dependent grid holes, not loss count) and timing/build gaps must be explained by the pipeline before any new capture is interpreted. Exit criterion: documented pipeline accounting, no unexplained gap class.

## Stage 1 — static multi-position calibration
- Multiple independent known poses: ≥6 non-coplanar orientations spread to bound conditioning (MET03: keep poses away from near-collinear sets; target κ(X) < 10 by Jacobi-SVD check); repeats randomized/balanced in order.
- Independent validation poses held out (MET16 leakage check mandatory: reported clean vs leaked residuals).
- Independent gravity estimate with stated uncertainty; g treated as unknown scale (MET04 ambiguity) unless a traceable local g is supplied.
- Temperature/vibration monitoring recorded; reference uncertainty budget per pose (Type A/B methods distinguished).
- Sample sizing: repetitions chosen so the half-width of the 95% CI on each calibration parameter is below a pre-declared fraction (e.g. 10%) of the parameter effect, computed from a pilot run or analytic propagation (MET12/MET13 rules); NO arbitrary 120 s guarantee.

## Stage 2 — dynamic gyro reference
- Calibrated turntable or reference gyro, or known angle + time with traceable uncertainty (MET06 sensitivity: time offset δt biases scale by the ramp profile — sync requirement derived from the pre-declared tolerance).
- Direction reversal, multi-axis excitation; mounting documented; train/locked-validation split; NO human inference in the reference value.
- Acceptance: residual independence on held-out dynamic segments; scale factor uncertainty from the reference chain, not from fit residuals.

## Cross-cutting falsifiable acceptance criteria
1. Rank check: rank(X) = 4 per output AND κ below pre-declared bound, else FAIL.
2. Gauge/scale: report parameters only together with the gauge convention and either fixed g or its uncertainty — otherwise the result is reported as unidentifiable (positive abstention).
3. Coverage: any reported CI must pass a simulation coverage check (MET11/MET12 class) within the binomial 95% band, else FAIL.
4. Leakage: clean-vs-leaked residual gap reported; leaked fits rejected.
5. All computations follow 06_CORRELATED_UNCERTAINTY_SPECTRAL_CONTRACT.md (finite-window, gap-aware, typed refusals).
