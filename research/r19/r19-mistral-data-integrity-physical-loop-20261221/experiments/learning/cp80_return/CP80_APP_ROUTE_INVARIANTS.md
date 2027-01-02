# CP80 App Route Invariants — exact VC67 source bound

Static source navigation only; call edges are not runtime proof. All paths are workspace-relative.

| Symptom | First source-bound checkpoint | Next checkpoint | Test / oracle | Known evidence |
|---|---|---|---|---|
| Observer timeout / no capture | `app/src/main/java/com/nexusomega/maps/sensor/SmtTimerActivity.kt#onCreate@49` | `app/src/main/java/com/nexusomega/maps/sensor/ScientificImuLaunchActivity.kt#onCreate@16` | CP80 preflight + host observer fixture; no tap retry | CP79_OBSERVER_ATTEMPT1/2 |
| Instrumentation start stops target UI | `app/src/main/java/com/nexusomega/maps/sensor/ScientificImuLaunchActivity.kt#onCreate@16` | `app/src/main/java/com/nexusomega/maps/sensor/ScientificImuBootstrap.kt#startLocalCapture@39` | Foreground/destination/profile preflight; runner termination separate | CP79 observer receipts |
| Sensor callback → admission → SQLite | `app/src/main/java/com/nexusomega/maps/sensor/ScientificImuCaptureEngine.kt#captureCallbackHandler@892` | `app/src/main/java/com/nexusomega/maps/r52/R52AuthoritativeSamplePath.kt#admit@59` | 50 ms event-gap oracle; raw canonical hash checks | VC67 historical 6002 rows |
| Deadline → drain → seal → export | `app/src/main/java/com/nexusomega/maps/r52/R52TransactionalWriter.kt#seal@1471` | `app/src/main/java/com/nexusomega/maps/r52/R52EnvelopeStream.kt#writeCanonical@29` | Deadline/seal and independent readback oracles | CP78/CP79 historical evidence |
| Recovery / migration / 13 original sessions | `app/src/main/java/com/nexusomega/maps/r52/R52LegacyMigration.kt#capturePostMigrationEvidence@532` | `app/src/main/java/com/nexusomega/maps/r52/R52SessionPreservation.kt#reconcileRestart@258` | Read-only lineage/count/integrity checks; no migration in CP80 | CP80 P1 session index |
| TwinLab / secondary probes ownership | `app/src/main/java/com/nexusomega/maps/twinlab/TwinLabCaptureService.kt#onStartCommand@82` | `app/src/main/java/com/nexusomega/maps/twinlab/TwinLabLaunchActivity.kt#onCreate@12` | Separate owner and no scientific-IMU start assertion | CP80 census owner UNKNOWN |
| Upload / remote control boundary | `app/src/main/java/com/nexusomega/maps/sensor/ScientificImuUploader.kt#upload@241` | `app/src/main/java/com/nexusomega/maps/NexusMapsApplication.kt#onCreate@20` | Local-only CP80; no network or remote mutation | CP80 scope |
| VIGIL package/update admission | `app/build.gradle.kts` | `Registry/source/artifact digest preflight` | Census validator + synthetic dryrun; no auto-install | CP80 VIGIL fixtures |
