# R18 T01–T06 Dual-Device Run Card

Execute every test first on Pixel, then on Oppo. Create a fresh `run_id` and capture before/after clock anchors. Do not copy observations between devices.

| Test | Owner | Probe | Purpose | Required observation |
|---|---|---|---|---|
| T01 | inactive | inactive | baseline | zero intended flow; owner state confirmed |
| T02 | inactive | started | reproduce missing-owner behavior | explicit owner-unavailable state; no silent IDLE |
| T03 | active | inactive | verify canonical owner | exactly one OS registration domain and canonical samples |
| T04 | active | started | causal comparison | probe consumes canonical samples; T04 compared with T02 |
| T05 | controlled stop | consumer retained | interruption behavior | explicit interruption; no stale synthetic continuation |
| T06 | restarted | consumer retained | recovery | new owner generation; sample flow restored without second owner |

## Per-test capture

- APK bytes/hash, signer, version and source commit.
- Owner state/generation and foreground-service lifecycle.
- OS registrations separated from consumer registrations.
- Canonical and probe sample counts.
- `SensorEvent.timestamp` monotonicity, delivery timing, actual rate and jitter.
- UI state sequence, logs, first-sample latency and reason codes.
- Host/device clock anchors before and after the test.
- Physical raw artifact descriptors and SHA-256.

## Decision

`T04 > T02` in real sample flow with a verified single owner strongly supports H18-01. If T03 or T04 has no canonical flow despite active owner, preserve the result and test permission, sensor inventory, lifecycle, foreground-service, OEM, power and thermal alternatives. Never force a PASS.

