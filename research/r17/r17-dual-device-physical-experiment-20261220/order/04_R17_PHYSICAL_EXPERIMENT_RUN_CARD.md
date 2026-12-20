# R17 Physical Experiment Run Card

## Before operator movement

1. Rehash the compact handoff and bind the Git commit used for source inspection.
2. Resolve Pixel `58201JEBF06640` over USB and Oppo `adb-93bd1037-WQ21VM._adb-tls-connect._tcp` over the closed hotspot WLAN.
3. Record `adb devices -l` plus manufacturer, model, device, build fingerprint, Android release/security patch and Nexus package/signature/version for both devices.
4. Verify candidate APK bytes and signer. Never uninstall or clear app data to overcome a mismatch.
5. Demonstrate exactly one hardware sensor capture owner. TwinLab/Visual Bodytwin may consume exported data but may not register a second physical listener.
6. Create a run directory whose name contains no personal name, IP address or location.
7. Record host wallclock/monotonic and device elapsed-realtime mapping pairs before every experiment block and after the final block.

## Experiment blocks

Each block requires a unique `run_id`, device placement, operator start marker, operator stop marker, repetition number and outcome.

| Block | Condition | Repetition rule | Primary purpose |
|---|---|---|---|
| B01 | Stable surface, neutral orientation | at least 3 | baseline bias, noise, sample timing |
| B02 | Stable surface, documented device orientations | at least 3 per chosen orientation | axis/sign/scale consistency |
| B03 | Operator seated, neutral | at least 3 | body-coupled rest baseline |
| B04 | Operator standing, neutral | at least 3 | posture transition baseline |
| B05 | Normal walking on free, level path | at least 3 | periodic motion and cross-device timing |
| B06 | Controlled left/right direction changes | balanced repetitions | turn response and symmetry description |
| B07 | Slow sit-to-stand and stand-to-sit | at least 3 | vertical/transient response |
| B08 | Controlled device-axis rotations without body strain | at least 3 | dynamic axis and gyro response |

No running, jumping, maximal exertion or unstable-surface task belongs to R17. The operator may reduce or omit a block; record `PARTIAL_OPERATOR_STOP` rather than inventing data.

## Required channels

- Raw accelerometer, gyroscope and available magnetometer values.
- Android `SensorEvent.timestamp`, delivery/ingest time and event `accuracy`.
- Sensor identity, vendor, version, resolution, maximum range, minimum delay, FIFO capacity and wake-up status.
- App session and sample IDs, lifecycle markers, capture-owner identity and error states.
- Device battery and temperature observations before/after blocks.
- APK SHA-256, signer, versionCode/versionName and source/build digest.

## Immediate checks after each block

- No nonmonotone per-sensor timestamps.
- No duplicate raw IDs or Raw/Derived collisions.
- Required event accuracy and sensor inventory preserved.
- Exported rows equal indexed rows.
- Every discontinuity, reconnect, app restart, lost sample or thermal event recorded.
- Raw bytes are sealed before any derived transformation.

## Final checks

1. Export SQLite, envelope and manifest atomically.
2. Rehash every file and create a raw-data index.
3. Reimport into a clean analysis directory.
4. Replay twice and compare deterministic result digests.
5. Run required negative mutants.
6. Store raw datasets as separately addressed chunks of at most 25 MiB.
7. Create the compact return of at most 5 MiB with references to raw chunks.
8. Produce bounded R18 patches and rollback instructions; do not activate calibration coefficients in R17.

## Stop conditions

Stop only the affected block for operator request/discomfort, environmental hazard, overheating, cable damage, repeated transport loss or raw-evidence corruption. Preserve earlier evidence. A failed block does not erase successful blocks or justify a global undocumented hold.
