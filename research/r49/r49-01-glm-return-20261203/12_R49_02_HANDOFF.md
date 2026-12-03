# R49-01 · 12 Handoff to R49-R2 — Dynamics & Bounded Disturbance

CONSUMER = adjudicated R1 results (this stack), NOT a producer of PASS alone.
R49-02 START = NO (adjudication first). No automatic next round.

## Inputs delivered

- Independent first judgment + preregistration: 02
- Sources/competing interpretations: 03
- Stability envelope contract (vector, falsifiers, frozen margins): 04
- NCAG candidate + comparators + falsifier set: 05
- Runnable code + independent oracles + raw receipts incl. preserved first
  failure: 06/07
- Mobile applicability + rollback/migration typed evidence: 08
- Metrics/uncertainty/resources: 09
- Candidate ledger (ACCEPT_WITH_CAVEATS/ACCEPT/DEFER/REJECT/SUPERSEDED): 10
- Unresolved gaps + owners: 11

## Explicit baseline envelope for R49-02 disturbance sweeps

- State: 6-dim function/invariant vector; tolerance 0.05; dwell 10; recovery
  budget 200; history cap 5000; per-family trials >= 100; censoring explicit;
  no success from empty stream; per-lane metrics only.
- Disturbance families to extend in R49-02: F1 magnitude sweep (sigma grid),
  F2 multi-fault composition, F3 adoption-vs-restore semantics (adaptation
  mechanism), F4 reference-error propagation chains, F5 correlated races
  (revocation/commit interleavings with in-flight effects), plus correlation
  BETWEEN families (new; not covered in R1).
- NCAG lanes to carry forward: contextual guard vs no-delay; RECONCILE
  semantics for in-flight effects; ABSTAIN coverage against task oracle;
  broader adversarial case families (close GAP-8).

## Forbidden in R49-02 (carried constraints)

No automatic adoption; no production write; no physical capture/install; no
human experiments without explicit grant; claim ceiling C1 descriptive only.
