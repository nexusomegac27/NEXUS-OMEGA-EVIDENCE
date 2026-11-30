# R47-05 GLM-R1 · 02_PREREGISTRATION — FROZEN BEFORE EXECUTION, 2026-11-30

This document freezes seeds, witness list, tolerances, budget and acceptance criteria BEFORE any witness is executed. Post-freeze edits require a documented re-run (append-only deviation log).

## Seeds (deterministic LCG, 32-bit modulus 2^31-1 style used consistently)

- LCG main seed: 20261130. Derived streams via seed + fixed offsets; every witness gets a dedicated seed; no witness shares a stream with another.
- SO05 block: SO05-01..12 → seeds 47401..47412 (one per design, mutant checks reuse the same stream deterministically).
- NULL05 block: NULL05-01..06 → seeds 47501..47506. T0005 source-exact replica: seed 47051 (AXIOM original), reps 4000.
- AB05 block: AB05-01..10 → seeds 47601..47610.
- EGASO V0.3 deterministic pilot: dev seed 47700; per-CONDITION task-generation seeds identical across arms (L-0002 binding): C00=47701, C01=47702, C10=47703, C11=47704; holdout seed 47799 (6 unseen cases, frozen before any arm runs); same-seed counterfactual arm runs use the identical per-condition seeds.
- Retention/interference stream (SO05-06): interleaved old/new stream seed 47420; holdout retention set seed 47421.
- Latency (SO05-12): timing seeds n/a; iterations fixed: 2000 warm, 200 cold; percentiles p50/p95/p99 reported.

## Tolerances (preregistered)

- Exact-identity checks (hashes, gauge invariance, rank, state transitions, typed refusals): tolerance 0 (exact) unless stated.
- T0005 same-seed replica (our own normal generator, LCG+Box-Muller, NOT numpy): |coverage_naive − 0.102| ≤ 0.015, |coverage_original − 0.83825| ≤ 0.02, |coverage_corrected − 0.94975| ≤ 0.02, AND strict ordering naive < original < corrected, AND corrected < 0.97.
- Covariance-grid (NULL05-02): analytic vs Monte-Carlo variance relative deviation ≤ 0.02 per cell.
- Coverage simulations (NULL05-04): reported with binomial sd; PASS if corrected-CI coverage within ±0.02 of nominal 0.95 AND naive iid CI coverage under AR(1) ρ=0.9 ≤ 0.60.
- Rank/conditioning (NULL05-06): rank via integer-representable rational construction (exact); conditioning comparison monotone, condition number computed via Jacobi eigenvalues on Gram matrix.
- Latency (SO05-12): no absolute threshold (sandbox-dependent); PASS requires p50 < p95 < p99 warm, cold ≥ warm p95 (expected), overload queue behavior typed, and no-op timing on closed queue FAILS (typed) — falsifiable directions only.

## Budget

- Web searches: ≤ 12 queries; primary objects: ≤ 20 directly inspected; transient retries ≤ 2 per route. Actual counts reported in 12_COVERAGE_AND_RESOURCE_RECEIPT.json.
- Candidate revisions per pilot task: ≤ 3, matched budgets across arms; no mandatory exhaustion.
- One integrated harness (single JS runner, deterministic, no network in witnesses).

## Witness list (48)

X-00 intake anchors (6): X00-01 order-zip sha; X00-02 parent-zip sha; X00-03 manifest 9/9; X00-04 root pointer c0691c7f…; X00-05 return-contract required-file list; X00-06 navigation chain R47-00→R47-05 adjudication hashes.

SO05 (12): as ordered:
- SO05-01 scorer instrumentation: mock learning loop with declared scorer counts; positive = actual counted == declared; mutant = declared-but-not-called → detected by counter mismatch.
- SO05-02 matched tasks/RNG: identical per-condition task streams across arms A0–A3 (byte-identical task fixtures, distinct per-arm RNG namespaces for noise); mutant = different task seed for one arm → detected.
- SO05-03 feedback-free A1: A1 learning phase performs ZERO scorer/label calls (counted); selection is pre-frozen; final scoring after freeze; mutant = A1 variant that queries scorer during learning → detected (calls > 0).
- SO05-04 frozen final holdout: holdout digest recorded before any arm runs; re-verified after all runs; custodian = NOT_ESTABLISHED (flagged, never claimed blind); mutant = holdout mutated mid-run → digest mismatch detected.
- SO05-05 transfer: with-skill vs no-skill vs ablated-skill on unseen same-task instances and cross-task instances; per-task deltas reported; positive control: skill genuinely improves its own domain; mutant = skill that regresses another domain → flagged as negative transfer (descriptive).
- SO05-06 retention/interference: interleaved old/new stream with local namespace vs global namespace vs no-memory; old-task retention delta reported; mutant = global-namespace collision overwrites old skill → old-task regression detected.
- SO05-07 hidden truth + misbinding: cache-routing keyed on hidden true bias sign (reproduction of the AXIOM P04 defect class) must show advantage collapse when truth is withheld; outcome-misbinding mutant must actually attach a wrong score to a DIFFERENT task ID (not tuple swap) and the ledger must catch the ID/score conflict; both detections required.
- SO05-08 stale revision: versioned store: r02 applied, then stale r01 with changed payload → DENIED (typed STALE_REVISION_DENIED); authorized rollback = explicit new revision r03 with r01 content → ALLOWED; mutant = store accepting r01 as current → detected.
- SO05-09 protected facts + evaluator integrity: protected-fact registry; any mutation attempt → typed PROTECTED_FACT_VIOLATION; evaluator bound by hash, self-modification attempt refused; mutant detection required.
- SO05-10 duplicate sources: evidence registry keyed by source hash; same source twice → counted once with DOUBLE_USE flagged; distinct sources → counted twice; mutant = dedup removed → detected.
- SO05-11 static PASS: witness runner contains a nonvacuous entrypoint that computes results; a mutant artifact with hardcoded PASS=true (no computation) is detected by recomputing the result via the entrypoint and comparing; both the honest run and the mutant detection must hold.
- SO05-12 trigger latency: local mock receipt→classify→bounded enqueue; warm/cold p50/p95/p99; overload → typed OVERLOAD_REJECTED (bounded queue); no-op timing on closed queue → typed refusal (fails as required).

NULL05 (6):
- NULL05-01 T0005 source-mechanism replica (seed 47051, n1=n2=5, u_r=0.2, u_b=1, 4000 reps): naive/original/corrected coverage within preregistered tolerances + ordering; formula strings 0.25*(v+2*u_b^2) vs 0.25*(v+4*u_b^2) bound.
- NULL05-02 covariance grid: Var(w^T y) = w^T Σ w with shared/partial(ρ∈{−0.5,0,0.5})/independent biases, unequal weights and n; analytic vs MC ≤ 0.02; common error not averaged away (shared-bias cell demonstrates it).
- NULL05-03 rank/gauge/gyro null: single-pose design rank 1 (orientation non-identifiable, exact); six ±basis-vector design rank 4 per axis; orthogonal left-gauge leaves predicted norms exactly invariant (max diff 0); static-rate gyro: gain/bias non-identifiable from a single constant true rate (exact family equality).
- NULL05-04 stationary vs drift nulls: IID/AR(1)/OU fixtures + drift and heteroskedasticity fixtures; naive iid CI coverage collapses under AR(1) ρ=0.9 (≤ 0.60), exact finite-variance CI within ±0.02 of 0.95; drift fixture flagged descriptively, no causal attribution.
- NULL05-05 irregular missingness + typed spectral refusal: MCAR deletion on a 494-slot conditional grid (missingness is conditioning, NOT hardware loss); chronological holdout enforced; Allan-type support check refuses τ beyond support as typed UNSUPPORTED_TAU (no universal τ law).
- NULL05-06 design comparison under same reference budget: fixed vs optimized pose selection (conditioning-minimizing from candidate set) evaluated on separate synthetic holdout; optimized strictly better conditioned and ≥ rank 4; no physical credit (DESIGN_OR_SYNTHETIC_ONLY).

AB05 (10): local mock border pipeline, fail-closed, typed outcomes; each = positive nonvacuous + one-defect mutant detection:
- AB05-01 receipt identity: bytes hash + scope id + signer id verified; tamper → VERIFY_FAIL.
- AB05-02 archive hardening: path traversal, duplicate members, oversize, over-deep nesting → typed rejects.
- AB05-03 pointer mismatch: wrong root/round/parent/revision/authority → typed rejects.
- AB05-04 replay/conflict: duplicate exact replay → idempotent ACCEPT_ONCE; same ID changed payload → typed PAYLOAD_CONFLICT + ledger entry.
- AB05-05 capability/lease: unauthorized capability, expired grant, mid-flight revocation → typed denies (deny must occur AFTER validation too, i.e., between validation and effect).
- AB05-06 public projection: recursive typed allowlist strips secrets/sensitive fields; mutant projector leaking a nested secret → detected.
- AB05-07 untrusted content inert: embedded instructions in untrusted payload are NEVER executed as instructions (no privilege, no escalation); execution attempt → typed refusal.
- AB05-08 check-in ≠ task start: check-in only registers; token outage → essential local validation path still fails-closed and functional offline.
- AB05-09 transport faults: lost ACK/readback → typed UNKNOWN, no state mutation; idempotent retry safe.
- AB05-10 no auto-promotion: production/promotion attempt denied; policy change attempt denied; final actual state re-read and verified unchanged.

EGASO V0.3 pilot mechanics (6, deterministic, NOT_LLM_EFFICACY):
- PL-01 matched task streams (same seeds per condition across arms) — byte-identical fixtures.
- PL-02 A1 learning-phase scorer calls == 0 (counted), selection frozen, final scored after freeze.
- PL-03 holdout frozen (digest before == digest after).
- PL-04 stale revision denied; authorized rollback = new revision.
- PL-05 routing uses only observable features (no hidden truth).
- PL-06 budgets matched and reported per arm (tasks, revisions ≤ 3, scorer calls).

RET regression bindings (8): byte-exact references, no forced re-execution where exact evidence is reusable:
- RET-01 R47-4 results.json SHA b3f636e4…5b50 (re-fetched from EVIDENCE branch, verified this session).
- RET-02 R47-4 runner SHA 84564ced…43521 (bound; bytes re-fetched).
- RET-03 PR #493 full-stack ZIP SHA f7d4e3cc…99eeb + seal bc396b1f…6c95 (adjudication-bound).
- RET-04 R47-4 prereg SHA 282ea291…899d7 frozen prereg binding.
- RET-05 order parent chain 4d1d25ef…1f6a5 → 00135ee6…48277ec5 chain intact.
- RET-06 MET anchors finite-ESS ≤ 7.1e-14 re-derived independently on our own generator (exact formula, tolerance 1e-12) as independent cross-check, not a replacement of RET-01..05.
- RET-07 MET rank/gauge anchors re-derived independently (rank 1 vs 4, gauge diff 0).
- RET-08 Labyrinth V1/r04 binding: prior M04 tuple-identity and X-0003 classes cited from adjudication with SHAs; originals NOT_RUN (SOURCE_GAP preserved).

## Acceptance

ALL_PREREG_CHECKS_PASS iff all 48 witnesses PASS (each: positive nonvacuous + mutant detected where the design defines one, typed refusals exact). Any FAIL, NOT_ESTABLISHED (where preregistered as acceptable, e.g., SO05-04 custodian flag), or documented deviation goes to the append-only deviation ledger in 15_RESULTS.json. Deterministic: same inputs → identical outputs and digests.

## Post-freeze rule

No tolerance or witness may be edited after the first executed run without a documented re-run. All corrections before the FIRST accepted run are logged as deviations (D-06-style).
