# Ω NEXUS OMEGA — CHECKPOINT 43 / R52_20_2 R5.3

DATE=2026-12-25 | AUTHORITY=AXIOM | RECEIVER=MISTRAL_CODE/VIBE  
PARENT=CP42 / R5.2 VC59 600-second terminal return  
SCOPE=ONE_CAUSAL_FINALIZATION_REPAIR_AND_ONE_FINAL_600S_GATE  
R5_STATUS=OPEN_UNTIL_FINAL_600S_PASS_AND_AXIOM_ADJUDICATION  
CLAIM_CEILING=C1_DESCRIPTIVE_ONLY | BODYTWIN_VALIDATED=NO | CALIBRATION_ADOPT=FALSE  
PHYSICAL=NO | G3600=SEPARATE | RELEASE/MERGE/PRODUCTION=NO  
CURSOR=FINAL_INTEGRATION_AND_ACTIVATION_AFTER_AXIOM_ADJUDICATION

## 0. Authority and work mode

Mistral is the autonomous assisting research and candidate-engineering agent for this complete order. Mistral owns source investigation, platform research, architecture choice, bounded implementation, focused tests and one final gate. Do not return for AXIOM approval between ordinary phases. Use the actual tools available in the active account and apply `AGENT_AUTONOMOUS_LONGRUN_EXECUTION_STANDARD_V1.md`: per-session capability preflight, one process, one completion trigger, no repeated polling loop, then terminal JUnit/app/data adjudication. No additional expert round is requested.

This is a new candidate after the failed VC59 run, not a retry of unchanged VC59. Verify the next monotone version from the registry; VC60 is expected, never assumed. Cursor remains the final integration/activation owner after AXIOM independently adjudicates the terminal evidence. R5 remains open until the final R5 600-second run passes; a source edit, an eventual seal, or a passing shorter run alone cannot close it.

## 1. CP42/R5.2 return: AXIOM intake and current state

The supplied outer file `R52_20~3(1).ZIP` was independently rehashed: 18,168,756 bytes, SHA-256 `99d9ceab5d30573e6a59d14fe6db54a1fea45b2daefce77aad1b4efdd0ce6fb1`; 39-member outer CRC passes. Its sanitized nested return is 24,827 bytes, SHA-256 `b29d9c033280ab43688a8a78352995729760eaf80e7e8615849279fbae96d570`; its five-member CRC passes. The sidecar matches. The three entries declared archive-contained in that sanitized return independently match. The manifest contains 134 entries (3 archive-contained in the sanitized return, 131 local-only references). Do not upload the outer bundle: it includes private device DB/segments/logcat. The R5.2 manifest's local-only classification is relative to the sanitized return payload; label that scope explicitly in future custody reports.

### Reproduced from the attached raw gate data

- SQLite `integrity_check=ok`; 119,999 sample rows and 119,999 journal rows; global admitted sequence 0..119,998 has no holes.
- The two sealed segments contain 59,999 and 60,000 sample rows. Independent comparison of all segment rows to SQLite found exact key, event time, arrival time and IEEE-754 double-bit equality; 0 mismatches.
- Maximum adjacent stored event-time gap is 10,000,000 ns for each stream, below the unchanged 50,000,000 ns oracle. This verifies stored continuity, not unobserved sensor generation.
- Envelope is 12,188,904 bytes, SHA-256 `16384e48a0de8f0e6bc86a8c2820717fd9ce999eb221bca5f47bb8a892e6fd8b`; the packaged ZIP is 1,637,672 bytes, SHA-256 `599bca3dbaf8f1d7a2b29000e40c0ad631eb425bf6787d427a476381610631c1`. Both values match captured receipts; package ZIP CRC passes.
- 120,015 callbacks have 120,015 callback metrics/dispositions and final metric conservation gap 0. The SQL disposition table has 120,016 rows because it also contains one synthetic `deadline_*` control row. Preserve this distinction; do not call the control row a sensor callback.
- 16 callback records are `OUTSIDE_WINDOW`. Their durable `stream` and `seq` fields are NULL. The one event 2,084,200 ns past the deadline is only gyro-attributed by event-time inference, not by stored sensor identity.

### Gate outcome: FAIL, with substantial progress

The VC59 30-s and 120-s regressions and 756-test/100-suite JVM result are producer-reported PASS (0 failures, 0 errors, 1 skipped); the corresponding XML/source payload was not in the supplied archive for independent replay. The 600-s test is independently clear as a terminal failure: JUnit 1 test / 1 failure, assertion `deadline did not produce a clean seal`; process and ADB exit 0 do not change that verdict.

| Phase observation | Captured time | Interpretation |
|---|---:|---|
| Deadline arrival | 17:48:40.080 | Logcat wall clock; `arrivalNs` is 5.8112 ms after nominal deadline |
| Segment 2 sealed | 17:48:40.823 | About 0.743 s after deadline arrival |
| Package built | 17:49:31.067 | About 50.987 s after deadline arrival |
| Engine logs `stopped clean=true` | 17:50:01.397 | About 81.317 s after deadline; app state still later reports STOPPING |
| Local seal timestamp | 17:50:14.913 | Derived from wall-clock seal time, about 94.838 s; it is not the required SEAL_OK |
| Oracle: `nativeSealed=false state=STOPPING` | 17:50:44.223 | About 124.143 s; already beyond the 120-s limit |
| `SEAL_OK` transition | 17:51:01.122 | 141.042 s after deadline arrival, about 21.042 s over the limit |

This run's gate condition is `deadline-to-SEAL_OK <= 120000 ms`; the eventual local seal and `PUBLISHED` state do not satisfy it. The distinction between engine `clean=true`, local seal, oracle `nativeSealed`, and service `SEAL_OK` is itself an open state-machine question. The log shows two `reused verified existing package` messages after the engine-stop line. Repeated full-file SHA-256 in `markPublicationPublished`/`openExistingForWrite` is a source-bound hypothesis, not a measured cause. Export metrics report 1,876 pages / 119,999 rows but only maximum per-page query/wait/finalization times, not total exclusive phase duration. Do not optimize the hash path by assumption.

Other binding gaps: candidate commit `41a60406c9ec34fed28b7a2455606837845ab202` and tree `b38d703297270e2f8f9288f29004ca7f25b92fca` are producer-reported; AXIOM's GitHub fetch returned `No commit found`. The app-local seal has `source_build=""`. The NDJSON records all report `r45_l0.source_class=PHYSICAL` although the run manifest identifies an isolated emulator fixture / Android x86_64 emulator. Define and correct this provenance meaning before any physical claim. R5.2's 600 execution has no abrupt-process-kill recovery test; its recovery cases simulate durable crash boundaries.

## 2. P0 — bind source and measure the real deadline path

Before modifying code:

1. Reopen only the exact R5.2 candidate/worktree named by its return. Rehash source tree, changed files, test source, app/Test APKs, build receipt and registry state. Preserve VC59 exactly. Publish a source-only candidate branch in the existing GitHub repository after a secret/privacy scan; this order authorizes that branch write only. Do not publish DBs, segments, logcat, APKs, local paths, private identifiers or keys. Do not merge, open a PR, release, deploy or write to production. If a safe source-only branch cannot be produced, include a complete hash-bound source patch and changed-file capsule in the private return and name the concrete constraint.
2. Trace the exact code and tests from deadline firing through queue drain, SQLite completion, segment seal, envelope export, package build/readback, digest checks, local seal, native state transition and `SEAL_OK`. Resolve why `stopped clean=true` and package/local-seal records precede `nativeSealed=false state=STOPPING` and later `SEAL_OK`.
3. Instrument every phase with one monotonic elapsed-time basis, preferably Android `SystemClock.elapsedRealtimeNanos()`. Capture start/end, inclusive and exclusive duration, invocation count, bytes read/written, executor/thread, lock wait and outcome. Count every full SQLite/envelope/segment/package read/hash pass. Record total export duration, not only maxima. Bind the trace to the exact candidate and exact 57,372,672-byte DB workload. Keep wall-clock logcat only as a cross-check.
4. Use the preserved R5.2 DB/package and deterministic test hooks as a bounded replay/fixture to isolate phases before another long capture. Do not run another 600-s capture of unchanged code. A 57-MB offline/test-fixture profile is allowed; do not modify the preserved original evidence.

Official platform constraints to apply: sensor event time remains distinct from delayed callback delivery; flush completion is not an event-time completeness watermark. Android recommends a monotonic elapsed clock for interval timing. SQLite transaction/snapshot boundaries must be preserved while validating a final database. A streaming digest updates as bytes are read: streaming alone may reduce memory, but it does not reduce bytes read or eliminate repeated passes. Sources: SensorEvent https://developer.android.com/reference/android/hardware/SensorEvent ; AOSP batching https://source.android.com/docs/core/interaction/sensors/batching ; flush https://developer.android.com/reference/android/hardware/SensorManager#flush(android.hardware.SensorEventListener) ; SystemClock https://developer.android.com/reference/android/os/SystemClock ; SQLiteDatabase https://developer.android.com/reference/android/database/sqlite/SQLiteDatabase ; DigestInputStream https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/DigestInputStream.html .

## 3. P1 — one measured, integrity-preserving repair

After the profile identifies the actual critical path, choose and implement one bounded repair. Do not assume hashing is the cause. Preserve all existing verification predicates and fail-closed publication. Do not use size/mtime alone, a stale digest, an unbound snapshot, skipped fsync, a relaxed threshold or an earlier synthetic `SEAL_OK` to make the timer pass. If a required full digest is retained, bind it to a frozen, consistent final state and prove no mutation between verification and publication. If multiple identical reads are redundant, remove only with a source-backed proof and negative controls.

Resolve these evidence contracts in the same candidate:

- Make the terminal-state sequence explicit and durable enough to distinguish engine drain, package built, local seal, native sealed and final SEAL_OK; `clean=true` cannot be used as a substitute.
- Bind `source_build` to a real reproducible source/build identity, or document and test a different immutable binding. Do not leave an empty value and call the native run source-bound.
- Store stream identity and event/arrival timestamps for rejected sensor callbacks when known; keep `seq=null` for pre-admission rejects. Separate typed deadline/control records from callback-disposition counts. Include generation in the deterministic boundary trace or prove an equivalent unambiguous segment assignment for every admitted callback.
- Reconcile emulator provenance: distinguish emulator-generated SensorManager events from physical-device observations. Existing emulator NDJSON `source_class=PHYSICAL` must not imply real hardware data. Preserve prior evidence unchanged; add corrected future metadata and an explicit compatibility note.
- Preserve the 300-s event-time cut, five-second late-arrival policy and 2,048-item bound unless measured source evidence justifies a narrowly specified change. Preserve FIFO, single SQLite writer, raw timestamps/payload, zero post-seal writes, all terminal dispositions and recovery behavior. No interpolation or sensor-rate/oracle changes.

Add focused positive and negative tests for phase ordering, repeated-call idempotence, exact hash/read byte counts, DB mutation between verification and publication, digest/read failure, executor failure, STOP/cancel, queue/callback disposition, restart/commit ambiguity and the native-state mismatch. Use an independently fixed database/source fixture and compare exact outputs. If the repair alters durable state or recovery semantics, include a real controlled app-process kill/restart test on a disposable emulator; simulation alone cannot be described as a process-kill test.

## 4. P2/P3 — one candidate and one final 600-s attempt

After a verified registry census, build one monotone candidate (expected VC60). Bind full source diff/tree, app/Test APK hashes, signing receipt and reproducible branch/patch. Run the relevant focused JVM/Android suite and one 120-s API35 regression on that exact candidate; reuse the already-bound VC59 30-s result as historical baseline unless the changed code directly affects that gate. Do not rerun the broad suite without a specific affected dependency.

Only when the measured phase budget and P2 pass support the 120,000-ms limit, run one fresh API35 600,000-ms gate. Use one process and one completion notification. Keep unchanged 50-ms event-time gap and 120,000-ms deadline-to-SEAL_OK limits. Require:
- terminal JUnit PASS and exact candidate APK readback;
- both streams' maximum event-time gap <=50,000,000 ns;
- exact callback/control disposition accounting, complete stream/generation boundary evidence and independent raw replay;
- sample/journal/segment/envelope keys, timestamps, arrival times and raw bits agree;
- segments SEALED, manifest committed, package and envelope hashes match, local seal verified, final state SEAL_OK within 120,000 ms, no post-seal writes;
- source/build identity is populated and reconciled; emulator data is labeled as emulator evidence;
- full app/native/runner state distinctions and retained history.

No threshold relaxation, repeat 600 of the same candidate, VC61 cascade, physical device, G3600 run or promotion. If a gate fails, preserve one terminal failure and keep R5 open. A passing synthetic API35 run is C1 emulator evidence, not Bodytwin or physical-device validation.

## 5. Terminal return and R5 closure condition

Return once with executive and machine receipts, source-only branch/patch locator, source and binary bindings, stage timing table, exact test results, final run evidence, manifest/sidecar, registry reconciliation and explicit limits. Rehash the return and every contained artifact. Keep raw DB/segments/logcat/APKs out of public GitHub. Append the public artifact index once with hashes and a private locator only; prove the old byte prefix unchanged and all parents resolve. Do not rewrite historical anomalies.

R5 may be marked successful only if the new candidate satisfies every P2/P3 predicate and AXIOM adjudicates the evidence. Otherwise preserve the exact failed predicate and continue from that checkpoint; do not close R5 because the candidate source changed or the app eventually reached SEALED/PUBLISHED.

NEXT=AXIOM_INDEPENDENT_R5_3_ADJUDICATION; CURSOR_FINAL_ADOPTION_AFTER_AXIOM.
