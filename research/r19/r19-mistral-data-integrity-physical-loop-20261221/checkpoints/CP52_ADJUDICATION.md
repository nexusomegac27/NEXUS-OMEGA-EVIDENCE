# Ω CP52 — R7.2 independent adjudication and expanded engineering mandate
2026-12-26 | AXIOM | C1_DESCRIPTIVE_ONLY
Parent 725fab1ce45d7598b77ac5b7d3bdfbe3b7da6742.
Remote index 38 rows, exact preceding 37 byte-prefix confirmed against
fd15eaed5bc1d0058df273f6fe93a60a893ec057. GEEP ledger remote 14 -> 15 -> 16
rows at CP51 order, prospective PLAN 1a45bbc8de94fecee81fd951d77ceabbc3ab0c2b,
REVIEW 53722c7ad1030feaf32a070fbe8fb0c0c1b2a76f; prefix preserved.
Review remains INCONCLUSIVE/PARTIAL/REPORTED; 313 ms limited offline preflight,
not round cost. No efficiency-gain claim.

## Independent intake
Operator outer ZIP 199549105 B SHA256
dc040fd9ae472f66ef595a26ff93da6accbed2952aee53ff1be36714a6110838.
CRC PASS; all three component archives CRC PASS, manifest sizes/hashes match.
Combined private stack 99758955 B
4e891defe21bcc7441df082aac64f601a7681971f9016887e33d2ee4f578208c.
CP51 work folder checksum 12/12, private manifest 18/18,
VC61 identity/source slice 11/11. Sanitized CP51 ZIP 12809 B
08b720ead3f73b44ace3e7d72da98ddc8f7db7a1e0aeba31ff362e02fdc358fb.
No private data/binaries or patches published.
Exact app APK 23736912 B 93608cafa390981e3b5d78f4f171316bacbceedb738727ab338ba1b5315226c3;
exact AndroidTest APK 681007 B 64dbb1bfb0316089515e01cffc3879b8d5d0d9265cd32c5e85905a322fa5838b.
Rehashed both independently MATCH. APK v2 signing-block certificate DER digest
both 034a69d80f766e48ea68768f124af7294f35da48f7e065cef15bf2a5c2d44a23.
Certificate extraction is not full cryptographic APK signature verification
(apksigner unavailable here; local executor must verify before install).
Final source owner commit 328b656707025a4bf9012af70f39ab96acf213a6 tree
d5c38d8197bde3e4b2b3683102b2e209a4494ceb per receipt; slice hash match,
full tree not reproduced.

## G600 evidence gap closed
Independent fresh read-only SQLite join of samples+commit_journal, selecting
only CP50 session, recomputed canonical fields including commit-batch ID
against exact R52MeasurementContract.kt (hash in source slice). This fixture
has three finite binary64 values (0, 0.812345027923584, 9.776321411132812),
for which ordinary decimal representation matches Java canonical representation;
not a general Java-double formatting oracle. 119997/119997 hashes match,
119997 unique envelope keys, missing/mismatch 0; published envelope SHA/bytes/
entry count match DB receipt. No new Android run. Previously verified CP51
DB/journal/segment exact fields, gap 10ms both, deadline-to-SEAL_OK 45.917s
log interval, JUnit PASS. CP50 final VC61 G600 ACCEPTED (C1 emulator).
Historical CP47 G3600 FAIL remains unchanged; no new candidate, long diagnostic
or repair. WAKE Windows 13 pass/1 OS symlink skip reported, not independent
Windows execution. No new physical proof, no calibration adoption.

## Source-specific monitor finding (not historical root cause)
Read exact final slice (source hashes matched). In ScientificImuCaptureEngine.kt:
- L1439 writeMetricsObserverForTest receives FINAL stop snapshot only.
- L1835 committedSampleObserverForTest observes rows downstream of durable
  commit, suitable for count/last progress, not pre-commit ingress.
- L2531-2540 callbackIngressObserverForTest invoked by completeCallbackIngress,
  not a live arrival clock: using it alone during stall may hide growth.
- L2976-2985 offloadSubmissionObserverForTest fires before pool.execute, hence
  ATTEMPTED submission, not proof enqueue succeeded. Use attempt counter and
  separately admitted/enqueued/committed metrics; not exact queue depth.
- L3136-3139 offloadBatchObserverForTest and batch timing only at dequeue;
  max wait and oldest-dequeued age are stale when no batch dequeues.
  L3142-3159 reservation batch waits share 30s deadline.
- L616-642 rotationDebugSnapshotForTest supplies phase/generation/barriers
  when safely accessed through an actual engine instance; do not assume
  singleton visibility or use reflection into production fields.
- R52R2StartStopInstrumentedTest.kt L236-343 bounded helper uses native profile
  and count-only hooks; L403ff older runProductionWindow retains full rows
  and ingress records, unsuitable for long diagnostic. L1303-1329
  startCapture accepts duration/runCard/profile args, but profile IDs are
  frozen SmtProfile 30/120/600/3600. Do not equate transport acceptance with
  profile validity. Test-only diagnostic route must use legitimate non-profile
  duration if supported, else separately bound diagnostic variant or a
  predeclared owner-safe early-stop on valid profile, not a gate PASS.
These findings explain why the prepared offline trigger cannot establish
live observation; no proof of original blocking operation from source alone.

## Decision
CP51 limited preflight accepted, R7 continues. Missing observer/dump is a
development task, not a reason to return for permission. Operator explicitly
expands Mistral's candidate-development/research mandate. CP52 authorizes
implementation/testing in isolated worktree and disposable emulator only,
including genuine positive+negative runtime observer tests and one bounded
diagnostic; candidate repair and qualification under fixed invariants.
Production installed app, real devices, canonical integration/release remain
untouched pending separate AXIOM GO and operator-authorized Cursor integration.
Avoid redundant 199MB archives: retain private originals locally with
durable hashes/locators; future compact deltas, no automatic duplication.
