# 03 — FIRST SEALED FINDINGS (R47-09, GLM R1)

Sealed before writing the synthesis narrative (04, 05). These are the accepted-run facts.

1. ACCEPTANCE: 63/63 preregistered checks PASS, ALL_PREREG_CHECKS_PASS, deterministic
   (two byte-identical runs, results SHA-256 68666657d6a8a23a5ba14f2909b7834166e4dd4c985c4ff426b2f7ece1895c5d).
2. FW-02 SMT candidate (event-time recomputation, V0.3 concept): 12/12. Window enforcement,
   half-open boundaries, delayed-deadline invariance, monotonic/wall separation, late batching,
   independent bound-receipt rejection, anomaly flagging, no-false-complete, typed drain
   timeout, digest crossbinding, typed abort, idempotency all PASS. Android adapter NOT_RUN.
3. FW-03 Metrology: rate receipt (100.0 Hz nominal, p95 dt < 12 ms, 1 gap flagged),
   Fisher-rank identifiability (correlated design rank 1 vs orthogonal rank 2),
   overlapping Allan finite/positive on synthetic stationary noise.
4. FW-04 Fusion: van Loan semigroup exact (< 1e-12), Joseph == naive at optimal gain
   (1.04e-17) while adversarial non-optimal gain keeps Joseph PD and breaks the naive form
   (typed), fake-Joseph exactly optimal for scalar measurement and measurably suboptimal
   under vector gain error, typed NON_PD/NON_FINITE/NON_SYMMETRIC failures, sigma-point
   moments exact (2.2e-16) with orientation mutant detected, Monte-Carlo consistency clean
   vs double-count ratio 1.75 (synthetic).
5. FW-05 EGASO/EGRR: scoped transfer beats uninformative baseline at equal budget,
   irrelevant control shows no benefit, negative transfer typed, retention digest-bound,
   EGRR queue bound 10 with typed OVERLOAD_DROP.
6. FW-06 CIA/ACE: synthetic arm mechanics with noisy perceived majority produce both harmful
   conformity and beneficial revision with denominators; no forced C4 advantage (observed
   ordering reported); no-exchange instability control stable; extraction falsifiers active
   (wrong number, wrong experiment, fabricated source typed, extrapolation flagged).
7. FW-07 WIRE: strict raw JSON tokenizer rejects duplicate keys, 1e999 (typed NONFINITE),
   depth, trailing bytes; manifests bound by digest/size; all 12 AXIOM counterprobes
   (Q01..Q05, A01..A03, M01..M02, C01..C02) now PASS with positive counterparts.
8. FW-08 SYSTEM: two-phase journal crash window safe, restart readback ledger-bound,
   fence enforced, exact historical restoration by bytes, never-adopted rollback refused.
9. FW-09 SYMBIOSIS: four-gate conjunction adopts only with G_FUS AND G_SO AND G_AB AND
   G_AUTH; wrong science with valid digest not adopted; wrong scope/authority not adopted.
10. PHYANA: same covariance with different information structure (effRank 1.25 vs 2.00,
    synthetic); correlated validator failure limits conjunctive gates (honest negative);
    order-dependent skill delta exceeds 200-permutation null (synthetic).

Counterevidence preserved: all producer claims remain C1; no LLM efficacy, no physical
validity, no BodyTwin validation is claimed anywhere in this return.
