# R47-05 GLM-R1 · 06_MATCHED_FALSIFICATION_RETENTION — 2026-11-30

C1_DESCRIPTIVE_ONLY. This document documents the matched falsification design (every witness = positive nonvacuous outcome + one-defect mutant detection) and the retention/interference results of the GLM-R1 lane.

## 1. Matched falsification pattern

All 28 new test designs (SO05-01..12, NULL05-01..06, AB05-01..10) plus the 6 pilot-mechanics witnesses (PL-01..06) follow one pattern:

1. Positive control must be nonvacuous (a real computation produces a real outcome, verified where possible by independent recomputation).
2. Exactly one defect is injected as a mutant; the pipeline must detect it with a typed outcome or counter mismatch.
3. Outcomes, counts, digests and the mutant detection are recorded in 15_RESULTS.json with actual entrypoint behavior.

Result: 48/48 witnesses PASS (positive nonvacuous AND mutant detected where the design defines one). Full per-witness details in 15_RESULTS.json.

## 2. Retention and interference design (SO05-06)

- Stream: interleaved old/new task stream (seed 47420), holdout retention set (seed 47421).
- Memory variants: local (domain-namespaced) skill store vs global (flat) namespace vs no-memory baseline.
- Metric: old-task retention score before/after new-task learning.

Observed:

| Variant | Retention before | Retention after |
|---------|------------------|-----------------|
| no-memory | 0.95 | 0.95 (no learning) |
| local namespace | 0.95 | 0.95 (preserved) |
| global namespace | 0.95 | 0.20 (collision overwrite) |

The global-namespace collision mutant demonstrably overwrites the old skill; old-task regression is detected (0.95 -> 0.20). This is the same global-edit interference / retrieval-collision class reported by S02, reproduced mechanically at prototype level.

## 3. Transfer and ablation (SO05-05)

| Condition | With skill | No skill | Ablated skill |
|-----------|-----------|----------|---------------|
| D1 (skill domain) | 0.95 | 0.60 | 0.85 |
| D2 (cross domain) | 0.30 | 0.55 | 0.55 |

- Same-task gain: +0.35 (positive control holds: the skill genuinely improves its own domain).
- Cross-task delta: -0.25 (skill regresses the other domain) -> negative-transfer flag FIRED.
- Ablation control: removing the skill's active component partially restores (0.85 vs 0.60 no-skill), isolating the skill contribution from model identity.

The negative-transfer flag is a detection capability demonstration, not a claim about any specific deployed skill.

## 4. Matched budgets across arms

Per PL-06: tasks per arm 96, max candidate revisions 3, scorer calls A0=48, A1=48, A2=1488, A3=1488. Dev evaluations are logged but do not determine the blind A1 cycle selection; all final scoring happens after freeze on the frozen holdout and retention sets. No repeated final reuse; fixed evaluator.

## 5. Prior regression bindings (stable references, not re-executed)

- SO-T01..T14, SO04-T01..T10, MET01..MET18, Labyrinth/M04 classes: preserved by stable reference with exact SHAs (RET-01..RET-08 in 15_RESULTS.json); no forced re-execution where exact evidence is reusable (prereg rule).
- R47-4 results b3f636e4…5b50, runner 84564ced…43521, prereg 282ea291…899d7, PR #493 ZIPs f7d4e3cc…99eeb / bc396b1f…6c95: all re-fetched and hash-verified this session.

## 6. Limits

- All synthetic/offline; NOT_LLM_EFFICACY; custodian NOT_ESTABLISHED; no physical experiments; formal credit NONE.
- Retention numbers are harness mechanics; they demonstrate the detection capabilities the order requires, not the superiority of any arm.
