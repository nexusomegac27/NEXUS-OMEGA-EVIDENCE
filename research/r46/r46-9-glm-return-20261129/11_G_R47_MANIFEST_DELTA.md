# G — R47 Scientific Manifest Review Delta (Deliverable 3 of 3) — GLM-R1

OBJECT=NEXUS_OMEGA_R46_9_GLM_R1_R47_MANIFEST_DELTA_20261129_R0
RULE=Evidence-bound proposals only; R47 V0 (sha256 ad045baa3620cd260f9ebdbe59b4d14abe0b18a0deca38106b8a9705a2a5378d) remains byte-identical; nothing silently written into V0. R47 stays PREPARED_NOT_OPENED.

## Proposed deltas (each with minimum source and test)
- D1 NEW PRINCIPLE XIV "Integration-readiness labeling": every integration-facing claim carries exactly one label EXECUTED_LOCAL_EVIDENCE / TEST_DESIGN / PRODUCER_CLAIM / SOURCE_GAP. Source: R46-8 adjudicated defect (hardcoded True accepted as verification) + this lane's mutant false-pass quantification. Minimum test: label-presence check over matrix rows (executable: parse matrix, assert label per row).
- D2 NEW PRINCIPLE XV "Acceptance-test falsification before suite credit": any PASS count without a reported one-defect false-pass rate on a blinded mutant corpus gets no integration credit. Source: F-B1 (9/12 mock false-pass vs 30/30 headline). Minimum test: false-pass-rate field must exist and be <100% of mutants rejected for credit.
- D3 PRINCIPLE IV extension: preregistrations must freeze exact expected outcomes (numbers/codes), not directions only. Source: this lane's E1..E4 exact expectations; DEV-5 shows fixture-level ambiguity costs reruns.
- D4 PRINCIPLE VII extension: "independent expected state" must live in a separate write domain (trust store) — self-consistent body+digest is locally undecidable (M5/M8 lesson; C3 TAMPERED proof). Minimum test: C3 falsifier.
- D5 PRINCIPLE IX extension: access ladder made explicit — PRIMARY_FETCHED > INDEX_LEVEL_QUARANTINE > UNVERIFIED_SECONDARY; conflicts resolve by primary pinning (NIST case S3 vs moltbook claim). Minimum test: source register schema validation.
- D6 PRINCIPLE X/VIII clarification: metric definitions (06 §8) gain two measurable fields now: false-pass-rate on blinded mutants; correction latency (seal→correction commit in artifact history). No efficiency claims until measured (still held).
- D7 LINEAGE completion in §III/VII: R46 lineage R1–R9 closed-form summary (05_CLAIM_LEDGER.json) becomes the canonical appendix source for the final supplement after AXIOM adjudication; continuity-recovery rule candidate (order §5.2) stays OUTSIDE the manifest until independently reviewed — consistent with its CANDIDATE_OBSERVED_CASE_01 state.

## Explicitly NOT proposed
No gate relaxation; no physical/live permission changes; no model rankings; no efficiency assertions; no silent V0 edits.

## R47 hypotheses/priorities (from order G, refined by this return)
(1) measure false-pass rates as first-class replication metric; (2) Kotlin golden-bytes completion for M05; (3) HAC-DANIS-style full-sequence innovation tests on synthetic NEXUS filters (S1 method, properly attributed, before any physical use); (4) UTF-16-ordering canonical descriptor cross-runtime test (S6 verified against RFC 8785 first); (5) TrustedTime as registry source-kind evaluation (S8). None of these opens or authorizes R47 by themselves.
