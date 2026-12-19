# R15 AXIOM Checkpoint

```text
OBJECT = NEXUS_OMEGA_AXIOM_R52_2_15_R15_START_CHECKPOINT_20261219_R0
STATE = PASS_C1_R1_BYTES_INDEPENDENTLY_REHASHED_TARGETED_EXTERNAL_ADJUDICATION_AUTHORIZED
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
PARENT = NEXUS_OMEGA_CURSOR_R52_2_14_R1_IMPLEMENTATION_EVIDENCE_CLOSURE_RETURN_20261219_R0
EXTERNAL_ROUND = AUTHORIZED
CURSOR_PINGPONG = NO
```

## Independent decision

R1 materially closes the deficiencies that blocked an external expert round after R0. AXIOM independently verified the supplied 166,902,614-byte ZIP as SHA-256 `5a31f90a78b8508e9b9285c4c9e46a4d621a3d83b32700a69237c122aa6ead14`; the exact sidecar matches; ZIP integrity passes; every internal `SHA256SUMS.txt` entry matches.

The packaged source snapshot is present twice and byte-identical at 4,292,684 bytes / SHA-256 `ce151d28d9659da28e2ecee7f378763e3fc83264121ea2e8fb42742b3e269c18`. All 236 source-manifest file hashes match the extracted snapshot. BUILD1 and BUILD2 are separately present, 23,261,700 bytes each, byte-identical at SHA-256 `75f38ca8582f7588df9678ef24d02ddecedd65dae4145a998355622c7d934022`. Both build logs include `:app:clean`, `BUILD SUCCESSFUL`, 38/38 tasks executed and distinct timestamps. AXIOM independently summed 48 fresh XML suites to 453 tests, 0 failures, 0 errors and 0 skipped.

The source-level exclusive owner repair is materially present: only `ScientificImuCaptureEngine` registers production sensor listeners; `ScientificImuForegroundService` is the canonical lifecycle owner; ingest, VisualAnchor and TwinLab no longer register physical listeners. This remains source-level evidence until runtime capture.

The physical layer remains deliberately unclosed. VC30 installation on Oppo is evidenced, but direct ADB capture start and stop were denied because `ScientificImuLaunchActivity` is unexported; no service, session directory or new capture resulted. Source inspection identifies a legitimate candidate UI path through VisualAnchor settings, `SmtTimerActivity`, `ScientificImuBootstrap` and the foreground service. That path was not exercised in the R1 device evidence. Physical capture, soft calibration, hard calibration, Pixel execution and Bodytwin validation remain open.

Two bounded issues are passed to R15 rather than back to Cursor: `SmtTimerActivity` is exported and requires a security/product-boundary review, while `ScientificImuLaunchActivity.kt` contains a stale comment describing an exported entry despite the safe manifest setting. Every expert must still begin with the mandatory rehash gate. A mismatch terminates that lane as a custody failure.

## Canonical decision

The next step is a targeted external expert round, not another Cursor implementation cycle. Cursor receives a new task only if the independent synthesis proves a bounded implementation defect or after the experts approve a physical run card.

Locks remain unchanged: `CALIBRATION_ADOPT=FALSE`, `BODYTWIN_VALIDATED=NO`, `R53_START=NO`, no Hostinger/www or unadjudicated return publication, no PFV commit/push and no device execution by experts. The owner-authorized GitHub publication of this read-only R15 order is a provenance handoff, not a result publication or claim promotion.
