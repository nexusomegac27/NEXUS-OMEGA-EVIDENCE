# Prereg and Deviations — R46-9 GLM-R1

OBJECT=NEXUS_OMEGA_R46_9_GLM_R1_PREREG_20261129_R0
FROZEN_AFTER_SEAL: sealed-first-findings SHA256 = 15cb2d472d671e56f87888900599c2ab9ea33cfbcab561cb135272e96c8980c4
This prereg was frozen BEFORE harness execution and BEFORE live search. Deviations are appended at the bottom, append-only.

## Pre-registered design

### H1 (A, mathematical)
The two discrete Qd formulations (signed Van-Loan q_theta/q_b vs Qc00=0 bias-only) are different oracles; ratio Q00_D06/Q00_alt ~= 3.0001e4 (analytic, to be recomputed symbolically and numerically). Null: they are the same oracle (REFUTED if ratio differs from model-conditional analytic value).

### H2 (B, wire/privacy)
Pre-registered mutant battery M1..M12 (single-defect, blinded scoring):
- Prediction P-B1: accept-oriented validator (reference reconstruction of R46-8 mock style) false-passes >= 8/12.
- Prediction P-B2: hardened validator false-passes 0/12 and accepts all positive fixtures (non-vacuity).
- Prediction P-B3: N25-style 304 tautology reproducible dynamically against a real local HTTP server with real source-time advance.
Scoring = exact expected outcomes per mutant; false-pass rate reported for both validators on identical corpus.

### H3 (C, transfer effects)
Ten targeted falsifiers C1..C8 (plus C6 crash-recovery split) executed against a NEW hardened local reference implementation (HTTP loopback + SQLite + own child SIGKILL), all effects local:
canonical descriptor binding, fresh-key conflict, trust-store digest substitution, real 304 age invariant, lost-ACK reconciliation, crash/rollback/monotone generation, atomic budget under N=64 racing reservations vs B=8, RFC 9530 structured digest with require-digest policy.
Each falsifier has exact expected outcome; PASS requires observed == expected with real effects, not flags.

### H4 (D, time)
Consolidation only; predictions: none new (NO_MATERIAL_DELTA expected). Deliverable = reconciliation table with source pins.

### H5 (E, live research)
Budget: 12 search queries, <=20 primary objects, <=2 transient retries per route, window priority 2026-11-22..29. Verification targets: arXiv 2611.03477 existence/status (HAC-DANIS), RFC 9530/9111/8785 errata, new UKF/SR-UKF/on-device-fusion primaries, NIST AI RMF updates, reproducibility news. Claim ledger of R46 series with execution-kind labels. NO_MATERIAL_DELTA is an acceptable outcome.

### H6 (F, integration matrix)
Fill M01..M09 with the 8 contract-required elements per module; SOURCE_GAP where PFV paths inaccessible; minimal-delta rule; superseded candidates named; PREPARED_NOT_DISPATCHED.

### H7 (G, manifest delta)
Evidence-bound amendment proposals only; V0 bytes untouched; delta delivered as separate review document.

### H8 (H, self-reflection)
Interaction ledger with categories POSITIVE/NEGATIVE/INSPIRATION_ONLY/CONFLICT; one candidate rule WITH regression test + named reviewer (AXIOM adjudication pending counts as review-pending, reviewer field = AXIOM).

### Resource plan (pre-registered)
1 integrated harness (two runtime modules: Node.js wire/privacy + Python transfer E2E), 1 correction target (R46-8 acceptance-test defects N18/N24/N25 -> hardened acceptance reference). 12 searches. Zero installs.

## Frozen expectations (exact numbers)
E1: Q00_D06 = 1.0000333333333334e-8; Q00_alt = 3.3333333333333333e-13; ratio ~= 30001.000000 (1e-8/3.3333333e-13 relative).
E2: mutant scores: mock-style validator >=8 false-pass; hardened 0 false-pass; positive corpus: mock-style passes all too (else corpus invalid).
E3: transfer falsifier outcomes exactly as C1..C8 list in sealed findings.
E4: budget test: successes == 8, typed rejections == 56 (N=64, B=8).

## Deviations (append-only; none at freeze time)
DEV-0: none at freeze.
DEV-1 (harness fixture, wire runner): initial run showed hardened validator rejecting ALL positives with DUPLICATE_KEY — my duplicate-key scanner extracted the key from the closing quote itself (empty key). Scanner fixed (backward scan from colon). Original run preserved in git-free local history as wire_privacy_results.defective-run1; defect was in MY harness, not in the validator concept.
DEV-2 (fixture design, wire runner): mutants M5/M8 initially carried stale digests after their single defect (violating my own one-defect principle); digests recomputed after defect application so each mutant isolates exactly one fault.
DEV-3 (fixture design, wire runner): false-pass classification initially counted ACCEPT where expected disposition was NOT_COMPUTED/DROP_FLAG as false pass; corrected to REJECTY={'REJECT','TYPED_ERROR'} per prereg semantics.
DEV-4 (transfer runner): ThreadPoolExecutor imported from wrong module (attribute error); assignment-order defect on Barrier(N); fixed, rerun.
DEV-5 (transfer runner fixtures): (a) server-side grant rows missing before valid commits -> AUTH_UNBOUND instead of commit path; grants issued via issue_grant() before valid commits; (b) C5-PRE-DEDUP initially used a different lease (new descriptor) instead of identical-descriptor retry; (c) C6B initially compared two reads instead of exercising real generation-CAS; real stale-CAS (rowcount 0) and current-CAS (rowcount 1) now executed; (d) H1 initially compared Fraction->float against double-arithmetic D06 record (1 ULP mismatch); resolved as H1-D06-PRECISION: recorded R46-8 constant is +1 ULP recording artifact, canonical value corrected to exact rational (see correction register in 04_R46_SCIENTIFIC_CLOSEOUT.md section 6).
DEV-6 (live research): NVD and MITRE CVE primary records unreachable from this lane (JS-rendered page; converter error) -> CVE-2026-116630 documented at SEARCH_INDEX_LEVEL with quarantine label; Nature d41586-026-00965-3 timed out -> index-level only; one transient retry used on arXiv export route (successful).
DEV-7 (prediction scoring): P-B3 was pre-registered in FF-B but verified in the transfer module (C4) because the 304 behavior is an HTTP-server property; both validators of the tautology predicate executed against real local HTTP responses.
