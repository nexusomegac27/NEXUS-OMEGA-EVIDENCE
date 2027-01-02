# Ω NEXUS OMEGA — CHECKPOINT 47 / R52_20_2 R6.1
## MISTRAL/VIBE: investigate and repair the G3600 finalization timeout

DATE=2026-12-26 | ISSUER=AXIOM | RECEIVER=MISTRAL_CODE/VIBE  
PARENT=CP46 order `e662718606993457bff1c317ce0d46fb2cd2bb30`; G3600 failure anchor `17483aa05359b997c7cd71ecd7a49bda9e4fb5eb`  
AUTHORITY=OPERATOR_DIRECTED_RESEARCH_AND_CANDIDATE_REPAIR  
CLAIM_CEILING=C1_DESCRIPTIVE_ONLY | BODYTWIN_VALIDATED=NO | CALIBRATION_ADOPT=FALSE  
PRIOR=R5_600S_C1_ADJUDICATED_WITH_CAVEATS | G3600_VC60=FAIL  
MODE=ONE_AUTONOMOUS_ORDER | CURSOR=FINAL_INTEGRATION_OWNER

## 0. Continuity and authority

New account: read AXIOM Identity Charter V1, CP43–CP46 and the last two CP46 index rows on branch `axiom/r19-g5-g8-continuation-20261221`. Do not assume inherited memory or device status. Mistral is the primary assisting research and candidate-engineering agent and may investigate, implement and test the fix in this order; no repeated AXIOM or Cursor permission is needed between ordinary phases. This order supersedes the earlier G3600 failure handoff's proposal-only/no-new-candidate limit for the bounded work below. No Abacus round.

Respect prior operator preferences: one process and completion trigger for long runs where actually supported; capability check at start; no repetitive live polling; preserve any existing workflow or background process, do not stop unrelated tasks. If account/time limits intervene, leave an exact resumable checkpoint. Source changes are scoped to a disposable candidate worktree; production integration and physical activation remain with Cursor.

## 1. AXIOM intake and causal finding

The uploaded outer file `R52_20~2(2).ZIP` is 22,226 bytes, SHA256 `42316e997ce2a31d3623aed27d56266fbfc280f81efb0b2188a01af0a6eb1540`; outer CRC PASS. Its embedded sanitized ZIP is 9,054 bytes, SHA256 `65e1167470cf694fc277dbe988f35e94dfb3c20883ae0ff5be45b4909c52023f`; CRC and all six SHA256SUMS entries match, as does the artifact-manifest sidecar `23f77a07d41c4707933c29b8b90c011b36f4c2d328331b9720af46200d6bc833`. AXIOM compared GitHub parent history: CP46 order → CP46 preflight anchor → G3600 failure anchor, linear and append-only. The failure ZIP contains sanitized reports, not the underlying raw files. AXIOM did not independently verify the raw DB/logcat/test or source in this account.

Mistral reports one VC60 API35 G3600 attempt: JUnit 1/1 failed, 3728.424 s, `deadline did not produce a clean seal`; `RECOVERY_PENDING`; SEAL_OK absent. Transport exit 0 does not override JUnit. The report attributes a 30-second future.get TimeoutException to `R52TransactionalWriter.onWriter` during `sqliteReadbackComplete` / `closeAndExport`. It reports SQLite integrity ok, 719,999 equal sample/journal/segment rows, 12 segments, 10 ms max stored gap per stream, zero row mismatches and conservation gap 0, plus 28 outside-window records (12 generation_late + 16 callback_stopped). These observations support preserved recorded data; they do not prove complete sensor generation or successful publication. DB `final_seal=1` is not terminal app publication: `commit_in_progress=1`, envelope OPEN, publication receipt 0 and manifest not committed. The ordered SQL scan of about 4 seconds is not a measurement of Kotlin canonical digest, queue wait, or lock wait. Final failure monotonic timestamp was not captured.

Treat writer timeout as an observed reported failure mode, not a fully isolated root cause. Queue backlog, executing digest cost, SQLite lock/I/O, serialization or post-timeout execution all remain hypotheses. A timed Future.get describes how long the caller waits, not proof the task was stopped; inspect exact cancel/interrupt path, worker lifecycle and later writes. Official references: https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/concurrent/Future.html and https://developer.android.com/reference/android/database/sqlite/SQLiteDatabase .

## 2. P0 — source, evidence and source-of-truth

Locate existing items through their exact CP46 paths and manifest before a broad search. Verify hashes and byte counts first:
- failure `runtime/r53/p3/g3600/evidence.tar` 366,875,648 bytes SHA256 `c549ad9e396cbd694f42f2aafb96d4e5b27e5740fb940506717744cabe6929cb`;
- `junit-console.log` SHA256 `75c75193e3ec2527dec4de10f8bb4d81904898717bbfa52346b790112cd31f5e`;
- `logcat-g3600.txt` SHA256 `5049fc9867ecd0df6b1439cda4a29bc9b9659b298a9282c458a143230d7952ca`;
- `evidence-review.json` SHA256 `6f338d84f377de4207c63c2720cb6cd35af406b79b39af97b222407a0fe6f4d2`;
- `reproduce_evidence_review.py` SHA256 `314f3ce18fbafb222f407b81315f5dde51007a266b0eab2f4c0a4a094e503927`;
- `G3600_SCOPED_PROPOSAL.md` SHA256 `98dc5d514ef7f9b00091ade41a47f8a852a5f84dbc430762eb89197282028a15`;
- VC60 source capsule 199,390 bytes SHA256 `03b91682b50b54b13c78406ca4c0437968bba1b216566b0b8a7dfb5d1e110a2c`, parent source commit `a7d8147c34679b2851f7cbda1cdd2bc8b5e49387`, source tree `ce4fdb7c83dcd16496c26458eb691ca9142ac2c2`. Preserve the exact bound app/test APK hashes from CP46.

Preserve original DB/WAL/SHM and failed AVD; analyze snapshots/copies only. Inspect original source and actual scoped proposal before choosing an architecture. Where originals or source are unavailable, continue any unaffected work; return exact unavailable path/hash and a compact authorized transfer request. A successful AXIOM check of receipt bytes is not independent raw replay.

Provide a small supplemental AXIOM slice containing the proposal, evidence-review, disposition and scan reports, JUnit excerpt, sanitized source fragments and their individual original hashes; do not make a 367-MB transfer a prerequisite for reading the proposal. Share raw evidence and source only through an authorized private location, never the public Evidence branch. Hash-only references are not verified durable backups.

## 3. P1 — quantify causality and select a repair

On copied actual G3600 evidence and exact VC60 code, isolate and separately measure: enqueue time, queue depth/oldest task, worker start, lock acquisition, SQLite connection and transaction, row read/iteration, canonical encoding/digest CPU and bytes, worker finish, caller timeout, cancellation status and any later commit/write. Use monotonic timestamps and total invocation counts. Reproduce deterministically at representative 719,999-row size offline/emulator where feasible; avoid requiring a new one-hour capture to study a preserved dataset. Reconcile P0/P1 profile measurements with evidence and report actual limits.

Evaluate the proposed writer-drain barrier plus consistent read-only snapshot as one option. Check Android/SQLite journaling mode and connection semantics; bind snapshot to the intended generation/session, transaction state and exact durable database evidence, including WAL/checkpoint effects when applicable. Never copy a live DB file blindly or assume a second connection is the same snapshot. Compare current canonical output byte-for-byte, including timestamps and IEEE754 edge cases. Verify queue drains, ordered admission, callback disposition, and no mutations between verification and publication. Examine the risk that a timed-out Future continues on its worker, causing stale/double/late transitions. Preserve one authoritative writer, fail-closed recovery, full hash/integrity checks and monotone state semantics. A barrier alone, timeout increase alone, stale hash cache, fake seal, weakened oracle, dropped rows or unsafely skipping scans do not establish a fix. Choose the simplest demonstrably correct design from evidence, which may differ from the proposal.

## 4. P2 — authorized candidate repair and focused tests

Implement scoped code and any directly affected tests in a clean, identifiable candidate branch/worktree. Maintain previous raw artifacts and ledger prefixes. Derive the next available monotonic VC from the actual current registry (VC61 expected only if free); reserve/build it only once a source decision is justified, bind source commit/tree, app/test hashes, version and signer. Do not equate exact source with identical APK unless verified.

Test the real Kotlin/Android implementation with a deterministic large copied fixture and a small set of relevant JVM/instrumented tests. Include queue backlog vs slow-running digest, timeout/cancel and late-completing worker, DB mutation between snapshot/check/publication, stale generation, duplicate terminal callbacks, writer/snapshot failure, crash/restart and incomplete recovery, bit-exact and nonfinite/negative-zero edge handling, no post-seal writes. Prove conditions on actual terminal state, not just source text or a separate toy model. Measure before/after using matched fixtures and report cold/warm conditions and exclusive/inclusive times; prove no safety predicate weakened.

Verify 30/120s focused regressions as appropriate to the modified path and retain the prior VC60 600s as historical evidence. If the repair affects 600s capture, execute one bounded 600s candidate regression before G3600, with the original 50 ms continuity and existing finalization limits; preserve every result. Retest only when a specific change or failure justifies it.

## 5. P3 — one G3600 candidate verification

This new order authorizes **one** G3600 emulator attempt on the repaired candidate after relevant tests and the representative fixture show the production timeout path is resolved. It is not authorization to rerun unchanged VC60. Record oracle and thresholds before launch, exact APK readbacks, 3,600,000 ms duration, resources, disk headroom, terminal process/JUnit and monotonic deadline-to-SEAL_OK, plus full segments/SQLite/journal/envelope/package reconciliation and callback/control accounting. Existing missing 3600-specific finalization predicate must be explicitly identified; apply only actually bound existing thresholds, do not invent, alter or backdate them. Preserve separate FAIL/NOT_RUN/PASS verdicts and recovery state.

If the fixture or prerequisite fails, do not launch a predictable 3600s failure; continue source research, produce exact fix and handoff, and return a concrete blocker. If one G3600 run fails, preserve it and do not silently retry. Use completion notification supported by the actual account and only one terminal report; long-running process state must remain recoverable after a quota interruption.

## 6. Cursor and canonical handoff

Construct a compact sanitized AXIOM report and machine receipt with complete provenance: original source/patch and candidate source/tree, version/app/test/signing hashes, evidence locations, observed vs producer-reported vs independently reproduced, per-phase metrics, root-cause confidence, test outcomes, preservation/registry prefix and G3600 status. Include source capsule/patch, changed-file manifest and exact base for Cursor in an authorized private GitHub-accessible location if available; otherwise provide honest exact local locator and preserve byte-identical artifacts. Make small evidence/proposal slice available for AXIOM as above. No 166 MB parent ZIP is required for every agent.

Publish only sanitized checkpoint/anchor to the existing public evidence branch, verify remote readback and causal parent; retain private evidence locally or in an authorized private destination. No raw device data, private identifiers, keys or APKs to public repo. Cursor receives an integration-ready candidate and independent targeted regression evidence, not an unexplained stack. Physical installation/capture, deployment, merge/release and server changes remain outside this order; existing operator authorizations for later phases are not revoked.

TERMINAL=FIX_AND_GATE_PASS_C1 | FIX_CANDIDATE_WITH_EVIDENCE | G3600_FAIL_WITH_EVIDENCE | PARTIAL_WITH_EXACT_MISSING_ITEM  
NEXT=AXIOM_ADJUDICATION_AND_CURSOR_INTEGRATION_HANDOFF
