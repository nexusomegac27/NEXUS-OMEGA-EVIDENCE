# SEALED FIRST FINDINGS — R46-9 GLM R1 (first seal, before peer review)

OBJECT = NEXUS_OMEGA_VIBE_R46_9_SEALED_FIRST_FINDINGS_GLM_R1_20261129_R0
SEALED_AT = 2026-11-29 (deterministic session clock; see deviation D9-01)
PREREG_BINDING = 02_PREREG.md, SHA-256 5e11ed74f82c2f3640806306be9af9a826fb503764812e87621adbe6d4e2e284
SELF_DISCLOSURE_BINDING = 00_SELF_DISCLOSURE.md, SHA-256 374029923f406a081366a15c7b581913fdf29986fead5e6f30b37b14f2404d30
ORDER_BINDING = Issue #488 order ZIP 88820e1294701822ba364f7fff831786a1c6cbc68d8ff6836d4c549b90e4a80a (13/13 CRC, sidecar MATCH)

This document is the first seal: the headline findings were fixed here before any
peer return or adjudication feedback was consulted for R46-9. Peer exposure at
intake: NONE (no peer R46-9 return existed). Prior-lane exposure (R46-8, own
authorship) is disclosed in 00_SELF_DISCLOSURE.md and does not touch R46-9
first findings.

## S1. Headline findings (sealed)

1. **Full-scope closeout executed under prereg:** 36/36 preregistered witnesses
   PASS across domains A-H, acceptance ALL_PREREG_CHECKS_PASS (04_RESULTS.json).
2. **Exact Van-Loan Qd verified against the scipy reference** (W-A1): closed form
   q*(dt + dt^3/3) = 1.0000333333333333e-8, cross -5e-11; agreement with the
   scipy value 1.0000333333333334e-8 at rel 1.65e-16. The R46-8 D06 lineage
   (closed form authoritative) is confirmed independently.
3. **Norm-moment covariance ambiguity demonstrated constructively** (W-A2):
   two model oracles with identical first two norm moments (analytically exact)
   but covariance differing by >50% per entry; no loss-free inference from norm
   moments to covariance. The R46-4 factor 26.746236 stays RECORDED_NOT_RECONSTRUCTED.
4. **Qc00=0 and Qc=q*I are materially different oracles** (W-A7): Q00 differs by
   factor ~30001; merging them into one reconciled value is prohibited (R8
   adjudication finding bound as falsifier).
5. **Mutation-of-the-test is a working control** (W-C4): the 304 short-circuit
   mutant is caught (STALE vs FRESH); the repaired validator keeps source-time
   semantics on both HTTP paths, and fetch does not reset source time (W-D2).
6. **All nine R8 AXIOM counterexamples are bound as typed falsifiers** (W-B2,
   W-B3, W-B5, W-B6, W-C2, W-C3, W-C4; corpus W-B8 = 78 cases, 0 unexplained).
7. **Atomic budget reservation holds under 200 crash interleavings** (W-C6);
   generation rollback never reuses numbers (W-C5); lost ACK yields typed
   UNKNOWN without auto-retry (W-C7).
8. **AR(1) variance-inflation factor reproduced** (W-D3): factor_hat 2.8738 vs
   target 2.88389, rel dev 0.35% (tolerance 5%).
9. **R47 foundation endorsed as CANDIDATE-ONLY** (08): all 13 principles
   reviewed against sealed V0 (ad045baa…); material live deltas recorded (NIST
   AI RMF under revision; RFC 9530 order-dependence falsifier; BodyTwin live
   corroboration; HAC-DANIS remains QUARANTINE).
10. **Continuity-recovery rule** NEXUS_CANONICAL_CONTINUITY_RECOVERY_V1 carried
    as CANDIDATE_OBSERVED_CASE_01 with regression falsifier (09, W-H2).

## S2. Sealed deviations (D9-01..D9-05)

D9-01 sandbox runtime; D9-02 R7 corpus rebuilt as seeded subset; D9-03 W-C1
7-vs-8 component count; D9-04 W-G1 operationalization (substance per prereg);
D9-05 seven runner V1 defects fixed before the accepted V3 run. Full texts in
04_RESULTS.json.

## S3. Not claimed

No physical capture, no production effect, no distributed exactly-once, no
model-weight or consciousness claims. do_not_sum=true; formal_gate_credit=NONE.

Seal hash of this file is recorded in 99_SHA256SUMS.txt and in the seal ZIP
R46_9_GLM_R1_SEALED_FIRST_FINDINGS_R0.zip (members 00, 02, 13).
