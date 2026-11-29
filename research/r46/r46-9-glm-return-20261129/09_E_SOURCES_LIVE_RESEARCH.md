# E — Sources, Live Research & Claim Fidelity — GLM-R1

OBJECT=NEXUS_OMEGA_R46_9_GLM_R1_SOURCES_LIVE_20261129_R0
WINDOW=2026-11-22..2026-11-29 priority (7-day), expansion to Oct/Nov 2026 as needed
BUDGET_USE=12/12 queries · 15 objects touched (≤20) · 1 transient retry (arXiv export route, successful) · 0 paid calls
RESULT=NO_MATERIAL_DELTA REJECTED — genuine material deltas exist (F-E1, F-Q, CVE corroboration); no forced novelty beyond them.

## 1. Primary sources directly fetched this lane (EXECUTED)
- S1 arXiv 2611.03477v1 — "A heteroskedasticity and autocorrelation consistent test for process noise calibration of Kalman filters in multi-sensor orbit determination", Malaver/Montilla/Vazquez, submitted 2026-11-02 17:18:03 UTC, physics.space-ph, DOI 10.48550/arXiv.2611.03477. HAC-DANIS evaluates process-noise calibration from the innovation sequence WITHOUT ground truth; rejects miscalibrated configurations (8/8 in paper context; UKF on simulated observations). NEXUS relevance: NIS acceptance must use full-sequence statistics; equal mean alone is no certificate. Upgrades R46-8 "candidate not integrated" to INTEGRATED_ANCHOR.
- S2 arXiv 2610.14773v1 — "An Unscented PrO Kalman Filter", Dan Kean, Zheyang Shen, Chris. J. Oates, submitted 2026-10-10, stat.ME. Filtering when the true data-generating process is not in the model class; unscented propagation; UKF-PrO(+), Lorenz96 evaluation. NEXUS relevance: model-conditional framing of all R46 fusion results; candidate method anchor for R47 robustness studies. INSPIRATION/METHOD, no transfer claim.
- S3 NIST AI RMF page (nist.gov/itl/ai-risk-management-framework), fetched 2026-11-29: AI RMF 1.0 (2023-01-26) current; GenAI Profile NIST-AI-600-1 (2024-07-26); concept note for an AI RMF Profile on Trustworthy AI in Critical Infrastructure (2026-04-07); revision underway per White House AI Action Plan. NEXUS relevance: R47 governance references remain valid; monitor revision, no certification claim.

## 2. Index-level candidates (SEARCH_INDEX_LEVEL — quarantined, primary not obtained)
- S4 CVE-2026-116630 (undici): "a conditional request can be validated by a 304"; fixed in undici 7.30.2/8.12.4. NVD page JS-empty and MITRE converter errored this lane → SOURCE_GAP on the primary record. Corroborates F-C2 (304 invariant is a real defect class in major HTTP clients). Quarantine until primary record available.
- S5 RFC 9530 history (datatracker): verified errata 2024-10-29; metadata sync 2026-05-20; no content update since → NO_MATERIAL_DELTA for the RFC.
- S6 RFC 8785 cross-runtime note (community TIL, unverified): JS vs Python canonical ordering divergence for keys above U+FFFF (UTF-16 code-unit vs code-point ordering). Relevance: canonical descriptors must pin the ordering; my fixtures use ASCII keys only (no divergence in scope). CANDIDATE for M05 contract text after primary verification against RFC 8785 §3.2.3 (which mandates UTF-16 code unit ordering — JS default sort matches; Python sort_keys does NOT above U+FFFF).
- S7 "Time-anchor" FSI Digital Investigation 58:302191 (Sept 2026) — clock manipulation detection (see 08).
- S8 Google TrustedTime API — infrastructure-anchored time (see 08).
- S9 Nature d41586-026-00965-3 "More self-reflection in research…" — timed out this lane; index-level only; ties to H/R47 replication-games metrics.
- S10 Tyner et al. 2026: 55.1% social-science replication rate (index-level) — contextual anchor for R47 measured-replication expectations; no claim transfer.
- S11 NIH 2026 "Gold Standard Science" agency-wide replication push (index-level) — governance context for R47 metrics section.
- S12-15 UKF application papers (PV storage 2026-11-23; NUV-RDUKF under cyberattack; tensor UKF IoV; NIS-validated QCREKF IOP ae6a06) — adjacent method landscape; no direct NEXUS delta; recorded for landscape completeness.

## 3. Conflicting source resolution
"Moltbook" post claiming "NIST released an updated AI RMF version November 2026" is NOT confirmed by the primary NIST page (S3) → classified UNVERIFIED_SECONDARY_CLAIM, superseded by S3. Lesson recorded (12): primary-page pinning resolves secondary-source conflicts cheaply.

## 4. R46 claim fidelity statement
Execution kinds are labeled per claim in 05_CLAIM_LEDGER.json; producer claims never carry executed weight; search-index items never carry primary weight; hashes recorded where bytes were actually fetched (this repo's own artifacts) else UNKNOWN — no fabricated digests.
