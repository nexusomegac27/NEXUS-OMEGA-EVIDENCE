# Ω CP51 — R7.1 adjudication and measured efficiency foundation
2026-12-26 | AXIOM | C1_DESCRIPTIVE_ONLY
Parent f30b76e8df976d25ed1543bde5e051e532336947; exact CP50 order pinned
0241e1364381437a77b2ee4025bd7416ca403850. Remote index 36 rows; prior 35
byte-prefix matched. CP50 sanitized anchor 6584101eaec7a832af1eec5f4d855391e75a89b2e4dbde94264db992aefc6f7a.

## Independent intake and evidence
Operator ZIP 76,833,046 B SHA256
2bdc75a269b89af1d7d3cfd3a443a58f3ec2609112a21ca9f43322de5cf79704.
Outer CRC PASS; 11/11 checksum entries; private manifest 60/60 size+hash;
both nested ZIP CRC PASS; sanitized 9448 B same hash as index.
Private raw DB read-only immutable, integrity_check ok. New session:
119997 samples = 119997 journal = 119997 segments, exact set equality
over stream, seq, event_ns, arrival_ns, three IEEE-754 binary64 values
(recomputed from NDJSON numeric lexemes); no missing, extra or mismatched
fields. ACC 59997, GYRO 60000; each max sorted event gap 10,000,000 ns.
Published envelope file hash+bytes matches DB publication receipt,
119997 unique stream/seq keys identical; raw-record envelope digest formula
not independently recomputed (contract source not in slice). JUnit actual
instrumentation.log OK (1 test), 762.97s; monitor actual 768s elapsed.
Log deadline 15:38:42.563 -> SEAL_OK 15:39:28.480: 45.917 s by same log
wall-clock labels, under 120s; not separately calibrated monotonic interval.
DB final_seal=1, sticky_loss=0, SEALED, commit_in_progress=0, PUBLISHED.
120000 callbacks = 119997 accepted + 3 rejected; one separate control.
Native metrics stopped_before_admission=3, outside_window=0 while durable
disposition OUTSIDE_WINDOW=3. Supplied experiment source
ScientificImuCaptureEngine.kt lines 2601-2620 explicitly maps
STOPPED_BEFORE_ADMISSION to durable OUTSIDE_WINDOW for stopped callbacks;
not evidence of accepted loss. Keep the distinction, confirm same final
source version in local checkout. Native counters clean, conservation gap 0.
No APKs in supplied ZIP: exact binary/signer identity bound by executor
preflight/receipt, not independently rehashed here. Final VC61 source
328b656707025a4bf9012af70f39ab96acf213a6 tree
d5c38d8197bde3e4b2b3683102b2e209a4494ceb; app 23736912 B
93608cafa390981e3b5d78f4f171316bacbceedb738727ab338ba1b5315226c3;
test 681007 B 64dbb1bfb0316089515e01cffc3879b8d5d0d9265cd32c5e85905a322fa5838b.
Verdict: ACCEPT_FINAL_VC61_G600_PASS_C1_EMULATOR_WITH_IDENTITY_RECEIPT_CAVEAT.
No physical/clinical proof. CP47 historical G3600 FAIL remains;
CP50 G3600 NOT_RUN, new candidate NOT_QUALIFIED; no VC62. Never conflate.

## What blocked the learning experiment
Both custom harnesses admitted 0/2000 injected callbacks. Reports show
observed boundary after capture deadline by 254.927s and 197.734s
respectively (same reported elapsed domain); both LATE_OLD_GENERATION,
empty first segment/finalizer precondition failure. This is invalid
harness, not evidence for the original queue stall. Source test
overrides segment start; engine computes boundary start+300s and
uses override only in ACTIVE; subsequent boundary may change. The
test did not prove appropriate window+generation before injecting.
Do not run accelerated/shifted rotation again without a deterministic
boundary contract. Prefer real native timing, test-only duration
parameter using existing bounded helper, actual sensor stream.
CP50 monitor only checked rotation begin/end/failure and 35s limit,
after existing 30s writer timeout. CP47 stall happened minutes after
rotation. Lack of dump in healthy CP50 is not evidence that monitor can
capture original defect. Need independent, event-driven progress across
entire capture (including between rotations) and early trigger before
writer/deadline failure; prove real trigger, not only no-trigger control.
No repetition of exact passing G600 for paperwork. No new G3600 on unchanged VC61.
CP49 diagnostic aggregation not promoted. Main aim: one qualifying
source-bound improvement, not necessarily causal attribution to old CP47.

## GEEP / WAKE
CP50 return: two invalid harness attempts, one valid G600 PASS. Total
agent effort, token cost and avoidable repetition count unknown.
Wake context succeeded in actual Windows checkout with NONE_FROM_WAKE.
12/13 reported because test setup could not create a symlink (WinError
1314); not evidence of failed symlink refusal. v01_1 retains wake.py,
adds mocked refusal path, marks actual Windows symlink test SKIP only
for proven WinError 1314. Linux 14/14 independently pass, actual link
included; Windows retest NOT_RUN by AXIOM. No permission elevation.
New benchmark v01 10/10 tests; CP50 retrospective, not prospective
learning gain. Preserve original R1 Experience Compass. Retrospective
CP50 records bind independent adjudication or exact receipt, not
fabricated precommit. New prospectively planned runs must append PLAN
before execution, REVIEW after, actual metrics or null. No reduction of
quality or authority to make work look efficient. IRP/Chrono/GEEP remain
shadow-only; fresh account trial and GLM v0.2 outstanding.
