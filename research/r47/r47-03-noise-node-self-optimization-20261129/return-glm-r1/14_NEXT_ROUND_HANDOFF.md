# R47-03 GLM R1 — Next-Round Handoff (recommendation for R47-04 METROLOGY only)

Round: R47-03 · Lane: GLM R1 · 2026-11-29 · Claim ceiling: C1_DESCRIPTIVE_ONLY

## Status

- This return is COMPLETE and SEALED (15_FINAL_SEAL.json); next state is **R47_03_RETURN_FOR_AXIOM_ADJUDICATION_ONLY**.
- No automatic round unlock, no Cursor dispatch, no competing order issued by this lane. R47-04 opens only by AXIOM adjudication of this return, per registry R02 (cursor: ONLY_AFTER_R47_10_ADJUDICATION_AND_OPERATOR_CLOSEOUT).

## Recommendation: R47-04 lane METROLOGY

**Goal**: replace descriptive noise characterizations by uncertainty-qualified metrology constants, without exceeding C1 until independent verification exists.

### Design requirements (from executed witnesses N-04/N-06/N-09/N-12/N-13)

1. Sessions: multi-orientation, each ≥ several minutes stationary, gap-controlled; declare per-statistic gap policy BEFORE computation (estimator, dt-threshold, bin membership).
2. References: independent drift/offset references (temperature log, known-orientation rests); N-09 shows single short series cannot separate drift.
3. Uncertainty: ESS-corrected, correlation-aware SEs for every constant (N-12 ratio 3.34; N-06 coverage collapse); report window, gap fraction, ESS, CI per constant.
4. Model selection: chronological one-step score only (N-14); report per-session, no pooling before dependence analysis (N-05).
5. Spectral/Allan: only tau windows with support (N-13 typed refusal otherwise).
6. NIS/NEES only with a stated Q/R source and defined consistency test; otherwise NOT_COMPUTED (current state, G-0001).
7. No hardware execution by experts; raw replay only per separate existing authorization (D-02 persists).

### Acceptance criteria for an R47-04 expert return (suggested, for AXIOM to fix in the order)

- Prereg frozen before computation; seeds/tolerances/holdouts declared.
- Every reported constant carries (window, estimator, gap policy, ESS, CI).
- Conservation rules exact (N-15 oracle pattern); byte-vs-semantic rule enforced (N-01).
- At least one preregistered falsification test executed with a negative-control mutant (N-16 pattern).
- Claim ceiling C1; peer exposure NONE at first seal; append-only error ledger carried forward.

### Parent IDs binding this handoff

- Parent adjudication: R47-02-A-0001/r00 (12ddd13bbe4ae9faa855f010f9614e71b371aaec1f3b3c67c4c28bdb5268a983)
- Order: NEXUS_OMEGA_AXIOM_R47_03_NEUTRAL_NOISE_EGASO_ORDER_20261129_R0.zip (80f1d7da3977a38c8d73fa2312824373474b53a1a9d4c9bffbdb36dedbee14bc)
- This return's first seal: 03_SEALED_FIRST_FINDINGS.md (binds prereg 74411d180687ed271605628bb06a309f4e89d889e5be48256a9b7ed837fa99b9)
- Open gaps inherited: R47-03-G-0001 (Q/R), G-0002 (raw replay), G-0003 (reference replay), G-0004 (time attestation), G-0005 (LLM arms), G-0006 (license labels)

## SO sublane carry-forward (R47-SO-04 next)

- A2 (typed, conserving, byte-rule-enforcing) is the only admissible candidate class from the pilot; A1 rejected (holdout regression); A3 LLM arms remain NOT_RUN until an environment with model-call capability and unchanged evaluator/holdout exists.
- Guard set to keep: max 3 revisions/task, matched budgets, protected-fact set, typed failures, content-addressed rollback (SO-T04/T05/T09/T11/T12/T13).
