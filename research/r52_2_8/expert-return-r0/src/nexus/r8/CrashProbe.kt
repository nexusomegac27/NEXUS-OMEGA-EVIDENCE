package nexus.r8

import java.io.File

/**
 * Crash probe child process: reaches a defined commit boundary, signals readiness, then waits
 * to be SIGKILLed by the harness. R8-D19/D20; SIGKILL is not a power-loss test (P0.6).
 */
object CrashProbe {
    @JvmStatic
    fun main(args: Array<String>) {
        // args: <mode> <dbPath> <readyMarker> <holdMarker> <receiptOutFile>
        val mode = args[0]
        val dbPath = args[1]
        val readyMarker = File(args[2])
        val holdMarker = File(args[3])
        val receiptOut = File(args[4])
        File(dbPath).delete()
        val store = Store(dbPath)
        store.open()
        val clock = SimClock(0)
        val scope = Scope("CRASH_DEVICE", "BOOT_1", "S_CRASH", 7L)
        val session = IntegratedSession(scope, store, clock, windowNs = 100L)

        fun rec(t0: Long, stream: Int, seq: Long, tag: Int): ByteArray =
            Legacy50.encode(t0, t0 + 5, t0 + 10, 0, stream, seq, floatArrayOf(tag.toFloat(), 1f, 2f, 3f))

        // commit batch A (2 records)
        val a1 = session.offer(rec(10, 0, 1, 1), clock.advance(1))
        val a2 = session.offer(rec(20, 1, 1, 2), clock.advance(1))
        session.requestFlush(setOf(0, 1))
        session.clock.advance(1_000_000)
        session.bindStop("CRASH_STOP")
        session.onFlushAck(0); session.onFlushAck(1)
        session.drain()
        val ra = session.commitBatch(session.reservedForBatch.values.toList())
        require(ra.state == CommitState.COMMITTED_CONFIRMED) { "batch A failed: ${ra.detail}" }

        when (mode) {
            "KILL_BEFORE_TERMINAL_COMMIT" -> {
                readyMarker.writeText("BATCH_A_COMMITTED")
                while (!holdMarker.exists()) Thread.sleep(5)
                // killed before final terminal transaction
                Thread.sleep(60_000)
            }
            "KILL_AFTER_TERMINAL_COMMIT" -> {
                val outcome = session.seal()
                require(outcome == SealOutcome.SEALED_SUCCESS) { "seal failed: ${session.lastRefusalReason}" }
                val t = store.readTerminal()!!
                receiptOut.writeText(t.digest)
                readyMarker.writeText("TERMINAL_COMMITTED")
                while (!holdMarker.exists()) Thread.sleep(5)
                Thread.sleep(60_000)
            }
            else -> error("unknown mode $mode")
        }
    }
}
