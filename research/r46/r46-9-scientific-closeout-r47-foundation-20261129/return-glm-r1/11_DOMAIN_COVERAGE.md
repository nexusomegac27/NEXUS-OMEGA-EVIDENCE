# DOMAIN COVERAGE — R46-9 GLM R1 (contract-required file)

OBJECT = NEXUS_OMEGA_VIBE_R46_9_DOMAIN_COVERAGE_GLM_R1_20261129_R0
Contract basis: 07_RETURN_CONTRACT (order member, SHA 9fc3d4cb…): domains A-H all required, no empty domain.
Run basis: 04_RESULTS.json, acceptance ALL_PREREG_CHECKS_PASS, 36/36 witnesses PASS.

## Coverage matrix (domain -> witnesses -> verdict)

| Domain | Scope | Witnesses | Verdict |
|---|---|---|---|
| W-00 | Intake & binding | W-00a (prereg+selfdisclosure digest binding), W-00b (4 order anchors), W-00c (SHA-256/CRC32 test vectors) | PASS |
| A | Scientific core (numerics, statistics, estimation) | W-A1 exact Van-Loan Qd (scipy agreement 1.65e-16), W-A2 constructive covariance ambiguity, W-A3 residual-moment identity + class-interval structure, W-A4 affine ranks 1/3/3/4/4 + gauge invariance, W-A5 true SR covariance ops + typed failures, W-A6 NIS/NEES preconditions, W-A7 Qc00=0 oracle separation (ratio ~30001) | PASS (7/7) |
| B | Wire/protocol validators + corpus governance | W-B1 nonsymmetric-before-PSD, W-B2 negative-NIS falsifier, W-B3 unknown-clock falsifier, W-B4 observe-before-source, W-B5 nested projection, W-B6 source-identity type, W-B7 canonical parse/int64, W-B8 integrated corpus 78 cases, 0 unexplained | PASS (8/8) |
| C | Custody, events, budgets, effects | W-C1 descriptor identity (7/7 perturbations), W-C2 stable event identity, W-C3 digest-substitution quarantine, W-C4 304 no-short-circuit + mutant caught, W-C5 generation CAS with rollback non-reuse, W-C6 atomic budget (200/200 interleavings), W-C7 lost-ACK UNKNOWN | PASS (7/7) |
| D | Time, provenance, sensor statistics | W-D1 five time kinds, W-D2 mapping validity + fetch-does-not-reset-source-time, W-D3 AR(1) factor reproduction (rel 0.35% vs 5% tol), W-D4 R21 provenance classification verbatim | PASS (4/4) |
| E | Claim ledger & source budget | W-E1 ledger completeness (17 rows, rounds R46-1..R46-9, gates), W-E2 budget compliance (12/12 queries, 13 primary objects, HAC-DANIS QUARANTINE) | PASS (2/2) |
| F | Cursor integration matrix | W-F1 M01-M09 completeness + dependency sanitization, W-F2 phase gates F0-F5 with F4/F5 NOT_AUTHORIZED | PASS (2/2) |
| G | R47 manifest delta | W-G1 all 13 principles referenced, CANDIDATE-ONLY, no authority/weight claims, sealed V0 SHA cited | PASS (1/1) |
| H | Interaction learning & gates | W-H1 ledger schema/categories (6 entries, all 4 categories), W-H2 continuity-recovery candidate + gates (do_not_sum, formal_credit NONE, physical14 0/14) | PASS (2/2) |

## Contract-gate status (unchanged by this return)

- physical14 = 0/14 (no physical capture this lane; P02 PARTIAL-equivalent diagnostics remain sandbox-bound)
- canonical_negative = 0/24, quorum = 0/3, full_science = 0/10 (peer/quorum-dependent)
- do_not_sum = true; formal_gate_credit = NONE
- ALT_D ACTIVE; E23 HOLD; W1/B01-B05 OPEN (owner-dependent)
- Cursor: NONE_UNTIL_OPERATOR_CLOSEOUT; R47: PREPARED_NOT_OPENED

## Empty-domain check

None of A-H is empty: A=7, B=8, C=7, D=4, E=2, F=2, G=1, H=1..2 witnesses executed, all PASS.
