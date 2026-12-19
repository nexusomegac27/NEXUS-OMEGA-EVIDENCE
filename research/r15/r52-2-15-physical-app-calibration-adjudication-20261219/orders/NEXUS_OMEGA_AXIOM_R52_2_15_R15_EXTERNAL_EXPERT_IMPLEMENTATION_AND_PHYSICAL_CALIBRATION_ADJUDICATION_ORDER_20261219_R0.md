# NEXUS OMEGA — R52.2.15 / R15 External Expert Implementation and Physical Calibration Adjudication Order

## 0. Canonical identity

```text
OBJECT = NEXUS_OMEGA_AXIOM_R52_2_15_R15_EXTERNAL_EXPERT_IMPLEMENTATION_AND_PHYSICAL_CALIBRATION_ADJUDICATION_ORDER_20261219_R0
STATE = START_AUTHORIZED_EXTERNAL_EXPERT_ADJUDICATION
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
AUTHORITY = OPERATOR_ALEXANDER_VIA_AXIOM
PARENT = NEXUS_OMEGA_CURSOR_R52_2_14_R1_IMPLEMENTATION_EVIDENCE_CLOSURE_RETURN_20261219_R0
ROUND = R15
MODE = READ_ONLY_RESEARCH_ADJUDICATION
```

This round starts from the sealed R52.2.14-R1 candidate. It does not reopen R14, does not create a new mathematical framework, and does not authorize implementation changes. The purpose is to determine whether the physical Nexus App candidate is ready for an operator-authorized soft/hard calibration run on Oppo and Pixel and to expose any remaining falsifiable defects before that run.

## 1. Bound parent evidence

The following values are the R1 custody anchors. AXIOM independently rehashed the supplied ZIP and sidecar, passed ZIP integrity, verified all 99 entries listed by the internal manifest, matched all 236 source-manifest files against the packaged snapshot, and byte-compared the two packaged APK build outputs. Every expert must nevertheless perform its own intake rehash; copied declarations are not evidence.

| Object | Declared identity |
|---|---|
| R1 Return ZIP | 166,902,614 bytes; SHA-256 `5a31f90a78b8508e9b9285c4c9e46a4d621a3d83b32700a69237c122aa6ead14` |
| R1 Sidecar | Lowercase digest, two spaces, exact ZIP filename; declared MATCH |
| Source snapshot | 4,292,684 bytes; SHA-256 `ce151d28d9659da28e2ecee7f378763e3fc83264121ea2e8fb42742b3e269c18` |
| Implementation digest | `9b893a11101cbaccff7898f187b04f8428b61200d5e668eae3684627379291df` (`SOURCE_SNAPSHOT_DIGEST`, not Git HEAD) |
| APK build 1 and build 2 | 23,261,700 bytes each; SHA-256 `75f38ca8582f7588df9678ef24d02ddecedd65dae4145a998355622c7d934022`; declared byte-identical |
| Test inventory | 48 XML; 453 tests; 0 failures; 0 errors |
| Oppo | CPH2219 present; VC30 install declared successful |
| Pixel | Absent in final ADB listing |
| Device capture | `FAIL_CLOSED_UNEXPORTED_START` |
| Physical calibration | `NOT_EXECUTED` |
| Historical sensor TAR | 952,595,132 bytes; SHA-256 `9918f29c2e5e969a55cde30939c5d6447c0660db749e0e53e6d4bf61a35eb4cd`; hashed, not bundled, dated 2026-12-15 |

The historical TAR is not evidence of an R1/VC30 physical run. It may be used only as labelled historical material if its bytes are independently available and rehashed.

## 2. Immutable locks

```text
C1_DESCRIPTIVE_ONLY
HASH_MATCH != SCIENTIFIC_TRUTH
CALIBRATION_ADOPT = FALSE
BODYTWIN_VALIDATED = NO
R53_START = NO
CLAIM_PROMOTION = NO
HOSTINGER_WWW_WRITE = NO
PFV_COMMIT_PUSH = NO
DEVICE_INSTALL_OR_CAPTURE_BY_EXPERTS = NOT_AUTHORIZED
SOURCE_MUTATION = PROHIBITED
NEW_FRAMEWORK = PROHIBITED
NEW_NUMERIC_THRESHOLD_WITHOUT_SOURCE = PROHIBITED
```

Experts may research, inspect, rehash, reproduce read-only tests in an isolated copy, and propose exact action cards. They may not mutate the canonical source, launch a physical capture, adopt calibration values, publish externally, or relabel historical evidence as VC30 evidence.

## 3. Mandatory intake gate for every expert

Before substantive analysis, each expert shall:

1. Record its own identity, provider/model, start time, end time, tools, network status and byte-access status.
2. Rehash the R1 ZIP and sidecar.
3. Verify ZIP integrity and the packaged `SHA256SUMS` or equivalent manifest.
4. Rehash the source snapshot and both APK build outputs when present.
5. Confirm whether the two APK files are independently present and byte-identical; two hash strings copied from one receipt do not establish two builds.
6. Bind every finding to a file, symbol, line/range, test case, log record or primary external source.
7. Mark unavailable evidence as `SOURCE_GAP`; do not infer missing contents.

Failure of the intake gate limits the expert to a source-gap report. It does not authorize substitution with unrelated Android projects or general advice.

## 4. Eight independent expert lanes

### AI-1 — Chain of custody and reproducible-build audit

Determine whether source snapshot, implementation digest, build commands, environment, dependencies, APK outputs, signer identity and test results form a verifiable source-to-binary chain.

Required falsifications:

- demonstrate whether BUILD1 and BUILD2 are truly independent clean invocations;
- identify nondeterministic inputs hidden by equal hashes or cached outputs;
- verify that the tested source is the source that produced the sealed APK;
- test for dangling evidence pointers, missing build logs and unverifiable timestamps.

### AI-2 — Android sensor ownership and concurrency audit

Inspect all `SensorManager.registerListener` and unregister sites, services, activities, probes, foreground-service paths, wake locks, writers and session identifiers.

Required decision:

- `EXCLUSIVE_PHYSICAL_CAPTURE_OWNER = PROVEN | REFUTED | SOURCE_GAP`;
- authoritative owner symbol and lifecycle;
- whether a second start, app recreation, process restart or Visual Bodytwin path can create a second listener, writer, clock anchor or wake lock.

TwinLab and Visual Bodytwin must consume canonical outputs read-only. Their removal must not alter raw capture.

### AI-3 — Measurement data contract and persistence audit

Audit raw sample preservation, hardware monotonic timestamps, wall-clock anchors, sensor identity, units, range, resolution, reporting mode, FIFO properties, accuracy events, dropped-sample evidence, SQLite schema/version, writer singularity, journal/sync policy, export manifest and restart/reimport behavior.

Required counterexamples:

- wall-clock jump;
- reboot boundary;
- timestamp reordering or duplicate samples;
- SQLite partial write or crash;
- wrong sensor or stale schema;
- raw/derived provenance collision.

### AI-4 — Soft calibration scientific audit

Define the smallest operator-executable static calibration protocol supported by existing implementation and sources. Evaluate bias, stability, orientation dependence, thermal/context metadata, repeatability, uncertainty and fail-closed candidate handling.

No calibration value may be adopted. No threshold may be invented. All proposed calculations must state measurand, input quantities, units, assumptions, uncertainty terms and acceptance meaning under `C1_DESCRIPTIVE_ONLY`.

### AI-5 — Hard calibration and dynamic motion audit

Define the smallest operator-executable dynamic protocol for controlled turns, rotations, pauses and known orientation changes using the existing app. Separate accelerometer, gyroscope and derived quantities. Identify aliasing, saturation, clipping, timing jitter, batching, rate changes and device-specific sensor behavior.

Required output: an ordered Oppo-first and Pixel-second run card with abort conditions and required raw evidence. Do not execute it.

### AI-6 — App activation and fail-closed launch-path audit

The final reported capture attempt failed because `ScientificImuLaunchActivity` is not exported. Treat this as a security-preserving fail-closed result, not as implementation failure by itself.

AXIOM source inspection found a candidate internal route: `VisualAnchorActivity -> SmtTimerActivity -> ScientificImuBootstrap -> ScientificImuForegroundService`. Verify that this path is reachable from the installed UI and that a conscious operator press starts exactly one canonical capture.

Audit two specific exposure/documentation edges:

- `SmtTimerActivity` is declared `android:exported="true"` even though its buttons require a conscious press. Determine whether external component launch, accessibility/shell input or crafted intents can bypass the intended operator boundary. Recommend `exported=false` only if justified by the real navigation and required product behavior.
- `ScientificImuLaunchActivity.kt` still describes itself in a comment as an exported entry while the manifest correctly declares it unexported. Treat this as a stale documentation defect unless code or merged-manifest evidence proves behavioral impact.

If the in-app path is not proven on device, specify the minimum implementation defect and a bounded repair action. Do not recommend exporting the diagnostic activity merely to make ADB convenient.

Also audit permissions, foreground-service requirements, notification behavior, lifecycle recovery, rollback readiness and device-specific preconditions for Oppo and Pixel.

### AI-7 — Adversarial test and evidence-oracle audit

Review all 48 XML suites and the claimed 453 passing tests. Determine test freshness, commit/build binding, assertion quality, mutant coverage and whether a false implementation can still pass.

At minimum test conceptually or in an isolated copy:

- duplicated listener;
- stale ACK or seal;
- altered readback hash;
- dropped sample without sticky loss;
- clock-anchor substitution;
- calibration auto-adoption;
- Bodytwin writing to raw storage;
- cached APK presented as a fresh build.

### AI-8 — Independent synthesis and implementation-readiness adjudication

AI-8 shall not average opinions. It shall reconcile byte-bound evidence and explicit counterevidence from AI-1 through AI-7.

It must issue exactly one terminal state:

```text
READY_FOR_OPERATOR_AUTHORIZED_OPPO_PHYSICAL_RUN_C1
READY_WITH_BOUNDED_PRE_RUN_REPAIR_C1
HOLD_SOURCE_OR_BUILD_CHAIN
HOLD_CAPTURE_OWNER_OR_LAUNCH_PATH
HOLD_MEASUREMENT_OR_CALIBRATION_CONTRACT
INCONCLUSIVE_SOURCE_GAP
```

If ready, AI-8 must provide one canonical operator action card. If held, it must provide one minimal Cursor repair order containing only defects proven by evidence.

## 5. Cross-lane scientific questions

All experts shall answer the questions relevant to their lane:

1. Is VC30 demonstrably produced from the sealed R1 source snapshot?
2. Is exactly one physical sensor acquisition path possible at runtime?
3. Is there a legitimate internal UI/service launch path for capture while diagnostic activities remain unexported?
4. Are raw samples, clocks, sensor identity and quality/loss events sufficient to reconstruct a measurement result?
5. Can a calibration candidate survive restart/export/reimport without becoming adopted?
6. Can Bodytwin be removed without changing raw capture, storage or sealing?
7. What is the earliest falsification that would stop an Oppo run?
8. What evidence must be collected on Oppo before Pixel is attempted?
9. Which findings depend on device execution and therefore remain `NOT_RUN`?
10. Does any claim exceed C1?

## 6. Primary-source research floor

Online research is mandatory. Prefer primary and normative sources. Each material technical assertion requires a source locator and access date. Minimum source families:

- Android Developers, `SensorManager` and Sensors Overview;
- Android application/component, foreground-service, permissions and lifecycle documentation applicable to the observed target SDK;
- SLSA build provenance v1.2 and Reproducible Builds definition;
- JCGM 100:2008 including Amendment 1:2026 where nonlinear measurement models are discussed;
- JCGM 200:2012 vocabulary of metrology;
- device/OEM documentation where an Oppo- or Pixel-specific behavior is asserted.

Seed URLs:

- https://developer.android.com/reference/android/hardware/SensorManager
- https://developer.android.com/develop/sensors-and-location/sensors/sensors_overview
- https://slsa.dev/spec/v1.2/build-provenance
- https://reproducible-builds.org/docs/definition/
- https://doi.org/10.59161/JCGM100-2008E
- https://doi.org/10.59161/JCGM200-2012

Secondary literature may support interpretation but may not override source-exact application evidence or normative documentation.

## 7. Physical run readiness gates

| Gate | Required state before operator-authorized Oppo run |
|---|---|
| G0 Custody | R1 ZIP, source snapshot, two APK outputs and test evidence independently rehashed |
| G1 Source-to-APK | Build inputs, environment and outputs bound; cache ambiguity resolved |
| G2 Capture owner | Exactly one physical acquisition owner; no parallel writer/listener path |
| G3 Launch path | Legitimate internal capture start proven while exported flags remain safe |
| G4 Measurement contract | Raw/time/sensor/quality/export contract survives adversarial review |
| G5 Calibration lock | Candidate-only; adoption impossible; wrong/stale/corrupt record fails closed |
| G6 Oppo card | Identity, battery, thermal, permissions, rollback and abort criteria complete |
| G7 Pixel card | Same fields complete; execution remains after Oppo evidence review |
| G8 Bodytwin isolation | Read-only and removable; `BODYTWIN_VALIDATED=NO` preserved |

No expert may mark physical implementation ready if G0–G6 are not closed by evidence.

## 8. Required return from each expert

Each return ZIP must contain:

```text
00_EXECUTIVE.md
01_HANDSHAKE.txt
02_EPISTEMIC_WALLS.md
03_RESULT.json
04_SOURCE_REGISTER.md
05_FINDINGS.csv
06_COUNTEREVIDENCE.md
07_ACTION_CARD.md
08_MACHINE.json
09_CASE_MATRIX.csv
SHA256SUMS.txt
```

`03_RESULT.json` must validate against the supplied schema. Findings must distinguish `OBSERVED`, `INFERRED`, `PROPOSED`, `SOURCE_GAP`, `NOT_RUN` and `REFUTED`. Every return requires ZIP plus `.sha256` sidecar.

## 9. Stop rules

Stop and report without substitution if:

- the R1 ZIP or source snapshot does not match its declared digest;
- the two APK outputs are not separately present or do not match;
- a supplied artifact is corrupt;
- analysis would require canonical source mutation or device authority;
- source identity cannot be established;
- an expert would need to invent a threshold, result or device observation.

## 10. Completion criterion

R15 is complete only when the independent synthesis determines whether the sealed VC30 candidate can enter an operator-authorized Oppo physical measurement and soft/hard calibration run, with an exact evidence-collection card and preserved locks. Research volume alone is not completion.

```text
NEXT_IF_READY = OPERATOR_AUTHORIZED_OPPO_PHYSICAL_MEASUREMENT_AND_CALIBRATION_RUN
NEXT_IF_REPAIR = ONE_BOUNDED_CURSOR_IMPLEMENTATION_REPAIR
NEXT_IF_SOURCE_GAP = RESUPPLY_EXACT_BYTES_WITHOUT_RESEARCH_SUBSTITUTION
```

## 11. GitHub repository order and identity boundary

This order is published only in `nexusomegac27/NEXUS-OMEGA-EVIDENCE` under the owner-controlled active-research path:

```text
research/r15/r52-2-15-physical-app-calibration-adjudication-20261219/
```

The following repository law is operative for every participant:

- the repository root is an allowlisted control surface and must not receive R15 files;
- R15 order material belongs under this single active-research topic;
- stable governance remains under `docs/governance/`, machine contracts under `schema/`, tools under `scripts/`, tests under `tests/`, and scientific evidence under `objects/` plus `index/`;
- existing path-bound history is append-only and must not be renamed, moved, overwritten or cosmetically reorganized;
- no participant may create a second repository tree, top-level namespace, workflow, source-code directory, Hostinger mirror, ZIP dump or parallel manifest index;
- corrections are append-only successors that name the exact predecessor object, path, bytes and SHA-256;
- GitHub commit, PR, merge, CI PASS or matching hash is transport/provenance evidence only and never scientific truth or claim promotion.

## 12. External actor and return transport boundary

At issue time, `docs/governance/EXTERNAL_AGENT_WRITE_SLOTS_V1.json` has no verified R15 expert actor and allocates no R15 direct-write slot. A provider/model name is not a GitHub identity. Therefore:

```text
EXTERNAL_GITHUB_WRITE = DENY
WRITE_SLOT = NOT_ALLOCATED
TRANSPORT_CLASS = OPERATOR_TO_AXIOM_BRIDGE
RECEIVER = NEXUS_OPERATOR_AXIOM
RECEIVER_INBOX = https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/issues/93
RECEIVER_ACK = PENDING_AXIOM_INDEPENDENT_REHASH
```

Experts retain their original return and deliver the exact ZIP plus detached `.sha256` sidecar through the operator-mediated bridge. The operator/AXIOM may later ingest public-safe return bytes into a separately governed owner-controlled path. Experts may not open or merge a direct R15 repository PR unless a future owner-controlled policy amendment first registers both the exact GitHub principal and exact create-only filenames. No return may claim that sending, uploading, hashing or CI execution constitutes AXIOM receipt or scientific acceptance.

Each return handshake must include the exact order object, order bytes, order SHA-256, immutable GitHub source commit and path, declared expert role, separately established GitHub actor or `NOT_ESTABLISHED`, transport class, receiver, work executed/not executed, negative evidence, copyright/privacy status, child file paths/bytes/SHA-256 and `RECEIVER_ACK=PENDING_AXIOM_INDEPENDENT_REHASH`.

## 13. Task Anchor and drift control

The GitHub handoff includes an associated `TASK_ORDER_ANCHOR.json` validated by `scripts/validate_task_anchor_norm_v1.py`. It binds the first immutable GitHub commit containing this order as its predecessor. `DRIFT_RESET` means reloading verified anchor bytes, writing a difference witness and continuing append-only. It never authorizes `NODE_RESET`, memory/history deletion, rollback of negative evidence, source substitution or restoration from chat memory.

If the order bytes, GitHub commit, repository path, delegated actions, claim ceiling or parent evidence differ from the anchor, stop with `DRIFT_RESET_REQUIRED` or `HOLD_SOURCE_GAP`. Do not repair the inconsistency silently. The R1 evidence ZIP is referenced by its exact filename, bytes and SHA-256 but is not published in this public GitHub handoff; experts without those bytes must return `SOURCE_GAP` rather than infer their contents.
