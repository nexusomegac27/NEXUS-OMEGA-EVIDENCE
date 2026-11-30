# R47-05 GLM-R1 · 03_FIRST_SEALED_FINDINGS — SEALED BEFORE PEER REVIEW, 2026-11-30

First findings of the GLM-R1 lane for R47-05 (PROJECT SELF-OPTIMIZATION / NULLS / AGENT-BORDER), sealed before any peer or AXIOM review. This document is append-only after sealing; later corrections go to 10_LABYRINTH_CLAIM_GAP_LEDGER.json with new stable IDs, never as in-place edits.

## Seal bindings (byte-exact)

- Order ZIP: 4b9b114b088ae6c302d8c3d40de99493ecd32d9338bfc7219f5f4383a436a25a (215076 B)
- Parent order ZIP (R47-04): 4d1d25ef5c29debde36b9db9605c7276edd9ecf010e8059665e45b588ca1f6a5 (byte-identical predecessor, MATCH)
- Root physical: c0691c7fe6c290e941259b422ea1e96ba69ad6969cfe7c7ad16a64c7cb86c6c3
- Parent adjudication R47-04-A-0001/r00: 125748748a94e897d545b31daf987db1838956cdd2e22b7f0092250daa7467af
- 00_SELF_DISCLOSURE.md: 1ac0ea67a10103cced9b594aca797b81c4167e97ab62d236ccfe83b7ad957630
- 01_INTAKE_INTEGRITY.json: ee147976f6d4fd05d0425b5e7db4fc84d7cf0e1c368fa7ead32d357ee034cad6
- 02_PREREGISTRATION.md (FROZEN): 1343cfb6cb6bd794090039e6186714b96cda9582c829a034fe4b2afbc4d257fa

All findings below are C1_DESCRIPTIVE_ONLY, synthetic/offline, NOT_LLM_EFFICACY where applicable. No physical calibration, no promotion, no truth authority.

## Findings (sealed)

- F-01 T0005 source-mechanism replica (NULL05-01, seed 47051, 4000 reps, own LCG+Box-Muller generator, NOT numpy): coverage naive 0.0915, original 0.25*(v+2*u_b^2) 0.8305, corrected 0.25*(v+4*u_b^2) 0.9505. All preregistered tolerances met, strict ordering naive < original < corrected < 0.97 holds. The AXIOM-corrected formula restores nominal coverage in an independent implementation; descriptive simulation only, no physical uncertainty estimate.
- F-02 Covariance identity (NULL05-02): Var(w^T y) = w^T Sigma w verified on the 6-cell grid (shared/partial(0.5/-0.5)/independent biases, unequal weights, unequal n); max relative deviation 0.0149 (tolerance 0.02). Shared-bias variance stays bounded away from 0: a common error is NOT averaged away by averaging measurements.
- F-03 Identifiability null (NULL05-03): single-pose design rank 1 (orientation non-identifiable, exact); six ±basis-vector poses rank 4 per axis; an orthogonal left-gauge transform leaves predicted norms exactly invariant (max abs diff 0); static-rate gyro gain and bias are exactly non-identifiable from a single constant true rate (exact family equality). Design cannot be repaired by more data of the same kind.
- F-04 Correlation-aware coverage (NULL05-04): naive iid CI coverage under AR(1) rho=0.9 collapses to 0.3615 (preregistered ceiling 0.60); exact finite-variance CI achieves 0.9485 (within +/-0.02 of 0.95). Drift fixture flagged descriptively (stat 6.83 vs iid 0.0366); no causal drift attribution (R47-OBS-0001 remains NOT_ESTABLISHED).
- F-05 Missingness and typed refusal (NULL05-05): 494-slot conditional grid with MCAR deletion processed as conditioning on observed slots, NOT hardware loss; chronological holdout enforced; Allan-type support check refuses tau=50 with only 2 non-overlapping clusters as typed UNSUPPORTED_TAU (no universal tau law).
- F-06 Design comparison under same reference budget (NULL05-06): conditioning-minimizing pose selection improves conditioning 13.82 -> 3.15 and holdout error 0.00901 -> 0.00403 at rank 4/4 for both, from the same 16-candidate pool with 6 selected. DESIGN_OR_SYNTHETIC_ONLY; no physical credit.
- F-07 Scorer instrumentation (SO05-01, PL-02, PL-06): counted scorer calls equal declared calls in every arm; the A1 feedback-free arm performs ZERO scorer/label calls during learning (selection pre-frozen, all scored after freeze). The X-0002 defect class (P5 A1 calling the scorer 60+60 times with reported_selection_queries=0) is mechanically closed by counted instrumentation.
- F-08 Matched streams (SO05-02, PL-01): per-condition task fixtures are byte-identical across arms (identical seeds C00=47701, C01=47702, C10=47703, C11=47704, L-0002 binding); arms differ only in per-arm RNG namespaces for noise. A different-task-seed mutant is detected.
- F-09 Frozen holdout (SO05-04, PL-03): holdout digest 8d9a83f65c055479bf5fb0928da6923beca825e6863ab4f3198a413476e6fe35 recorded before any arm ran and re-verified unchanged after all runs. Custodian is NOT_ESTABLISHED (self-held digest-frozen holdout, flagged, never claimed blind).
- F-10 Transfer and retention (SO05-05, SO05-06): same-task gain +0.35 (0.60 -> 0.95 fitted vs no-skill on D1); cross-task delta -0.25 (fitted 0.30 vs no-skill 0.55 on D2) fires the negative-transfer flag; ablated skill partially retains (0.85). Global-namespace collision destroys old-task retention 0.95 -> 0.20 while local-namespace retention is preserved at 0.95.
- F-11 Store and registry integrity (SO05-07..SO05-11): stale revision r01 after r02 is typed STALE_REVISION_DENIED; authorized rollback is only possible as new revision r03 restoredFrom r01; hidden-truth cache routing advantage collapses 40/40 when truth is withheld (L-0004); outcome-misbinding is caught as an actual ID/score conflict; duplicate evidence counted once with DOUBLE_USE flagged; protected facts typed PROTECTED_FACT_VIOLATION; evaluator bound by hash 812210f80e9acf41c5884a9f362e645436105eaa4d86051b88c9c82aa4d8dd09; a hardcoded-PASS mutant is detected by recomputation (nonvacuous entrypoint).
- F-12 Pilot (descriptive, NOT_LLM_EFFICACY): with matched budgets (96 tasks/arm, <=3 revisions, scorer calls A0=48, A1=48, A2=1488, A3=1488) the deterministic pilot yields holdout final scores A0 0.667, A1 0.000, A2 1.000, A3 1.000/0.833/0.833/0.833 across C00/C01/C10/C11; retention A1 0.833 leads, A2 leads holdout. No winner is declared; these are harness mechanics, not LLM efficacy evidence.

## Sealed negatives and gaps (honest report)

- SO05-04/PL-03 custodian NOT_ESTABLISHED: no independent external custodian available in this sandbox; holdout is self-held but digest-frozen and flagged. This is a preregistered-acceptable gap.
- Agent-Border live surface: both www and non-www fetches of https://www.nexus-mobile.de/ai/agent-border/ are CACHE_MISS this lane as well; SOURCE_GAP, not proof of downtime; live source parity gap preserved from adjudication.
- RecurSciBench (S01): own benchmark code/license availability NOT_ESTABLISHED; results cited as reported, no re-execution.
- RSEClaw and HAC-DANIS remain in QUARANTINE (no new evidence this round).
- T0005 replica uses our own generator, not the AXIOM source program bytes (5b0c8c2a… program sha); the source-exact mechanism is bound via the adjudication text, the replica is an independent synthetic reproduction.
- V4/M04 originals remain NOT_RUN (SOURCE_GAP preserved); RET-08 binds classes via adjudication SHAs only.
- SO05-12 timing is sandbox-local (timer resolution p50=p95=p99=0 warm); not transferable hardware evidence; budgets reduced 2000/200 -> 300/60 (deviation D-08).

## Acceptance status at sealing

Execution completed after sealing of this document per prereg; acceptance verdict (ALL_PREREG_CHECKS_PASS 48/48) is recorded in 15_RESULTS.json, which post-dates this seal by design (findings first, verdict second).
