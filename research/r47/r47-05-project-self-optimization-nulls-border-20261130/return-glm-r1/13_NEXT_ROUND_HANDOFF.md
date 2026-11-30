# R47-05 GLM-R1 · 13_NEXT_ROUND_HANDOFF — 2026-11-30

Status: R47-05 return complete, awaiting AXIOM_ADJUDICATION_ONLY. This handoff is a RECOMMENDATION ONLY for R47-06; it dispatches nothing, unlocks nothing, and creates no competing order.

## Recommendation for R47-06 — FUSION (operator's plan R47-00..R47-10 preserved)

1. Fusion scope: bring the R47-04 metrology products (T0005 corrected formula, finite ESS/covariance, rank/gauge/gyro nulls, typed spectral refusal, design optimization) together with the R47-05 project-learning products (counted instrumentation, stale-revision store, namespace-local memory, duplicate-evidence dedup, nonvacuous-PASS detection, typed AB pipeline) into one versioned, adjudicated candidate set — via adjudicated versioned candidates only, no auto-adoption.
2. Carry model-dependent prerequisites explicitly labeled: finite AR(1)/OU covariance and ESS assume stationarity; design optimization is DESIGN_OR_SYNTHETIC_ONLY; no physical parameter transfer to any physical lane.
3. Open items to resolve in fusion:
   - T0005 estimand mismatch: replica uses our own generator; the AXIOM source program (sha 5b0c8c2a…, from PV archive 74481 B 7a666091…) remains the only source-exact instance. If AXIOM authorizes, bind fusion tests to the source-exact witness (06_AXIOM_SO_NULLS_WITNESS.py, sha b38d6560…9b0c8) rather than replicas.
   - V4/M04 original bytes remain required (SOURCE_GAP preserved since R47-03/04); Labyrinth replay classes are bound via adjudication SHAs only.
   - Independent custodian for holdouts (R47-05-G-0002): fusion should not add new frozen-holdout experiments without an established custodian, or must flag NOT_ESTABLISHED again.
   - Agent-Border live bytes: resolve the CACHE_MISS SOURCE_GAP (R47-05-G-0001) before any boundary work builds on live assumptions.
4. Formal gates unchanged: 0/14, 0/24, 0/3, 0/10; ALT_D ACTIVE, E23 HOLD, W1/B01-B05 OPEN; C1_DESCRIPTIVE_ONLY; FORMAL_CREDIT NONE; R47-09-AB stays PLANNED (Issue #48); cursor ONLY_AFTER_AXIOM_ADJUDICATION.
5. No round unlock by this lane: R47-06 starts only by operator/AXIOM dispatch.

## Products of this round (stable IDs)

- R47-05_PROJECT_LEARNING_BASELINE_AND_TRANSFER (04)
- R47-SO-05_SKILL_CANDIDATE_CATALOG_AND_DIFFS (05)
- R47-SO-05_MATCHED_FALSIFICATION_AND_RETENTION (06)
- R47-05_NULL_CALIBRATION_WITNESS (07)
- R47-05_AGENT_BORDER_INTERFACE_CONTRACT (08)
- R47-09_AB_UPDATE_REQUIREMENTS_DELTA, planning only (09)
- R47-05_LABYRINTH_CLAIM_AND_GAP_LEDGER (10)
- R47-05_NEXT_ROUND_HANDOFF (this file)
