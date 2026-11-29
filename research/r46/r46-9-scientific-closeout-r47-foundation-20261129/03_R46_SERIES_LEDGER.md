# Provisional R46 series synthesis through R8
PR heads checked 2026-11-29, all draft/unmerged; prior findings based on earlier adjudications, not complete historical replay this turn. R9 must supply exact full claim ledger and remaining gap dispositions.
| Round | Issue/PR and head | Scoped progress / residual |
|---|---|---|
| R46-1 | #465/#466 d3d952ce4e02086ff6ee3c7b9f92af5afbd9093e | Connectivity and source fidelity; offline prep and read-only routes reported, no runtime validation |
| R46-2 | #468/#469 c2b897c1b4c36987581f9bbaf53ae61d36add682 | Cursor reported ADB read-only CPH2219, installed 1.3.11-vc15, local L0-L3 tests18/18, historical R21 raw match private, final delta APK22946537/f191dd09 prefix, local browser PASS; no install/capture/live write, D1-D3 pending; return source not independently rehashed this turn |
| R46-3 | #470/#471 d7e1c95d276b20254b8c30a4de4b1310d18a1b31 | R21 ACC7014/GYRO7004 reported, same norm moments different covariance, no loss-free inference |
| R46-4 | #476/#477 f39aeeb28b991747af44fe8f18e4a042969480b0 | Conditional RMS26.746236, residual moment bounds .026088..027653 m/s2, affine ranks1/3/3/4/4, unknown rotation gauge, no measured calibration |
| R46-5 | #479/#480 37f186202a288f8ed534c4326c7bf4c5064b8a0a | 30k synthetic shared-error, gating, equal mean different variance; actual filter implementations later defects; no actual OPPO Q/R/NIS/NEES |
| R46-6 | #481/#482 6f8bd7ba8664094fe2c48f6b162b7815510b724d | 6000 synthetic AR1 factor2.88389, offset/phase gauge, clocks/replay; linear KF candidate reproduced subsequently; Van Loan residual corrected |
| R46-7 | #483/#484 31465a5d8c4c32894cb676216a6aedec9839c92f | Neutral full scope R1 supersedes named R0; 69/69 each Python/Node/Java independently replayed prior round, Kotlin not run, signed model correction and parser residuals |
| R46-8 | #485/#486 92596bf50e63d3d65c9c381db9d4e4e31b03818d | Prior 14/14 local SQLite, current 30/30 JS mock and 18/18 local HTTP/crash; new authority, source/observer and semantics residuals |
| R46-9 | active, return pending | Final adjudication and R47 foundation, series not yet closed |
Historical gates unchanged: physical14=0/14, canonical_negative=0/24, quorum=0/3, full_science=0/10, ALT_D ACTIVE, E23 HOLD, W1 OPEN, B01-B05 OPEN, BODYTWIN_VALIDATED=NO, OWNER_ONE_SHOT=NOT_READY. No gate credit from synthetic/reference counts.