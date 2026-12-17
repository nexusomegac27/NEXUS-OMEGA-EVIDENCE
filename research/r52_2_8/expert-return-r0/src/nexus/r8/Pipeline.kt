package nexus.r8

import java.io.File

/**
 * End-to-end capture-adapter -> admission -> reorder -> reserve -> batch writer ->
 * commit/reconcile -> STOP/drain -> fresh readback -> terminal receipt (P0.8, R8-D27).
 * The same candidate and the same sources serve positive, negative, mutation and replay runs.
 */
object Pipeline {
    data class Result(
        val sealed: Boolean, val receiptDigest: String?, val receiptBytes: ByteArray?,
        val readback: IntegratedSession.ReadbackResult?, val refusal: String?
    )

    fun runSynthetic(
        dbPath: String, scope: Scope, clock: SimClock,
        records: List<ByteArray>, partitions: List<Int>,
        windowNs: Long = 100L, drainBudgetNs: Long = 1000L,
        flushRequestBeforeStop: Boolean = true
    ): Result {
        File(dbPath).delete()
        val store = Store(dbPath)
        store.open()
        val session = IntegratedSession(scope, store, clock, windowNs, drainBudgetNs)
        var idx = 0
        var maxT0 = 0L
        var pi = 0
        while (idx < records.size) {
            val size = partitions[pi % partitions.size]
            pi++
            val chunk = records.subList(idx, minOf(idx + size, records.size))
            idx += size
            for (b in chunk) { maxT0 = maxOf(maxT0, Legacy50.t0(b)); session.offer(b, clock.advance(1)) }
        }
        val need = maxT0 + 2 - clock.now()
        if (need > 0) clock.advance(need)
        if (flushRequestBeforeStop) session.requestFlush(setOf(0, 1))
        session.bindStop("TEST_STOP")
        clock.advance(10)
        session.onFlushAck(0); session.onFlushAck(1)
        session.drain()
        val all = session.reservedForBatch.values.toList()
        var batchTarget = 2
        var i = 0
        while (i < all.size) {
            val end = minOf(i + batchTarget, all.size)
            val part = all.subList(i, end)
            val rec = session.commitBatch(part)
            if (rec.state == CommitState.DEFINITELY_FAILED || rec.state == CommitState.UNKNOWN_OUTCOME) {
                val miss = session.reconcile(part)
                if (miss.stillMissing.isNotEmpty()) session.commitBatch(miss.stillMissing)
            }
            i = end
            batchTarget = if (batchTarget == 2) 3 else 2
        }
        val outcome = session.seal()
        val rb = session.independentReadback()
        val t = store.readTerminal()
        return Result(outcome == SealOutcome.SEALED_SUCCESS, t?.digest, t?.bytes, rb, session.lastRefusalReason)
    }
}

/** Standalone corpus replay entry point for the private historical raw corpus (T18, AXIOM-only). */
object PipelineT18Docs {
    fun corpusReplayUsage(): String =
        "java -cp <cp> nexus.r8.CorpusReplayKt <corpus-file-50B-records> <device> <boot> <session> <generation> <window-ns> [db-path]"
}

object CorpusReplay {
    @JvmStatic
    fun main(args: Array<String>) {
        if (args.size < 6) {
            println("usage: corpus <file> <device> <boot> <session> <generation> <windowNs> [dbPath]")
            return
        }
        val file = File(args[0])
        val raw = file.readBytes()
        require(raw.size % Legacy50.SIZE == 0) { "corpus must be a concatenated 50-byte record stream" }
        val scope = Scope(args[1], args[2], args[3], args[4].toLong())
        val window = args[5].toLong()
        val dbPath = if (args.size > 6) args[6] else file.absolutePath + ".r8replay.db"
        File(dbPath).delete()
        val store = Store(dbPath)
        store.open()
        val clock = SimClock(0)
        val session = IntegratedSession(scope, store, clock, windowNs = window)
        val n = raw.size / Legacy50.SIZE
        var admitted = 0; var other = 0; var maxT0 = 0L
        for (i in 0 until n) {
            val b = raw.copyOfRange(i * Legacy50.SIZE, (i + 1) * Legacy50.SIZE)
            maxT0 = maxOf(maxT0, Legacy50.t0(b))
            when (session.offer(b, clock.advance(1))) {
                is OfferDisposition.AdmittedReserved -> admitted++
                else -> other++
            }
        }
        val need = maxT0 + 2 - clock.now()
        if (need > 0) clock.advance(need)
        session.requestFlush(setOf(0, 1))
        session.bindStop("CORPUS_REPLAY")
        session.onFlushAck(0); session.onFlushAck(1)
        session.drain()
        val batch = session.reservedForBatch.values.toList()
        var idx = 0
        val bs = 128
        while (idx < batch.size) {
            val end = minOf(idx + bs, batch.size)
            val part = batch.subList(idx, end)
            val rec = session.commitBatch(part)
            if (rec.state != CommitState.COMMITTED_CONFIRMED) {
                val miss = session.reconcile(part)
                if (miss.stillMissing.isNotEmpty()) session.commitBatch(miss.stillMissing)
            }
            idx = end
        }
        session.drain()
        val outcome = session.seal()
        val t = store.readTerminal()
        val rb = session.independentReadback()
        println("CORPUS_RECORDS=$n")
        println("ADMITTED_FIRST=$admitted")
        println("OTHER_DISPOSITIONS=$other")
        println("COMMITTED=${rb.count}")
        println("CANONICAL_ORDER=${rb.canonicalOrder}")
        println("CANONICAL_PAYLOAD_SHA256=${rb.payloadDigest}")
        println("SEAL=$outcome")
        println("TERMINAL_RECEIPT_SHA256=${t?.digest ?: "NONE"}")
    }
}
