# R47-04 GLM-R1 · 14_NEXT_ROUND_HANDOFF — recommendation only, 2026-11-30

Status: recommendation ONLY for AXIOM. No competing order, no automatic R47-05 opening, cursor remains ONLY_AFTER_R47_10_ADJUDICATION_AND_OPERATOR_CLOSEOUT.

## Recommendation for R47-05 (NULLS lane)
- Parent binding: this return (R47-04 GLM-R1), parent adjudication R47-03-A-0001/r00 32cee16f…9cc9551, root adjudication c3284c26…ab09.
- Primary recommendation: NULLS with alternative controls — pre-register null models alongside physical hypotheses for every calibrated quantity: (a) null of no calibration effect (identity A, zero bias) scored on the same holdout; (b) permutation/null-distribution baselines for every coverage claim (MET11/MET12 machinery reusable); (c) prequential scoring with untouched final holdout (MET15 pattern) as the default estimand.
- Carry-over defects to close in R47-05 designs: T0005 combined shared-covariance implementation (R47-04-X-0001: estimand mismatch unresolved, .83825 unexplained); X-0005 S01 residual lag-1 0.7665575214250477 after block centering (competing explanations open); V4/M04 originals must be supplied with bytes if any production claim is ever considered (R47-04-X-0003/X-0004).
- SO-05 recommendation: keep A0–A3 as equal competitors; add an independent custodian for the holdout or classify custody NOT_ESTABLISHED (protocol requirement); LLM-arm execution only if inference is authorized; measure actual inference cost per arm; keep abstention scoring and quarantine semantics (typed rejections, no deletion).
- Falsifiable acceptance for any R47-05 claim: pre-registered null comparison + holdout evaluated exactly once + coverage within binomial band + typed refusals per 06 contract; C1_DESCRIPTIVE_ONLY until AXIOM adjudicates otherwise.

## Explicit non-goals
No round unlock, no Cursor task, no production writes, no evaluator/model/authority changes, no physical execution (F4b/F4c/F5 NOT_AUTHORIZED), no private raw disclosure.
