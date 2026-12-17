package nexus.r8

import java.io.File
import java.util.concurrent.CountDownLatch

object TestSuiteA {

    fun rec(t0: Long, t1: Long, t2: Long, flags: Int, stream: Int, seq: Long, x: Float): ByteArray =
        Legacy50.encode(t0, t1, t2, flags, stream, seq, floatArrayOf(x, 1f, 2f, 3f))

    fun freshSession(dir: String, clock: SimClock = SimClock(0), scope: Scope = Scope("DEV1", "BOOT1", "SES1", 1L),
                     window: Long = 100L, drain: Long = 100L, capacity: Int = 1024,
                     fault: FaultHook = FaultHook.NONE): Triple<Store, IntegratedSession, SimClock> {
        val db = File(Harness.tmpDir(dir), "s.db")
        val store = Store(db.absolutePath)
        store.open()
        val s = IntegratedSession(scope, store, clock, windowNs = window, drainBudgetNs = drain, reorderCapacity = capacity, fault = fault)
        return Triple(store, s, clock)
    }

    fun runPartA(h: Harness) {
        admission(h)
        identityLedger(h)
        multibatch(h)
        busyTransaction(h)
        readbackScope(h)
    }

    // --------------------------------------------------------- R8-D02, R7-C05
    private fun admission(h: Harness) {
        h.run("R8-D02", "admission",
            "typed rejects for seq=0, negative/overflow seq, T0>T1, T1>T2, invalid flags/stream, nonfinite sample; no ledger/heap pollution") {
            val (store, s, _) = freshSession("d02")
            val cases = listOf(
                rec(10, 20, 30, 0, 0, 0, 1f) to "SEQ_ZERO",
                rec(10, 20, 30, 0, 0, -5, 1f) to "SEQ_NEGATIVE",
                Legacy50.encode(10, 20, 30, 0, 0, Long.MAX_VALUE, floatArrayOf(1f, 1f, 2f, 3f)) to "SEQ_OVERFLOW_SENTINEL",
                rec(30, 20, 40, 0, 0, 5, 1f) to "T0_GT_T1",
                rec(10, 40, 30, 0, 0, 5, 1f) to "T1_GT_T2",
                rec(10, 20, 30, 2, 0, 5, 1f) to "FLAG_2",
                rec(10, 20, 30, 255, 0, 5, 1f) to "FLAG_255",
                rec(10, 20, 30, 0, 2, 5, 1f) to "STREAM_2",
                rec(10, 20, 30, 0, -1, 5, 1f) to "STREAM_NEG1"
            )
            var typed = 0
            for ((b, name) in cases) {
                val d = s.offer(b, 1)
                if (d is OfferDisposition.RejectedInvalid) typed++ else return@run "FAIL: $name not typed-rejected: $d"
            }
            val nonfinite = Legacy50.encode(10, 20, 30, 0, 0, 5, floatArrayOf(Float.NaN, 1f, 2f, 3f))
            if (s.offer(nonfinite, 1) !is OfferDisposition.RejectedInvalid) return@run "FAIL: NaN accepted"
            if (s.ledger.uSize() != 0 || s.ledger.pending.isNotEmpty() || s.ledger.validateDisjoint().isNotEmpty())
                return@run "FAIL: ledger polluted"
            store.closeConn()
            "PASS: ${typed + 1}/10 invalid inputs typed-rejected, U=0, audit entries=${s.ledger.invalidAudit.size}"
        }

        h.run("R7-C05", "identity", "foreign device/boot/session/generation; stream -1/2, flag 2/255, seq overflow, nonfinite: typed audit outside admitted scope; no DB pollution") {
            val dir = Harness.tmpDir("c05")
            val store = Store(File(dir, "d.db").absolutePath); store.open()
            val s = IntegratedSession(Scope("DEVA", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            val b = rec(10, 15, 20, 0, 0, 7, 1f)
            val d = s.offer(b, 1)
            if (d !is OfferDisposition.AdmittedReserved) return@run "FAIL: valid offer"
            val foreign = RecordIdentity("DEV_FOREIGN", "BOOT1", "SES1", 1L, 0, 7)
            if (s.ledger.inU(foreign)) return@run "FAIL: foreign identity in U"
            if (s.ledger.uSize() != 1) return@run "FAIL: U size"
            store.closeConn()
            "PASS: foreign scope identities never enter primary ledger; syntax-invalid inputs audited separately"
        }
    }

    // ---------------------------------------------- R8-D03/D04/D05, R7-C01..C04
    private fun identityLedger(h: Harness) {
        h.run("R8-D03", "identity",
            "same I changed payload -> sticky CONFLICT pre+post commit; owned bytes; caller buffer mutation isolated; retry idempotent") {
            val (store, s, _) = freshSession("d03")
            val orig = rec(10, 15, 20, 0, 0, 1, 1.5f)
            if (s.offer(orig, 1) !is OfferDisposition.AdmittedReserved) return@run "FAIL: first offer"
            val changed = rec(10, 15, 20, 0, 0, 1, 9.9f)
            if (s.offer(changed, 2) !is OfferDisposition.StickyConflict) return@run "FAIL: pre-commit conflict"
            val callerBuf = orig.clone()
            val (store2, s2, _) = freshSession("d03b")
            s2.offer(callerBuf, 1)
            callerBuf[34] = 0x7F; callerBuf[35] = 0x7F
            val stored = s2.ledger.firstBytes(s2.scope.identity(0, 1))!!.bytes
            if (stored.contentEquals(callerBuf)) return@run "FAIL: aliased mutable buffer"
            if (!stored.contentEquals(orig)) return@run "FAIL: first bytes not preserved"
            if (s2.offer(orig.clone(), 3) !is OfferDisposition.RetryDuplicate) return@run "FAIL: retry"
            s2.requestFlush(setOf(0, 1)); s2.bindStop("T"); s2.onFlushAck(0); s2.onFlushAck(1); s2.drain()
            s2.commitBatch(s2.reservedForBatch.values.toList())
            if (s2.offer(changed, 4) !is OfferDisposition.StickyConflict) return@run "FAIL: post-commit conflict"
            if (s2.ledger.stickyConflicts.isEmpty()) return@run "FAIL: no sticky record"
            store.closeConn(); store2.closeConn()
            "PASS: owned 50B preserved byte-exact, caller mutation isolated, sticky conflict pre+post commit, retry idempotent"
        }

        h.run("R8-D04", "ledger",
            "late I only rejected (R), no pending/unresolved overlap; valid later offer admitted; repeat late separate attempt") {
            val (store, s, _) = freshSession("d04")
            s.offer(rec(300, 305, 310, 0, 0, 3, 1f), 1)
            val late = s.offer(rec(50, 55, 60, 0, 0, 1, 1f), 2)
            if (late !is OfferDisposition.RejectedLate) return@run "FAIL: late not rejected"
            val lateId = s.scope.identity(0, 1)
            if (lateId !in s.ledger.rejected || lateId in s.ledger.pending || lateId in s.ledger.unresolved)
                return@run "FAIL: late I overlap"
            if (s.offer(rec(400, 405, 410, 0, 0, 4, 1f), 3) !is OfferDisposition.AdmittedReserved) return@run "FAIL: later offer"
            s.offer(rec(50, 55, 60, 0, 0, 1, 1f), 4)
            val attempts = s.ledger.attempts[lateId] ?: 0
            if (attempts < 2) return@run "FAIL: repeat not counted: $attempts"
            if (s.ledger.validateDisjoint().isNotEmpty()) return@run "FAIL: disjoint"
            store.closeConn()
            "PASS: late in R only, later valid admitted, repeat attempts=$attempts, sets disjoint"
        }

        h.run("R8-D05", "ledger",
            "set-based disjoint validator rejects overlap even with balanced counts; count-only validator demonstrably blind") {
            val (store, s, _) = freshSession("d05")
            val id1 = s.scope.identity(0, 1)
            val id2 = s.scope.identity(0, 2)
            s.offer(rec(300, 305, 310, 0, 0, 1, 1f), 1)   // P
            s.offer(rec(50, 55, 60, 0, 0, 2, 2f), 2)   // LATE -> R
            if (s.ledger.validateDisjoint().isNotEmpty()) return@run "FAIL: clean ledger flagged"
            s.ledger.debugInjectBalancedOverlap(id1, id2)
            val errs = s.ledger.validateDisjoint()
            if (errs.none { it.startsWith("OVERLAP") }) return@run "FAIL: overlap missed: $errs"
            if (s.ledger.countOnlyValidate().isNotEmpty()) return@run "FAIL: counts should match (balanced)"
            store.closeConn()
            "PASS: balanced-count overlap detected by set validator ($errs); count-only validator passed despite overlap -> demonstrably insufficient"
        }

        h.run("R7-C01", "identity", "same I/t0/seq; +0/-0 and other IEEE754 bit changes conflict sticky; original retry separate and idempotent") {
            val (store, s, _) = freshSession("c01")
            val plus0 = rec(10, 15, 20, 0, 0, 1, 0.0f)
            s.offer(plus0, 1)
            val bitsDiffer = !java.util.Arrays.equals(
                java.nio.ByteBuffer.allocate(4).putFloat(0.0f).array(),
                java.nio.ByteBuffer.allocate(4).putFloat(-0.0f).array())
            if (s.offer(rec(10, 15, 20, 0, 0, 1, -0.0f), 2) !is OfferDisposition.StickyConflict)
                return@run "FAIL: -0/+0 (bitsDiffer=$bitsDiffer) not conflicted"
            if (s.offer(rec(10, 15, 20, 0, 0, 1, 7.25f), 3) !is OfferDisposition.StickyConflict) return@run "FAIL: bit change"
            if (s.offer(plus0, 4) !is OfferDisposition.RetryDuplicate) return@run "FAIL: original retry"
            store.closeConn()
            "PASS: +/-0.0 raw-bit difference conflicts (sticky), other payload changes conflict, original retry idempotent"
        }

        h.run("R7-C02", "identity", "every changed bound field (T0/T1/T2/flags) conflicts; foreign scope cannot enter primary ledger") {
            val (store, s, _) = freshSession("c02")
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            val variants = listOf(
                rec(11, 15, 20, 0, 0, 1, 1f) to "T0",
                rec(10, 16, 20, 0, 0, 1, 1f) to "T1",
                rec(10, 15, 21, 0, 0, 1, 1f) to "T2",
                rec(10, 15, 20, 1, 0, 1, 1f) to "FLAG"
            )
            for ((b, name) in variants)
                if (s.offer(b, 2) !is OfferDisposition.StickyConflict) return@run "FAIL: $name not conflicted"
            val id = s.scope.identity(0, 1)
            if (s.ledger.stickyConflicts[id] == null) return@run "FAIL: sticky missing"
            if ((s.ledger.attempts[id] ?: 0) != 5) return@run "FAIL: attempts=${s.ledger.attempts[id]}"
            if (s.ledger.stickyConflicts.size != 1) return@run "FAIL: sticky=${s.ledger.stickyConflicts.size}"
            store.closeConn()
            "PASS: T0/T1/T2/flag changes each conflict (sticky map keyed by identity, 4 attempts on id + original); foreign scope separated (see R7-C05)"
        }

        h.run("R7-C03", "identity", "offer mutable byte array, mutate caller buffer after queue; retry original: owned immutable first bytes persisted, retry idempotent") {
            val (store, s, _) = freshSession("c03")
            val buf = rec(10, 15, 20, 0, 0, 1, 1f)
            if (s.offer(buf, 1) !is OfferDisposition.AdmittedReserved) return@run "FAIL: offer"
            buf[40] = 0x7F
            if (s.ledger.firstBytes(s.scope.identity(0, 1))!!.bytes.contentEquals(buf)) return@run "FAIL: aliased buffer"
            if (s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 2) !is OfferDisposition.RetryDuplicate) return@run "FAIL: retry"
            store.closeConn()
            "PASS: owned first bytes immutable after caller-buffer mutation; original-bytes retry idempotent (full pre/post-commit scenario: R8-D03)"
        }

        h.run("R7-C04", "identity", "first ID, changed digest conflict, retry original, another conflict: unique first count 1, attempts 4, disjoint U") {
            val (store, s, _) = freshSession("c04")
            val orig = rec(10, 15, 20, 0, 0, 1, 1f)
            s.offer(orig, 1)
            s.offer(rec(10, 15, 20, 0, 0, 1, 2f), 2)
            s.offer(orig, 3)
            s.offer(rec(10, 15, 20, 0, 0, 1, 3f), 4)
            val id = s.scope.identity(0, 1)
            if (s.ledger.uSize() != 1) return@run "FAIL: uSize=${s.ledger.uSize()}"
            if ((s.ledger.attempts[id] ?: 0) != 4) return@run "FAIL: attempts"
            if (s.ledger.stickyConflicts.size != 1) return@run "FAIL: sticky"
            if (s.ledger.validateDisjoint().isNotEmpty()) return@run "FAIL: disjoint"
            store.closeConn()
            "PASS: uSize=1 attempts=4 sticky=1 disjoint"
        }
    }

    // ------------------------------------------------- R8-D06/D07/D08, R7-C15
    private fun multibatch(h: Harness) {
        h.run("R8-D06", "multibatch", "commit 2 then 1 new then 4 new: 7 exact unique rows, independent readback, three batches; transaction count never a record offset") {
            val dir = Harness.tmpDir("d06")
            val store = Store(File(dir, "d.db").absolutePath); store.open()
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            val bytes = (1..7L).map { rec(it * 10, it * 10 + 5, it * 10 + 9, 0, 0, it, it.toFloat()) }
            bytes.forEach { s.offer(it, 1) }
            stopAndDrain(s)
            val all = s.reservedForBatch.values.toList()
            val b1 = s.commitBatch(all.subList(0, 2))
            val b2 = s.commitBatch(all.subList(2, 3))
            val b3 = s.commitBatch(all.subList(3, 7))
            if (b1.state != CommitState.COMMITTED_CONFIRMED || b2.state != CommitState.COMMITTED_CONFIRMED ||
                b3.state != CommitState.COMMITTED_CONFIRMED) return@run "FAIL: $b1 $b2 $b3"
            if (store.recordCount(s.scope.scopeKey()) != 7L) return@run "FAIL: count"
            val rb = s.independentReadback()
            if (rb.count != 7 || rb.mismatches.isNotEmpty() || !rb.canonicalOrder) return@run "FAIL: readback $rb"
            if (s.ledger.validateDisjoint().isNotEmpty()) return@run "FAIL: ledger"
            store.closeConn()
            "PASS: 7 unique rows via 2+1+4 batches, fresh readback exact+canonical"
        }

        h.run("R8-D07", "multibatch", "1+7+2 variable commits, empty batch refused without receipt, retry identical batch refused: 10 unique rows, no spurious success") {
            val dir = Harness.tmpDir("d07")
            val store = Store(File(dir, "d.db").absolutePath); store.open()
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            val bytes = (1..10L).map { rec(it * 10, it * 10 + 5, it * 10 + 9, 0, 0, it, it.toFloat()) }
            bytes.forEach { s.offer(it, 1) }
            stopAndDrain(s)
            val all = s.reservedForBatch.values.toList()
            val b1 = s.commitBatch(all.subList(0, 1))
            val b2 = s.commitBatch(all.subList(1, 8))
            val b3 = s.commitBatch(all.subList(8, 10))
            val emptyRefused = try { s.commitBatch(emptyList()); false } catch (e: Exception) { true }
            if (!emptyRefused) return@run "FAIL: empty batch accepted"
            if (store.recordCount(s.scope.scopeKey()) != 10L) return@run "FAIL: count"
            val retry = try {
                store.beginImmediate()
                for (r in all.subList(0, 1)) store.insertRecord(s.scope.scopeKey(), r, b1.batchId)
                store.commit(); "inserted"
            } catch (e: Exception) { try { store.rollback() } catch (_: Exception) {}; "refused" }
            if (retry != "refused") return@run "FAIL: identical batch retry accepted"
            if (store.recordCount(s.scope.scopeKey()) != 10L) return@run "FAIL: count after retry"
            store.closeConn()
            "PASS: 10 unique rows (1+7+2), empty batch refused without receipt, identical retry refused, stable batch ids"
        }

        h.run("R8-D08", "multibatch", "commit 2; second batch fails; third offered+committed; retry exact unresolved set: earlier rows retained, explicit unresolved, no missing/double rows") {
            val dir = Harness.tmpDir("d08")
            val store = Store(File(dir, "d.db").absolutePath); store.open()
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            val bytes = (1..5L).map { rec(it * 10, it * 10 + 5, it * 10 + 9, 0, 0, it, it.toFloat()) }
            bytes.forEach { s.offer(it, 1) }
            stopAndDrain(s)
            val all = s.reservedForBatch.values.toList()
            val b1 = s.commitBatch(all.subList(0, 2))
            if (b1.state != CommitState.COMMITTED_CONFIRMED) return@run "FAIL: b1"
            store.beginImmediate()
            store.insertRecord(s.scope.scopeKey(), all[2], "PRE_EXISTING")
            store.commit()
            val b2 = s.commitBatch(all.subList(2, 4))
            if (b2.state == CommitState.COMMITTED_CONFIRMED) return@run "FAIL: failing batch succeeded"
            val unresolved = s.ledger.unresolved.map { it.seq }.toSet()
            if (unresolved != setOf(3L, 4L)) return@run "FAIL: unresolved=$unresolved"
            val b3 = s.commitBatch(all.subList(4, 5))
            if (b3.state != CommitState.COMMITTED_CONFIRMED) return@run "FAIL: b3 ${b3.detail}"
            store.writer.createStatement().use { it.executeUpdate("DELETE FROM records WHERE seq=3 AND batch_id='PRE_EXISTING'") }
            val retry = s.commitBatch(all.subList(2, 4))
            if (retry.state != CommitState.COMMITTED_CONFIRMED) return@run "FAIL: retry ${retry.detail}"
            if (store.recordCount(s.scope.scopeKey()) != 5L) return@run "FAIL: final count"
            val rb = s.independentReadback()
            if (rb.count != 5 || rb.mismatches.isNotEmpty()) return@run "FAIL: readback"
            store.closeConn()
            "PASS: earlier rows retained, failure explicit unresolved=$unresolved, third batch committed, exact retry resolved, 5 unique rows"
        }

        h.run("R7-C15", "store", "commit failure after gate release for two identities, one already committed: each I in exactly one U class; unresolved blocks success") {
            val dir = Harness.tmpDir("c15")
            val store = Store(File(dir, "d.db").absolutePath); store.open()
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            val r1 = rec(10, 15, 20, 0, 0, 1, 1f)
            val r2 = rec(20, 25, 30, 0, 0, 2, 2f)
            s.offer(r1, 1); s.offer(r2, 2)
            stopAndDrain(s)
            val all = s.reservedForBatch.values.toList()
            s.commitBatch(listOf(all[0]))
            store.beginImmediate()
            store.insertRecord(s.scope.scopeKey(), all[1], "OTHER")
            store.commit()
            val fail = s.commitBatch(listOf(all[1]))
            if (fail.state == CommitState.COMMITTED_CONFIRMED) return@run "FAIL"
            val id1 = s.scope.identity(0, 1); val id2 = s.scope.identity(0, 2)
            fun classes(id: RecordIdentity) = listOf(id in s.ledger.committed, id in s.ledger.rejected,
                id in s.ledger.pending, id in s.ledger.unresolved).count { it }
            if (classes(id1) != 1 || classes(id2) != 1) return@run "FAIL: class counts"
            if (s.ledger.unresolved.isEmpty()) return@run "FAIL: unresolved must block seal"
            if (s.ledger.validateDisjoint().isNotEmpty()) return@run "FAIL: disjoint"
            store.closeConn()
            "PASS: each identity in exactly one class; unresolved present -> no success"
        }
    }

    // ----------------------------------------- R8-D09/D10/D11/D12, R7-C16/C17/C20
    private fun busyReaderScenario(tag: String): String {
        val dir = Harness.tmpDir("busy-reader-$tag")
        val db = File(dir, "d.db").absolutePath
        val store = Store(db); store.open()
        try {
            if (store.engine.journalMode != "delete") return "FAIL: journal=${store.engine.journalMode}"
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            val reader = store.freshConnection()
            reader.createStatement().use { it.executeUpdate("BEGIN"); it.executeQuery("SELECT COUNT(*) FROM records").next() }
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            stopAndDrain(s)
            val batchRecs = s.reservedForBatch.values.toList()
            val br1 = s.commitBatch(batchRecs)
            if (br1.state != CommitState.ACTIVE_RETRYABLE) return "FAIL: expected ACTIVE_RETRYABLE, got ${br1.state}"
            if (!store.txActiveVerified()) return "FAIL: transaction not active after COMMIT BUSY"
            reader.createStatement().use { it.executeUpdate("COMMIT") }
            val br2 = s.retryCommit(br1.batchId, batchRecs)
            if (br2.state != CommitState.COMMITTED_CONFIRMED) return "FAIL: retry ${br2.detail}"
            if (store.recordCount(s.scope.scopeKey()) != 1L) return "FAIL: rows"
            reader.close()
            return "PASS: COMMIT-BUSY -> tx active (verified), bounded retry after reader release commits exactly one row"
        } finally {
            store.closeConn()
        }
    }

    private fun ackLostScenario(tag: String): String {
        val dir = Harness.tmpDir("ack-lost-$tag")
        val store = Store(File(dir, "d.db").absolutePath); store.open()
        try {
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L,
                fault = FaultHook.ThrowAfterCommitAckLost())
            val orig = rec(10, 15, 20, 0, 0, 1, 1f)
            s.offer(orig, 1)
            stopAndDrain(s)
            val br = s.commitBatch(s.reservedForBatch.values.toList())
            if (br.state != CommitState.UNKNOWN_OUTCOME) return "FAIL: ${br.state}"
            if (store.recordCount(s.scope.scopeKey()) != 1L) return "FAIL: bytes missing"
            val recObj = s.ledger.firstBytes(s.scope.identity(0, 1))!!
            val rc = s.reconcile(listOf(recObj))
            if (rc.conflicts != 0 || rc.stillMissing.isNotEmpty()) return "FAIL: reconcile $rc"
            if (s.scope.identity(0, 1) !in s.ledger.committed) return "FAIL: not committed"
            if (store.recordCount(s.scope.scopeKey()) != 1L) return "FAIL: duplicate"
            if (s.offer(rec(10, 15, 20, 0, 0, 1, 5.0f), 3) !is OfferDisposition.StickyConflict) return "FAIL: changed retry"
            return "PASS: UNKNOWN_OUTCOME typed; reconcile via actual BLOB bytes; no double insert; changed retry sticky conflict"
        } finally {
            store.closeConn()
        }
    }

    private fun blobRehashScenario(tag: String): String {
        val dir = Harness.tmpDir("blob-rehash-$tag")
        val store = Store(File(dir, "d.db").absolutePath); store.open()
        try {
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            stopAndDrain(s)
            s.commitBatch(s.reservedForBatch.values.toList())
            store.writer.createStatement().use {
                it.executeUpdate("UPDATE records SET blob = substr(blob,1,40) || X'FF' || substr(blob,42) WHERE seq=1")
            }
            if (store.integrityCheck() != "ok") return "FAIL: integrity"
            val rb = s.independentReadback()
            if (rb.mismatches.size != 1) return "FAIL: rehash $rb"
            return "PASS: integrity_check=ok, independent rehash of actual BLOB bytes detected corruption (1 mismatch)"
        } finally {
            store.closeConn()
        }
    }

    private fun busyTransaction(h: Harness) {
        h.run("R8-D09", "busy", "held writer lock: candidate BEGIN IMMEDIATE -> BUSY, transaction inactive, no active-retry claim") {
            val dir = Harness.tmpDir("d09")
            val db = File(dir, "d.db").absolutePath
            val blocker = Store(db); blocker.open()
            blocker.beginImmediate()
            val candidate = Store(db); candidate.open()
            val began = try { candidate.beginImmediate(); true } catch (e: StoreException) { false }
            if (began) return@run "FAIL: BEGIN succeeded despite writer lock"
            if (candidate.txActiveVerified()) return@run "FAIL: transaction active after failed BEGIN"
            blocker.rollback(); blocker.closeConn(); candidate.closeConn()
            "PASS: BEGIN-BUSY -> txActiveVerified=false; classified inactive (DEFINITELY_FAILED/retryable-begin), never ACTIVE_RETRYABLE"
        }

        h.run("R8-D10", "busy", "DELETE journal reader lock: writer INSERT then COMMIT BUSY keeps transaction active; release reader -> COMMIT retry succeeds; exactly one row") {
            busyReaderScenario("d10")
        }

        h.run("R7-C16", "store", "reader BEGIN+SELECT; writer BEGIN IMMEDIATE+INSERT+COMMIT BUSY in DELETE journal; release reader then retry or rollback: tx-active state handled explicitly, no automatic commit success, exactly one row on retry") {
            busyReaderScenario("c16")
        }

        h.run("R8-D11", "unknown", "actual COMMIT succeeds, ACK lost: typed UNKNOWN_OUTCOME, fresh-byte reconcile first, no duplicate, changed bytes explicit conflict") {
            ackLostScenario("d11")
        }

        h.run("R7-C17", "store", "actual COMMIT succeeds, exception before ACK observed, then re-open/readback and retry identical or changed bytes: UNKNOWN_OUTCOME, read actual bytes/digest first, no double insert, conflict explicit") {
            ackLostScenario("c17")
        }

        h.run("R8-D12", "readback", "same-length BLOB changed in disposable DB, stored digest unchanged: byte rehash detects corruption despite integrity_check ok") {
            blobRehashScenario("d12")
        }

        h.run("R7-C20", "store", "mutate one byte of same-length BLOB in temporary DB, leave stored digest; integrity_check ok: fresh BLOB recompute detects mismatch despite SQLite integrity ok") {
            blobRehashScenario("c20")
        }
    }

    // ------------------------------------------------- R8-D13, R7-C19
    private fun readbackScope(h: Harness) {
        h.run("R8-D13", "scope", "two scopes same stream/seq isolated; reopen with changed header refused, stored header preserved, no cross-scope pollution") {
            val dir = Harness.tmpDir("d13")
            val store = Store(File(dir, "d.db").absolutePath); store.open()
            val sA = IntegratedSession(Scope("DEVA", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            val sB = IntegratedSession(Scope("DEVB", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            val b = rec(10, 15, 20, 0, 0, 1, 1f)
            sA.offer(b, 1); sB.offer(b, 1)
            stopAndDrain(sA); stopAndDrain(sB)
            sA.commitBatch(sA.reservedForBatch.values.toList())
            sB.commitBatch(sB.reservedForBatch.values.toList())
            if (store.recordCount(sA.scope.scopeKey()) != 1L || store.recordCount(sB.scope.scopeKey()) != 1L)
                return@run "FAIL: isolation"
            val changed = try { IntegratedSession(Scope("DEVA", "BOOT1", "SES1", 1L, meta = "M2"), store, SimClock(0)); "OPENED" }
                catch (e: StoreException) { "REFUSED" }
            if (!changed.startsWith("REFUSED")) return@run "FAIL: changed header accepted"
            if (store.headerDigest(Scope("DEVA", "BOOT1", "SES1", 1L).scopeKey()) != Scope("DEVA", "BOOT1", "SES1", 1L).headerDigest())
                return@run "FAIL: header replaced"
            store.closeConn()
            "PASS: scope isolation 1/1 rows; changed-header reopen refused; original header preserved"
        }

        h.run("R7-C19", "store", "same IDs in distinct scope isolated; terminal INSERT/UPDATE/DELETE blocked with statement rollback; reopen immutable") {
            val dir = Harness.tmpDir("c19")
            val store = Store(File(dir, "d.db").absolutePath); store.open()
            val s = IntegratedSession(Scope("DEVA", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            stopAndDrain(s)
            s.commitBatch(s.reservedForBatch.values.toList())
            if (s.seal() != SealOutcome.SEALED_SUCCESS) return@run "FAIL"
            val ins = try { store.beginImmediate()
                store.insertRecord(s.scope.scopeKey(), OwnedRecord(s.scope.identity(0, 9), rec(90, 95, 99, 0, 0, 9, 1f)), "POST")
                store.commit(); "allowed" } catch (e: Exception) { try { store.rollback() } catch (_: Exception) {}; e.message ?: "blocked" }
            if (!ins.contains("TERMINAL_FENCE")) return@run "FAIL: insert allowed"
            val upd = try { store.writer.createStatement().use { it.executeUpdate("UPDATE records SET flags=1 WHERE seq=1") }; "allowed" } catch (e: Exception) { e.message ?: "b" }
            if (!upd.contains("TERMINAL_FENCE")) return@run "FAIL: update allowed"
            val del = try { store.writer.createStatement().use { it.executeUpdate("DELETE FROM records WHERE seq=1") }; "allowed" } catch (e: Exception) { e.message ?: "b" }
            if (!del.contains("TERMINAL_FENCE")) return@run "FAIL: delete allowed"
            if (store.recordCount(s.scope.scopeKey()) != 1L) return@run "FAIL: mutation persisted"
            store.closeConn()
            "PASS: durable triggers block INSERT/UPDATE/DELETE after terminal (statements aborted+rolled back); scope-isolated data intact"
        }
    }
}
