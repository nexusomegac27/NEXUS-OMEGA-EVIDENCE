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
