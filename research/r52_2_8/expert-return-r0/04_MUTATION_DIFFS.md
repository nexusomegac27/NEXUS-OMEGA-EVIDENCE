# MUTATION_DIFFS — 12 reale Quell-Mutanten (je eine semantische Änderung)

Evidence class: SOURCE_MUTATION (kein Design-Only-Mutant, kein Input-Mutant, keine Umbenennung).
Je Mutant: Diff gegen den Kandidatenstand r0, Build, vollständiger Suite-Lauf, beobachtete Killer.

| Mutant | Behauptung (Vertrag) | Erwarteter Killer | Beobachtete Killer | Verdict | Dauer |
|---|---|---|---|---|---|
| M1 | P0.2: transaction/batch counters are never used as a record offset or index | R8-D08 | R8-D06, R8-D08, R8-D27, R7-C24 | MUTANT_KILLED | 68.8s |
| M2 | P0.3-P0.5: terminal receipt/fence is written only after all seal preconditions are jointly proven | R8-D14 | R8-D14, R8-D16, R8-D17, R8-D18, R7-C06, R7-C07, R8-D20, R8-D21, R8-D23, R8-D25, R7-C10, R8-D32 | MUTANT_KILLED | 108.9s |
| M3 | P0.8: readback trusts recomputed digest of actual BLOB bytes, never the stored digest column | R8-D12 | R8-D12, R7-C20 | MUTANT_KILLED | 72.0s |
| M4 | P1.E: covariance backtransform Sigma = D * Sigma_s * D^T is applied exactly, including off-diagonals | R8-D29 | R8-D29, R7-C22 | MUTANT_KILLED | 71.7s |
| M5 | P1.E: sigma^2 underflow to zero is a typed NUMERIC_LIMIT reject, never a zero-uncertainty success | R8-D30 | R8-D30 | MUTANT_KILLED | 71.5s |
| M6 | P0.7: ledger invariant validator is set-based (pairwise disjoint classes), not count-based | R8-D05 | R8-D05 | MUTANT_KILLED | 67.5s |
| M7 | P0.6: COMMIT-SQLITE_BUSY leaves the transaction active and retryable (DEFINITELY_FAILED would be a false claim) | R8-D10 | R8-D10, R7-C16 | MUTANT_KILLED | 72.8s |
| M8 | P0.7: offered bytes are owned (copied); caller buffer mutation cannot alter stored records | R8-D03 | R8-D03, R7-C03 | MUTANT_KILLED | 70.1s |
| M9 | P0.8: integrity digest covers the full record bytes, not a subset | R8-D12 | R8-D03, R7-C01, R7-C03, R8-D12, R7-C20, R7-C13 | MUTANT_KILLED | 70.4s |
| M10 | P0.7: per-event admission performs full typed syntax validation before ledger admission | R8-D02 | R8-D02 | MUTANT_KILLED | 73.9s |
| M11 | P0.4: final terminal transaction is guarded against TOCTOU by snapshot-version re-verification inside the transaction | R8-D18 | R8-D18 | MUTANT_KILLED | 71.4s |
| M12 | P0.6: failed BEGIN IMMEDIATE leaves no active transaction; tx-activity is verified, never claimed from the error path | R8-D09 | R8-D09 | MUTANT_KILLED | 71.2s |

---

## M1 — P0.2: transaction/batch counters are never used as a record offset or index

Erwarteter Killer: R8-D08; beobachtete Killer: R8-D06, R8-D08, R8-D27, R7-C24; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 68.8s).

```diff  (nexus/r8/Store.kt)
--- src/nexus/r8/Store.kt	2026-12-17 22:19:03.178733631 +0000
+++ mutants/M1/src/nexus/r8/Store.kt	2026-12-17 22:48:45.749292230 +0000
@@ -191,7 +191,8 @@
         val b = rec.bytes
         val ps = writer.prepareStatement(
             "INSERT INTO records(scope_key, stream, seq, t0, t1, t2, flags, blob, digest, batch_id) VALUES(?,?,?,?,?,?,?,?,?,?)")
-        ps.setString(1, scopeKey); ps.setInt(2, rec.identity.stream); ps.setLong(3, rec.identity.seq)
+        val seqOffset = writer.createStatement().use { st -> st.executeQuery("SELECT COUNT(*) FROM batches").getLong(1) }
+        ps.setString(1, scopeKey); ps.setInt(2, rec.identity.stream); ps.setLong(3, rec.identity.seq + seqOffset)
         ps.setLong(4, Legacy50.t0(b)); ps.setLong(5, Legacy50.t1(b)); ps.setLong(6, Legacy50.t2(b))
         ps.setInt(7, Legacy50.flags(b)); ps.setBytes(8, b); ps.setString(9, rec.digest)
         ps.setString(10, batchId)
```

Mutant-Beweismittel: `mutants/M1/src/` (vollständiger gepatchter Quellstand), `mutants/M1/results/HARNESS_RESULTS.json`.

## M2 — P0.3-P0.5: terminal receipt/fence is written only after all seal preconditions are jointly proven

Erwarteter Killer: R8-D14; beobachtete Killer: R8-D14, R8-D16, R8-D17, R8-D18, R7-C06, R7-C07, R8-D20, R8-D21, R8-D23, R8-D25, R7-C10, R8-D32; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 108.9s).

```diff  (nexus/r8/Session.kt)
--- src/nexus/r8/Session.kt	2026-12-17 22:06:33.575243622 +0000
+++ mutants/M2/src/nexus/r8/Session.kt	2026-12-17 22:49:54.585282710 +0000
@@ -439,6 +439,9 @@
         if (state == SessionState.TERMINAL_SUCCESS) {
             terminalReceipt?.let { return SealOutcome.SEALED_SUCCESS } // idempotent, never rewritten
         }
+        store.writeTerminal(buildReceipt("SEALED_SUCCESS", 0L, "", "", 0), utc())
+        state = SessionState.TERMINAL_SUCCESS
+        return SealOutcome.SEALED_SUCCESS
         if (state == SessionState.TERMINAL_INCOMPLETE) return SealOutcome.TERMINAL_INCOMPLETE
         if (state != SessionState.STOP_BOUND_DRAINING) { lastRefusalReason = "NOT_STOP_BOUND"; return SealOutcome.REFUSED }
         if (firstValidStopNs == null) { lastRefusalReason = "NO_VALID_STOP"; return SealOutcome.REFUSED }
```

Mutant-Beweismittel: `mutants/M2/src/` (vollständiger gepatchter Quellstand), `mutants/M2/results/HARNESS_RESULTS.json`.

## M3 — P0.8: readback trusts recomputed digest of actual BLOB bytes, never the stored digest column

Erwarteter Killer: R8-D12; beobachtete Killer: R8-D12, R7-C20; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 72.0s).

```diff  (nexus/r8/Store.kt)
--- src/nexus/r8/Store.kt	2026-12-17 22:19:03.178733631 +0000
+++ mutants/M3/src/nexus/r8/Store.kt	2026-12-17 22:51:43.459120064 +0000
@@ -224,7 +224,7 @@
             while (rs.next()) {
                 val stream = rs.getInt(1); val seq = rs.getLong(2)
                 val bytes = rs.getBytes(7); val storedDigest = rs.getString(8)
-                val actual = if (rehash) Digest.sha256(bytes) else storedDigest
+                val actual = storedDigest
                 val id = RecordIdentity(headerOf(scopeKey)!!.first, headerOf(scopeKey)!!.second,
                     headerOf(scopeKey)!!.third, headerOf(scopeKey)!!.fourth, stream, seq)
                 out.add(StoredRow(id, bytes, actual, rs.getLong(3), rs.getLong(4), rs.getLong(5), rs.getInt(6), rs.getString(9)))
```

Mutant-Beweismittel: `mutants/M3/src/` (vollständiger gepatchter Quellstand), `mutants/M3/results/HARNESS_RESULTS.json`.

## M4 — P1.E: covariance backtransform Sigma = D * Sigma_s * D^T is applied exactly, including off-diagonals

Erwarteter Killer: R8-D29; beobachtete Killer: R8-D29, R7-C22; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 71.7s).

```diff  (nexus/r8/Calib.kt)
--- src/nexus/r8/Calib.kt	2026-12-17 21:57:32.162161703 +0000
+++ mutants/M4/src/nexus/r8/Calib.kt	2026-12-17 22:52:55.424228121 +0000
@@ -209,7 +209,7 @@
         val p = d.size
         return DoubleArray(p * p) { idx ->
             val i = idx / p; val j = idx % p
-            d[i] * covScaled[idx] * d[j]
+            covScaled[idx]
         }
     }
```

Mutant-Beweismittel: `mutants/M4/src/` (vollständiger gepatchter Quellstand), `mutants/M4/results/HARNESS_RESULTS.json`.

## M5 — P1.E: sigma^2 underflow to zero is a typed NUMERIC_LIMIT reject, never a zero-uncertainty success

Erwarteter Killer: R8-D30; beobachtete Killer: R8-D30; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 71.5s).

```diff  (nexus/r8/Calib.kt)
--- src/nexus/r8/Calib.kt	2026-12-17 21:57:32.162161703 +0000
+++ mutants/M5/src/nexus/r8/Calib.kt	2026-12-17 22:54:07.105608348 +0000
@@ -43,7 +43,6 @@
             if (!knownSigma.isFinite() || knownSigma <= 0.0) return CalibOutcome.Reject("INVALID_SIGMA", "sigma=$knownSigma")
             val s2 = knownSigma * knownSigma
             if (!s2.isFinite()) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma^2 overflow: sigma=$knownSigma")
-            if (s2 == 0.0) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma^2 underflow to 0: sigma=$knownSigma")
         }
         val A = Array(n) { DoubleArray(p + 1) }; for (i in 0 until n) { for (j in 0 until p) A[i][j] = Xin[i][j]; A[i][p] = y[i] }
         // Householder
@@ -101,7 +100,6 @@
             sse / df
         }
         if (!sigma2.isFinite() || sigma2 < 0.0) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma2=$sigma2")
-        if (sigma2 == 0.0 && knownSigma != null) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma2 underflow")
         val cov = DoubleArray(p * p)
         for (i in 0 until p) for (j in 0 until p) {
             var s = 0.0
```

```diff  (nexus/r8/Calib.kt)
--- src/nexus/r8/Calib.kt	2026-12-17 21:57:32.162161703 +0000
+++ mutants/M5/src/nexus/r8/Calib.kt	2026-12-17 22:54:07.105608348 +0000
@@ -43,7 +43,6 @@
             if (!knownSigma.isFinite() || knownSigma <= 0.0) return CalibOutcome.Reject("INVALID_SIGMA", "sigma=$knownSigma")
             val s2 = knownSigma * knownSigma
             if (!s2.isFinite()) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma^2 overflow: sigma=$knownSigma")
-            if (s2 == 0.0) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma^2 underflow to 0: sigma=$knownSigma")
         }
         val A = Array(n) { DoubleArray(p + 1) }; for (i in 0 until n) { for (j in 0 until p) A[i][j] = Xin[i][j]; A[i][p] = y[i] }
         // Householder
@@ -101,7 +100,6 @@
             sse / df
         }
         if (!sigma2.isFinite() || sigma2 < 0.0) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma2=$sigma2")
-        if (sigma2 == 0.0 && knownSigma != null) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma2 underflow")
         val cov = DoubleArray(p * p)
         for (i in 0 until p) for (j in 0 until p) {
             var s = 0.0
```

Mutant-Beweismittel: `mutants/M5/src/` (vollständiger gepatchter Quellstand), `mutants/M5/results/HARNESS_RESULTS.json`.

## M6 — P0.7: ledger invariant validator is set-based (pairwise disjoint classes), not count-based

Erwarteter Killer: R8-D05; beobachtete Killer: R8-D05; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 67.5s).

```diff  (nexus/r8/Reorder.kt)
--- src/nexus/r8/Reorder.kt	2026-12-17 21:57:32.161310136 +0000
+++ mutants/M6/src/nexus/r8/Reorder.kt	2026-12-17 22:55:18.586586297 +0000
@@ -60,6 +60,7 @@
 
     /** Pairwise-disjoint set-based invariant over concrete immutable identities. */
     fun validateDisjoint(): List<String> {
+        return countOnlyValidate()
         val errs = ArrayList<String>()
         val classes = linkedMapOf("C" to committed, "R" to rejected, "P" to pending, "X" to unresolved)
         val seen = HashMap<RecordIdentity, String>()
```

Mutant-Beweismittel: `mutants/M6/src/` (vollständiger gepatchter Quellstand), `mutants/M6/results/HARNESS_RESULTS.json`.

## M7 — P0.6: COMMIT-SQLITE_BUSY leaves the transaction active and retryable (DEFINITELY_FAILED would be a false claim)

Erwarteter Killer: R8-D10; beobachtete Killer: R8-D10, R7-C16; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 72.8s).

```diff  (nexus/r8/Store.kt)
--- src/nexus/r8/Store.kt	2026-12-17 22:19:03.178733631 +0000
+++ mutants/M7/src/nexus/r8/Store.kt	2026-12-17 22:56:26.113720537 +0000
@@ -158,7 +158,7 @@
             txActive = false
             CommitState.COMMITTED_CONFIRMED
         } catch (e: SQLException) {
-            if (isBusy(e)) {
+            if (false) {
                 // COMMIT BUSY: the transaction is still active on this connection.
                 CommitState.ACTIVE_RETRYABLE
             } else {
```

Mutant-Beweismittel: `mutants/M7/src/` (vollständiger gepatchter Quellstand), `mutants/M7/results/HARNESS_RESULTS.json`.

## M8 — P0.7: offered bytes are owned (copied); caller buffer mutation cannot alter stored records

Erwarteter Killer: R8-D03; beobachtete Killer: R8-D03, R7-C03; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 70.1s).

```diff  (nexus/r8/Session.kt)
--- src/nexus/r8/Session.kt	2026-12-17 22:06:33.575243622 +0000
+++ mutants/M8/src/nexus/r8/Session.kt	2026-12-17 22:57:38.895270367 +0000
@@ -221,7 +221,7 @@
             if (at >= cutoff) { return rejectValid(bytes, id0, "CUTOFF_EQUALITY_OR_LATE_ARRIVAL") }
             if (Legacy50.t0(bytes) >= winEnd) { return rejectValid(bytes, id0, "OUT_OF_WINDOW") }
         }
-        val rec = OwnedRecord(id0, bytes.copyOf())
+        val rec = OwnedRecord(id0, bytes)
         val key = rec.key
         when (reorder.decide(key)) {
             ReorderAdmit.LATE_REJECTED -> return rejectValid(bytes, id0, "LATE")
```

Mutant-Beweismittel: `mutants/M8/src/` (vollständiger gepatchter Quellstand), `mutants/M8/results/HARNESS_RESULTS.json`.

## M9 — P0.8: integrity digest covers the full record bytes, not a subset

Erwarteter Killer: R8-D12; beobachtete Killer: R8-D03, R7-C01, R7-C03, R8-D12, R7-C20, R7-C13; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 70.4s).

```diff  (nexus/r8/Core.kt)
--- src/nexus/r8/Core.kt	2026-12-17 21:57:32.159785159 +0000
+++ mutants/M9/src/nexus/r8/Core.kt	2026-12-17 22:58:49.014979678 +0000
@@ -112,7 +112,7 @@
 
 /** Owned immutable record bytes bound to identity, digest over the full byte content. */
 class OwnedRecord(val identity: RecordIdentity, val bytes: ByteArray) {
-    val digest: String = Digest.sha256(bytes)
+    val digest: String = Digest.sha256(java.util.Arrays.copyOfRange(bytes, 0, 40))
     val key: SortKey = SortKey(Legacy50.t0(bytes), identity.stream, identity.seq)
     init { bytes.clone() } // defensive: owned copy; no aliasing of caller buffers
 }
```

```diff  (nexus/r8/Store.kt)
--- src/nexus/r8/Store.kt	2026-12-17 22:19:03.178733631 +0000
+++ mutants/M9/src/nexus/r8/Store.kt	2026-12-17 22:58:49.015059168 +0000
@@ -224,7 +224,7 @@
             while (rs.next()) {
                 val stream = rs.getInt(1); val seq = rs.getLong(2)
                 val bytes = rs.getBytes(7); val storedDigest = rs.getString(8)
-                val actual = if (rehash) Digest.sha256(bytes) else storedDigest
+                val actual = if (rehash) Digest.sha256(java.util.Arrays.copyOfRange(bytes, 0, 40)) else storedDigest
                 val id = RecordIdentity(headerOf(scopeKey)!!.first, headerOf(scopeKey)!!.second,
                     headerOf(scopeKey)!!.third, headerOf(scopeKey)!!.fourth, stream, seq)
                 out.add(StoredRow(id, bytes, actual, rs.getLong(3), rs.getLong(4), rs.getLong(5), rs.getInt(6), rs.getString(9)))
```

Mutant-Beweismittel: `mutants/M9/src/` (vollständiger gepatchter Quellstand), `mutants/M9/results/HARNESS_RESULTS.json`.

## M10 — P0.7: per-event admission performs full typed syntax validation before ledger admission

Erwarteter Killer: R8-D02; beobachtete Killer: R8-D02; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 73.9s).

```diff  (nexus/r8/Core.kt)
--- src/nexus/r8/Core.kt	2026-12-17 21:57:32.159785159 +0000
+++ mutants/M10/src/nexus/r8/Core.kt	2026-12-17 22:59:59.431449837 +0000
@@ -94,6 +94,7 @@
 object RecordSyntax {
     /** Full scope+syntax validation of a 50-byte legacy record against an identity. */
     fun validate(bytes: ByteArray, id: RecordIdentity): SyntaxValidity {
+        return SyntaxValidity.VALID
         if (bytes.size != Legacy50.SIZE) return SyntaxValidity.WRONG_SIZE
         val t0 = Legacy50.t0(bytes); val t1 = Legacy50.t1(bytes); val t2 = Legacy50.t2(bytes)
         if (t0 < 0 || t0 > t1 || t1 > t2) return SyntaxValidity.INVALID_TIME_ORDER
```

Mutant-Beweismittel: `mutants/M10/src/` (vollständiger gepatchter Quellstand), `mutants/M10/results/HARNESS_RESULTS.json`.

## M11 — P0.4: final terminal transaction is guarded against TOCTOU by snapshot-version re-verification inside the transaction

Erwarteter Killer: R8-D18; beobachtete Killer: R8-D18; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 71.4s).

```diff  (nexus/r8/Session.kt)
--- src/nexus/r8/Session.kt	2026-12-17 22:06:33.575243622 +0000
+++ mutants/M11/src/nexus/r8/Session.kt	2026-12-17 23:01:13.287405145 +0000
@@ -462,11 +462,6 @@
         try {
             store.beginImmediate()
             val inTxVersion = store.snapshotVersion()
-            if (inTxVersion != preVersion) {
-                store.rollback()
-                lastRefusalReason = "TOCTOU_VERSION_MISMATCH"
-                return SealOutcome.REFUSED
-            }
             // Re-validate inventory inside the exclusive transaction.
             val ps = store.writer.prepareStatement("SELECT COUNT(*) FROM records WHERE scope_key=?")
             ps.setString(1, scope.scopeKey())
```

Mutant-Beweismittel: `mutants/M11/src/` (vollständiger gepatchter Quellstand), `mutants/M11/results/HARNESS_RESULTS.json`.

## M12 — P0.6: failed BEGIN IMMEDIATE leaves no active transaction; tx-activity is verified, never claimed from the error path

Erwarteter Killer: R8-D09; beobachtete Killer: R8-D09; Verdict: **MUTANT_KILLED** (Build ok, Suite-Lauf komplett, 71.2s).

```diff  (nexus/r8/Store.kt)
--- src/nexus/r8/Store.kt	2026-12-17 22:19:03.178733631 +0000
+++ mutants/M12/src/nexus/r8/Store.kt	2026-12-17 23:02:24.705468836 +0000
@@ -137,7 +137,7 @@
             writer.createStatement().use { it.executeUpdate("BEGIN IMMEDIATE") }
             txActive = true
         } catch (e: SQLException) {
-            // BEGIN failed: engine holds no active transaction on this connection.
+            txActive = true
             throw StoreException("BEGIN_IMMEDIATE_FAILED: ${e.message}", e.message)
         }
     }
```

Mutant-Beweismittel: `mutants/M12/src/` (vollständiger gepatchter Quellstand), `mutants/M12/results/HARNESS_RESULTS.json`.
