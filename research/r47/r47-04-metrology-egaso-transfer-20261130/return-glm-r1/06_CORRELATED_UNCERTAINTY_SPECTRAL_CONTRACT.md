# R47-04_CORRELATED_UNCERTAINTY_AND_SPECTRAL_CONTRACT (GLM-R1, 2026-11-30, C1_DESCRIPTIVE_ONLY)

This contract binds how uncertainty is computed when samples are correlated, in finite windows, on irregular times, and which quantities are refused.

## Finite-window correlated uncertainty (Section C)
- Exact finite stationary AR(1): Var(X̄) = (γ0/n)·(1 + 2·Σ_{k=1}^{n-1}(1−k/n)·ρ^k); ESS = n/f. Reproduced AXIOM anchors ≤7.1e-14 (MET08): n50/ρ.99 finite ESS 1.1741939618948 vs asymptotic 0.2512562814070354; n1000/ρ.9 53.1349628055261 vs 52.63157894736841; n50/ρ−.5 146.103896103896 vs 150. ESS is an estimator-specific variance equivalent, not a count of independent observations.
- General case: Var(wᵀy) = wᵀΣw; OU Σ_ij = v·exp(−λ|t_i−t_j|) only under model assumptions; with actual sample times the weighted-mean variance was 0.2124737925 vs iid 0.02 (ratio 10.62, MET09) — estimand is the sample mean, not the time-average; state which.
- Uncertainty of estimated parameters and of reference errors propagate into every derived quantity; nonstationarity/heteroskedasticity must be tested (block/segment statistics), HAC bandwidth and block-bootstrap assumptions disclosed, gap policies stated; no iid CI on autocorrelated samples (MET11: naive 0.3505 vs finite-formula 0.949 coverage on AR(1) ρ=.9, n=1000, 2000 reps).
- AXIOM R47-03 block-centered residuals and between-SS fractions are treated as exploratory transformations; competing explanations remain open (X-0005); no physical drift attribution; the R47-03 nested-window z ≈ −73 is NOT a calibrated hypothesis test (overlap, fitted φ).
- T0005 combined adjusted coverage .83825 is NOT restored nominal .95: shared covariance implementation incomplete or estimand mismatch (single device .9515, naive .102). Correct analytic oracle for a device mean under shared bias: u = sqrt(u_b² + u_e²/n) (MET12: naive coverage 0.1745, oracle 0.94875). Separate full-shared / independent / partial-correlation / reference-uncertainty cases in any future estimation.
- GUM: first-order Jacobian J Σ Jᵀ adequate only for near-linear maps; joint Monte Carlo over all inputs is the reference for nonlinear propagation (MET13); no uniform fixed k=2 guarantee.

## Spectral / stability (Section D)
- PSD/Allan estimators are compared only on contiguous uniformly sampled segments; actual timestamps, gap policy, aliasing, leakage, detrend, window choice and noise type must be disclosed; overlap does not create independence — equivalent degrees of freedom corrected (MET14: EDF = clusters − 1 reported per τ).
- τ/frequency support is estimator-specific: MET14 refuses τ=50 s on a 100 s record (2 clusters < 3) with typed code UNSUPPORTED_TAU; there is no universal τ ≤ T/10 law.
- No imputed L0 data. If an irregular-time estimator is used, its assumptions must be proven with synthetic recovery tests and the result labelled derived.

## Standing refusals
PHYSICAL_Q_R=NOT_ESTABLISHED; NIS/NEES=NOT_COMPUTED; no causal attribution for R47-OBS-0001; no physical calibration parameters; all synthetic quantities labelled synthetic.
