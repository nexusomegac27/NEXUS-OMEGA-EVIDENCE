# R46-9 GLM R1 — Preregistration (FROZEN BEFORE RUNNER EXECUTION)

OBJECT = NEXUS_OMEGA_VIBE_R46_9_FINAL_SCIENTIFIC_CLOSEOUT_R47_FOUNDATION_GLM_R1_20261129_R0
Frozen: 2026-11-29, before any runner execution and before any R46-9 peer-return inspection (none exists).
This preregistration binds the witness list, expectations and stack layout of the R46-9 GLM R1 return. The runner 03_WITNESSES_RUNNER.js is executed only after this file is finalized; the runner computes the SHA-256 of this file (W-00) and any later change invalidates W-00.

## Scope of execution

Deterministic sandbox only. All statistical fixtures are synthetic and seeded (LCG). All values are MODEL_CONDITIONAL or SYNTHETIC unless marked as producer observation. Historical R21 data stay historical. No physical capture, no production effect, no distributed exactly-once claims.

## Witness list (preregistered, 36 total)

### W-00 block — integrity binding (3)
- W-00a: prereg digest binding — runner computes SHA-256 of this prereg and of 00_SELF_DISCLOSURE.md; both recorded in 04_RESULTS.json.
- W-00b: intake anchors recorded — order ZIP SHA 88820e12…, manifest SHA 01198369…, order SHA b116ffe8…, R47 manifest SHA ad045baa… must appear verbatim in the runner's anchor table (ALL MATCH from 01_INTAKE_INTEGRITY.json).
- W-00c: harness sanity — own SHA-256 implementation must reproduce the known test vector abc -> ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad and the known CRC32 of "123456789" = cbf43926.

### A block — final mathematical/metrological adjudication (7)
- W-A1: exact Van-Loan Qd for A=[[0,-1],[0,0]], Qc=q_theta*I, q_theta=1e-6, dt=0.01: closed form Q00=q_theta*(dt+dt^3/3)=1.0000333333333333e-8, cross=-q_theta*dt^2/2=-5e-11. EXPECT: closed form agrees with the R8 GLM scipy reference value 1.0000333333333334e-8 within rel 1e-15; sign of cross term is NEGATIVE and model-bound. (D06 lineage; AXIOM-adjudicated.)
- W-A2: norm-moment covariance ambiguity (construction clarified 2026-11-29 pre-execution; expectation direction unchanged): construct two DISTINCT 3-axis noise models (isotropic vs. correlated/aligned construction) with IDENTICAL first two norm moments (E||x||^2, Var||x||^2 within 1e-9 relative) but materially DIFFERENT covariance matrices (relative difference > 50% in at least one entry). This demonstrates: norm moments do NOT determine the covariance (no loss-free inference). The R46-4 factor 26.746236 is RECORDED_NOT_RECONSTRUCTED (producer value, model-conditional; original construction bytes not re-derived this round, SOURCE_GAP noted).
- W-A3: residual moment-class bound (construction clarified pre-execution): verify the exact arithmetic identity gravity_residual_mean_abs = |mag_mean - 9.80665| = 0.026088001091459367 using mag_mean = 9.832738001091458 (exact to 1e-15); then demonstrate the class-interval logic: a shared-reference misalignment of magnitude delta adds a bounded shift |delta*cos(angle)| <= delta to the residual mean, so for the documented sub-family with delta <= 0.001565 the residual mean remains inside the preregistered class interval [0.026088, 0.027653]. The interval itself is RECORDED from R46-4 (upper-bound construction bytes SOURCE_GAP).
- W-A4: affine rank/gauge: the five documented construction matrices must show exact ranks 1/3/3/4/4; a gauge shift of the rotation anchor must leave all ranks unchanged. EXPECT: exact integer rank identity.
- W-A5: true SR covariance operation: Cholesky factor update/downdate must preserve symmetry and positive-definiteness through 100 random SPD downdates; clipped/invalid weights must produce a typed failure (object with status/code), never NaN silently, never jitter. EXPECT: 100/100 valid, typed failure on the injected defect.
- W-A6: NIS/NEES preconditions: negative NIS is INVALID regardless of innovation presence; NIS with null innovation evidence INVALID; NEES requires independent true state -> NOT_COMPUTED recorded for R21. EXPECT: typed rejections, no numeric output for unmet preconditions.
- W-A7: Qc00=0 model separation: with Qc00=0 the exact Q00 reduces to q_b*dt^3/3=3.333e-13; this is a DIFFERENT model oracle than q_theta=1e-6 and must not be merged into one reconciled value. EXPECT: arithmetic identities verified, model separation documented in result.

### B block — strict wire and privacy falsification (8, all EXECUTED on this runner's own fixture corpus)
- W-B1: nonsymmetric covariance matrix -> typed REJECT BEFORE PSD check.
- W-B2: negative NIS with null innovation evidence -> typed REJECT (no "OK").
- W-B3: unknown clock mapping source -> typed REJECT (no silent "OK").
- W-B4: observation time before source/capture time (future source time) -> typed INVALID.
- W-B5: nested sensitive field inside a payload object -> recursively REMOVED by typed allowlist projection (PROJECTED), no leakage at any depth.
- W-B6: source identity as a list (wrong type) -> typed error object (status/code), not an uncaught exception.
- W-B7: canonical integer handling: int64 values must round-trip as exact canonical decimal strings; duplicate decoded keys REJECTED; non-finite floats REJECTED; dimension mismatches REJECTED before parse completion.
- W-B8: corpus governance: the integrated fixture corpus (>= 69 cases from R7 lineage + R9 additions) must be fully exercised, every case must have a classified intent, and unexplained count must be 0.

### C block — end-to-end effect semantics (7)
- W-C1: canonical request descriptor binds principal/action/scope/epoch/lease/event-key/payload-digest; two descriptors differing in ANY component must produce distinct identities. EXPECT: 8/8 component perturbations detected.
- W-C2: stable event identity: the same logical event submitted under a DIFFERENT arbitrary key must still resolve to the SAME event identity and be rejected as duplicate (no second COMMITTED_LOCAL). EXPECT: single commit, second attempt -> DUPLICATE typed.
- W-C3: snapshot+digest substitution: replacing both stored body and stored digest with a synthetic fixture must be caught by an INDEPENDENT trusted expected digest from a separate custody channel. EXPECT: MISMATCH -> QUARANTINE.
- W-C4: 304 age invariant: with a real before/after source-time pair, a cache revalidation MUST run the source-time check even when a 304 is returned (no short-circuit as in the R8 producer finding). EXPECT: 304 with stale source time -> typed STALE, 304 with fresh source time -> FRESH, both paths check the source time.
- W-C5: monotone generation CAS: snapshot pointer advances only monotonically; rollback restores a prior generation without breaking monotonicity of NEW commits. EXPECT: enforced.
- W-C6: atomic budget reservation: reserve/consume/release in one transaction; a simulated crash between reserve and consume must leave exactly one of (reserved, released), never a double spend. EXPECT: 200/200 simulated interleavings correct.
- W-C7: lost ACK/timeout: an unacknowledged effect attempt must resolve UNKNOWN (typed), never auto-retry. EXPECT: UNKNOWN status emitted.

### D block — time and physical reference (4)
- W-D1: five time kinds (event, capture, receive, publish, fetch) must be structurally distinct fields with distinct semantics. EXPECT: separation enforced.
- W-D2: clock mapping validity interval: query inside interval VALID, outside -> INVALID/EXPIRED; fetch time must never reset source time. EXPECT: enforced with real before/after values.
- W-D3: AR(1) freshness decay: synthetic 6000-sample AR(1) must reproduce the R46-6 factor 2.88389 within 5% (tolerance preregistered at 5% because the lag-1 estimator standard error at n=6000 is ~3%; seeded, deterministic).
- W-D4: R21 provenance classification: recorded as DERIVED_FROM_CURSOR_PUBLIC_SAFE_AGGREGATE_NOT_RAW with nis/nees NOT_COMPUTED; no raw replay claim. EXPECT: classification recorded verbatim.

### E block — source and claim fidelity (2)
- W-E1: claim ledger completeness: 05_R46_CLAIM_LEDGER.json must contain rows for R46-1..R46-8 plus R46-9, each with evidence class, execution kind, disposition and next allowed delta; machine check of required fields.
- W-E2: source budget governance: live research must use <= 12 queries and <= 20 primary objects; every retrieval recorded with access mode; HAC-DANIS 2611.03477 stays QUARANTINE (candidate); NO_MATERIAL_DELTA allowed without forced novelty.

### F block — integration foundation (2)
- W-F1: 07_CURSOR_INTEGRATION_MATRIX.json must contain modules M01-M09, each with scientific basis, module boundary, exact input/output, acceptance + counterexample, dependencies/versions or SOURCE_GAP, rollback path, authorization state; no invented local paths.
- W-F2: phases F0-F5 present; F4/F5 marked NOT_AUTHORIZED; CURSOR_FINAL_ORDER = NOT_YET_ISSUED; no instruction to Cursor inside this return.

### G block — R47 manifest review (1)
- W-G1: 08_R47_MANIFEST_DELTA.md must reference all 13 principles of R47 V0 (verified against the sealed SHA ad045baa…), every proposed change must be CANDIDATE-only, no authority/weight/persistence claims, each rule with minimum falsifier.

### H block — closure and interaction learning (2)
- W-H1: 09_INTERACTION_LEARNING_LEDGER.json entries must each carry category in {POSITIVE, NEGATIVE, INSPIRATION_ONLY, CONFLICT}, exact evidence, interpretation vs observation, proposed rule or NONE, falsifier/regression, review status.
- W-H2: continuity recovery rule candidate (repository-anchored rehash before conversation reconstruction) must be present as CANDIDATE with regression and independent reviewer status; do_not_sum=true; formal_gate_credit=NONE recorded.

## Acceptance criterion

ALL_PREREG_CHECKS_PASS iff every witness above yields PASS (typed failures where preregistered are PASS for the check itself). Any FAIL must be reported verbatim in 04_RESULTS.json with divergence class. Deviations from prereg, if any, must be listed in the deviations section of 04_RESULTS.json before any other content is produced from the run.

## Deviations registered at freeze time

- D9-01: The R8 GLM runner executed inside a TypeScript sandbox rather than Node; runtime/downdate counts differ from the R8 GLM values and match AXIOM's replay in magnitude (documented, predicates unaffected). For R46-9 the runner is executed in the same sandbox; runtime figures are sandbox-specific, not comparable across runtimes.
- D9-02: Fixture corpus counting rule: R7's 69 cases are represented by an equivalent seeded subset of >= 69 cases rebuilt inside this runner (original R7 corpus bytes are not re-fetched this round; SOURCE_GAP for byte-exact reuse, noted in 10_SOURCES.md).
