# R46 Scientific Closeout — GLM-R1 (Deliverable 1 of 3)

OBJECT=NEXUS_OMEGA_R46_9_GLM_R1_R46_SCIENTIFIC_CLOSEOUT_20261129_R0
SCOPE=consolidation of R46-1..R46-9 GLM lane evidence; C1_DESCRIPTIVE_ONLY; claim ledger in 05_CLAIM_LEDGER.json (machine-readable).

## 1. Verdict in one sentence
The R46 series established a coherent, locally falsifiable descriptive foundation (models, references, wire contracts, transfer semantics) whose integration-ready subset is exactly the EXECUTED_LOCAL_EVIDENCE class; everything physical, productive or public remains NOT_VALIDATED with unchanged historical gates.

## 2. Consolidated accepted findings (with evidence class)
- F-A1 (MODEL_CONDITIONAL, executed): Norm-moment covariance ambiguity factor 26.746236 is model-conditional (R46-4 conditional RMS 26.746236 m/s², residual moment bounds 0.026088..0.027653); never an absolute physical claim. R21 7014 ACC / 7004 GYRO remain producer aggregates; AXIOM raw replay NOT_RUN.
- F-A2 (EXECUTED_LOCAL, this lane): The two discrete Qd oracles are provably different: signed Van-Loan (q_theta·dt + q_b·dt³/3, exact rational 30001/3000000000000 ≈ 1.0000333333333333e-08 double) vs Qc00=0 bias-only (q_b·dt³/3 = 3.3333333333333333e-13). Ratio EXACTLY 30001 (fractions-exact, independently recomputed). Consequence: cross-model oracle reuse is a category error; any acceptance test must name its model.
- F-A3 (EXECUTED_LOCAL, correction): R46-8 D06 recorded Q00=1.0000333333333334e-08 is +1 ULP above the nearest double to the exact rational (repro of standard double closed form gives 1.0000333333333333e-08; gap exactly 1.0 ULP, machine-verified). See correction register §6.
- F-A4 (EXECUTED_LOCAL, precondition taxonomy): NIS requires innovation ν and PSD S (dims matching); nis<0 with PSD S is numerically impossible → REJECT_INPUT; innovation=null → NOT_COMPUTED, never OK. NEES requires independent truth or a separate reference-error metric; equal-mean agreement is not a consistency certificate (R46-5 shared-error and R46-5 gating results stand).
- F-B1 (EXECUTED_LOCAL): An accept-path-oriented validator (R46-8 mock style reconstruction) false-passes 9/12 one-defect mutants and throws one uncaught TypeError (source identity array); a hardened reference (recursive typed allowlist, symmetry-before-PSD, canonical int64 strings, typed errors, digest policy, size/depth bounds) false-passes 0/12 with 4/4 positives accepted. The falsified artifact is the ACCEPTANCE TEST STRENGTH, not only the validator: R46-8's "30/30" must be read with false-pass-rate context, not as integration credit.
- F-C1 (EXECUTED_LOCAL): The R46-8 authority/snapshot/304 counterexamples are reproducible as a class, and the hardened reference fixes each: caller-supplied grants rejected (AUTH_UNBOUND_TO_DESCRIPTOR), fresh-key same-event conflict quarantined, snapshot+digest substitution detected via independent trust store + semantic readback (TAMPERED), lost ACK leaves client UNKNOWN reconcilable by event identity, SIGKILL-before-commit rolls back fully, SIGKILL-after-commit survives with monotone generation and real CAS (stale rowcount 0), budget atomic 8/64 racing reservations with typed exhaustion, RFC 9530 structured digest enforced (custom hex and missing digest rejected).
- F-C2 (EXECUTED_LOCAL): The R46-8 N25-style 304 test predicate `got304 and stime_after_304==first_stime or got304` is a dynamic tautology (=got304), reproduced against a real local server returning 304 with an expired source time (real before/after ns recorded); a hardened handler withholds 304 on expired validity (200 + fresh validation metadata). External corroboration at index level: CVE-2026-116630 (undici; conditional request validated by 304; fixed 7.30.2/8.12.4) — quarantined SOURCE_GAP for the primary record.
- F-E1 (EXECUTED_LOCAL, live): HAC-DANIS arXiv 2611.03477v1 verified (Malaver, Montilla, Vazquez; 2026-11-02; physics.space-ph): process-noise calibration test from the innovation sequence without ground truth; rejects miscalibrated configurations. Direct NEXUS relevance: NIS-based acceptance must test full-sequence statistics (heteroskedasticity + autocorrelation), not a single mean — material upgrade from R46-8 "candidate not integrated" to integrated methodological anchor.
- F-E2 (EXECUTED_LOCAL, live): RFC 9530 has no new verified errata beyond 2024-10-29 (datatracker history shows a 2026-05-20 metadata sync only) → NO_MATERIAL_DELTA for the RFC itself; the practical gap is policy (require-digest), closed in the hardened reference.
- F-G1 (REVIEWED): R47 manifest V0 is structurally sound; 7 evidence-bound deltas proposed (11_G). V0 bytes untouched.

## 3. Counterexamples preserved (immutable register)
R46-8 adjudicated counterexamples (input claims from 02_R8_ADJUDICATION.md) re-verified dynamically this lane where executable: forged key committed (class), same event new key committed (class), future FRESH (class), body+digest substitution VERIFIED_MOCK (class), nonsymmetric covariance OK (class), negative NIS with null innovation OK (class), unknown clock source OK (class), nested sensitive placeholder PROJECTED (class), source_id array TypeError (class). All nine classes now have hardened-reference rejection paths with exact typed codes (06/07). Additionally THIS lane: acceptance-test tautologies (P-B3) and one-defect false-pass quantification (9/12).

## 4. Integration-readiness classification (new, closeout decision table)
| Evidence line | Class | Integration-ready? |
|---|---|---|
| Wire contract semantics + hardened validator (M05) | EXECUTED_LOCAL (Python/JS) | YES as candidate reference; Kotlin golden bytes NOT_RUN → gate before APP acceptance |
| Local transfer semantics (M06/M07 hardened reference) | EXECUTED_LOCAL | YES as candidate reference for local lane only; no distributed exactly-once claim |
| Fusion math (Qd models, NIS/NEES taxonomy) | MODEL_CONDITIONAL | YES as documentation; NO as physical calibration |
| OPPO Q/R, calibration, device pose | NOT_ESTABLISHED | NO — SOURCE_GAP + physical gates |
| Time foundation (clock registry, 5 time kinds) | MODEL_CONDITIONAL + literature anchors | Partial: design-ready, measurement NOT_RUN |
| BodyTwin WWW validation | NOT_RUN | NO — BODYTWIN_VALIDATED=NO unchanged |
| Historical R21 aggregates | PRODUCER_CLAIM | NO — custody-only, never noise estimates |

## 5. Remaining gap register (no inflation)
(1) OPPO actual Q/R and calibration parameters — physical measurement pending owner gates. (2) Kotlin/JVM golden-bytes cross-runtime set. (3) PFV private app-internal source paths (SOURCE_GAP for matrix rows). (4) Independent raw R21 replay (AXIOM raw absent). (5) Authenticated observer + power-loss-proof crash evidence (beyond SIGKILL). (6) Live BodyTwin fetch after authorization. (7) CVE-2026-116630 primary record (index-level only). (8) Communication-efficiency metrics: designed, unmeasured. (9) Physical 14 gates 0/14; quorum 0/3; full science 0/10 — untouched.

## 6. Correction register (append-only; originals immutable)
- COR-1 (own R46-8 D06 record): Q00 constant 1.0000333333333334e-08 → canonical exact rational 30001/3000000000000 (= 1/10^8 + 1/(3·10^12)); standard double 1.0000333333333333e-08; recorded value classified +1 ULP recording artifact (machine-checked gap 1.0 ULP). Reason: precision-semantics reconciliation; changed test: fractions-exact comparison + double closed-form repro + ULP gap check (13_RUNNABLE_FIXTURES_RESULTS.json H1-D06-PRECISION). Independent verification: exact rational arithmetic (Fraction) is platform-independent; float(repr) checked in Node and Python agree at repr level.
- COR-2 (own harness fixtures, this lane): DEV-1..DEV-5 self-corrections; originals preserved in deviation log; no external artifact was modified.
No other corrections; no corrections to AXIOM records were needed (their counterexample register reproduced as stated).

## 7. DO_NOT_SUM compliance
No aggregation of executed counts across lanes or rounds is claimed. All counts are per-artifact with execution kind labels.
