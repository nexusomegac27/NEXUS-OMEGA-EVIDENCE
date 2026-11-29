# Domain Coverage A–H — R46-9 GLM-R1

OBJECT=NEXUS_OMEGA_R46_9_GLM_R1_DOMAIN_COVERAGE_20261129_R0
Contract: all eight domains required; statuses from allowed set {PASS_CANDIDATE, PARTIAL, NOT_RUN, HOLD, REJECT, NO_MATERIAL_DELTA}.

| Domain | Status | Coverage summary | Executed vs design | Detailed in |
|---|---|---|---|---|
| A — Final math/metrology adjudication | PASS_CANDIDATE | Qd oracle non-identity proven EXACTLY (ratio 30001, exact rational); D06 1-ULP recording artifact corrected (own record); NIS/NEES precondition taxonomy consolidated; asymmetric-before-PSD gate fixed in hardened reference | EXECUTED (exact rational + double repro) | 04 §2, §6; 13 runner |
| B — Final strict wire/privacy falsification | PASS_CANDIDATE | 12/12 one-defect mutants meet expectations in hardened reference; mock-style reconstruction false-passes 9/12 + 1 uncaught TypeError; 4/4 positives accepted both (non-vacuity) | EXECUTED (Node v24.22.3) | 06; 13 |
| C — End-to-end transfer/effect evidence | PASS_CANDIDATE | 11 falsifiers executed against hardened local reference: descriptor-bound auth, fresh-key conflict, trust-store anti-substitution, real 304 age invariant (+ dynamic tautology repro), lost-ACK UNKNOWN→reconcilable, SIGKILL rollback/recovery, real generation-CAS, atomic budget 8/64, RFC 9530 digest policy | EXECUTED (Python 3.12, loopback+SQLite+own SIGKILL children) | 07; 13 |
| D — Time and physical reference | PARTIAL | Consolidation complete with source pins; no new capture (governance); clock-manipulation literature (Time-anchor FSI 2026, Google TrustedTime) added as candidates; stationary-run design constraints restated; Kotlin/device runtimes NOT_RUN | CONSOLIDATED + live additions; physical NOT_RUN by order | 08 |
| E — Source/claim fidelity | PASS_CANDIDATE | 12/12 queries, 15 objects ≤20, 7-day window honored; HAC-DANIS arXiv 2611.03477 VERIFIED primary (material delta); CVE-2026-116630 corroborates 304 invariant (index-level, quarantined); NIST AI RMF status pinned; 2 SOURCE_GAPs; full R46 claim ledger delivered | EXECUTED | 09; 05_CLAIM_LEDGER.json |
| F — Cursor integration matrix | PARTIAL (by design) | All 9 modules filled with 8 contract elements; PFV private paths = SOURCE_GAP (no access); Kotlin golden-bytes = NOT_RUN; PREPARED_NOT_DISPATCHED honored; no Cursor contact | DESIGNED with exact public pins + SOURCE_GAPs | 10 |
| G — R47 manifest review delta | PASS_CANDIDATE | 7 evidence-bound amendment proposals, incl. 2 new principles (integration-readiness labels; acceptance-test falsification); V0 bytes untouched | REVIEWED + DELTA | 11 |
| H — Self-reflection/interaction learning | PASS_CANDIDATE | 10-entry interaction ledger (POSITIVE/NEGATIVE/INSPIRATION_ONLY/CONFLICT); candidate rule WITH executable regression + reviewer=AXIOM pending; self-corrections DEV-1..7 append-only | EXECUTED | 12 |

Holds and unchanged gates: physical14=0/14, canonical_negative=0/24, quorum=0/3, full_science=0/10, ALT_D ACTIVE, E23 HOLD, W1/B01-B05 OPEN, BODYTWIN_VALIDATED=NO, formal credit NONE, DO_NOT_SUM=TRUE.

Cross-domain rule kept: no aggregate gate inflation; 207-style runtime check counts never equated to independent hypotheses; hardcoded PASS never credited as execution.
