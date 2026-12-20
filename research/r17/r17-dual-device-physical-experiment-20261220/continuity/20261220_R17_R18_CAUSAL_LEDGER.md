# NEXUS OMEGA — R17 continuity ledger / R18 preparation
Date: 2026-12-20. Authority: Operator Alexander → OMEGA → AXIOM.
Parent commit: dcb39c6d0b7157167886b017a600f3662879f8ea
Claim ceiling: C1_DESCRIPTIVE_ONLY. No claim promotion.
Provenance: chronological reconstruction from operator-relayed Mistral returns and AXIOM chat decisions; not original device logs or independently rehashed binaries. Append-only; original order unchanged.

## E01 — Intake and scoped hold adjudication
Mistral reported ADB 37.0.0, Pixel 9a connected, Oppo initially unavailable. Pixel installed com.nexusomega.maps vc22 / 1.3.16-r52-9-twinlab-local-vc22, 23110724 bytes, SHA prefix/suffix b7db6a58…49d1. Target vc30 / 1.3.24-r52-2-14-measurement-calibration-r0, 23261700 bytes, 75f38ca8…4022. Agent proposed global hold. AXIOM rejected global hold on current evidence: hash/version mismatch is not signature conflict or proof of destructive recovery. Preserve vc30 target, authorize scoped non-destructive vc22 baseline, locate candidate, verify signatures, migrations, retention and recovery; Oppo blocker lane-local. No uninstall, data clear, root, bootloader unlock, reset or forced downgrade.

## E02 — Dual ADB and candidate recovery
Mistral reported Oppo CPH2219 connected via wireless ADB; installed vc30 extracted, 23261700 bytes, expected SHA match reported; identical debug certificate to vc22 (034a69d8…4a23); both minSdk26/targetSdk35. databases/ empty on both; Oppo files/scientific_imu/ contains manifests, sidecars, segments and offline_queue.json. Full hashes and original outputs not supplied in chat. AXIOM: empty databases do not exclude file migrations; saved vc22 APK is not proven rollback. Decision: compact 5–10 min vc22 baseline, preserve accessible raw data and hashes, check file-based migrations and retention, then conditional in-place Pixel upgrade using verified vc30 and authorized device-specific adb install -r. Postinstall rehash, signature, launch, data retention separate. No destructive recovery. Compare Pixel vc22→vc30, Pixel vc30↔Oppo vc30, original↔replay; control conditions, no automatic calibration adoption. Dual-device clock mapping with uncertainty; NIS/NEES only with prerequisites.

## E03 — P0 runtime regression and binary diff (reported)
Mistral reported vc22 Pixel 3240 samples, vc30 probe idle/no samples on both devices, both connected (Oppo mDNS). vc22 APK 16 DEX, vc30 17; relevant probe in classes11.dex vs classes12.dex. dexdump reported VisualAnchorLocalImuProbe changed from SensorEventListener with Handler/HandlerThread and SensorManager.registerListener to ScientificImuCanonicalStream.SampleListener with addListener. Hypothesis: probe subscribes but ScientificImuCaptureEngine is not activated by Labor Start; no source samples, silent IDLE. Cross-device reproduction weakens exclusively device-specific explanation; does not eliminate all device effects. Original DEX and runtime evidence not independently inspected. Pixel postinstall rehash/retention not supplied in this chat.

## E04 — AXIOM R17 causal falsification / R18 P0 order
Preserve single capture owner per device/capture domain; probe remains consumer, no direct competing registration. Seal full APK/DEX hashes, tool version, commands, original disassembly, semantic diff and runtime logs. Inspect probe, stream, engine, Labor Start/Stop and lifecycle/service paths. Bind Kotlin source, commit and build to actual APK before patching.
Intervention matrix on both vc30 devices: T01 owner off/probe off; T02 owner off/probe started; T03 owner on/probe off; T04 owner on/probe started; T05 owner stopped/probe subscribed; T06 owner restarted. Record owner state, OS registrations where observable, stream/probe counts, UI, monotonic timestamps and logs. T04 vs T02 restoring samples supports hypothesis; otherwise investigate alternatives. No synthetic injection as physical evidence or unauthorized APK modification.
R18-P01 P0: lifecycle coordinator requests/reuses owner; consider leases; do not stop shared owner while authorized consumers remain.
R18-P02 P0: explicit start requested, waiting owner, waiting first sample, capturing, stop requested/stopped and owner unavailable, registration failure, first sample timeout, stream interruption errors. Names provisional; justified configurable timeouts; no silent IDLE.
R18-P03 P0: guard competing owners and repeated/concurrent starts.
R18-P04 P0: executable positive/negative start/stop/restart, registration failure, first sample timeout, interruption, consumer release, activity recreation, background/foreground, process restart tests; mutants must fail.
R18-P05 P0: same bound candidate on Pixel/Oppo; rehash, signature, physical samples, monotonicity, owner uniqueness, stop/restart, retention and replay.
R18-P06 P1: persistence, raw/derived separation, export/reimport/replay regression.
Each patch: defect ID, priority, evidence, hypothesis, exact source/method, minimal change, reproduction, positive/negative test, acceptance, rollback/retention, uncertainty. Return Cursor-ready specification, not production deployment.

## E05 — Current terminal checkpoint
R17=CONTINUE_CAUSAL_VALIDATION
VC30_REGRESSION=P0_REPORTED
BINARY_DIFF=MATERIAL_EVIDENCE_REPORTED
CAUSAL_INTERVENTION=PENDING
SOURCE_TO_BINARY_BINDING=PENDING
SINGLE_CAPTURE_OWNER=PRESERVE
R18_PATCH_SPECIFICATION=AUTHORIZED
R18_IMPLEMENTATION=PREPARE
R18_PRODUCTION_DEPLOY=NOT_AUTHORIZED
CLAIM_CEILING=C1_DESCRIPTIVE_ONLY
NEXT=MISTRAL_EXECUTE_NOW
Return: binary diff status, intervention status, hypothesis/alternatives, source binding, Pixel/Oppo runtime, P0 patch specification, regression matrix, readiness, evidence manifest, minimum operator action. Preserve original R17 return contract. No main merge, Hostinger/WWW changes or claim promotion. Historical 166902614-byte parent remains cold custody only; no full download gate.

## E06 — R1 independent archive and DEX adjudication
Mistral R1 canonical ZIP: 3501195 bytes, SHA-256 1d51e9b4f073e09b355b20eeae8b0c730f0907e9589f27b926d1796b63be8a12; main manifest SHA-256 5490cc281004ed49c25830d17c916573f67d77ba2d42391a11049ab795de0113. AXIOM independently reported 103/103 manifest matches and 3/3 available DEX integrity checks. Static binary evidence supports the capture-owner fail-closed path; runtime causality remains unconfirmed. Claim ceiling remains C1_DESCRIPTIVE_ONLY.

## E07 — Independent offline S001 byte/structural replay
S001 records.bin and export.bin: 523600 bytes each, SHA-256 914524fa5b589dc391a7293858bf658fda9c8539ffb98f9c01af18a643b56db8; byte-identical. Independent parser decoded 10472 fixed 50-byte records, 5236 per inferred type. Canonical replay SHA-256 8f5e20205ac19d205224ae3a32a1d42cb1f05262467d7da6bb0aabc3c84f38b0; second implementation cross-check passed. Ten record-level negative controls passed; originals remained unchanged. The 50-byte layout, timestamp semantics, sensor mapping and accuracy field remain inferred/not source-bound. App reimport/replay and physical validity are NOT_RUN/NOT_ESTABLISHED.

## E08 — Calibration identifiability and uncertainty
Historical S001 analysis is descriptive only. Ten complete windows were flagged by an explicitly exploratory screen; the partial window was excluded. Full accelerometer scale, bias-separated-from-orientation, axis misalignment, time-varying bias and temperature coefficients are not identifiable from this run. CALIBRATION_ADOPT=FALSE. NIS/NEES not computed; format, clock, axis/unit and reference-orientation uncertainty components remain unquantified.

## E09 — P07 privacy-preserving security audit
Local static scan covered 194 APK/DEX/known XML artifacts (308658902 bytes) without emitting secret or endpoint values. Credential labels were observed in vc22 and vc30; a heuristic context comparison found no high-complexity shared candidate. Credential identity and validity are NOT_ESTABLISHED/NOT_RUN. The previously reported vc22 embedded credential remains potentially compromised. Authorized administrator review, revocation and rotation are required; no server or production change was made. P07-A/B/C remain proposed, not applied.

## E10 — P06 persistence falsification reference harness
Reference-only harness passed 11/11 cases on temporary copies, including boundary-aligned half-write, wrong hash, missing files, duplicate IDs, nonmonotonic time, stale session and deterministic replay. Historical queue aggregate: 5 entries, 3 unique package IDs, 5 SHA256_MISMATCH conflict holds; one package ID occurs three times with different hashes. No production queue was modified and no app patch was applied. Actual app writer, live crash test and real reimport remain open.

## E11 — Non-destructive dual-device runtime preflight
Current Pixel and Oppo base APKs independently pulled to private custody: each 23261700 bytes, SHA-256 75f38ca8582f7588df9678ef24d02ddecedd65dae4145a998355622c7d934022; common signer SHA-256 034a69d80f766e48ea68768f124af7294f35da48f7e065cef15bf2a5c2d44a23. Both report versionCode 30. Current PID sensor-registration line count is zero on both; four Pixel lines belong to an older PID and are not current vc30 owner evidence. Metadata-only persistence differs: Pixel scientific_imu file count 1 with queue/runtime state absent; Oppo count 9327 with 8503 segment files, 820 package files and queue/runtime state present. This is a scoped retention/migration issue, not a global hold. Three clock anchors per device were recorded; drift is NOT_ESTABLISHED and no validated synchronization is claimed. T01-T06 and physical blocks remain NOT_RUN pending operator UI participation.

## E12 — Source-to-binary binding and exact asset request
A historical R15 pointer reports parent ZIP 166902614 bytes / SHA-256 5a31f90a78b8508e9b9285c4c9e46a4d621a3d83b32700a69237c122aa6ead14 and source snapshot 4292684 bytes / SHA-256 ce151d28d9659da28e2ecee7f378763e3fc83264121ea2e8fb42742b3e269c18. The parent ZIP is absent locally and was not published to GitHub. Current local/GitHub searches did not establish canonical Kotlin source, commit, blobs or build binding. SOURCE_TO_BINARY_BINDING=NOT_ESTABLISHED_INDEPENDENTLY; no source patch or production deployment. Exact parent/source asset request remains OPEN.

## E13 — Terminal continuation status
R17_SOURCE_BINDING_STATUS=NOT_ESTABLISHED_INDEPENDENTLY
R17_CAUSAL_INTERVENTION_STATUS=NOT_RUN_OPERATOR_UI_REQUIRED
R17_S001_INDEPENDENT_REPLAY_STATUS=PASS_OFFLINE_BYTE_STRUCTURAL_ONLY
R17_CALIBRATION_IDENTIFIABILITY_STATUS=DESCRIPTIVE_ONLY_FULL_PARAMETERS_NOT_IDENTIFIABLE
R17_CLOCK_MAPPING_STATUS=PARTIAL_DRIFT_NOT_ESTABLISHED
R17_PERSISTENCE_FALSIFICATION_STATUS=REFERENCE_HARNESS_PASS_APP_NOT_RUN
R17_SECURITY_AUDIT_STATUS=STATIC_SCAN_EXECUTED_CREDENTIAL_VALIDITY_NOT_RUN
R18_P01_P07_READINESS=SPECIFIED_NOT_APPLIED_SOURCE_BINDING_OPEN
GLOBAL_HOLD=NOT_TRIGGERED_SCOPED_BLOCKERS_ONLY
CALIBRATION_ADOPT=FALSE
R18_PRODUCTION_DEPLOY=NOT_AUTHORIZED
NEXT=OPERATOR_UI_T01_T06_PHYSICAL_BLOCKS_ADMIN_CREDENTIAL_REVIEW_AND_EXACT_SOURCE_ASSET
Independent GitHub readback is required after commit; this entry does not assert its own commit/readback.


## E14 — Final research continuation order and input binding
AXIOM final order copied unchanged to the new continuation workspace; order SHA-256 54eb38a20b8534b684561069a413c3ff831df37ba58142b7a998e207523cb2da. R0 continuation input is bound by AXIOM-reported bytes 117668 and SHA-256 fc1bbe8227821f861f2f2dce0acdab46962e72d5d1142480e278f3e3e4e2e3e9 with CRC PASS reported. The original R0 ZIP is absent in the current local workspace, so independent local rehash is NOT_RUN and no reconstructed archive is substituted. This is a scoped open input gate, not a global hold.

## E15 — Privacy-safe runtime and repeated clock anchors
Both devices were automatically discovered through the existing ADB server and report versionCode 30. Seven non-destructive clock anchors per device were recorded over approximately 65 seconds with host wall/monotonic bounds, device wall/uptime, round-trip intervals and process/boot presence flags. Serials, dynamic endpoints, raw registration lines and file contents were not emitted. Offset and transport variability remain descriptive; drift and an affine clock model are NOT_ESTABLISHED. T01-T06 and physical blocks remain NOT_RUN pending operator UI participation.

## E16 — Persistence asymmetry metadata comparison
Privacy-safe metadata inventory confirms the scoped asymmetry: Pixel scientific_imu file count 1 with queue/runtime state absent and r52_chain.sqlite present; Oppo count 9327 with 8503 segment files, 820 package files, 262 manifest-like files and queue/runtime state present. Oppo aggregate size is 3710598059 bytes; age and size distributions are recorded without paths or contents. Queue structure was parsed in memory only: 5 entries, 3 unique package IDs, one duplicate-ID group, one ID/hash conflict group and five SHA256_MISMATCH conflict holds; no IDs or hashes were emitted. Session ID consistency is NOT_EVALUABLE because the field is absent. H01-H06 remain NOT_ADJUDICATED; full manifest hash coverage and raw package validation are NOT_RUN.

## E17 — P06 extended atomicity reference harness
The new reference harness passed 18/18 cases on temporary copies, including record-boundary half-write, complete count with wrong sequence, wrong manifest, missing commit marker, duplicate package ID with different hash, identical ID/hash idempotent replay, simulated crashes before commit, after data write and during publication, and restart after incomplete transaction. Atomic single-file replacement is combined with a commit-bound manifest; multi-file visibility is not claimed atomic. Crash points are simulated exceptions, not OS crashes. Android app runtime remains NOT_RUN and no productive queue or app patch was changed.

## E18 — S001 format confidence
Structural checks pass for fixed 50-byte framing, byte-identical records/export, receipt counts, big-endian sequence coverage, candidate timestamp monotonicity, finite big-endian float32 values and zero reserved byte. Alternative little-endian time, sequence and float layouts were evaluated as heuristics. BYTE_LAYOUT_CONFIRMED is structural only; FIELD_SEMANTICS_INFERRED, SOURCE_SCHEMA_BOUND=NOT_ESTABLISHED and PHYSICAL_UNIT_VALIDATED=NOT_ESTABLISHED remain unchanged. Paired timestamp equality alone is not treated as proof of endianness or semantics.

## E19 — Calibration readiness and P08 research candidate
A calibration-readiness state machine was implemented with explicit state history and nine synthetic tests passing. S001 evaluates to EXCITATION_INSUFFICIENT with source/unit, rank/conditioning, temperature, uncertainty and independent-validation gates also open. No coefficients were estimated or adopted; CALIBRATION_ADOPT=FALSE. P08 remains a research candidate, not a production patch.

## E20 — Source asset and P07 acceptance
The exact R15 source snapshot request remains OPEN with reported 4292684 bytes and SHA-256 ce151d28d9659da28e2ecee7f378763e3fc83264121ea2e8fb42742b3e269c18; exact filename, repository and commit are not established. The 166902614-byte parent remains COLD_CUSTODY_ONLY. P07 acceptance requires build-time dummy-canary detection, no static credentials in distribution artifacts, no values/secret hashes/endpoints in logs, and authorized admin revocation/rotation. Credential identity and validity remain NOT_ESTABLISHED/NOT_RUN.

## E21 — R18 acceptance matrix
A machine-readable P01-P07 matrix was generated with defect, evidence, source binding, test ID/type, expected and observed behavior, acceptance criterion, status, residual uncertainty and rollback for every row. P06 is REFERENCE_PASS_APP_NOT_RUN; P01-P05 physical runtime remains NOT_RUN; P07 remains proposed and admin-open. P08 is separately labelled RESEARCH_CANDIDATE_ONLY.

## E22 — Final R17 research checkpoint
R17_CAUSAL_INTERVENTION_STATUS=NOT_RUN_OPERATOR_UI_REQUIRED
R17_PERSISTENCE_ASYMMETRY_STATUS=METADATA_CONFIRMED_HYPOTHESES_NOT_ADJUDICATED
R17_ATOMICITY_FALSIFICATION_STATUS=REFERENCE_18_18_PASS_ANDROID_NOT_RUN
R17_S001_FORMAT_CONFIDENCE=STRUCTURAL_PASS_SEMANTICS_INFERRED_SOURCE_AND_UNITS_OPEN
R17_CALIBRATION_READINESS=EXCITATION_INSUFFICIENT_ADOPTION_DENIED
R17_CLOCK_MAPPING_STATUS=PARTIAL_7_ANCHORS_DRIFT_NOT_ESTABLISHED
R17_SOURCE_ASSET_REQUEST=OPEN_EXACT_SOURCE_SNAPSHOT_REQUIRED
R17_SECURITY_STATUS=STATIC_SCAN_EXECUTED_ADMIN_VALIDITY_NOT_RUN
R18_P01_P07_ACCEPTANCE_MATRIX=GENERATED_NOT_APPLIED
R18_IMPLEMENTATION_READINESS=PARTIAL_SOURCE_BINDING_OPEN
GLOBAL_HOLD=NOT_TRIGGERED_SCOPED_BLOCKERS_ONLY
CALIBRATION_ADOPT=FALSE
R18_PRODUCTION_DEPLOY=NOT_AUTHORIZED
NEXT=OPERATOR_UI_SOURCE_ASSET_ADMIN_AND_R0_ZIP_REATTACH_FOR_INDEPENDENT_REHASH
