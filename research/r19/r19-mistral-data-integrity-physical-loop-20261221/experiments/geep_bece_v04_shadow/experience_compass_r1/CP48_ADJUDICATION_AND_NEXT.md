# Ω CP48 — AXIOM partial adjudication and GEEP experience intake

DATE = 2026-12-26
STATE = PARTIAL_C1_DIAGNOSTIC_EVIDENCE_AND_RESEARCH_MEMORY
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
G3600_CP47 = G3600_FAIL_WITH_EVIDENCE
FINAL_VC61_G600 = NOT_RUN
PRODUCTION_REPAIR = NO
PHYSICAL_EXECUTION = NOT_RUN

Parent public anchor: 92712d9cd7ad88e04926feff5f7f8d6ea2e2f09e.
AXIOM independently read back the 33-row remote artifact index; byte-exact
against the supplied CP48 readback; SHA256
a66d9a536acf8802be0bd66c53c22ca8f229b55624e6b1e02124762f643735a9.
The 32-row prefix matches the supplied predecessor. No rewriting.

Outer CP48-D~1.ZIP CRC PASS, 39 members, SHA256
3a7a95e22b6a4493a76cdc28f654a535f99ac8588d41d7bb365a42df16420480.
All 10 outer SHA256SUMS entries match. Nested sanitized ZIP: 6,678 bytes,
CRC PASS, 3 entries, SHA256
6c29dbce60c0a54c20a35f8c51b6de9f799e31a3026b09f4bcd079d24aa3fcb6.
Nested private bundle CRC PASS, 4 entries, SHA256
ebc3b3e84514b39ef89481c240a996afb09baf038fc33efb622e4b6001de5a24.
Private source patch and raw logs retained in operator custody; not uploaded.

Observed in supplied reports, not a new independently executed Android test:
- Injected latch captured offload reservation wait and writer latch; expected diagnostic.
- Artificial unpaced overload exposed writer disposition query; historical root cause unknown.
- Incorrect pre-STOP pending-zero assertion: 616 pending at ~200 callbacks/s
  corresponds to about 3.08 s; known 3 s reorder window, idle threads and
  clean STOP are consistent with intentional retention, not proven deadlock.
- Corrected 1,000-row/100-Hz-per-stream synthetic control clean on final STOP:
  1,000 SQLite and segment rows, 0 gap, pending 0, no drain timeout.
- 15 focused JVM tests reported green. Adapter log reports 85 tests OK,
  matching supplied log hash; 3 adapter artifacts missing, no independent
  rerun possible. Raw per-probe reports and exact APK bytes not supplied.
- 2,048 historical DB-only rows remain preserved, not repaired by CP48.

Next efficient R52 action (existing Cursor integration authority unchanged):
preserve CP47 as fail and use CP48 diagnostic patch as isolated probes only.
No speculation based solely on a sampled rawQuery stack; no repeated G3600
until a new exact candidate is qualified. Separate intentional reorder-held
work from the actual offload queue depth and oldest work age; measure producer
arrival and worker completions per short interval. At roughly 200 arrivals/s,
a 2,048 queue would fill in ~10.24 s at zero service from empty, a simple
diagnostic bound only (not the measured stall cause). Match copied DB sizes
and rotation state, compare query plans, transaction durations, writer
reservation latency, scheduler/GC/I/O observations and no-hook controls.
A repeatable target-rate contention mechanism under matching fixture conditions
can justify a bounded repair even if the historical thread stack is missing.
No requirement to exactly recreate inaccessible historical circumstances;
do not weaken accounting, FIFO, publication or thresholds. Pass an exact
repaired candidate G600 then one fresh G3600, not a diagnostic APK alias.
Cursor owns final integration / physical activation. GEEP cannot pass these
gates or enlarge an agent's authority.

For the next Mistral handoff only, obtain:
- curiosity_fw/fail_closed_adapter.py SHA256 b60e96aec5fc777e2726ad1e54a3a13609476c163c897bfe1a824781ee7d4494
- curiosity_fw/tests/test_fail_closed_adapter.py SHA256 e0f7d1a64b0ec0eb24b09d5430613d8912f4fa2318cd18cde3823ab45d9e1396
- CP48_GEEP_RESEARCH_REPORT.md SHA256 9a594432e0b1b2baf88510fc8ffb7847eef6400a814ca5aa82d567caa6cce392
Use prior bound v0.4 research GitHub directory, no repeat broad discovery.
New Experience Compass R1 is separate; seed is historical (not calibrated).
Next assigned researcher should register prospective plans and append
actual terminal outcomes one time per independent episode. No extra GEEP
run burden on R52, no additional app constraints.
