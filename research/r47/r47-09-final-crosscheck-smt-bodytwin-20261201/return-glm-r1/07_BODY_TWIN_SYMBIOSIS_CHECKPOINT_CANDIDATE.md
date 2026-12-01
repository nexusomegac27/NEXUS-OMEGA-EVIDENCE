# 07 — BODY_TWIN & SYMBIOSIS CHECKPOINT CANDIDATE (R47-BT-SYM-CP-0001/r00)

Status: PLANNED_NOT_BOUND. This is a checkpoint CANDIDATE, not a validated twin and not an
adopted checkpoint. Binding happens only after AXIOM final adjudication and rehash.

## What the checkpoint would freeze

1. Evidence baseline: root c0691c7fe6c290e941259b422ea1e96ba69ad6969cfe7c7ad16a64c7cb86c6c3;
   R47-08 order 340e31d4...; R47-09 R1 order b797e1f5...; this return stack (99_SHA256SUMS.txt).
2. Symbiosis gate definitions: G_FUS (fusion oracles + consistency), G_SO (scoped transfer +
   retention + no negative transfer), G_AB (strict wire verdicts, independent evaluator),
   G_AUTH (separate authorization, grant-bound effects). Adoption = conjunction only.
3. BODY_TWIN distinction register: device pose != body pose; QWEN static model rank 3/6
   (stated, static); no dynamic reference exists; F4b (static known poses) and F4c (dynamic
   independent angle/rate/time reference) remain preregistration-only designs.
4. Historical timer baseline: R09 r00 root replay aggregates (truncated sessions, cause
   UNKNOWN) preserved as immutable L1 context, never overwritten.

## Recovery contract (candidate semantics)

- Reconstructable from: custody order ZIPs (hashes above) + this stack + runner.
- Recovery test (future, after binding): rehash all inputs, re-run 22_R47_09_FRAMEWORK_RUNNER.js,
  expect byte-identical results (SHA-256 68666657d6a8a23a5ba14f2909b7834166e4dd4c985c4ff426b2f7ece1895c5d),
  then restore any single resource revision exactly and read back.

## Explicit non-claims

- BODYTWIN_VALIDATED = NO. No physical Q/R, no physical NIS/NEES, no human pose proof.
- No OPPO LIVE capture in R47-09. Physical work only after integration evidence and a separate
  physical authorization (see 12_NEXT_PHYSICAL_PREREG_DRAFT.md).
