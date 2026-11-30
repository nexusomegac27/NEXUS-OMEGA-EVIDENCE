# R47-04_CALIBRATION_IDENTIFIABILITY_WITNESS (GLM-R1, 2026-11-30, C1_DESCRIPTIVE_ONLY)

Model: y = A·f + b + ε (accelerometer), y_g = G·ω + b_g + ε_g (gyro); explicit conventions: f = specific force in device frame, A maps to reference frame, signs per AXIOM X-0007. All witnesses executed in 14_MET_WITNESSES_RUNNER.js (runner 84564ced…43521), results in 15_RESULTS.json.

## Executed witnesses
- MET02: X=[f^T,1] rank 1 (one static orientation) vs rank 4 (six ±basis vectors) per output; 12 unknowns across 3 outputs. Algebraic full rank ≠ metrological sufficiency.
- MET03: conditioning κ 1.73205 (orthogonal-ish six-pose design) → 210.522 (1° near-collinear poses). Unit rescale of force inputs (×1000) leaves rank 4 but raises κ to 577.35 while the intercept column stays unscaled — mixed units degrade design; report unit conventions explicitly.
- MET04: orthogonal left gauge O (90° about z) leaves gravity-norm predictions exactly invariant (max difference 0, matrix changed = true) — matches AXIOM norm_gauge; unknown local g gives exact (A,cg) scale ambiguity: (A, 9.81) and (A/1.0101, 9.81·1.0101) produce identical predictions. Norm-only calibration cannot identify orientation; no claim of exact local g from phone norms.
- MET05: static-only data identifies gyro bias (est 0.030009 vs 0.03 within noise) but dynamic gain/misalignment is unobservable (G and 2G fit static residuals identically). Static gyro zero is NOT a calibrated dynamic scale.
- MET06: known-angle dynamic reference with ramp rate profile: 50 ms time offset shifts the integrated angle by exactly ω·0.1·δt = 0.005 rad-scale equivalent; 0.01 rad angle error propagates 1:1. Time sync and angle reference uncertainty enter the budget directly (traceable uncertainty required in Stage 2 design, see 07).
- MET07: common-mode (shared) error produces rank-1 covariance with the dominant eigenvector aligned across outputs; the naive independent-diagonal model hides this (rank 3). Multi-device agreement is not absolute truth under shared error.
- MET16: including validation poses in the fit deflates held-out residuals (0.00423584 vs clean 0.00438589) — leakage detector; reference error/bias shifts calibration parameters (β shift 4.2e-4 here).

## Comparisons (design table, no execution)
axis-aligned diagonal vs full affine vs norm-ellipsoid vs parameter-constrained triangular vs independent reference rotations — algebraic content captured by MET02–MET04; the norm-ellipsoid form constrains SPD ellipsoid but cannot break the O·C gauge or the g-scale ambiguity; only an independent reference rotation set (or calibrated turntable/reference gyro) adds the missing information.

## Verdict
Rank conditions (H-M1) and gauge/scale non-identifiability (H-M2) confirmed descriptively. Calibration parameters remain ALGEBRAIC_ONLY; no physical calibration performed (DESIGN_ONLY); Stage 1/2 designs with traceable uncertainty are specified in 07_F4B_F4C_REFERENCE_EXPERIMENT_DESIGN.md.
