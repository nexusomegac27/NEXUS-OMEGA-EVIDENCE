# R47-03 GLM R1 — Noise Falsification & Metrology Handoff (N01–N16 dispositions → R47-04)

Round: R47-03 · Lane: GLM R1 · 2026-11-29 · Claim ceiling: C1_DESCRIPTIVE_ONLY

## Part A — N01–N16 dispositions (all executed as witnesses, 44/44 PASS)

| ID | Design | Disposition | Result |
|---|---|---|---|
| N-01 | Byte-identity vs semantic equality; false-accept mutant (sorted-keys canonical issued as byte identity) | EXECUTED | SEMANTIC_EQUAL_NOT_BYTE_IDENTITY; mutant detected (R47-02-X-0001 rule) |
| N-02 | ddof identity for small n | EXECUTED | ratio 1.25 = n/(n−1) exact; second-moment identity holds only for ddof=1 |
| N-03 | Regime-change window sensitivity fixture | EXECUTED | lag-1 full 0.628 vs first-30s 0.782 → WINDOW_CHOICE_CHANGES_STATISTIC |
| N-04 | Gap-excluded lag estimator under 30% seeded deletions | EXECUTED | gap-excluded 0.7926 vs naive 0.7503 (truth 0.8); threshold 1.5×median required |
| N-05 | Same mean/variance, different dependence | EXECUTED | lag-1 +1 vs −0.99; ESS 0 vs 990 |
| N-06 | iid vs AR(1) CI coverage (400 reps) | EXECUTED | coverage 0.9425 vs 0.34 |
| N-07 | OU transition stability across dt (1e-6..1e3) | EXECUTED | expm1-stable, limits hold, var ≥ 0 |
| N-08 | Chronology / leakage detector | EXECUTED | chronological split PASS; shuffled split LEAKAGE_REJECT |
| N-09 | Drift non-identifiability (single short series) | EXECUTED | apparent t = 0.79 → NOT_IDENTIFIABLE |
| N-10 | MCAR vs selective missingness + exact conservation | EXECUTED | mean shift 0.018 vs 0.330; conservation exact |
| N-11 | Nonstationarity block ratio | EXECUTED | ratio 3.76 → NONSTATIONARY_SUSPECTED (typed) |
| N-12 | Correlation-aware SE MC (ρ=0.9, n=1000, 2000 reps, seed 47011) | EXECUTED | ratio 3.34; R47-01 W-E3 replication consistent |
| N-13 | Gap-aware Allan/PSD support refusal | EXECUTED | tau=10s → typed REFUSE_UNSUPPORTED |
| N-14 | Model selection by chronological one-step score | EXECUTED | AR-truth → OU; IID-truth → IID; no forced complexity |
| N-15 | M04 conservation oracle (3 documented cases) | EXECUTED | all broken (loss+dup); duplicate-test True = FALSE_ACCEPT |
| N-16 | Independent acceptance evaluator + mutant + typed null + rollback hash | EXECUTED | all four sub-checks PASS |

## Part B — Open noise questions (HYPOTHESIS/DESIGN class, falsifiable)

- H-A: the ~0.7985 s GYRO gap pattern (≈80×dt_median) is batching/pipeline-stall, not sensor dropout. Discriminator: gap phase alignment vs event-rate duty cycle; falsifier: gaps uniformly distributed in phase.
- H-B: S01 window sensitivity stems from a low-frequency regime in the first window. Discriminator: block-lag profile over time; falsifier: sensitivity persists after regime removal.
- H-C: equal first-30s event counts (3006) reflect scheduler quantum, not physics. Falsifier: count regularity persists across rate changes.

## Part C — R47-04 METROLOGY design requirements (recommendation, no competing order)

1. **Multi-orientation, longer stationary sessions** (≥ several minutes per orientation) so Allan/PSD tau support exists (N-13 rule becomes satisfiable for tau ≥ 10 s).
2. **Independent references** for drift/offset (temperature log, known-orientation rests) — N-09 identifiability requires them.
3. **Correlation-aware uncertainty** for every reported constant: ESS-corrected SEs (N-12/N-06), no iid CI on autocorrelated streams.
4. **Gap policy declared per statistic** (N-04): estimator, dt-threshold, and time-bin membership fixed in prereg before computation.
5. **No hardware execution by experts**; raw replay only per separate existing authorization (RAW_REPLAY=NOT_RUN stays).
6. Acceptance criteria for R47-04 returns: prereg frozen before computation; NIS/NEES computable only with stated Q/R source; every constant reported with window, gaps, ESS, and CI; conservation rules exact; claim ceiling C1.
