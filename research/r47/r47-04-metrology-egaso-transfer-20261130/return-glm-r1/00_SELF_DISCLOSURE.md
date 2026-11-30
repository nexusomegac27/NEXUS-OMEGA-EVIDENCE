# R47-04 GLM-R1 · 00_SELF_DISCLOSURE — external expert, 2026-11-30

OBJECT=R47-04-O-0001/r00; NODE=R47-SO-04-O-0001/r00; LANE=METROLOGY+SO-04 (identical scope A–H plus SO as all experts)
MODEL_FAMILY=GLM (Z.ai); EXACT_VERSION=UNKNOWN (no version attestation available in sandbox)
ENVIRONMENT=Vibe Work sandbox: deterministic TypeScript harness (run_typescript), no NumPy/SciPy, no network I/O in-program, no Node.js; file delivery via authorized public EVIDENCE mirror only.

## Prior exposure (actual, disclosed)
- This lane (GLM family) authored the R47-01 EVIDENCE return (PR #491, prereg 17704e15a35f96a7d3bda05529a83f37b1e0ab2d59a2a762433887b381c64161b, full archive 1dd55d02…8d048) and the R47-03 NOISE return (PR #492, head 10c0d782…45b6c, prereg 74411d18…, results 924c12a0…, runner 52c057cf…, full archive 130591 B 1c88f4c3885304ac5d105dd754bcce3928fae4bab34ee91c2eaa852f7ed8cbb9).
- Therefore this return is NOT independent model-family evidence. Independence here is lane-internal within one model family; AXIOM must weigh accordingly.
- R47-03 peer returns were read only through the AXIOM adjudication 01_R47_03_ADJUDICATION.md (SHA256 32cee16f2d8a87485f23c00322efea5f67eda50cf329b35bee669b96f9cc9551). Peer return bytes were NOT fetched or read directly. Exposure classification: ADJUDICATION_RELAY_ONLY.
- The R47-03 PV return ZIP (74481 B, 7a666091…6d7d6) containing P_T0007_LABYRINTH_ADVERSARIAL.py and P_T0006_M04_CONSERVATION.py is NOT embedded anywhere reachable from this order → original V4 validator and M04 code are SOURCE_GAP for this lane.

## Source families
- F1 order/custody chain: order ZIP NEXUS_OMEGA_AXIOM_R47_04_…20261130_R0.zip (SHA256 4d1d25ef5c29debde36b9db9605c7276edd9ecf010e8059665e45b588ca1f6a5, 175834 B, sidecar MATCH), 10 members 10/10 CRC OK, 9/9 manifest MATCH, commit 4a026ad7cc6f34b12eab8c2fea19126fe0ea90ee, Issue #46 (private custody repo, read-only).
- F2 AXIOM witness data: 03_AXIOM_WITNESS_SUMMARY.json (31f4a8cc…3f28c3) — retrospective AXIOM private replay values used as regression anchors.
- F3 metrology primary sources: BIPM VIM 2.41, GUM-5:2026, NIST 2026 low-frequency gravity-rotation calibration, NIST 2022 Type-B, NIST 2022 Allan gaps, ISO 16063-16 catalog, Tedaldi 2014 record (see 11_SOURCE_REGISTER.md).
- F4 SO/agent-literature: RSE-Bench 2610.19910, Dwork 1506.02629, Inventa 2611.21847, feedback-free 2611.25534, SkillLearnBench 2604.20087, SkillOpt (Microsoft), GEPA, Paper2Agent, OpenEvolve, OpenHands SDK; HAC-DANIS 2611.03477 QUARANTINE.
- F5 prior round identities (hashes only, from adjudication).
- F6 environment precedent (R47-01/R47-03 delivery pattern; public mirror, custody untouched).

## Limits (actual)
- L-01: no access to private raw root bytes → RAW_REPLAY=NOT_RUN; all AXIOM replay values are regression anchors from 03, not re-executed raw analysis.
- L-02: EGASO arms A0–A3 implemented as deterministic algorithmic prototypes; no LLM inference available in sandbox → claims are about harness/estimand properties, NOT agent skill-learning efficacy (explicitly NOT_RUN for LLM arms).
- L-03: MET17/MET18 operate on REIMPLEMENTATION_FROM_ADJUDICATION of documented behavior (X-0003/X-0004); original V4/M04 execution NOT_RUN by AXIOM decision; no claim about originals beyond adjudicated observations.
- L-04: no external time attestation; all timestamps are local sandbox observations.
- L-05: repository license labels/commits not pinned this turn; literature artifacts are reference-only, quarantined where direct access failed.
- L-06: physical work is DESIGN_ONLY per contract; no hardware, no ADB, no APK, no capture.
