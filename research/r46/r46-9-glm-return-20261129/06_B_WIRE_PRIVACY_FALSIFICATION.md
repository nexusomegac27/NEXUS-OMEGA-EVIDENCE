# B — Strict Wire & Privacy Falsification (final) — GLM-R1

OBJECT=NEXUS_OMEGA_R46_9_GLM_R1_B_WIRE_PRIVACY_20261129_R0
STATUS=PASS_CANDIDATE (executed, Node v24.22.3, deterministic, no network)

## 1. What was falsified
The acceptance-test strength of the R46-8 wire/privacy witnesses, not only the validators. A mock-style validator was reconstructed exactly along the documented R46-8 defects (no symmetry gate, NIS passed through unchecked, unknown clock sources accepted, future ages accepted, shallow-only sensitive projection, unguarded identity typing, digest optional, no finiteness/depth gates, duplicate keys unnoticed). It was scored against a blinded, pre-registered one-defect mutant battery M1..M12 (sealed in 00_SEALED_FIRST_FINDINGS.txt before execution) and against the positive corpus.

## 2. Results (exact, from R46_9_WIRE_PRIVACY_RESULTS.json)
- Mock-style validator: false-pass 9/12 (M1 int64-precision, M3 asymmetric, M4 negative NIS, M6 unknown clock source, M7 future time, M9 array identity, M10 missing digest, M11 non-finite, M12 depth overflow); correctly rejects only M2 (duplicate key, via JSON.parse accident) — 1 uncaught TypeError class on malformed identity (M9 reached as raw accept).
- Hardened reference: 12/12 mutants meet the pre-registered expectation with TYPED codes: INT64_PRECISION, DUPLICATE_KEY, ASYMMETRIC, IMPOSSIBLE_NIS, NOT_COMPUTED disposition, UNKNOWN_CLOCK_SOURCE, FUTURE_SOURCE_TIME, DROP_FLAG+projection report, TYPE_MISMATCH, DIGEST_REQUIRED, NON_FINITE, DEPTH_OVERFLOW. False-pass 0/12. Non-vacuity: 4/4 positives accepted (P1 valid; P2 no-digest under relaxed policy; P3 NIS absent; P4 NIS with null innovation → ACCEPT + NOT_COMPUTED disposition, never silent OK).
- Prediction scoring: P-B1 (mock ≥8) predicted ≥8, observed 9 → PASS_CANDIDATE. P-B2 (hardened 0 false-pass + all positives) → PASS_CANDIDATE. P-B3 → scored in transfer module (DEV-7).

## 3. Order-B requirements coverage map
schema confusion rejected (typed schema gate) · exact canonical signed/unsigned int64 as decimal strings (M1) · decoded duplicates rejected at scanner level (M2, I-JSON/RFC 8785 unique names) · finite ops (M11) · dimensions and symmetry BEFORE PSD (M3; Sylvester leading minors after symmetry gate) · source and claim binding (producer registry + claim class enum) · temporal validity (M7, plus stale bound) · recursive typed allowlist projection with drop+flag report (M8; blacklist patterns never the mechanism) · typed errors everywhere (ValidationError with code+path; zero uncaught in hardened run) · size/depth bounds (M12, MAX_BYTES 65536 / MAX_DEPTH 32) · public entrypoint exercised (both validators run through one entry). 207-style runtime check counting was NOT equated to independent hypotheses; every mutant is a distinct hypothesis with exact expected outcome.

## 4. Scope and boundary
Python/JS runtimes only; Kotlin golden-bytes cross-check NOT_RUN (no JVM in lane). Fixtures are synthetic quarantine-class; no production payloads; sensitive strings are synthetic placeholders. The hardened reference is a CANDIDATE for M05/M08 acceptance, not a production claim.

## 5. Lesson bound into interaction ledger
Self-consistent body+digest is locally undecidable (M5/M8 needed digest recomputation to isolate single defects) — the same fact that makes snapshot+digest substitution dangerous; the fix is external binding (trust store), proven in 07. This is the strongest single argument for commit-bound authority in the wire contract.
