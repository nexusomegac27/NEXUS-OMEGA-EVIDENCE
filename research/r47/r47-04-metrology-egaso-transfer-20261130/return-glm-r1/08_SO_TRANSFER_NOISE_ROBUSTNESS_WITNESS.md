# R47-SO-04_TRANSFER_AND_NOISE_ROBUSTNESS_WITNESS (GLM-R1, 2026-11-30, C1_DESCRIPTIVE_ONLY)

Binding: 04_SO_04_PROTOCOL.md (95e4604c…bc09c), EGASO V0.1 unchanged, R47-03-A-0001 32cee16f…9cc9551. All four arms A0 (fixed baseline), A1 (feedback-free), A2 (evidence+verifier), A3 (verified reuse) compete equally; NO expected winner.

## Actual execution class
Deterministic algorithmic prototype (D-05): no LLM inference available in the sandbox; claims are about harness/estimand properties, NOT agent skill-learning efficacy. LLM-arm execution: NOT_RUN.

## Executed pilot (14_MET_WITNESSES_RUNNER.js, seeds per 02 §Seeds)
- Factorial noise channels, task-preserving (truth + scorer immutable): C00 (clean/clean), C01/C10 (single-channel instruction/evidence noise during learning), C11 (noisy/noisy). Evaluation always clean with frozen skill store (SO04-T07).
- Matched measured budgets: 24 task executions per arm (SO04-BUDGET); ≤3 candidate revisions per task; development tasks exclude transfer tasks.
- Holdout custody: 6 transfer tasks (unseen rank/ESS/conservation/uncertainty/gauge cases), digest 5d5f1469c71da596…c9cdd recorded BEFORE any arm ran; unchanged after (SO04-T04). Holdout evaluated exactly once per arm after freeze.
- Conservation semantics: receipt multiset, logical idempotence and typed PAYLOAD_CONFLICT separated (MET17/SO04-T01/T02); identical ID+payload retransmission has no duplicate logical effect; distinct IDs with same values valid; receipts retained even under conflict.
- Checkpoint/rollback: exact state-hash restoration verified, corrupted state detectable (SO04-T03/T09); protected domain facts preserved.
- Tamper/stale authority: forged authority → typed AUTHORITY_MISMATCH_REJECTED + quarantine entry, not deletion (SO04-T08).
- A1 symmetry: positive and negative outcomes recorded symmetrically; no outcome-dependent selection (SO04-T05). A1 designed weakness on duplicate-ID-changed-payload (tuple-identity semantics) appears in dev and is closed by typed rules in A2/A3 — descriptive only.
- Timing (D-01): local single-sample 300-answer loop 0 ms measured (< 1 s proposed p95 bound, overload stop armed); NO full research latency claim (SO04-T10).

## Final holdout results (descriptive, no generalization)
A0 5/6 correct (conservation case wrong), A1/A2/A3 6/6, zero false accepts in all arms. a1HoldoutRegression=false in this prototype. Correct scientific abstention is scored as correct when evidence is insufficient (M-ABST-01).

## Literature reconciliation (reference-only)
RSE-Bench 2610.19910 separates noise during learning from input-side noise at evaluation and reports retention 25.5–42.1% of clean gains under tested noisy learning — used as classification context only; code repo RSEClaw direct 404 → SOURCE_GAP, no import. SkillOpt (official Microsoft) bounded edit/validation-gated updates, GEPA, SkillLearnBench 2604.20087, feedback-free 2611.25534 (avg −15pp after 30 generations), Inventa 2611.21847 — all reference-only, no adoption; HAC-DANIS QUARANTINE retained. NO_MATERIAL_DELTA would be reported if sources added nothing; here they inform the four-channel factorial design without importing numerical claims.

## Hard checks (non-negotiable, retained)
Provenance/authority/privacy/evaluator unchanged; no critical regression; independent heldout improvement or equal quality at lower measured cost required before ANY promotion; no automatic promotion; negative results reported equally.
