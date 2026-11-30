# R47-05 GLM-R1 · 04_PROJECT_LEARNING_BASELINE_AND_TRANSFER — 2026-11-30

C1_DESCRIPTIVE_ONLY · NOT_LLM_EFFICACY · DESIGN_OR_SYNTHETIC_ONLY. This document reports the project-learning baseline and transfer evidence of the GLM-R1 lane: the deterministic EGASO V0.3 pilot mechanics and the SO05 instrumentation witnesses, all executed offline in the Vibe sandbox on synthetic fixtures. No actual LLM was fine-tuned or evaluated; nothing here is efficacy evidence.

## 1. Arms and matched budgets

Four arms A0..A3 per order scope B, identical task fixtures, matched budgets, per-arm RNG namespaces:

- A0 fixed skill (baseline prompt/skill, no adaptation).
- A1 feedback-free candidate edits: ZERO scorer/label calls during learning (counted, PL-02 = 0 learning calls); selection pre-frozen; all scoring after freeze.
- A2 evidence+verifier guided adaptation.
- A3 A2 plus verified reuse (only previously verified candidates reused).

Budgets actually observed (PL-06): tasks per arm 96 (12 dev + 6 holdout + 6 retention per condition x 4 conditions), max candidate revisions 3, scorer calls A0=48, A1=48 (final-only), A2=1488, A3=1488. Budgets are matched per arm and reported; no mandatory exhaustion; calls vs decisions distinguished.

## 2. Conditions and noise

C00 clean, C01 noisy selection, C10 noisy execution-record, C11 noisy outcome binding; immutable truth/scorer; every arm receives an independent clean final evaluation (no noisy final execution in any arm). Per-condition task-generation seeds identical across arms (C00=47701, C01=47702, C10=47703, C11=47704; L-0002 binding; PL-01 byte-identical fixtures verified, mutant with different seed detected).

## 3. Holdout and custody

Holdout of 6 unseen cases per condition frozen before any arm ran; digest 8d9a83f65c055479bf5fb0928da6923beca825e6863ab4f3198a413476e6fe35 recorded before and re-verified identical after all runs (PL-03). Custodian: NOT_ESTABLISHED — no independent external custodian exists in this sandbox; the holdout is self-held but digest-frozen and the gap is flagged rather than claimed blind (SO05-04).

## 4. Instrumentation witnesses (SO05)

- SO05-01 PASS: counted scorer calls == declared (60 declared, 60 actual); declared-but-not-called mutant detected.
- SO05-02 PASS: byte-identical matched task streams across arms; mutant with different task seed detected.
- SO05-03 PASS: A1 learning-phase scorer calls = 0 (counted); selection frozen before final scoring; mutant A1 variant that queries the scorer during learning (12 calls) detected.
- SO05-07 PASS: hidden-truth cache routing (P04 defect class) matches while truth is available 40/40 and the advantage collapses without truth; outcome-misbinding mutant attaches a wrong score to a DIFFERENT task ID and the ledger catches the ID/score conflict (L-0004). P04-style hidden-truth routing is prohibited and mechanically detectable.

## 5. Deterministic pilot results (descriptive)

Holdout final scores (fraction correct, 6 cases per condition) and retention scores:

| Arm | C00 final/ret | C01 final/ret | C10 final/ret | C11 final/ret |
|-----|---------------|---------------|---------------|---------------|
| A0  | 0.667 / 0.333 | 0.667 / 0.333 | 0.667 / 0.333 | 0.667 / 0.333 |
| A1  | 0.000 / 0.833 | 0.000 / 0.833 | 0.000 / 0.833 | 0.000 / 0.833 |
| A2  | 1.000 / 0.500 | 1.000 / 0.500 | 1.000 / 0.500 | 1.000 / 0.500 |
| A3  | 1.000 / 0.500 | 0.833 / 0.500 | 0.833 / 0.500 | 0.833 / 0.500 |

Reading (descriptive only, NO winner declared): A2 leads holdout final score; A1 leads retention while losing holdout final — the same qualitative pattern AXIOM saw in the P5 same-seed retrospective (A1 leads, no winner). These numbers are harness mechanics on synthetic fixtures with a deterministic scorer; they do NOT measure LLM efficacy and must not be aggregated with the R47-4 centroid C factors (different seeds, different fixtures, C01/C11 noisy selection is not noisy final execution).

Store log of the pilot (PL-04): D1 r01 APPLIED, r02 APPLIED, then stale r01 STALE_REVISION_DENIED, authorized rollback executed as r03 restoredFrom r01 (final revision r03). Rule R47-SO-05-L-0003.

## 6. Transfer, retention, ablation (SO05-05/06, details in 06)

Same-task gain +0.35, cross-task delta -0.25 with negative-transfer flag fired, ablation partially retains (0.85); global-namespace collision destroys old-task retention (0.95 -> 0.20), local namespace preserves it (0.95). Positive control "new skills can hurt" is demonstrated; "no change wins" and "A1 wins" remain possible outcomes and are not excluded.

## 7. Limits

- NOT_LLM_EFFICACY: deterministic mock scorer/tasks; no model weights, no real LLM calls.
- Custodian NOT_ESTABLISHED (flagged).
- Latency evidence is sandbox-local (SO05-12; warm p50=p95=p99=0 due to timer resolution) and not transferable.
- Formal credit NONE; validated findings feed NEXUS only through adjudicated versioned candidates (05_SKILL_CANDIDATE_CATALOG_AND_DIFFS.json), not auto-adoption.
