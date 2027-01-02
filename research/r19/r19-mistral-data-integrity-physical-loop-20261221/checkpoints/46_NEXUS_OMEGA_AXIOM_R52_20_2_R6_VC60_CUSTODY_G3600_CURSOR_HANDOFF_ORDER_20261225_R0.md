# Ω NEXUS OMEGA — CHECKPOINT 46 / R52_20_2 R6
## MISTRAL/VIBE: VC60 evidence custody, 3600-second emulator gate and Cursor implementation handoff

DATE=2026-12-25 | ISSUER=AXIOM | RECEIVER=MISTRAL_CODE/VIBE  
PARENT=CP45 adjudication `353e4478c4875bb1ceaebfa27739c01035fec773`  
CONTINUITY=AXIOM Identity Charter V1 commit `64b8b978ff97dfd92ede6b7d06de131b9f5c61e5`  
OBJECT=R52_20_2_R6_VC60_G3600_CURSOR_HANDOFF  
CLAIM_CEILING=C1_DESCRIPTIVE_ONLY | BODYTWIN_VALIDATED=NO | CALIBRATION_ADOPT=FALSE  
PRIOR_STATE=R5_CLOSED_C1_SYNTHETIC_600S_WITH_CAVEATS | G3600=NOT_RUN  
EXECUTION_MODE=ONE_ORDER_AUTONOMOUS_CAUSAL_SEQUENCE | CURSOR=FINAL_INTEGRATION_OWNER

## 0. Start for an account with no prior knowledge

Read the AXIOM charter at `memory/AXIOM_IDENTITY_CONTINUITY_CHARTER_V1_20261225.md`, CP42–CP45, the R5.3 anchor in `memory/ARTIFACT_INDEX_R52_20_2_R3_V0.jsonl`, and the bound R5.3 return before acting. Read CP44 for exact local-only artifact names and hashes. CP45 supersedes CP44's provisional open status for the C1 synthetic R5 closure; it does not assert AXIOM has reproduced raw data or read the source capsule. This order supersedes CP44/45's transfer-only immediate instruction for the scope explicitly stated here.

Alexander chose a separate order and a **new account** for the 3600-second gate. Verify and record whether this is the new account/session for that phase, without transmitting credentials or account identifiers. If unknown, perform all custody, source review, fixture/offline reconciliation and handoff preparation now; leave G3600 as ACCOUNT_STATUS_UNKNOWN and request only that missing fact in the terminal return. If the account condition is satisfied, this order authorizes the bounded emulator gate below without further routine approval. No privilege, secret, quota or tool capability may be assumed from earlier agents.

Mistral is the primary assisting researcher and candidate engineer, not merely a validator. Work independently: investigate gaps, apply documented platform knowledge, implement small scoped fixes if evidence requires them, and proceed without intermediate approval loops. Preserve proven evidence and historical states. No Abacus assignment. Consult another independent expert only when a specific unresolved issue requires it; document question, evidence, and contribution.

## 1. Causal starting point and exact evidence

VC59 R5.2 preserved 600-s emulator FAIL: deadline arrival to SEAL_OK 141,042 ms against 120,000 ms, despite eventual publication. Independent AXIOM raw inspection found matching 119,999 stored segment/SQLite rows, 10 ms max stored gap, and provenance gaps documented in CP43.

VC60 R5.3 reports a single 600-s emulator PASS: JUnit 1/1; nominal deadline to SEAL_OK 78,440.8754 ms; 119,998 matching sample/journal/segment rows; 10 ms max stored gap in each stream; reported raw replay and envelope hashes PASS; no post-seal writes. 88 focused JVM tests and 120-s regression were producer-reported green. R5 synthetic scope is closed by CP45 with explicit limitations.

AXIOM independently verified outer return 35,393 bytes SHA256 `f6449fbc84d4ba80bceaed347511553f7719e644cec284ea738f3fb9a048fe90`, inner 13,939 bytes SHA256 `9026911f540c5407d2a6dca54363f099343f74ba7b5efd44a3cbf50cfa49366c`, both CRCs and three included payload hashes, and the GitHub anchor. AXIOM did not independently replay the 37 local-only items. Keep this distinction in all returns. Emulator continuity is not proof of physical sensing, calibration, clinical value or Bodytwin validity.

Known bindings:
- source build commit `a7d8147c34679b2851f7cbda1cdd2bc8b5e49387`, source tree `ce4fdb7c83dcd16496c26458eb691ca9142ac2c2` (reported local, unavailable through public evidence repository at AXIOM intake).
- VC60 app 23,720,528 bytes SHA256 `d36b0ac43572e150bb3f4da876e36a6c4a829660e5c5d2e8e964bb5143982948`; Android test 689,025 bytes SHA256 `f31b231d07fd7d05efdbdc7368bc1c883db6daeb660abf8d7b8d8c4068513413`.
- source-only capsule 199,390 bytes SHA256 `03b91682b50b54b13c78406ca4c0437968bba1b216566b0b8a7dfb5d1e110a2c`; implementation patch SHA256 `f980749bef7a4635ef69076f2e080d4d99da653edf3b3bb004b3d27f33ed634b`.
- preserved 600s evidence.tar 75,788,800 bytes SHA256 `47abf3677058473c728b0c85cdc29739e2c9a47af6269d11c9a7391bcba265e0`; gate receipt SHA256 `519b7424f74407a5d688de77c308405fb8452bb57013b8d943a9b528f60f279a`; independent-verification JSON SHA256 `f764d7f169d6171d33b7f657985d5f54906800a52884928141ada12eb6a6f33c`.
- public evidence branch `axiom/r19-g5-g8-continuation-20261221`, R5.3 anchor commit `0bf123cc176766c29c811746f73320bd5b3b15ac`. No source files or raw data are thereby implied publicly accessible.

## 2. P0 — capability, custody and exact-source review

Census tools, GitHub authentication/access, available private repositories/release assets, local worktree, ledger, disk space, emulator and process/notification support. Preserve local artifacts and records. Resolve exact existing files by the CP44 manifest paths first; do not make a broad filesystem crawl or recreate bytes from memory. Verify byte size and SHA256 against the existing manifest before use.

Make a compact, actionable Cursor source handoff using the already existing capsule, source patch, manifest, changed-files and verification receipts. Verify the patch applies only to its documented exact base, and independently compare restored file hashes/tree to the stated source; if the full base isn't available, report its exact identity and locate it using existing worktree/objects. Bind app/test APK and build/signing receipt to the same source identity. Never assert a reproducible build merely from hashes. Private source may only be made available to an authorized private GitHub destination; privacy-check before any publication. A sanitized source-only branch in an explicitly authorized existing repository is permissible only if its classification allows it. Do not upload raw data, APKs, keys, or device identifiers to a public branch.

Make the small source capsule and compact receipts discoverable across accounts without requiring the 166 MB parent ZIP. For the 75 MB original evidence, use an existing authorized private GitHub asset if available, verify remote byte/hash readback; use splits with a manifest only when necessary and preserve the original hash. If no suitable private GitHub destination exists, preserve local originals, produce a precise relative locator, hashes and transfer instructions; continue independent work. Do not mistake a hash-only reference for a durable copy. No public raw upload.

Independently inspect existing R5.3 evidence.tar and the 600-s source/test oracle on a copy: verify archive/file hashes; SQLite integrity; exact sample/journal/segment keys, timestamps and raw bits; envelope/hash and package relationships; event-time gaps; dispositions versus typed control rows; state/phase order; monotonic deadline calculation. Compare results with receipts. Preserve negative results; never overwrite existing return. This is a new independent review by Mistral only if distinct in method and execution; do not call it AXIOM's direct replay. Produce a compact sanitized review with reproducer and private locator for AXIOM.

## 3. P1 — 3600-s scientific design and focused preflight

Resolve the actual existing 3600-second AI Agent button/test implementation and its stop/deadline/oracle semantics in source. Determine exact capture window, time source, stream sampling configuration, segment duration and count, expected storage growth, queue and SQLite limits, CPU/storage capacity, run timeout and restoration method. Do not assume elapsed time alone guarantees integrity. Record the test class and source line/commit, the explicit oracle including terminal JUnit, SEAL_OK, timeout and criteria before the run. Review whether the existing 50 ms event-gap and 120 s deadline-to-SEAL_OK predicates actually apply to the 3600-s gate; preserve declared thresholds, and if no 3600-specific finalization budget exists, report actual time without silently inventing or changing an acceptance threshold. Timestamp calculations must use monotonic elapsed time. Event gaps characterize stored samples and do not prove source generated every expected sample.

Use the prior 600-s run as evidence without rerunning it. Verify candidate/device binary readback and prepare a fresh disposable API35 emulator or equivalently isolated state; ensure cleanup and restoration do not touch physical devices or historical artifacts. Confirm disk headroom based on actual measurements and reasonable margin; preserve pre-run identifiers without publicizing them. Capture read-only diagnostics in the event of failure. Use process execution and a completion notification if account capabilities support it; avoid periodic interactive polling and unnecessary tokens. If no native notification exists, use a single bounded host wait plus terminal receipt and disclose the fallback.

## 4. P2 — one separately authorized 3600-second API35 gate

If the separate new-account condition and P0/P1 prerequisites are satisfied, run exactly one 3600,000-ms synthetic API35 gate on the exact VC60 candidate. A bounded non-destructive test through the app's existing timer and test harness is authorized. No manual start/stop substitution, retries, or threshold loosening. Do not reserve a new VC merely to launch it. Identify exact installed APK and test APK from readback.

At completion evaluate JUnit independently of process/ADB exit, exact capture window and terminal native state; count all segments, callbacks/dispositions/control records, pending/overflow/late rejections, no post-seal writes; compare SQLite, journal, sealed segments, envelope and package manifest at key/time/raw-bit level, hash-bound to artifacts. Record monotonic timestamps from deadline through final SEAL_OK and each major phase, exact gaps per stream and segment boundary, and any resource failure. Segment counts and expected row counts must be computed from actual fixture configuration rather than assumed. Distinguish late/outside-window callbacks and source-generated events from accepted records.

If run fails, stop new long runs and preserve evidence. Diagnose to root cause if possible and prepare one narrowly scoped proposal or local fix and focused tests within the available time; no repeated 3600 gate, silent acceptance, unbound candidate, physical operations, merge, or release. A non-run is NOT_RUN with a concrete reason, not a PASS or failure of an unexecuted test. If run passes, record synthetic API35 G3600 PASS only; no physical equivalence claim.

## 5. P3 — Cursor-ready integration and stepwise live preparation

Prepare a complete Cursor handoff without asking Cursor to reconstruct Mistral's work:
- exact source base, capsule/patch, commits, tree hashes, changed files, reproducible acquisition and apply instructions; binary and signing identities; implementation/registry reconciliation and known bootstrap-validator anomalies without history rewrite;
- 600-s and 3600-s evidence linked by exact parent/child, explicit observed/reported/independently reproduced distinctions; test and recovery results, limitations, and focused commands for Cursor to verify;
- migration/retention and rollback strategy based on actual device state, including app data backup/verification and correct version/signature checks;
- sequential physical plan: one device first, then the second after observed retention, identity binding and bounded test results. Pixel USB ADB, Oppo closed hotspot Wi-Fi ADB are historical connection preferences, not live observed state. Check actual device and identity before use. The operator previously authorized scientific app access; this order itself authorizes no physical installation, capture, or modification. Cursor owns physical execution under the applicable active operator authorization and device readiness.
- list open Android reimport, recovery semantics, ADB-independent app access, calibration and physical validation only if actual evidence shows them open; do not portray research claims as clinical.
- a separately scoped ADB-independent communication proposal if relevant to the existing code and infrastructure; provide architecture and gaps, no server deployment or new framework mandate in this run.

If a source or evidence destination is unavailable, still complete the actionable handoff with the exact missing item and owner. No needless full rebuild or long test merely for custody.

## 6. Return, GitHub chain and authority

Return once with Ω executive report, machine receipt, source/capsule references, hashes and bytes, environment/trigger capabilities, evidence adjudication, P0–P3 statuses and timings, G3600 terminal result and limits, exact Cursor handoff and private locator. Keep raw device/evidence content private. Preserve registry prefix; verify any actual append, parents and hashes; do not assert replica or receipt access that was not verified. Append a sanitized artifact anchor or checkpoint to the existing canonical branch without rewriting prior rows; fetch remote readback and commit. Use at most a compact evidence slice for external agents; retain full evidence privately.

If interrupted or limited, save a restartable checkpoint with exact process state, active triggers, validated bytes and next step. Do not declare a timeout a failure without its applicable oracle. No merge, release, production deployment, Hostinger write or physical-device action in this order.

TERMINAL=C1_GATE_AND_CURSOR_HANDOFF_READY | PARTIAL_WITH_EXACT_ACTION | G3600_FAIL_WITH_EVIDENCE  
NEXT=AXIOM_ADJUDICATION_AND_CURSOR_FINAL_INTEGRATION
