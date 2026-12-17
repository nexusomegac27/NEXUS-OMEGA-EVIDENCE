# EXECUTIVE — R52_2_8 GLM Version B (R0, 2026-12-18)

## 1. Intake and remote verification (executed, not assumed)

- R52_2_7 adjudication archive received by operator: SHA-256 `ded296cd…d83f` verified
  byte-identical to the canonical value; ZIP CRC 15/15 OK; internal manifest 14/14 MATCH.
- R52_2_8 order retrieved directly from the pinned commit `cc6b5497e3136556457ed38aaef93883eadb465e`
  (issue #523): order ZIP 55,278 B, SHA-256 `1d7df93a…ee2f6` — exact MATCH; internal
  manifest 7/7 MATCH; CRC 8/8 PASS; inherited R7 order, baseline identity and challenge
  catalog included.
- Environment: kotlinc 2.0.21, OpenJDK 21.0.13.1, sqlite-jdbc 3.46.1.3 (engine 3.46.1),
  Python 3.12.16. No Android build toolchain, no device, no app-original sources.

## 2. What was built (one candidate, one source set)

A complete host-executable Kotlin/JVM integration candidate (package `com.nexusomega.r8`)
implementing the full chain: capture adapter → admission (typed validation) → identity
ledger (disjoint sets C/R/P/X over concrete IDs+digests) → bounded reorder gate
(per-event highwater, inclusive release, late-vs-released-frontier, sticky overflow) →
transactional store (SQLite, BEGIN IMMEDIATE, per-row rowcount, batch identity table,
data_version) → session owner (single authoritative state machine, exact flush-ACK set,
drain barrier, time-window validation) → atomic terminal transaction (receipt + fence,
TOCTOU guard via data_version + in-tx fingerprint) → post-commit fresh re-read →
terminal receipt. Same candidate runs positive, negative, mutation and replay tests.

## 3. Empirical results (actual executions)

- **R8-D01–D32: 31 PASS, 1 NOT_RUN (D28 T18 — AXIOM custody), 0 FAIL.**
- **R7-C01–C24: 24 PASS, 0 FAIL.**
- **Full-lifecycle replay (D27)**: 8 pipelines over two synthetic 50-byte corpora shaped
  after the historical record counts (10,472 + 14,456 = 24,928 records; 523,600 + 722,800 B),
  partitions 1/7/128/full × commit schedules — byte-exact emission and store payload equal
  to the pre-registered independent Python oracle.
- **Real crash probes (D19/D20)**: SIGKILL before terminal commit → prior batches durable,
  no receipt/fence; SIGKILL after terminal commit → receipt byte-identical to an
  independent recomputation (`bd36c192…`), idempotent reconciliation.
- **Engine cross-check** (libsqlite3 3.54.1, independent of the JDBC layer): COMMIT-BUSY
  leaves the transaction ACTIVE; failed COMMIT leaves a journal requiring recovery by a
  fresh connection; statement ABORT is not a transaction rollback. These findings were
  then handled in the candidate: engine-truth lock probing (second-writer probe),
  typed UNKNOWN_OUTCOME, poisoned-connection recovery with forced rollback, and a safe
  `rollbackStuckTx()` gate before retry inserts.
- **SOURCE_MUTATION: 10/10 killed** (count-only ledger validator, transaction-count-as-
  record-offset, INSERT OR IGNORE success, premature fence, receipt mismatch,
  trust-stored-digest, chunk-level highwater, transposed calibration design, blind retry,
  count-only ACK validation) — all compiled, all killed by the designated killer probes.

## 4. Falsification findings that also refute AXIOM-side assumptions

- The JDBC `autoCommit` flag is NOT authoritative for the engine transaction state after
  COMMIT-BUSY (sqlite-jdbc 3.46.1.3 reports the transaction ended while the engine lock
  and hot journal persist). AXIOM's R7 engine probe statement "BUSY at COMMIT → transaction
  active" holds at the C-API level, but the JDBC layer adds a divergent flag layer that
  MUST NOT be trusted for disposition. This is a new counter-evidence item beyond R7.
- A failed COMMIT leaves a hot journal that blocks NEW connections even after the writer's
  transaction flag ended; recovery requires an explicit rollback on the writer connection.
- `Thread.sleep`-free determinism was required: the executor probe uses queue-state gating
  to make the "Future ≠ admission" evidence reproducible.

## 5. Honest limits (details in EVIDENCE_LIMITATIONS.md)

T18 not run by expert; VC29 app sources not bound (typed adapter, no IR2-PASS claim on
app level); SIGKILL ≠ power loss; ENOSPC simulated at the injection seam (rollback-busy
is a real engine condition); calibration digital-only, no adoption; no device I/O; no
native Android build.

## 6. Deliverable

One sealed revision: `NEXUS_OMEGA_GLM_R52_2_8_VERSION_B_RETURN_20261218_R0.zip` with
detached SHA-256 and internal manifest (all files except the manifest itself). Source
tree reproducible from an empty authorized working copy via `build.sh`; probes via
`java -cp build/out1:<kotlin-stdlib>:<sqlite-jdbc> com.nexusomega.r8.probes.ProbesMain all`.
