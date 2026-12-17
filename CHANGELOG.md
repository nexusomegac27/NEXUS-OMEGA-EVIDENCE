# CHANGELOG — development iterations of this revision (honest evidence chain)

All fixture sets, seeds, expected dispositions and tolerances were pre-registered before
the first probe run and never changed. The candidate source evolved through documented
bug-fix iterations; each iteration was compiled and re-run. The final revision is bound
in PREREGISTRATION.json (source manifest 874864b1…) and the official log
build/probes_final.log (55 PASS / 0 FAIL / 1 NOT_RUN).

1. **R0-dev1 — compile fixes**: AdmitError extended Throwable; Ledger.transition moved to
   companion (entry-synchronized); gate emittedRaws removed; deterministic packer added
   (JRE-only image lacks `jar`).
2. **R0-dev2 — codec/json**: boot/session space-padding for scopes with <4 ASCII chars
   (fixture corpora unchanged: they use exact 4-byte boots); CanonicalJson null handling.
3. **R0-dev3 — readback double-hash bug (material)**: `Crypto.sha256Hex(md.digest())`
   hashed the ALREADY digested bytes a second time in Store.canonicalPayloadDigest,
   fingerprintTx, reconcileAsCommitted and terminal re-reads. Isolated via a Kotlin
   script (sha256(concat) == oracle, md-sequential == divergent). Fixed by accumulating
   into ByteArrayOutputStream and hashing once. Verified against the independent Python
   oracle; caught by D07/D27 byte-identity assertions. This bug would have invalidated
   every payload-digest proof had it survived.
4. **R0-dev4 — retryBatch design (material)**: UNKNOWN/failed batches need BOTH paths:
   (a) reconcile against actual bytes (commit may have landed), and (b) fresh insert of
   the exact unresolved identities with the original bytes (rows proven absent). Gate
   `rollbackStuckTx()` added inside insertBatch; safe only after rows-proven-absent
   (a landed commit ends the transaction, so an active tx implies non-durable changes).
5. **R0-dev5 — COMMIT-BUSY engine truth (material, new counter-evidence)**: the JDBC
   autoCommit flag is not authoritative after COMMIT-BUSY. Classification now probes the
   second-writer lock truth; both outcomes typed (tx-still-active/rollback-busy →
   UNKNOWN; tx-ended → UNKNOWN + poisoned-connection recovery). Engine-level cross-check
   on libsqlite3 3.54.1 (oracle/sqlite_engine_probe.json) confirms COMMIT-BUSY keeps the
   transaction ACTIVE and a failed COMMIT leaves a hot journal that blocks new
   connections until the writer connection rolls back. Poisoned-connection recovery
   (forced rollback + reconnect) added to the store.
6. **R0-dev6 — probe determinism**: ProbeCtx.dir now deletes stale directories (stale
   fence/batch rows would leak across runs); executor probe uses queue-state gating;
   D24 observation fields de-inverted.
7. **R0-dev7 — CrashChild time domain (material)**: the crash child's seal used stop=5000
   below the corpus T0 domain → TIME_WINDOW_VIOLATION. Fixed (stop=199,000,000 within
   [99,000,000, 200,000,000)); D20 then verified receipt byte-identity under real SIGKILL.
8. **R0-final**: full suite 55 PASS / 0 FAIL / 1 NOT_RUN (D28 T18); mutants regenerated
   against the final source (M6/M9 anchors updated for the changed code), 10/10 killed.
