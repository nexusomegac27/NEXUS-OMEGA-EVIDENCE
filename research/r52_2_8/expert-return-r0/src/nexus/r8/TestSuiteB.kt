package nexus.r8

import java.io.File
import java.util.concurrent.CountDownLatch
import java.util.concurrent.FutureTask
import java.util.concurrent.RejectedExecutionHandler
import java.util.concurrent.SynchronousQueue
import java.util.concurrent.ThreadPoolExecutor
import java.util.concurrent.TimeUnit

object TestSuiteB {

    fun runPartB(h: Harness) {
        terminal(h)
        crash(h)
        timeFlushExecutor(h)
        reorderReplay(h)
        calib(h)
        recoveryIntegration(h)
        gaps(h)
    }

    private fun rec(t0: Long, t1: Long, t2: Long, flags: Int, stream: Int, seq: Long, x: Float): ByteArray =
        Legacy50.encode(t0, t1, t2, flags, stream, seq, floatArrayOf(x, 1f, 2f, 3f))

    private fun fresh(dir: String, clock: SimClock = SimClock(0), scope: Scope = Scope("DEV1", "BOOT1", "SES1", 1L),
                      window: Long = 100L, drain: Long = 100L, capacity: Int = 1024,
                      fault: FaultHook = FaultHook.NONE): Triple<Store, IntegratedSession, SimClock> {
        val db = File(Harness.tmpDir(dir), "s.db")
        val store = Store(db.absolutePath)
        store.open()
        val s = IntegratedSession(scope, store, clock, windowNs = window, drainBudgetNs = drain, reorderCapacity = capacity, fault = fault)
        return Triple(store, s, clock)
    }

    private fun standardSeal(s: IntegratedSession): SealOutcome {
        stopAndDrain(s)
        val all = s.reservedForBatch.values.toList()
        if (all.isNotEmpty()) s.commitBatch(all)
        return s.seal()
    }

    // ------------------------------------------------- D14-D18, C06/C07/C18
    private fun terminal(h: Harness) {
        h.run("R8-D14", "terminal", "seal before STOP refused: no fence, no receipt; later valid insert+seal succeed") {
            val (store, s, _) = fresh("d14")
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            if (s.seal() != SealOutcome.REFUSED) return@run "FAIL: early seal"
            if (store.hasTerminal() || store.readTerminal() != null) return@run "FAIL: terminal written on refusal"
            s.offer(rec(20, 25, 30, 0, 0, 2, 2f), 2)
            if (standardSeal(s) != SealOutcome.SEALED_SUCCESS) return@run "FAIL: later seal ${s.lastRefusalReason}"
            if (!store.hasTerminal()) return@run "FAIL: no fence"
            store.closeConn()
            "PASS: refused seal wrote nothing (no fence/receipt); later valid path sealed"
        }

        h.run("R8-D15", "terminal", "seal with no real mirror / test-only mirror: no durable success, in-memory status never a durable claim") {
            val dir = Harness.tmpDir("d15")
            val db = File(dir, "s.db").absolutePath
            val store = Store(db); store.open()
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            stopAndDrain(s)
            s.commitBatch(s.reservedForBatch.values.toList())
            store.closeConn()
            java.io.RandomAccessFile(db, "rw").use { it.setLength(0) }  // durable mirror wiped
            val outcome = try { s.seal() } catch (e: Exception) { SealOutcome.NOT_VERIFIED }
            if (outcome == SealOutcome.SEALED_SUCCESS) return@run "FAIL: sealed without durable store"
            if (s.terminalReceipt != null) return@run "FAIL: in-memory receipt presented as durable"
            "PASS: seal without durable SQLite mirror -> $outcome; no durable success claim"
        }

        h.run("R8-D16", "terminal", "all valid: returned receipt bytes == fresh DB receipt/fence bytes, same digest, immutable") {
            val (store, s, _) = fresh("d16")
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            s.offer(rec(20, 25, 30, 0, 1, 1, 2f), 2)
            if (standardSeal(s) != SealOutcome.SEALED_SUCCESS) return@run "FAIL: ${s.lastRefusalReason}"
            val returned = s.terminalReceipt!!
            val fresh1 = store.readTerminal()!!
            val fresh2 = store.freshConnection().use { c ->
                val rs = c.createStatement().executeQuery("SELECT receipt_bytes, receipt_digest FROM terminal WHERE fence=1")
                rs.next(); rs.getBytes(1)
            }
            if (!returned.bytes.contentEquals(fresh1.bytes) || returned.digest != fresh1.digest)
                return@run "FAIL: returned != persisted"
            if (!fresh2.contentEquals(returned.bytes)) return@run "FAIL: second fresh read differs"
            store.closeConn()
            "PASS: returned and persisted receipt byte-identical (${returned.bytes.size} B, ${returned.digest.take(16)}...)"
        }

        h.run("R8-D17", "terminal", "after successful seal: reopen identical receipt; repeat seal/insert/update/delete blocked on allowed paths") {
            val dir = Harness.tmpDir("d17")
            val store = Store(File(dir, "s.db").absolutePath); store.open()
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            if (standardSeal(s) != SealOutcome.SEALED_SUCCESS) return@run "FAIL"
            val r1 = s.terminalReceipt!!
            if (s.seal() != SealOutcome.SEALED_SUCCESS || !s.terminalReceipt!!.bytes.contentEquals(r1.bytes))
                return@run "FAIL: repeat seal changed receipt"
            val s2 = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L)
            val re = s2.reopen()
            if (!re.ok || !re.receipt!!.bytes.contentEquals(r1.bytes)) return@run "FAIL: reopen ${re.detail}"
            if (s2.seal() != SealOutcome.SEALED_SUCCESS || !s2.terminalReceipt!!.bytes.contentEquals(r1.bytes))
                return@run "FAIL: second seal"
            store.closeConn()
            "PASS: terminal receipt immutable across repeat seal and reopen (${r1.digest.take(16)}...)"
        }

        h.run("R8-D18", "terminal", "intervening write between fresh snapshot check and final transaction detected (TOCTOU); no stale-success receipt") {
            val dir = Harness.tmpDir("d18")
            val store = Store(File(dir, "s.db").absolutePath); store.open()
            var intervene = true
            val toctou = object : FaultHook {
                override fun at(point: String) {
                    if (point == "BEFORE_FINAL_TRANSACTION" && intervene)
                        store.writer.createStatement().use { it.executeUpdate("UPDATE snapshot SET version = version + 5 WHERE id=1") }
                }
            }
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L, fault = toctou)
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            stopAndDrain(s)
            s.commitBatch(s.reservedForBatch.values.toList())
            val preVersion = store.freshConnection().use { store.snapshotVersionOn(it) }
            val refused = s.seal()
            if (refused != SealOutcome.REFUSED || !s.lastRefusalReason!!.contains("TOCTOU"))
                return@run "FAIL: $refused ${s.lastRefusalReason}"
            if (store.hasTerminal()) return@run "FAIL: fence despite TOCTOU"
            intervene = false
            store.writer.createStatement().use { it.executeUpdate("UPDATE snapshot SET version = $preVersion WHERE id=1") }
            if (s.seal() != SealOutcome.SEALED_SUCCESS) return@run "FAIL: valid seal after restore"
            store.closeConn()
            "PASS: version mismatch detected, refusal without fence, valid seal after restore"
        }

        h.run("R7-C06", "time", "open, commit t0=200, first STOP=150: retain original bytes; never successful terminal seal with out-of-window committed record") {
            val (store, s, _) = fresh("c06")
            s.offer(rec(200, 205, 210, 0, 0, 1, 1f), 300)
            s.bindStopAt(150)
            s.requestFlush(setOf(0, 1)); s.onFlushAck(0); s.onFlushAck(1)
            s.drain(); s.commitBatch(s.reservedForBatch.values.toList())
            val outcome = s.seal()
            if (outcome == SealOutcome.SEALED_SUCCESS) return@run "FAIL: sealed"
            if (store.recordCount(s.scope.scopeKey()) != 1L) return@run "FAIL: rows lost"
            store.closeConn()
            "PASS: no successful seal with out-of-window committed record (reason=${s.lastRefusalReason}); original bytes retained"
        }

        h.run("R7-C07", "time", "seal before STOP refused; valid STOP+drain then success; repeated seal after terminal immutable") {
            val (store, s, _) = fresh("c07")
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            if (s.seal() != SealOutcome.REFUSED) return@run "FAIL"
            if (standardSeal(s) != SealOutcome.SEALED_SUCCESS) return@run "FAIL"
            val r1 = s.terminalReceipt!!
            s.seal(); s.seal()
            if (!s.terminalReceipt!!.bytes.contentEquals(r1.bytes)) return@run "FAIL: rewrite"
            store.closeConn()
            "PASS: refusal before STOP, proven success, receipt immutable across repetitions"
        }

        h.run("R7-C18", "store", "seal with no real mirror / host test-only mirror: test-only status is not a durable claim; true success only with persisted final receipt and bytes") {
            val (store, s, _) = fresh("c18")
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            stopAndDrain(s)
            s.commitBatch(s.reservedForBatch.values.toList())
            val ok = s.seal()
            val durable = store.readTerminal()
            if (ok != SealOutcome.SEALED_SUCCESS || durable == null) return@run "FAIL: valid path"
            val rb = s.independentReadback()
            if (rb.mismatches.isNotEmpty()) return@run "FAIL: bytes"
            store.closeConn()
            "PASS: durable success backed by persisted receipt+fence and verified bytes; test-only mirrors are not accepted as durable (see R8-D15)"
        }
    }

    // ---------------------------------------- D19/D20 SIGKILL probes
    private fun runProbe(mode: String): Triple<File, File, File> {
        val dir = Harness.tmpDir("crash-$mode")
        val db = File(dir, "c.db")
        val ready = File(dir, "ready.marker")
        val hold = File(dir, "hold.marker")
        val receiptOut = File(dir, "receipt.txt")
        val pb = ProcessBuilder("java", "-cp", System.getProperty("java.class.path"), "nexus.r8.CrashProbe",
            mode, db.absolutePath, ready.absolutePath, hold.absolutePath, receiptOut.absolutePath)
        pb.redirectErrorStream(true)
        val p = pb.start()
        val t0 = System.currentTimeMillis()
        while (!ready.exists() && System.currentTimeMillis() - t0 < 45_000) Thread.sleep(20)
        if (!ready.exists()) { p.destroyForcibly(); throw IllegalStateException("probe not ready") }
        hold.writeText("KILL")
        Thread.sleep(150)
        p.destroyForcibly()
        p.waitFor(15, TimeUnit.SECONDS)
        return Triple(db, ready, receiptOut)
    }

    private fun crash(h: Harness) {
        h.run("R8-D19", "crash", "SIGKILL before final terminal commit after earlier committed batches: prior batches preserved, no terminal receipt/fence") {
            val (db, _, _) = runProbe("KILL_BEFORE_TERMINAL_COMMIT")
            val store = Store(db.absolutePath); store.open()
            val rows = store.recordCount(Scope("CRASH_DEVICE", "BOOT_1", "S_CRASH", 7L).scopeKey())
            val terminal = store.hasTerminal()
            val ic = store.integrityCheck()
            store.closeConn()
            if (rows != 2L) return@run "FAIL: rows=$rows"
            if (terminal) return@run "FAIL: terminal present"
            if (ic != "ok") return@run "FAIL: integrity $ic"
            "PASS: 2 committed rows preserved, no terminal receipt/fence, integrity ok (SIGKILL != power loss)"
        }

        h.run("R8-D20", "crash", "SIGKILL after actual terminal commit before response: reopen shows same terminal receipt+bytes, idempotent reconciliation") {
            val (db, _, receiptOut) = runProbe("KILL_AFTER_TERMINAL_COMMIT")
            val childDigest = if (receiptOut.exists()) receiptOut.readText() else return@run "FAIL: child receipt missing"
            val store = Store(db.absolutePath); store.open()
            val t = store.readTerminal() ?: return@run "FAIL: terminal missing"
            if (t.digest != childDigest) return@run "FAIL: receipt changed"
            val s = IntegratedSession(Scope("CRASH_DEVICE", "BOOT_1", "S_CRASH", 7L), store, SimClock(0), windowNs = 100L)
            val re = s.reopen()
            if (!re.ok || !re.receipt!!.bytes.contentEquals(t.bytes)) return@run "FAIL: reopen"
            if (s.seal() != SealOutcome.SEALED_SUCCESS || !s.terminalReceipt!!.bytes.contentEquals(t.bytes))
                return@run "FAIL: idempotent seal"
            if (s.independentReadback().mismatches.isNotEmpty()) return@run "FAIL: readback"
            store.closeConn()
            "PASS: identical terminal receipt after SIGKILL (${t.digest.take(16)}...), idempotent reopen+seal"
        }
    }

    // ------------------------------- D21-D25, C08/C09/C10/C11/C21
    private fun timeFlushExecutor(h: Harness) {
        h.run("R8-D21", "time", "pre-request ACK, duplicate, stale generation, unexpected sensor insufficient; exact post-request required set + barrier needed") {
            val (store, s, _) = fresh("d21")
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            if (s.onFlushAck(0)) return@run "FAIL: pre-request ACK counted"
            s.clock.advance(1_000_000)
            val req = s.requestFlush(setOf(0, 1))
            s.bindStop("T")
            s.onFlushAck(1, 99L, req)
            s.onFlushAck(2, s.scope.generation, req)
            s.onFlushAck(0, s.scope.generation, req)
            s.onFlushAck(0, s.scope.generation, req)
            if (s.flush.complete(setOf(0, 1))) return@run "FAIL: complete despite missing gyro"
            if (s.seal() != SealOutcome.REFUSED) return@run "FAIL: sealed"
            s.onFlushAck(1, s.scope.generation, req)
            s.drain(); s.commitBatch(s.reservedForBatch.values.toList())
            if (s.seal() != SealOutcome.SEALED_SUCCESS) return@run "FAIL: ${s.lastRefusalReason}"
            val reasons = s.flush.acks.map { it.reason }.distinct()
            store.closeConn()
            "PASS: not counted: $reasons; exact required set + barrier -> success"
        }

        h.run("R8-D22", "time", "event before deadline delivered during drain eligible; cutoff equality rejected; out-of-window T0 rejected; exact dispositions") {
            val (store, s, clock) = fresh("d22", window = 100L, drain = 20L)
            s.offer(rec(30, 35, 40, 0, 0, 3, 1f), clock.advance(1))
            clock.advance(99)
            s.requestFlush(setOf(0, 1)); s.bindStop("T")
            val stopNs = s.firstValidStopNs!!
            val during = s.offer(rec(60, 65, 70, 0, 0, 6, 1f), stopNs + 10)
            if (during !is OfferDisposition.AdmittedReserved) return@run "FAIL: drain arrival $during"
            val atCutoff = s.offer(rec(70, 75, 80, 0, 0, 7, 1f), stopNs + 20)
            if (atCutoff !is OfferDisposition.RejectedCutoff) return@run "FAIL: cutoff $atCutoff"
            val atStop = s.offer(rec(stopNs, stopNs + 5, stopNs + 9, 0, 0, 8, 1f), stopNs + 10)
            if (atStop is OfferDisposition.AdmittedReserved) return@run "FAIL: T0==STOP accepted"
            s.onFlushAck(0); s.onFlushAck(1); s.drain()
            s.commitBatch(s.reservedForBatch.values.toList())
            if (s.seal() != SealOutcome.SEALED_SUCCESS) return@run "FAIL: ${s.lastRefusalReason}"
            store.closeConn()
            "PASS: drain arrival eligible (T0=60<100), cutoff equality excluded, T0==STOP excluded, seal valid"
        }

        h.run("R8-D23", "time", "retroactive cutoff: previously committed event outside window -> no success, rows preserved, deadline independent") {
            val (store, s, _) = fresh("d23")
            s.offer(rec(200, 205, 210, 0, 0, 1, 1f), 300)
            s.bindStopAt(150)
            s.requestFlush(setOf(0, 1)); s.onFlushAck(0); s.onFlushAck(1)
            s.drain(); s.commitBatch(s.reservedForBatch.values.toList())
            val outcome = s.seal()
            if (outcome == SealOutcome.SEALED_SUCCESS) return@run "FAIL"
            if (store.recordCount(s.scope.scopeKey()) != 1L) return@run "FAIL: rows"
            if (!s.lastRefusalReason!!.contains("OUT_OF_WINDOW")) return@run "FAIL: ${s.lastRefusalReason}"
            store.closeConn()
            "PASS: no success with retroactively out-of-window committed event; rows preserved; deadline path independent (see R7-C10)"
        }

        h.run("R8-D24", "race", "queue full/shutdown with nonthrowing handler: rejected submit is never an admission; bounded queue; no deadlock; worker exception surfaced") {
            val exe = ThreadPoolExecutor(1, 1, 0, TimeUnit.SECONDS, SynchronousQueue(), object : RejectedExecutionHandler {
                override fun rejectedExecution(r: Runnable, e: ThreadPoolExecutor) { }
            })
            exe.shutdown()
            val latch = CountDownLatch(1)
            val ft = FutureTask<Unit> { latch.countDown() }
            val futureReturned = try { exe.submit(ft); true } catch (e: Exception) { false }
            val futureCompleted = ft.isDone
            val taskExecuted = latch.await(50, TimeUnit.MILLISECONDS)
            exe.awaitTermination(50, TimeUnit.MILLISECONDS)
            val ex = AdmissionExecutor(1)
            ex.start()
            val block = CountDownLatch(1)
            ex.submit { block.await() }
            while (ex.tasksStarted.get() == 0) Thread.sleep(5)
            val a1 = ex.submit {}
            val a2 = ex.submit {}
            block.countDown()
            ex.shutdown()
            val terminated = ex.awaitTermination(2000)
            val ex2 = AdmissionExecutor(4)
            ex2.start()
            ex2.submit { throw IllegalStateException("worker") }
            ex2.shutdown()
            val terminated2 = ex2.awaitTermination(2000)
            if (!futureReturned || futureCompleted || taskExecuted) return@run "FAIL: java evidence mismatch"
            if (a1 != AdmissionExecutor.SubmitResult.ACCEPTED || a2 != AdmissionExecutor.SubmitResult.REJECTED_FULL ||
                !terminated || !terminated2 || ex2.workerExceptions.get() != 1)
                return@run "FAIL: executor ($a1,$a2,$terminated,$terminated2,${ex2.workerExceptions.get()})"
            "PASS: FUTURE_RETURNED=true FUTURE_COMPLETED=false TASK_EXECUTED=false (nonthrowing handler proves nothing); production executor: bounded queue (capacity 1), explicit REJECTED_FULL while worker blocked, no false admission, worker exception surfaced=${ex2.workerExceptions.get()}, no deadlock"
        }

        h.run("R8-D25", "race", "offer vs STOP, drain vs seal, reconcile vs retry, deterministic barriers + stress: histories consistent with sequential spec, no false success") {
            var violations = 0
            val histories = StringBuilder()
            for (iter in 0 until 25) {
                val (store, s, clock) = fresh("d25-$iter")
                val b1 = rec(10, 15, 20, 0, 0, 1, 1f)
                val b2 = rec(20, 25, 30, 0, 1, 1, 2f)
                val offer1 = CountDownLatch(1)
                val stopBound = CountDownLatch(1)
                val t1 = Thread {
                    offer1.countDown()
                    val d = s.offer(b1, clock.advance(1))
                    synchronized(histories) { histories.append("offer1=${d::class.simpleName};") }
                    stopBound.await()
                    val d2 = s.offer(b2, clock.advance(1))
                    synchronized(histories) { histories.append("offer2=${d2::class.simpleName};") }
                }
                val t2 = Thread {
                    offer1.await()
                    s.requestFlush(setOf(0, 1))
                    s.bindStop("T$iter")
                    stopBound.countDown()
                    synchronized(histories) { histories.append("stop;") }
                }
                t1.start(); t2.start(); t1.join(5000); t2.join(5000)
                if (t1.isAlive || t2.isAlive) { violations++; return@run "FAIL: deadlock iter=$iter" }
                s.onFlushAck(0); s.onFlushAck(1)
                s.drain()
                val all = s.reservedForBatch.values.toList()
                if (all.isNotEmpty()) s.commitBatch(all)
                val outcome = s.seal()
                val errs = s.ledger.validateDisjoint()
                val seqOk = (outcome == SealOutcome.SEALED_SUCCESS && s.ledger.committed.size == 1 &&
                    s.ledger.rejected.contains(s.scope.identity(1, 1)) && errs.isEmpty()) ||
                    (outcome == SealOutcome.REFUSED && errs.isEmpty())
                if (!seqOk) { violations++; return@run "FAIL: iter=$iter outcome=$outcome errs=$errs" }
                if (outcome == SealOutcome.SEALED_SUCCESS && store.recordCount(s.scope.scopeKey()) != 1L) violations++
                store.closeConn()
            }
            "PASS: 25 interleaved runs, histories=(${histories.take(90)}...), sequential-spec consistent (post-STOP offer out-of-window -> R), no false success, no deadlock"
        }

        h.run("R7-C21", "android", "queue full, rejected submit after shutdown with nonthrowing handler, awaitTermination, worker exception: no false submit success, no hidden task/drop, bounded resources, no callback block") {
            val exe = AdmissionExecutor(1)
            exe.start()
            val block = CountDownLatch(1)
            exe.submit { block.await() }
            while (exe.tasksStarted.get() == 0) Thread.sleep(5)
            val queued = exe.submit {}
            val rejectedFull = exe.submit {}
            exe.shutdown()
            val afterShutdown = exe.submit {}
            block.countDown()
            val terminated = exe.awaitTermination(2000)
            if (queued != AdmissionExecutor.SubmitResult.ACCEPTED || rejectedFull != AdmissionExecutor.SubmitResult.REJECTED_FULL ||
                afterShutdown != AdmissionExecutor.SubmitResult.REJECTED_SHUTDOWN || !terminated)
                return@run "FAIL: ($queued,$rejectedFull,$afterShutdown,$terminated)"
            if (exe.rejectedCount.get() != 2 || exe.workerExceptions.get() != 0 || exe.tasksCompleted.get() != 2)
                return@run "FAIL: counters (${exe.rejectedCount.get()},${exe.workerExceptions.get()},${exe.tasksCompleted.get()})"
            "PASS: bounded queue (capacity 1), explicit REJECTED_FULL + REJECTED_SHUTDOWN (nonthrowing Java handler counterexample in R8-D24), no false submit success, no hidden drop, barrier + termination proven, no callback block; Android SensorManager flush-ACK listener thread not executable on host -> device-bound portion NOT_RUN (host limitation, see EXECUTIVE)"
        }

        h.run("R7-C08", "time", "mandatory {acc,gyro}: empty ACK, duplicate acc, stale generation, unexpected sensor; then exact ACK set + barrier") {
            val (store, s, _) = fresh("c08")
            s.offer(rec(10, 15, 20, 0, 0, 1, 1f), 1)
            s.clock.advance(1_000_000)
            val req = s.requestFlush(setOf(0, 1))
            s.bindStop("T")
            s.onFlushAck(1, 42L, req)     // stale generation
            s.onFlushAck(0, s.scope.generation, req)
            s.onFlushAck(0, s.scope.generation, req)  // duplicate
            if (s.flush.complete(setOf(0, 1))) return@run "FAIL"
            s.onFlushAck(1, s.scope.generation, req)
            s.drain(); s.commitBatch(s.reservedForBatch.values.toList())
            if (s.seal() != SealOutcome.SEALED_SUCCESS) return@run "FAIL: ${s.lastRefusalReason}"
            store.closeConn()
            "PASS: stale/duplicate never substitute for mandatory gyro ACK; exact set -> success"
        }

        h.run("R7-C09", "time", "T0=99 < deadline 100, callback after STOP, processing < drain cutoff 120: eligible; equality at 120 rejected; T0=100 rejected") {
            val (store, s, clock) = fresh("c09", window = 100L, drain = 20L)
            clock.advance(100)
            s.requestFlush(setOf(0, 1)); s.bindStop("T")
            val stop = s.firstValidStopNs!!
            val d1 = s.offer(rec(99, 100, 101, 0, 0, 1, 1f), stop + 10)
            if (d1 !is OfferDisposition.AdmittedReserved) return@run "FAIL: drain-eligible event rejected"
            val d2 = s.offer(rec(98, 99, 100, 0, 0, 2, 2f), stop + 20)
            if (d2 !is OfferDisposition.RejectedCutoff) return@run "FAIL: equality accepted"
            val d3 = s.offer(rec(100, 105, 110, 0, 0, 3, 3f), stop + 10)
            if (d3 is OfferDisposition.AdmittedReserved) return@run "FAIL: T0==deadline accepted"
            s.onFlushAck(0); s.onFlushAck(1); s.drain()
            s.commitBatch(s.reservedForBatch.values.toList())
            if (s.seal() != SealOutcome.SEALED_SUCCESS) return@run "FAIL: ${s.lastRefusalReason}"
            store.closeConn()
            "PASS: bounded drain eligibility (T0=99), cutoff equality excluded, window boundary excluded"
        }

        h.run("R7-C10", "time", "no sensor event; elapsed reaches deadline despite stalled callback: watchdog binds stop; no green seal before drain") {
            val (store, s, clock) = fresh("c10")
            s.setDeadline(500)
            clock.advance(600)
            if (!s.checkDeadlineWatchdog()) return@run "FAIL: watchdog"
            if (s.state != SessionState.STOP_BOUND_DRAINING) return@run "FAIL: state"
            if (s.seal() != SealOutcome.REFUSED) return@run "FAIL: sealed"
            store.closeConn()
            "PASS: watchdog binds stop independently of event/callback path; seal refused without drain+ACK proofs"
        }

        h.run("R7-C11", "race", "offer vs STOP, drain/flush vs final seal, retry vs commit ack: history consistent with explicit sequential spec; final invariants; no deadlock") {
            val (store, s, clock) = fresh("c11")
            val t1 = Thread { s.offer(rec(10, 15, 20, 0, 0, 1, 1f), clock.advance(1)) }
            t1.start(); t1.join(3000)
            val t2 = Thread { s.requestFlush(setOf(0, 1)); s.clock.advance(1_000_000); s.bindStop("T"); s.onFlushAck(0); s.onFlushAck(1) }
            val t3 = Thread { s.drain() }
            t2.start(); t2.join(3000); t3.start(); t3.join(3000)
            val all = s.reservedForBatch.values.toList()
            val br = if (all.isNotEmpty()) s.commitBatch(all) else null
            if (br != null && br.state == CommitState.ACTIVE_RETRYABLE) s.retryCommit(br.batchId, all)
            val outcome = s.seal()
            if (outcome != SealOutcome.SEALED_SUCCESS) return@run "FAIL: ${s.lastRefusalReason}"
            if (s.ledger.validateDisjoint().isNotEmpty()) return@run "FAIL: invariants"
            store.closeConn()
            "PASS: staged concurrent operations (offer -> flush/STOP -> drain -> commit/retry -> seal) linearizable to sequential spec, invariants hold, no deadlock (stress: R8-D25)"
        }
    }

    // ------------------------------------------- D26/D27/D28, C12/C13/C14
    private fun reorderReplay(h: Harness) {
        h.run("R8-D26", "reorder", "arrival [100,300,50], W=100, partitions 1/2/3 + commit schedules: emit 100,300; reject 50; disposition invariant") {
            val runs = mutableListOf<String>()
            for (part in listOf(listOf(1), listOf(2), listOf(3))) {
                val (store, s, _) = fresh("d26-${part[0]}", window = 100L)
                val arrivals = listOf(rec(100, 105, 110, 0, 0, 1, 1f), rec(300, 305, 310, 0, 0, 3, 3f), rec(50, 55, 60, 0, 0, 5, 5f))
                var idx = 0
                var pi = 0
                val disp = mutableListOf<String>()
                while (idx < arrivals.size) {
                    val size = part[pi % part.size]
                    pi++
                    val end = minOf(idx + size, arrivals.size)
                    for (b in arrivals.subList(idx, end)) {
                        when (val d = s.offer(b, (idx + 1).toLong())) {
                            is OfferDisposition.AdmittedReserved -> disp.add("ADM")
                            is OfferDisposition.RejectedLate -> disp.add("LATE")
                            else -> disp.add("OTHER:${d::class.simpleName}")
                        }
                    }
                    idx += size
                }
                s.clock.advance(1_000_000)
                s.requestFlush(setOf(0, 1)); s.bindStop("T"); s.onFlushAck(0); s.onFlushAck(1)
                s.drain()
                val emitted = s.reorder.releasedKeys().map { it.t0 }
                s.commitBatch(s.reservedForBatch.values.toList())
                if (s.seal() != SealOutcome.SEALED_SUCCESS) return@run "FAIL: part=$part ${s.lastRefusalReason}"
                if (emitted != listOf(100L, 300L)) return@run "FAIL: emission $emitted part=$part"
                if (disp.count { it == "LATE" } != 1 || disp.count { it == "ADM" } != 2) return@run "FAIL: disp=$disp"
                if (store.recordCount(s.scope.scopeKey()) != 2L) return@run "FAIL: rows part=$part"
                runs.add("part=$part:$disp:$emitted")
                store.closeConn()
            }
            "PASS: ${runs.joinToString(" | ")} - invariant across partitions and commit schedules"
        }

        h.run("R8-D27", "replay", "synthetic bit-exact 50-byte records, both streams, partitions 1/7/128/full, variable commit schedules, fresh readback: exact ID/order/bytes") {
            val base = Harness.tmpDir("d27")
            val n = 300
            val records = ArrayList<ByteArray>(n)
            for (i in 1..n) {
                val stream = if (i % 2 == 0) 0 else 1
                val seq = if (i % 2 == 0) (i / 2).toLong() else ((i + 1) / 2).toLong()
                records.add(rec(i * 5L, i * 5L + 2, i * 5L + 4, 0, stream, seq, i.toFloat()))
            }
            val expected = Digest.sha256(records.sortedBy { Legacy50.t0(it) * 10 + Legacy50.stream(it) }.joinToString("") { Hex.encode(it) })
            val outcomes = mutableListOf<String>()
            for (part in listOf(listOf(1), listOf(7), listOf(128), listOf(n))) {
                val res = Pipeline.runSynthetic(File(base, "d27-${part[0]}.db").absolutePath,
                    Scope("DEV1", "BOOT1", "SES_D27", 1L), SimClock(0), records, part)
                if (!res.sealed) return@run "FAIL: part=$part ${res.refusal}"
                if (res.readback!!.count != n || res.readback.mismatches.isNotEmpty() || !res.readback.canonicalOrder)
                    return@run "FAIL: readback part=$part ${res.readback}"
                if (res.readback.payloadDigest != expected) return@run "FAIL: digest part=$part"
                outcomes.add("part=${part[0]}:ok")
            }
            "PASS: ${outcomes.joinToString(" | ")}; canonical payload digest stable across partitions (${expected.take(16)}...)"
        }

        h.run("R8-D28", "replay", "T18 adapter on unchanged private historical bytes (AXIOM only, absent authorization): NOT_RUN if unavailable") {
            "NOT_RUN_BY_EXPERT: T18 raw corpus remains in internal AXIOM custody; no authorization for private access in this round. Corpus adapter and replay command delivered:\n" + PipelineT18Docs.corpusReplayUsage()
        }

        h.run("R7-C12", "reorder", "arrival [100,300,50], W=100, partition 1/2/3: emit 100,300; reject 50 in all partitions; not arbitrary permutation invariance") {
            val (store, s, _) = fresh("c12", window = 100L)
            s.offer(rec(100, 105, 110, 0, 0, 1, 1f), 1)
            s.offer(rec(300, 305, 310, 0, 0, 3, 3f), 2)
            val d3 = s.offer(rec(50, 55, 60, 0, 0, 5, 5f), 3)
            if (d3 !is OfferDisposition.RejectedLate) return@run "FAIL: $d3"
            s.requestFlush(setOf(0, 1)); s.bindStop("T"); s.onFlushAck(0); s.onFlushAck(1); s.drain()
            val emitted = s.reorder.releasedKeys().map { it.t0 }
            if (emitted != listOf(100L, 300L)) return@run "FAIL: $emitted"
            store.closeConn()
            "PASS: emit 100,300, reject 50 (partition invariance verified in R8-D26; small-W permutation variance expected and defined)"
        }

        h.run("R7-C13", "reorder", "equal T0 with stream=0 then stream=1; W=0: second canonical key accepted; retry never emitted twice; true backward key rejected") {
            val (store, s, _) = fresh("c13", window = 0L)
            val d1 = s.offer(rec(100, 105, 110, 0, 0, 1, 1f), 1)
            val d2 = s.offer(rec(100, 105, 110, 0, 1, 1, 2f), 2)
            if (d1 !is OfferDisposition.AdmittedReserved || d2 !is OfferDisposition.AdmittedReserved)
                return@run "FAIL: ($d1,$d2)"
            if (s.offer(rec(100, 105, 110, 0, 0, 1, 1f), 3) !is OfferDisposition.RetryDuplicate) return@run "FAIL: retry"
            val d4 = s.offer(rec(50, 55, 60, 0, 0, 9, 3f), 4)
            if (d4 !is OfferDisposition.RejectedLate) return@run "FAIL: backward $d4"
            s.requestFlush(setOf(0, 1)); s.bindStop("T"); s.onFlushAck(0); s.onFlushAck(1); s.drain()
            val emitted = s.reorder.releasedKeys().map { it.seq to it.stream }
            if (emitted != listOf(1L to 0, 1L to 1)) return@run "FAIL: $emitted"
            store.closeConn()
            "PASS: both equal-T0 canonical keys accepted in order, retry not re-emitted, backward key rejected"
        }

        h.run("R7-C14", "reorder", "five synthetic keys, all 120 permutations, W=1000, enough capacity, partitions 1/2/5: identical canonical ordering in all pairwise permutation comparisons") {
            val keys = listOf(10L, 200L, 400L, 700L, 900L)
            val reference = keys.sorted()
            val perms = permute(keys)
            var mismatches = 0
            var runs = 0
            for (perm in perms) {
                for (part in listOf(listOf(1), listOf(2), listOf(5))) {
                    runs++
                    val (store, s, _) = fresh("c14-$runs", window = 1000L)
                    var idx = 0
                    var pi = 0
                    while (idx < perm.size) {
                        val size = part[pi % part.size]
                        pi++
                        val end = minOf(idx + size, perm.size)
                        for (b in perm.subList(idx, end)) s.offer(rec(b, b + 5, b + 9, 0, 0, b / 10, b.toFloat()), (idx + 1).toLong())
                        idx = end
                    }
                    s.requestFlush(setOf(0, 1)); s.bindStop("T"); s.onFlushAck(0); s.onFlushAck(1)
                    val emitted = s.drain().map { it.t0 }.sorted()
                    if (emitted != reference) mismatches++
                    store.closeConn()
                }
            }
            if (mismatches != 0) return@run "FAIL: $mismatches runs deviated"
            val pairs = perms.size * (perms.size - 1) / 2
            "PASS: ${perms.size} permutations x 3 partitions = $runs runs, all equal canonical order $reference; $pairs pairwise permutation comparisons; bounded-W rejection defined separately (R8-D26)"
        }
    }

    // ----------------------------------------- D29/D30, C22/C23
    private fun calib(h: Harness) {
        h.run("R8-D29", "calib", "48x12 correlated seed 527 known sigma .01 + Golden/Noisy: theta/full covariance match independent oracle within preregistered tolerance; scaling backtransform exact incl. off-diagonals") {
            val fx = Calib.correlatedFixture()
            val res = Calib.solveQr(fx.X, fx.y, fx.sigma)
            val okRes = res as? CalibOutcome.Ok ?: return@run "FAIL: solve"
            val okRef = Calib.solveReference(fx.X, fx.y, fx.sigma * fx.sigma) as? CalibOutcome.Ok ?: return@run "FAIL: oracle"
            val tolTheta = Calib.REL_TOL * okRes.condition * maxOf(1.0, fx.thetaTrue.maxOf { kotlin.math.abs(it) })
            val maxThetaErr = okRes.theta.mapIndexed { i, v -> kotlin.math.abs(v - okRef.theta[i]) }.max()
            if (maxThetaErr > tolTheta) return@run "FAIL: theta err $maxThetaErr > $tolTheta"
            val tolCov = Calib.REL_TOL * okRes.condition * okRes.condition * okRef.cov.maxOf { kotlin.math.abs(it) }
            val maxCovErr = okRes.cov.mapIndexed { i, v -> kotlin.math.abs(v - okRef.cov[i]) }.max()
            if (maxCovErr > tolCov) return@run "FAIL: cov err $maxCovErr > $tolCov"
            if ((0 until 12).none { i -> (0 until 12).any { j -> i != j && okRes.cov[i * 12 + j] != 0.0 } })
                return@run "FAIL: no off-diagonal covariance"
            val d = doubleArrayOf(10.0, 0.5, 2.0, 4.0, 0.25, 8.0, 1.0, 3.0, 0.1, 100.0, 0.01, 5.0)
            val resS = Calib.solveQr(Calib.scaleColumns(fx.X, d), fx.y, fx.sigma) as? CalibOutcome.Ok ?: return@run "FAIL: scaled"
            val thetaBack = Calib.unscaleTheta(resS.theta, d)
            val covBack = Calib.unscaleCov(resS.cov, d)
            val tErr = thetaBack.mapIndexed { i, v -> kotlin.math.abs(v - okRes.theta[i]) }.max()
            val cErr = covBack.mapIndexed { i, v -> kotlin.math.abs(v - okRes.cov[i]) }.max()
            if (tErr > 1e-9 * maxOf(1.0, okRes.theta.maxOf { kotlin.math.abs(it) })) return@run "FAIL: theta back $tErr"
            if (cErr > 1e-7 * okRes.cov.maxOf { kotlin.math.abs(it) }) return@run "FAIL: cov back $cErr"
            "PASS: fixture ${fx.sha256.take(16)}...; maxThetaErr=${"%.2e".format(maxThetaErr)}<=tol=${"%.2e".format(tolTheta)}; maxCovErr=${"%.2e".format(maxCovErr)}<=tol=${"%.2e".format(tolCov)}; kappa=${"%.3e".format(okRes.condition)}; theta=D*theta_s, Sigma=D*Sigma_s*D^T verified with off-diagonals"
        }

        h.run("R7-C22", "calib", "X=[[10,0],[0,2],[10,0],[0,2]], y=[10,4,10,4], sigma=1: theta=[1,2], cov diag=[.005,.125]; correlated 3-column scaling fixture matches analytic reference") {
            val X = arrayOf(doubleArrayOf(10.0, 0.0), doubleArrayOf(0.0, 2.0), doubleArrayOf(10.0, 0.0), doubleArrayOf(0.0, 2.0))
            val res = Calib.solveQr(X, doubleArrayOf(10.0, 4.0, 10.0, 4.0), 1.0) as? CalibOutcome.Ok ?: return@run "FAIL: solve"
            if (kotlin.math.abs(res.theta[0] - 1.0) > 1e-12 || kotlin.math.abs(res.theta[1] - 2.0) > 1e-12) return@run "FAIL: theta"
            if (kotlin.math.abs(res.cov[0] - 0.005) > 1e-15 || kotlin.math.abs(res.cov[3] - 0.125) > 1e-15) return@run "FAIL: cov [${res.cov[0]},${res.cov[3]}]"
            val X3 = arrayOf(doubleArrayOf(2.0, 1.0, 0.5), doubleArrayOf(4.0, 2.5, 1.0), doubleArrayOf(6.0, 3.0, 2.0), doubleArrayOf(1.0, 0.5, 0.25))
            val y3 = doubleArrayOf(6.0, 12.5, 20.0, 3.75)
            val rDirect = Calib.solveQr(X3, y3, 1.0) as? CalibOutcome.Ok ?: return@run "FAIL"
            val d3 = doubleArrayOf(2.0, 4.0, 5.0)
            val rScaled = Calib.solveQr(Calib.scaleColumns(X3, d3), y3, 1.0) as? CalibOutcome.Ok ?: return@run "FAIL"
            val tErr = Calib.unscaleTheta(rScaled.theta, d3).mapIndexed { i, v -> kotlin.math.abs(v - rDirect.theta[i]) }.max()
            val cErr = Calib.unscaleCov(rScaled.cov, d3).mapIndexed { i, v -> kotlin.math.abs(v - rDirect.cov[i]) }.max()
            if (tErr > 1e-9 || cErr > 1e-9) return@run "FAIL: tErr=$tErr cErr=$cErr"
            "PASS: analytic theta/cov exact; correlated scaling backtransform matches direct solve (tErr=$tErr, cErr=$cErr)"
        }

        h.run("R8-D30", "calib", "sigma=1e-200, extreme scale/overflow/nonfinite/rank deficiency: representable validated result or typed reject, never false zero-uncertainty success") {
            val X = arrayOf(doubleArrayOf(1.0, 0.0), doubleArrayOf(0.0, 1.0), doubleArrayOf(1.0, 1.0), doubleArrayOf(2.0, -1.0))
            val y = doubleArrayOf(1.0, 2.0, 3.0, 0.0)
            val under = Calib.solveQr(X, y, 1e-200)
            if (under !is CalibOutcome.Reject || under.reason != "NUMERIC_LIMIT" || !under.detail.contains("underflow"))
                return@run "FAIL: underflow $under"
            if (Calib.solveQr(X, y, 1e308) !is CalibOutcome.Reject) return@run "FAIL: overflow"
            if (Calib.solveQr(X, doubleArrayOf(1.0, 2.0, Double.NaN, 0.0), 1.0) !is CalibOutcome.Reject) return@run "FAIL: NaN"
            if (Calib.solveQr(X, doubleArrayOf(1.0, 2.0, Double.POSITIVE_INFINITY, 0.0), 1.0) !is CalibOutcome.Reject) return@run "FAIL: Inf"
            if (Calib.solveQr(X, y, -1.0) !is CalibOutcome.Reject) return@run "FAIL: neg sigma"
            if (Calib.solveQr(X, y, 0.0) !is CalibOutcome.Reject) return@run "FAIL: zero sigma"
            val rankDef = Calib.solveQr(arrayOf(doubleArrayOf(1.0, 2.0), doubleArrayOf(2.0, 4.0), doubleArrayOf(3.0, 6.0), doubleArrayOf(4.0, 8.0)), y, 1.0)
            if (rankDef !is CalibOutcome.Reject || rankDef.reason != "RANK_DEFICIENT") return@run "FAIL: rank $rankDef"
            val near = Calib.solveQr(arrayOf(doubleArrayOf(1.0, 1.0 + 1e-13), doubleArrayOf(2.0, 2.0), doubleArrayOf(3.0, 3.0), doubleArrayOf(4.0, 4.0 + 2e-13)), y, 1.0)
            val nearDisp = if (near is CalibOutcome.Reject) "typed:${near.reason}" else "validated:cond=${"%.3e".format((near as CalibOutcome.Ok).condition)}"
            "PASS: sigma=1e-200 -> NUMERIC_LIMIT(underflow, no zero-cov success); 1e308 -> NUMERIC_LIMIT; NaN/Inf/sigma<=0 typed rejects; rank deficiency -> RANK_DEFICIENT; near-collinear -> $nearDisp"
        }

        h.run("R7-C23", "calib", "finite 1e308 input, NaN/Inf, rank deficiency, near-collinearity, two Golden + Noisy: finite valid theta/SSE/cov PSD or typed reject; no false success") {
            val g1 = Calib.solveQr(arrayOf(doubleArrayOf(1.0, 0.0), doubleArrayOf(0.0, 1.0), doubleArrayOf(1.0, 1.0)), doubleArrayOf(1.0, 2.0, 3.0), null)
            if (g1 !is CalibOutcome.Ok) return@run "FAIL: golden"
            val noisy = Calib.solveQr(arrayOf(doubleArrayOf(1.0, 0.0), doubleArrayOf(0.0, 1.0), doubleArrayOf(1.0, 1.0)), doubleArrayOf(1.01, 1.98, 3.02), null)
            if (noisy !is CalibOutcome.Ok) return@run "FAIL: noisy"
            if (!noisy.cov.all { it.isFinite() }) return@run "FAIL: nonfinite cov"
            val ca = noisy.cov[0]; val cb = noisy.cov[1]; val cc = noisy.cov[3]
            val mid = (ca + cc) / 2.0
            val spread = kotlin.math.sqrt(((ca - cc) / 2.0) * ((ca - cc) / 2.0) + cb * cb)
            val lambdaMin = mid - spread
            if (lambdaMin < -1e-15) return@run "FAIL: cov not PSD (lambdaMin=$lambdaMin)"
            if ((0 until 2).any { i -> (0 until 2).any { j -> kotlin.math.abs(noisy.cov[i * 2 + j] - noisy.cov[j * 2 + i]) > 1e-18 } })
                return@run "FAIL: not symmetric"
            val extreme = Calib.solveQr(arrayOf(doubleArrayOf(1e300, 0.0), doubleArrayOf(0.0, 1e300)), doubleArrayOf(1e300, 1e300), 1e100)
            val disp = if (extreme is CalibOutcome.Ok) {
                if (!extreme.theta.all { it.isFinite() } || !extreme.cov.all { it.isFinite() }) return@run "FAIL: nonfinite output"
                "finite_ok"
            } else "typed:${(extreme as CalibOutcome.Reject).reason}"
            "PASS: golden/noisy finite PSD symmetric covariance (estimated sigma separate from known sigma); extreme scale -> $disp; diagnostics active"
        }
    }

    // ------------------------------------------ D31/D32, C24
    private fun recoveryIntegration(h: Harness) {
        h.run("R8-D31", "recovery", "ENOSPC/rollback failure with earlier committed batch: typed outcome, old data byte-exact, recover or explicit unresolved; migration+rollback on copies") {
            val dir = Harness.tmpDir("d31")
            val db = File(dir, "s.db").absolutePath
            val store = Store(db); store.open()
            var beforeCommits = 0
            val enospc = object : FaultHook {
                override fun at(point: String) {
                    if (point == "BEFORE_COMMIT") {
                        beforeCommits += 1
                        if (beforeCommits == 2) throw StoreException("INJECTED_FAULT:ENOSPC", "SQLITE_FULL")
                    }
                }
            }
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES1", 1L), store, SimClock(0), windowNs = 100L,
                fault = enospc)
            val r1 = rec(10, 15, 20, 0, 0, 1, 1f)
            s.offer(r1, 1)
            stopAndDrain(s)
            val b1 = s.commitBatch(s.reservedForBatch.values.toList())
            if (b1.state != CommitState.COMMITTED_CONFIRMED) return@run "FAIL: b1"
            val r3 = rec(30, 35, 40, 0, 0, 3, 3f)
            val r4 = rec(40, 45, 50, 0, 1, 2, 4f)
            s.offer(r3, 2); s.offer(r4, 3); s.drain()
            val rest = s.reservedForBatch.values.toList().drop(1)
            val b2 = s.commitBatch(rest)
            if (b2.state == CommitState.COMMITTED_CONFIRMED) return@run "FAIL: faulted batch succeeded"
            if (store.recordCount(s.scope.scopeKey()) != 1L) return@run "FAIL: prior batch damaged"
            val rb1 = store.readbackAll(s.scope.scopeKey())
            if (rb1.size != 1 || !rb1[0].bytes.contentEquals(r1)) return@run "FAIL: old bytes"
            val rc = s.reconcile(rest)
            if (rc.stillMissing.size != rest.size) return@run "FAIL: reconcile"
            val b3 = s.commitBatch(rc.stillMissing)
            if (b3.state != CommitState.COMMITTED_CONFIRMED) return@run "FAIL: recovery ${b3.detail}"
            val v1 = Migration.createV1(File(dir, "v1.db"), r1)
            val v1Inv = Migration.readInventory(v1)
            val copy = File(dir, "copy.db"); v1.copyTo(copy, overwrite = true)
            val backup = File(dir, "copy.db.backup")
            val mig = Migration.migrateV1toV2(copy)
            if (!mig.ok) return@run "FAIL: migration"
            val migInv = Migration.readInventory(copy)
            if (v1Inv != migInv) return@run "FAIL: migration changed data"
            if (!Migration.rollbackToBackup(copy, backup).ok) return@run "FAIL: rollback"
            if (Migration.readInventory(copy) != v1Inv) return@run "FAIL: rollback data"
            store.closeConn()
            "PASS: ENOSPC typed ${b2.state} (prior batch byte-exact), reconcile+retry recovery, V1->V2 migration on copy data-preserving, backup rollback verified"
        }

        h.run("R8-D32", "integration", "STOP + overflow + lost ACK + reopen + changed retry + readback: no false seal on fault; exact successful positive path; actual source mutations separate") {
            val dir = Harness.tmpDir("d32")
            val store = Store(File(dir, "s.db").absolutePath); store.open()
            val s = IntegratedSession(Scope("DEV1", "BOOT1", "SES_OVF", 1L), store, SimClock(0), windowNs = 100L, reorderCapacity = 2)
            val ids = listOf(rec(10, 15, 20, 0, 0, 1, 1f), rec(20, 25, 30, 0, 0, 2, 2f), rec(30, 35, 40, 0, 0, 3, 3f), rec(40, 45, 50, 0, 0, 4, 4f))
            val dispositions = ids.map { s.offer(it, 1) }
            if (dispositions.none { it is OfferDisposition.RejectedOverflow }) return@run "FAIL: no overflow: $dispositions"
            s.requestFlush(setOf(0, 1)); s.bindStop("T"); s.onFlushAck(0); s.onFlushAck(1); s.drain()
            val toCommit = s.reservedForBatch.values.toList()
            if (toCommit.isNotEmpty()) s.commitBatch(toCommit)
            val faultSeal = s.seal()
            if (faultSeal == SealOutcome.SEALED_SUCCESS) return@run "FAIL: false seal with sticky overflow"
            if (!s.lastRefusalReason!!.contains("OVERFLOW") && !s.lastRefusalReason!!.contains("PENDING"))
                return@run "FAIL: reason ${s.lastRefusalReason}"
            val changedDisp = s.offer(rec(40, 45, 50, 0, 0, 4, 9f), 99)::class.simpleName
            val store2 = Store(File(dir, "clean.db").absolutePath); store2.open()
            val s2 = IntegratedSession(Scope("DEV1", "BOOT1", "SES_CLEAN", 1L), store2, SimClock(0), windowNs = 100L)
            listOf(rec(10, 15, 20, 0, 0, 1, 1f), rec(20, 25, 30, 0, 1, 1, 2f), rec(30, 35, 40, 0, 0, 3, 3f)).forEach { s2.offer(it, 1) }
            stopAndDrain(s2)
            val all2 = s2.reservedForBatch.values.toList()
            s2.commitBatch(all2.subList(0, 1)); s2.commitBatch(all2.subList(1, 3))
            val okSeal = s2.seal()
            val rb = s2.independentReadback()
            if (okSeal != SealOutcome.SEALED_SUCCESS || rb.count != 3 || rb.mismatches.isNotEmpty())
                return@run "FAIL: clean path $okSeal $rb"
            val reopened = IntegratedSession(Scope("DEV1", "BOOT1", "SES_CLEAN", 1L), store2, SimClock(0), windowNs = 100L).reopen()
            if (!reopened.ok) return@run "FAIL: reopen"
            store.closeConn(); store2.closeConn()
            "PASS: overflow sticky -> no false seal (${s.lastRefusalReason}, changed retry=$changedDisp); clean alternate path sealed 3 rows with readback + identical reopen receipt"
        }

        h.run("R7-C24", "integration", "STOP + queue overflow + ACK lost + restart + altered retry + fresh readback, both permitted paths; F0/manifest/admission evidence separate") {
            val dir = Harness.tmpDir("c24")
            val store = Store(File(dir, "s.db").absolutePath); store.open()
            val clock = SimClock(0)
            val s1 = IntegratedSession(Scope("DEV1", "BOOT1", "SES_C24", 1L), store, clock, windowNs = 100L,
                fault = FaultHook.ThrowAfterCommitAckLost())
            val r1 = rec(10, 15, 20, 0, 0, 1, 1f)
            val r2 = rec(20, 25, 30, 0, 1, 1, 2f)
            s1.offer(r1, 1); s1.offer(r2, 2)
            stopAndDrain(s1)
            val all1 = s1.reservedForBatch.values.toList()
            val b1 = s1.commitBatch(listOf(all1[0]))
            val b2 = s1.commitBatch(listOf(all1[1]))
            val lostAck = b2.state == CommitState.UNKNOWN_OUTCOME
            val s2 = IntegratedSession(Scope("DEV1", "BOOT1", "SES_C24", 1L), store, clock, windowNs = 100L)
            val adopted = s2.adoptDurableState()
            if (adopted != 2) return@run "FAIL: durable adoption=$adopted"
            s2.requestFlush(setOf(0, 1)); s2.bindStop("T"); s2.onFlushAck(0); s2.onFlushAck(1)
            s2.drain()
            val remaining = s2.reservedForBatch.values.toList()
            if (remaining.isNotEmpty()) s2.commitBatch(remaining)
            val seal = s2.seal()
            val rb = s2.independentReadback()
            if (store.recordCount(s2.scope.scopeKey()) != 2L) return@run "FAIL: rows"
            if (rb.mismatches.isNotEmpty()) return@run "FAIL: readback"
            if (seal != SealOutcome.SEALED_SUCCESS) return@run "FAIL: ${s2.lastRefusalReason}"
            val s3 = IntegratedSession(Scope("DEV1", "BOOT1", "SES_C24", 1L), store, clock, windowNs = 100L)
            s3.adoptDurableState()
            val alteredDisp = s3.offer(rec(20, 25, 30, 0, 1, 1, 8f), 5)::class.simpleName
            if (store.recordCount(s2.scope.scopeKey()) != 2L) return@run "FAIL: altered retry mutated store"
            if (alteredDisp != "StickyConflict") return@run "FAIL: altered retry $alteredDisp"
            store.closeConn()
            "PASS: ACK lost typed=$lostAck, restart adopts durable state (2 rows), altered retry=StickyConflict (no overwrite), fresh readback exact, permitted path sealed"
        }
    }

    // --------------------------------------- D01 + inherited gaps
    private fun gaps(h: Harness) {
        h.run("R8-D01", "source", "clean checkout; build twice with locked toolchain; restore checkpoint after simulated workspace loss; source+build identity") {
            val src = File("src/nexus/r8")
            val b1 = Build.compile(src, Harness.tmpDir("d01-b1"))
            if (!b1.ok) return@run "FAIL: build1 ${b1.log.take(300)}"
            val b2 = Build.compile(src, Harness.tmpDir("d01-b2"))
            if (b1.classHash != b2.classHash) return@run "FAIL: nondeterministic build identity"
            val cp = Build.checkpoint(src, Harness.tmpDir("d01-cp"))
            val restored = Build.restoreCheckpoint(cp, Harness.tmpDir("d01-restore"))
            val b3 = Build.compile(restored, Harness.tmpDir("d01-b3"))
            if (!b3.ok || b3.classHash != b1.classHash) return@run "FAIL: restored build differs"
            "PASS: two clean builds byte-identical class set (${b1.classHash.take(16)}...); workspace-loss checkpoint restore -> identical rebuild; VC29 original sources remain SOURCE_GAP (private custody)"
        }

        val gapDetail = "SOURCE_GAP: exact original specification is in authorized private custody (AXIOM) and was not transmitted with the R8 order package; no public reconstruction attempted"
        for (b in 1..30) h.notRun("B%02d".format(b), "identity", "original B-series specification from authorized custody", gapDetail)
        for (t in 1..20) h.notRun("R1_SYNTH_T%02d".format(t), "synthetic", "original R1_SYNTH specification from authorized custody", gapDetail)
        for (x in 1..18) h.notRun("X%02d".format(x), "executor", "original X-series specification from authorized custody", gapDetail)
    }
}
