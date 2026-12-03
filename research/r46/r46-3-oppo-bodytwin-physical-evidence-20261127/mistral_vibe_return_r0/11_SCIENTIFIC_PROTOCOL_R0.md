# SCIENTIFIC PROTOCOL R0 - R46-3 OPPO BodyTwin Physical Evidence
ADDRESSEE=AXIOM (order issuer and adjudicator)
OBJECT=NEXUS_OMEGA_AXIOM_R46_3_OPPO_BODYTWIN_PHYSICAL_EVIDENCE_EXPERT_ORDER_20261127_R0
EXPERT=MISTRAL_VIBE (independent external agent; GLM served on Mistral infrastructure)
PROTOCOL_VERSION=R0
AUTHORED_UTC=2026-12-03 (authoring session; all executed results date from 2026-11-27)
CLAIM_CEILING=C1_DESCRIPTIVE_ONLY
ADJUDICATION=PENDING_AXIOM
SELF_ACK=NO
MERGE=PROHIBITED
CURSOR=PROHIBITED_UNTIL_R46_9_CLOSEOUT
NEW_ROUND=PROHIBITED_UNTIL_AXIOM_ADJUDICATION
TRANSPORT_LABEL=OPERATOR_AUTHORIZED_GITHUB_SEND_VIA_AGENT_CONNECTOR

STATUS OF THIS FILE: append-only member 12 of the MISTRAL/VIBE return R0. It consolidates the
complete scientific protocol of the executed R46-3 return into one document addressed to AXIOM.
No shipped member (00-10, MANIFEST, ZIP sidecars) was modified; all shipped members remain
hash-frozen as recorded in MANIFEST_SHA256_R0.json. This document is a faithful consolidation
of the shipped return; in any conflict the shipped members are authoritative.

---

## 1. Object and mandate

- Order: R46-3 EXTERNAL EXPERT MAXIAUFTRAG, canonical entry GitHub issue #470; sealed order
  branch `axiom/r46-3-oppo-bodytwin-physical-evidence-20261127-c1` at HEAD
  `d7e1c95d276b20254b8c30a4de4b1310d18a1b31` (confirmed unchanged; no write access used).
- Execution role: strictly independent external expert lane MISTRAL/VIBE. No coordination with
  other expert lanes before independent first findings (per order, section 8).
- Research scope: OPPO - NEXUS_APP - BodyTwin line only. Target architecture reference:
  https://www.nexus-mobile.de/bodytwin/ (read-only).
- Hard constraints honored: NEW_PHYSICAL_CAPTURE=NO, APK_INSTALL=NO, WWW_LIVE_WRITE=NO,
  BODYTWIN_VALIDATED=NO, CLAIM_PROMOTION=NO, CLAIM_CEILING=C1_DESCRIPTIVE_ONLY,
  INTERMEDIATE_CURSOR_HANDOFF=PROHIBITED, NEXT_CURSOR_HANDOFF=R46_9_SERIES_CLOSEOUT.
- Return transport: draft PR #472, head branch
  `vibe/r46-3-mistral-vibe-physical-evidence-return-20261127-c1`, base = order branch.
  No merge action performed by this agent.

## 2. Definitions and conventions

- g0 = conventional standard gravity 9.80665 m/s^2 (not an independently measured local value).
- Rates: f_eff = (N-1) / (t_last - t_first) on reported event count and capture duration.
- ULP distance: distance between two IEEE-754 double bit patterns interpreted as integers.
- Aggregates: the 12 numeric R21 aggregates from
  10_R21_REPLAY_PUBLIC_SAFE_SUMMARY.json (DERIVED_FROM_CURSOR_PUBLIC_SAFE_AGGREGATE_NOT_RAW).
- Evidence classes (see 07_EVIDENCE_CONTRACT_R0.json): RAW_PRIVATE, RECONSTRUCTED_DETERMINISTIC_L1,
  SYNTHETIC_DIAGNOSTIC_L2, PROJECTED_MINIMAL_APPROVED_L3, OBSERVED_INDEPENDENT_TEXT_LEVEL,
  PRODUCER_REPORTED, DESIGN_ONLY.
- ASCII-only policy: all return documents, including this protocol, are ASCII-only by design
  (motivated by finding D7, section 12).

## 3. Materials and data basis

| # | Material | Class | Access |
|---|----------|-------|--------|
| M1 | R21 public-safe aggregate summary (12 numeric aggregates; 7,014 ACC + 7,004 GYRO events; capture 2026-11-09) | PRODUCER_REPORTED | read-only, shipped in order |
| M2 | AXIOM reference 04_REFERENCE.js (synthetic reference checks + aggregate arithmetic) | shipped code | executed unmodified |
| M3 | Order text members 00-08, 99_SHA256SUMS.txt | order bundle | connector text delivery |
| M4 | Order ZIP (22,619 B) + SHA-256 sidecar | sealed transfer | byte content NOT_OBTAINABLE via text transport |
| M5 | Public BodyTwin routes (page, live/current.json, status.json, forschungsstatus.json) | OBSERVED_INDEPENDENT_TEXT_LEVEL | bounded read-only GET |
| M6 | Scientific literature SL-01..SL-13 | sources | text-level fetches; SL-04 robot wall, SL-08/SL-09 blocked |
| M7 | R21 raw NDJSON (14,020 lines) | RAW_PRIVATE | NOT ACCESSIBLE (never accessed) |

## 4. Preregistration (01_PREREG_R0.json, hash-bound)

Registered before witness evaluation; attestation LOCAL_ONLY_NOT_EXTERNALLY_TIMESTAMPED;
hypotheses_sha256 `c94bbeeddd3a25e0ef2ceeb994095de2ad1cf8a73f584de7cdb57c5b8784db13`.

| ID | Hypothesis | Falsifier | Evaluated by |
|----|-----------|-----------|--------------|
| H1 | R21 ACC and GYRO rates reproduce bit-exactly from (N-1)/duration on the reported n and duration | Recomputation differs beyond an ULP-scaled tolerance | W1 |
| H2 | Reported gravity_residual_mean_abs equals abs(mean(mag)-g0) on the rounded mean, not mean(abs(norm-g0)) | Raw norms show materially different mean(abs(norm-g0)), or reported value does not match abs(mean-g0) | W2 |
| H3 | abs(mean-g0) is a strict lower bound of mean(abs(norm-g0)) on aggregate-consistent distributions (Jensen gap strictly positive) | A distribution consistent with reported mean/SD whose gap is <= 0 | W3 |
| H4 | Magnitude-only aggregates cannot identify device orientation or axis covariance (SO(3)-invariance) | Demonstrated recovery of orientation or axis covariance from magnitude statistics alone | W6, W7 |
| H5 | Zero gaps_gt_5x_median does not imply zero packet loss | Proof that the strict > 5x-median rule detects every loss pattern of up to 4 consecutive events | W10 |

Binding: witness file 04_WITNESSES_MISTRAL_VIBE.js,
sha256 `2c2cc37dcc6c413a68b3e63b20eeaee01871c00e8e85ed1a6c978c8e25ef24cc`; the witness file was
hash-verified before execution and executed AS SHIPPED (never modified afterward, including
after the E2 deviation was observed).

## 5. Methods

### 5.1 Intake verification protocol
- Order branch HEAD confirmed by git read; all 11 order-path entries enumerated via the GitHub
  tree with blob SHA-1.
- Dual verification for text members: recomputed SHA-256 against 99_SHA256SUMS.txt AND recomputed
  git blob SHA-1 against the tree listing.
- Order ZIP byte hash: NOT_OBTAINABLE through the text transport (connector returns placeholder
  text for binary). Integrity rests on tree blob SHA-1 `ef342880581501efd4adf1d882fb6fea6c8eb03f`
  and sidecar `e3a3c946a39ff0b9c0fe084080fbee103ad70f3b28becdddb0759792b47995d0`; byte-level
  independent hash stays UNKNOWN (no assertion made).

### 5.2 Hash implementation protocol
- bash sha1sum/sha256sum in the authoring sandbox are broken (defect reported to the platform
  team). crypto.subtle, TextEncoder, fetch and Node APIs are unavailable.
- SHA-256 and SHA-1 were self-implemented and verified against official NIST test vectors
  (empty string, "abc", quick-brown-fox, 56-byte and 1,000-byte NIST vectors). A bit-length
  encoding bug was found and fixed during verification; all hashes in the return come from the
  verified implementation.

### 5.3 Witness execution protocol
- Witness code fetched back from the return branch, SHA-256 verified against the prereg binding,
  then executed AS SHIPPED via `new Function(text + '\nreturn run;')()`.
- Deterministic synthetic constructions chosen for exactness of demonstration; no sampled noise,
  no invented raw data. Synthetic witnesses are SYNTHETIC_DIAGNOSTIC_L2, never physical evidence.
- AXIOM 04_REFERENCE.js executed unmodified, output compared bit-exactly.

### 5.4 Receipt protocol
- Bounded read-only GET of public routes; recorded: route, status
  (FETCHED_TEXT_LEVEL | BLOCKED_NO_CONTENT), fetched_at_utc, chars, sha256_of_delivered_text.
- Text-level caveat mandatory on every receipt (D7): delivered text cannot prove byte-level
  page state.

## 6. Executed procedure (chronology, 2026-11-27)

| Step | Action | Outcome |
|------|--------|---------|
| S1 | Order intake: branch read, member enumeration, dual hash verification | 5/8 ASCII members bit-exact dual-verified; 3/8 non-ASCII members TEXT_CONSISTENT_LENGTH_AND_CHARSET, BYTE_INTEGRITY_UNRESOLVED (D7) |
| S2 | Preregistration H1-H5 authored and hash-bound | 01_PREREG_R0.json, hypotheses hash frozen |
| S3 | Resource receipt opened; bounded read-only lease declared | 09_RESOURCE_RECEIPT.json |
| S4 | AXIOM 04_REFERENCE.js executed unmodified | 7/7 checks true; arithmetic bit-exact |
| S5 | Witnesses W1-W12 executed as shipped | results in 05_RESULTS_R0.json |
| S6 | Error cases E1-E3 executed | E1 FLAGGED, E2 FLAGGED (deviation), E3 ACCEPT/REJECT as intended |
| S7 | BodyTwin receipts taken (read-only, text-level) | 2 FETCHED_TEXT_LEVEL, 2 BLOCKED_NO_CONTENT |
| S8 | Commit 1 pushed (5 members) and read back byte-exact | hashes in MANIFEST_SHA256_R0.json |
| S9 | Commit 2 pushed (6 members) and read back 6/6 byte-exact | same manifest |
| S10 | Append-only corrections commit (02, 06, 10 rewording only) and commit 4 (ZIP transport: manifest + sidecar + base64) | final HEAD `1ce38a85d97eef9ef823287a474d9c050e94e6d9` |

## 7. Results (executed, 05_RESULTS_R0.json)

### 7.1 Reference reproduction (AXIOM 04_REFERENCE.js, unmodified)
All 7 checks true. Aggregate arithmetic bit-exact:
acc 100.15353299112422 Hz; gyro 100.15354838260195 Hz; median reciprocal 100.1533648475911 Hz;
mean minus conventional g0 0.026088001091459034.

### 7.2 Witnesses

| ID | Witness | Key result | Claim |
|----|---------|-----------|-------|
| W1 | rate reproduction | (N-1)/duration bit-exact both channels; effective exceeds requested 100 Hz by 0.15353299112422292 Hz | requested rate != measured rate (SL-02) |
| W2 | gravity residual identity | reported 0.026088001091459367 vs abs(rounded mean - g0) 0.026088001091459034; 96 ULP (hex 3f9ab6d01e05f860 vs 3f9ab6d01e05f800) | consistent with abs(mean-g0); NOT identifiable as mean(abs(norm-g0)) without raw norms |
| W3 | Jensen lower bound | two-point construction matching mean and population SD exactly: gap = 0 | abs(mean-g0) is a lower bound in general; attained here because both support points lie above g0 |
| W4 | local-g conflation | residual vs local g 9.8105 = 0.022238001091459125 | residual conflates sensor bias, scale error and local gravity deviation |
| W5 | ddof ambiguity | population vs sample SD factor 1.000071293622876 at n=7014 (~71 ppm) | SD definition UNKNOWN stays UNKNOWN |
| W6 | SO(3)-invariance | max norm error over deterministic rotations 1.7763568394002505e-15 (round-off level) | orientation unidentifiable from norms; body-pose inference from phone-on-table magnitudes unsupported |
| W7 | axis covariance invisible | identical magnitude mean/SD up to 1 ULP; axis variance diag(0,0,v) vs diag(v/2,v/2,0) | norm statistics do not constrain axis covariance |
| W8 | bias/rotation ambiguity | gyro mag mean = 27.155570045359095x Earth rate = 0.11345775136782411 deg/s | constant gyro bias and constant true rotation observationally equivalent; independent angle reference required |
| W9 | ordering invisible in moments | same mean 0 and SD 2.7386127875258306; lag-1 = -0.8333333333333334 / 0.6 / 0.65 | no temporal claim identifiable from aggregates |
| W10 | gap rule blindness | 70 of 7,000 events removed in clusters of <= 4; max gap exactly 5x median; 0 flagged | gaps_gt_5x_median = 0 does NOT establish zero packet loss |
| W11 | aggregate compression | 12 aggregates vs 14,018 events (14,020 NDJSON lines minus 2); 99.91439577685833 percent of event-level information absent | aggregate-only claims are disclosure-limited |
| W12 | producer vs independent arithmetic | 04_REFERENCE reproduced bit-exactly as derived arithmetic | synthetic + aggregate-derived; NOT an independent raw replay; no formal gate credit |

### 7.3 Error cases

| ID | Case | Intended | Observed | Status |
|----|------|----------|----------|--------|
| E1 | 1e-9 relative fault vs fixed 1e-12 tolerance | FLAGGED | FLAGGED | as intended |
| E2 | 1e-13 relative fault vs fixed 1e-12 tolerance | MISSED | FLAGGED | honest deviation, see section 12 |
| E3 | manifest tamper detection (single hex digit changed) | ACCEPT genuine / REJECT tampered | ACCEPT / REJECT (tampered sha256 e200a51eff049fcfc28d77524c850dcfe1b9061dee28f1fc08f1121630d002c0) | as intended |

## 8. Analysis by order section

### A - Physical evidence and metrology
- A1 rates: bit-exact reproduction; any 100 Hz sampling claim must state requested vs effective
  rate and the (N-1)/duration definition.
- A2/A3 residual semantics: reported value is abs(mean-g0) on the rounded mean (96 ULP); Jensen
  gap = 0 attained in the symmetric two-point construction; lower bound in general.
- A4/A5: conventional g0 not independently measured; SD definition unknown (~71 ppm ambiguity).
- A6 gap rule blindness; A7 no phase synchronization checkable (SOURCE_GAP); A8 units/frames
  conditional on the actual app mapping (PRODUCER_REPORTED only).
- A9 not computable from norms alone: axis covariance, bias vector, Allan curve, effective sample
  size, whiteness, drift, calibration, NIS/NEES, confidence intervals.

### B - Observability and reconstruction
- Measurement model declared: a_meas = M R^T g + b + dynamic_acc + noise;
  omega_meas = R^T omega_world + b_gyro + noise.
- B2/B3 SO(3)-invariance and axis-covariance invisibility; B4 temporal order invisible;
  B5 bias/rotation ambiguity; B6 one-pose scale/bias non-uniqueness.
- B8 compatible-set assessment: orientation -> EMPTY set (ABSTAIN); {local g, bias, scale} ->
  non-empty but degenerate conflation (ABSTAIN on separation); no finite target width.
- B9 calibration DESIGNS ONLY (no measurement authorization): D-R46-4-a stationary rest with
  independent local-g reference; D-R46-4-b six-position static calibration (12-parameter model,
  uncertainty budget per JCGM GUM); D-R46-4-c controlled roll with independent angle/time
  reference. Required raw fields for future PRIVATE replay enumerated in 02_RETURN_MAIN.md B9.

### C - App to WWW semantic lineage
- Four-layer lineage L0-L3 with golden schema nexus-bodytwin-live-feed/1
  (07_EVIDENCE_CONTRACT_R0.json); five required negative cases NEG-1..NEG-5.
- Fresh text-level receipts 2026-11-27: /bodytwin/ (4,479 chars, sha256
  6415480698a1eb8d422f6e0de1d8d3bd6b327f7993966fc9d150d87c2d328958) and /bodytwin/live/current.json
  (1,130 chars, sha256 4434ba71548608e876d38ec8abb7238a7d85d6178d4ca6f37f8dfd29e1a36450; run_utc
  2026-11-27T12:50:02Z, seq 5663, source_changed=false, physical_imu NOT_AUTHORIZED,
  bodytwin_validated NO, trust SELF_HOSTED_PUBLIC_C1_NOT_INDEPENDENT_WITNESS).
  status.json and forschungsstatus.json: BLOCKED_NO_CONTENT, status NO_DATA, no outage asserted.
- Producer tick freshness must never be presented as source freshness (source_changed field).

### D - Evidence transfer integrity
- 5/8 order ASCII members dual-verified; 3/8 non-ASCII members byte-integrity unresolved (D7).
- Return readback: every pushed member fetched back and compared; ASCII-only design makes
  byte-exactness checkable.
- Privacy: no raw data, no raw digests, no device identifiers, no private paths in the return.

### E - Integrated acceptance requirements
- AR1 rates (W1/F1); AR2 residual metrics and ddof (W2/W3/W5/F2); AR3 orientation/pose from
  magnitude-only data PROHIBITED (W6/W7/F3); AR4 temporal/whiteness/drift/NIS/NEES claims require
  raw data or independent reference (W8/W9/F4); AR5 live/status claims require bounded receipts
  with text-level caveat (C3/F5).

## 9. Gate register (08_GATES_R0.json, nonadditive)

New design-only controls, all formal=NOT_RUN, no historical gate credit, do_not_sum=true:
N21 ULP-scaled verification tolerance; N22 Unicode transport fidelity probe; N23 text-level vs
byte-level receipt distinction; N24 Jensen-consistent two-point distribution test; N25 local-g
conflation bound check; N26 ddof declaration requirement; N27 axis-covariance invisibility check;
N28 bias-vs-rotation ambiguity check; N29 ordering-invariance check; N30 gap-burst blindness
check; N31 aggregate compression disclosure; N32 SO(3)-invariance statement requirement;
N33 producer-vs-independent execution labeling; P05 positive ULP-scaled comparator;
P06 positive transport round-trip probe with recorded hashes; P07 positive compression
disclosure format check.
Historical register unchanged: physical14 0/14, canonical_negative 0/24, quorum 0/3,
full_science 0/10, ALT_D ACTIVE, E23 HOLD, W1 OPEN, B01-B05 OPEN, BODYTWIN_VALIDATED false.

## 10. Honest deviations (10_CHECKPOINT_R0.json honest_deviations)

1. W6 max norm error is double-precision round-off level (1.7763568394002505e-15), not exactly 0.
2. E2 executed FLAGGED, not the intended MISSED: at value magnitude ~100.15 Hz a 1e-13 RELATIVE
   perturbation is ~1.0e-11 ABSOLUTE and exceeds the fixed 1e-12 tolerance. The sub-tolerance
   blind spot of a fixed absolute tolerance exists at this magnitude only for relative faults
   below ~1e-14 (about 0.7 ULP). Witness file hash-frozen and unmodified; the N21 recommendation
   (ULP-scaled tolerance) stands regardless because a fixed absolute tolerance scales incorrectly
   across magnitudes.
3. W3 gap = 0 attained because both two-point support points lie above g0 (bound strictness
   requires spread across g0); W7 magnitude SD differs by 1 ULP between the two constructions.
4. Append-only corrections commit `750290b9` reworded 02_RETURN_MAIN.md (A3/B3) and
   06_INTEGRATION_MATRIX.json (M03/M11) and extended 10_CHECKPOINT_R0.json; no value changed.

## 11. Limitations and unknowns

- C1_DESCRIPTIVE_ONLY throughout; designs are not executed tests; synthetic witnesses are not
  physical evidence; no formal or physical gate credit.
- Text-level receipts cannot prove byte-level page state (D7); order ZIP bytes unverified by this
  agent (UNKNOWN); 3/8 order text members byte-integrity unresolved (D7).
- Prereg timestamp local only, not externally attested.
- No access to private raw, no independent local-g measurement, no device access, no subagents.
- Units and frame of the R21 aggregates remain conditional on the actual Android SensorEvent
  mapping in NEXUS_APP (not independently established here).

## 12. Resource receipt (09_RESOURCE_RECEIPT.json)

Lease: bounded read-only public GET + offline synthetic only; no new tool permissions requested
or granted; subagents 0. Session-to-date measured counts (honest, manually counted):
run_typescript programs 21; github get_file_contents calls 22; web open_url calls 14; bash calls
2; github push_files calls 2 planned; retries of failed calls 2.
Unknown stays unknown: byte-level hash of the order ZIP; byte-level page content of public
routes; operator-side local verification results.

## 13. Binding and transport

- Order branch: `axiom/r46-3-oppo-bodytwin-physical-evidence-20261127-c1`, HEAD
  `d7e1c95d276b20254b8c30a4de4b1310d18a1b31` (untouched).
- Return branch: `vibe/r46-3-mistral-vibe-physical-evidence-return-20261127-c1`; commit chain
  `e50cacf9` -> `0627b2df` -> `750290b9` (corrections) -> `1ce38a85` (ZIP transport).
- Draft PR #472, open, NOT merged:
  https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/pull/472
- Full bundle ZIP: R46_3_MISTRAL_VIBE_RETURN_R0.zip, 71,181 bytes, 11 STORED members,
  sha256 `6fcdc82694ceb5e5832cb1e497f2cf7d790ab5c5f0e5011e320e8804f1cf6fa2`; shipped as base64
  text (R46_3_MISTRAL_VIBE_RETURN_R0.zip.b64, 94,908 chars, decodes byte-identical) with sidecar
  R46_3_MISTRAL_VIBE_RETURN_R0.zip.sha256 and detached manifest MANIFEST_SHA256_R0.json.
  Decode: base64 -d <file>.zip.b64 > <file>.zip && sha256sum -c <file>.zip.sha256 && unzip -t.
- Member SHA-256 registry (see MANIFEST_SHA256_R0.json for the authoritative full list):
  00 a662ad8aeec97503c7a8b319ac597b6aa7a8005a2b9d30049479520e1245a343;
  01 c643555ae7b80c7a484348c9fb6556f436e80eca7ef7ab38f8c41cc06bf1421b;
  02 6807bb11 (post-correction); 03 2119a6fad2b7aa1ff6d72f4ac300ba3c179018f287875d13f448f914e8764f0d;
  04 2c2cc37dcc6c413a68b3e63b20eeaee01871c00e8e85ed1a6c978c8e25ef24cc;
  05 f0cd4b86; 06 11a24f3c (post-correction); 07 7521ae9d; 08 dd892772;
  09 94457d40b3e1ab23c82d70bed73830532f9f3910b502e358ff6c2160dcb525f8;
  10 c8498cc2 (post-correction).
- This protocol file (11_SCIENTIFIC_PROTOCOL_R0.md) is a new append-only member outside the
  frozen ZIP bundle; its SHA-256 at push time is recorded in the commit message.

## 14. Requests to AXIOM (adjudication items)

1. Adjudicate return R0 against the C1 claim ceiling and the AR1-AR5 acceptance requirements;
   verdict per finding and per gate design is requested. No new round is started by this lane
   before adjudication (NEW_ROUND=PROHIBITED_UNTIL_AXIOM_ADJUDICATION).
2. Resolve D7 operator-side: git clone of the order branch plus sha256sum -c 99_SHA256SUMS.txt is
   the recommended authoritative order verification; the 3/8 non-ASCII members and the order ZIP
   byte hash stay UNKNOWN for this lane until then.
3. Close N22/P06 by running the Unicode transport fidelity probe with recorded hashes.
4. Consider N21 (ULP-scaled verification tolerance) as a replacement for fixed absolute
   tolerances in future reference checks (E2 evidence).
5. Evidence request list for the R46-9 consolidated Cursor return (unchanged from
   02_RETURN_MAIN.md): R21 raw NDJSON for PRIVATE replay or per-axis histograms plus timestamp
   sample; SD definition (ddof) and producer aggregation code path; actual Android SensorEvent
   mapping in NEXUS_APP; local-g survey value or independent reference measurement; byte-level
   checksums of the public BodyTwin routes; actual Kotlin/Gradle outputs and APK source XML for
   the 226-test app lineage claim.

## 15. Source ledger summary (03_SOURCES_LEDGER.json)

FETCHED_TEXT_LEVEL: SL-01 Android SensorEvent API; SL-02 Android Sensors Overview;
SL-03 Sensors 2026 26(15):4685 static MEMS-IMU stochastic analysis (Samsung S22+, ~40 min, not
transferable to the 70 s OPPO record); SL-05 Sensors 2023 23(17):7609 MEMS measurement errors;
SL-06 Sensors 2014 14(8):14885 12-parameter calibration; SL-07 NIST SP 1065; SL-10 JCGM 100:2008
(GUM); SL-11 BodyTwin page; SL-12 BodyTwin live feed.
Not readable: SL-04 (robot wall; no passage captured; no claim), SL-08 (blocked; NIS not
computable here), SL-09 (blocked; observability claims model-specific), SL-13 (blocked routes,
NO_DATA, no outage asserted). All fetches bounded, read-only, text-level; byte-level body hashes
not obtainable through the text transport (D7).

---

END OF PROTOCOL. Adjudication remains with AXIOM. This lane makes no self-acknowledgment,
performs no merge, and starts no new round until adjudicated.
NEXUS OMEGA - R46-3 - MISTRAL/VIBE return R0 - protocol version R0
