package nexus.r8

import java.util.concurrent.atomic.AtomicInteger
import java.util.concurrent.locks.ReentrantLock
import kotlin.concurrent.withLock

enum class SessionState { OPEN, STOP_BOUND_DRAINING, SEAL_ELIGIBLE, TERMINAL_SUCCESS, TERMINAL_INCOMPLETE }

enum class SealOutcome { SEALED_SUCCESS, REFUSED, TERMINAL_INCOMPLETE, NOT_VERIFIED }

/** Typed admission disposition for one offered record. */
sealed class OfferDisposition {
    object AdmittedCommitted : OfferDisposition()
    data class AdmittedReserved(val releasedKeys: List<SortKey>) : OfferDisposition()
    object RejectedInvalid : OfferDisposition()
    object RejectedLate : OfferDisposition()
    object RejectedOverflow : OfferDisposition()
    object RejectedOutOfWindow : OfferDisposition()
    object RejectedCutoff : OfferDisposition()
    object RetryDuplicate : OfferDisposition()
    object StickyConflict : OfferDisposition()
}

class FlushTracker {
    data class Request(val generation: Long, val requestId: Long, val expected: Set<Int>, val boundAtNs: Long)
    data class AckRecord(val sensor: Int, val generation: Long, val requestId: Long, val atNs: Long, val counted: Boolean, val reason: String)

    var active: Request? = null; private set
    val acks = ArrayList<AckRecord>()
    val counted = LinkedHashSet<Int>()

    fun request(generation: Long, requestId: Long, streams: Set<Int>, atNs: Long) {
        require(active == null) { "flush already requested" }
        active = Request(generation, requestId, streams, atNs)
    }

    fun ack(sensor: Int, generation: Long, requestId: Long, atNs: Long): Boolean {
        val req = active
        val (ok, reason) = when {
            req == null -> false to "NO_ACTIVE_REQUEST"
            generation != req.generation -> false to "STALE_GENERATION"
            requestId != req.requestId -> false to "WRONG_REQUEST"
            sensor !in req.expected -> false to "UNEXPECTED_SENSOR"
            sensor in counted -> false to "DUPLICATE"
            atNs < req.boundAtNs -> false to "PRE_REQUEST_ACK"
            else -> true to "COUNTED"
        }
        acks.add(AckRecord(sensor, generation, requestId, atNs, ok, reason))
        if (ok) counted.add(sensor)
        return ok
    }

    fun complete(expected: Set<Int>): Boolean = counted.containsAll(expected)
}

/** Deterministic bounded admission executor: rejected submit is never an admission (P1.A). */
class AdmissionExecutor(private val capacity: Int) {
    enum class SubmitResult { ACCEPTED, REJECTED_SHUTDOWN, REJECTED_FULL }
    private val lock = ReentrantLock()
    private val notEmpty = lock.newCondition()
    private val queue = ArrayDeque<Runnable>()
    @Volatile private var shutdownFlag = false
    @Volatile private var terminatedFlag = false
    val rejectedCount = AtomicInteger()
    val tasksStarted = AtomicInteger()
    val tasksCompleted = AtomicInteger()
    val workerExceptions = AtomicInteger()
    private var worker: Thread? = null

    fun start() {
        worker = Thread {
            while (true) {
                val task: Runnable? = lock.withLock {
                    while (queue.isEmpty() && !shutdownFlag) notEmpty.await()
                    if (queue.isEmpty() && shutdownFlag) { terminatedFlag = true; null }
                    else { val t = queue.removeFirst(); tasksStarted.incrementAndGet(); t }
                }
                if (task == null) break
                try { task.run() } catch (t: Throwable) { workerExceptions.incrementAndGet() }
                finally { tasksCompleted.incrementAndGet() }
            }
        }
        worker!!.start()
    }

    fun submit(task: Runnable): SubmitResult = lock.withLock {
        when {
            shutdownFlag -> { rejectedCount.incrementAndGet(); SubmitResult.REJECTED_SHUTDOWN }
            queue.size >= capacity -> { rejectedCount.incrementAndGet(); SubmitResult.REJECTED_FULL }
            else -> { queue.addLast(task); notEmpty.signal(); SubmitResult.ACCEPTED }
        }
    }

    /** Barrier: queue drained and every started task finished. */
    fun barrier(): Boolean = lock.withLock { queue.isEmpty() } && tasksStarted.get() == tasksCompleted.get()

    fun shutdown() { lock.withLock { shutdownFlag = true; notEmpty.signalAll() } }

    fun awaitTermination(timeoutMs: Long): Boolean {
        val t = worker ?: return true
        t.join(timeoutMs)
        return !t.isAlive
    }
}

data class Scope(val device: String, val boot: String, val session: String, val generation: Long, val meta: String = "M1") {
    fun identity(stream: Int, seq: Long) = RecordIdentity(device, boot, session, generation, stream, seq)
    fun scopeKey(): String = Digest.sha256("$device\u0000$boot\u0000$session\u0000$generation".toByteArray(Charsets.UTF_8))
    fun headerDigest(): String = Digest.sha256("$device\u0000$boot\u0000$session\u0000$generation\u0000HEADER\u0000$meta".toByteArray(Charsets.UTF_8))
}

/** Injection points for fault tests; production uses FaultHook.NONE. */
interface FaultHook {
    fun at(point: String)
    object NONE : FaultHook { override fun at(point: String) {} }
    class Fixed(private val points: Set<String>) : FaultHook {
        override fun at(point: String) { if (point in points) throw StoreException("INJECTED_FAULT:$point", "SQLITE_FULL") }
    }
    class ThrowAfterCommitAckLost : FaultHook {
        override fun at(point: String) { if (point == "AFTER_COMMIT_BEFORE_ACK") throw StoreException("ACK_LOST", null) }
    }
    class OncePoint(private val point: String, private val sqlState: String = "SQLITE_FULL") : FaultHook {
        private var fired = false
        override fun at(p: String) {
            if (p == point && !fired) { fired = true; throw StoreException("INJECTED_FAULT:$point", sqlState) }
        }
    }
}

/**
 * One authoritative SessionOwner per scope: admission -> reorder -> reserve -> batch writer ->
 * commit/reconcile -> STOP/drain -> fresh readback -> atomic terminal receipt (P0.2-P0.8).
 */
class IntegratedSession(
    val scope: Scope,
    private val store: Store,
    val clock: SimClock,
    private val windowNs: Long = 100L,
    private val drainBudgetNs: Long = 100L,
    private val reorderCapacity: Int = 1024,
    private val executor: AdmissionExecutor = AdmissionExecutor(64),
    private val fault: FaultHook = FaultHook.NONE
) {
    val ledger = IdentityLedger()
    val reorder = ReorderCore(windowNs, reorderCapacity)
    val flush = FlushTracker()
    private val keyToIdentity = LinkedHashMap<SortKey, RecordIdentity>()
    private val keyToRecord = LinkedHashMap<SortKey, OwnedRecord>()
    val reservedForBatch = LinkedHashMap<SortKey, OwnedRecord>()
    var state: SessionState = SessionState.OPEN; private set
    var startNs: Long = clock.now(); private set
    var deadlineNs: Long = Long.MAX_VALUE; private set
    var firstValidStopNs: Long? = null; private set
    var drainCutoffNs: Long? = null; private set
    var lastRefusalReason: String? = null; private set
    var terminalReceipt: TerminalReceiptBytes? = null; private set
    var batchCounter: Long = 0
    private val commitRetryLimit = 5

    init {
        executor.start()
        val sk = scope.scopeKey()
        val existing = store.headerDigest(sk)
        if (existing == null) {
            store.bindHeader(sk, scope.headerDigest(), scope.device, scope.boot, scope.session, scope.generation, utc())
        } else if (existing != scope.headerDigest()) {
            throw StoreException("HEADER_MISMATCH_ON_REOPEN: stored header preserved, session refused", null)
        }
    }

    private fun utc(): String = java.time.Instant.ofEpochMilli(clock.nowNs / 1_000_000).toString()

    fun setDeadline(ns: Long) { deadlineNs = ns }

    /** Deadline watchdog binds stop independently of the event/callback path. */
    fun checkDeadlineWatchdog(): Boolean {
        if (state == SessionState.OPEN && clock.now() >= deadlineNs) {
            bindStop("WATCHDOG_DEADLINE")
            return true
        }
        return false
    }

    fun requestFlush(streams: Set<Int>): Long {
        val requestId = clock.now()
        flush.request(scope.generation, requestId, streams, clock.now())
        return requestId
    }

    fun onFlushAck(sensor: Int, generation: Long = scope.generation, requestId: Long? = null): Boolean {
        val rid = requestId ?: flush.active?.requestId ?: return false
        return flush.ack(sensor, generation, rid, clock.now())
    }

    /**
     * Offer one record: per-event admission in arrival order (P0.7). processingArrival is the
     * monotone processing time used for drain-cutoff eligibility.
     */
    fun offer(bytes: ByteArray, processingArrivalNs: Long = clock.now()): OfferDisposition {
        val at = processingArrivalNs
        if (state == SessionState.TERMINAL_SUCCESS || state == SessionState.TERMINAL_INCOMPLETE)
            throw StoreException("SESSION_TERMINAL", null)
        val id0 = scope.identity(Legacy50.stream(bytes), Legacy50.seq(bytes))
        val validity = RecordSyntax.validate(bytes, id0)
        if (validity != SyntaxValidity.VALID) {
            ledger.auditInvalid("att@$at:${Digest.sha256(bytes).take(12)}", validity.name)
            return OfferDisposition.RejectedInvalid
        }
        if (ledger.inU(id0)) {
            val firstRec = ledger.firstBytes(id0)!!
            if (firstRec.digest == Digest.sha256(bytes)) {
                ledger.countRetry(id0)
                return OfferDisposition.RetryDuplicate
            }
            ledger.markConflict(id0, "SAME_IDENTITY_DIFFERENT_BYTES")
            return OfferDisposition.StickyConflict
        }
        if (state == SessionState.STOP_BOUND_DRAINING) {
            val cutoff = drainCutoffNs!!
            val winEnd = minOf(deadlineNs, firstValidStopNs!!)
            if (at >= cutoff) { return rejectValid(bytes, id0, "CUTOFF_EQUALITY_OR_LATE_ARRIVAL") }
            if (Legacy50.t0(bytes) >= winEnd) { return rejectValid(bytes, id0, "OUT_OF_WINDOW") }
        }
        val rec = OwnedRecord(id0, bytes.copyOf())
        val key = rec.key
        when (reorder.decide(key)) {
            ReorderAdmit.LATE_REJECTED -> return rejectValid(bytes, id0, "LATE")
            ReorderAdmit.OVERFLOW_REJECTED -> {
                ledger.admitFirst(rec)
                ledger.transition(id0, ledger.pending, ledger.rejected)
                ledger.markOverflow()
                return OfferDisposition.RejectedOverflow
            }
            ReorderAdmit.DUPLICATE_RETRY -> { ledger.countRetry(id0); return OfferDisposition.RetryDuplicate }
            ReorderAdmit.ADMITTED_RESERVED -> {}
        }
        ledger.admitFirst(rec)
        keyToIdentity[key] = id0
        keyToRecord[key] = rec
        val released = reorder.releaseOnEvent(key)
        for (k in released) {
            val r = keyToRecord.getValue(k)
            reservedForBatch[k] = r
        }
        return OfferDisposition.AdmittedReserved(released)
    }

    private fun rejectValid(bytes: ByteArray, id: RecordIdentity, reason: String): OfferDisposition {
        ledger.admitFirst(OwnedRecord(id, bytes))
        ledger.transition(id, ledger.pending, ledger.rejected)
        lastRefusalReason = reason
        return when (reason) {
            "LATE" -> OfferDisposition.RejectedLate
            "OUT_OF_WINDOW" -> OfferDisposition.RejectedOutOfWindow
            else -> OfferDisposition.RejectedCutoff
        }
    }

    /** Bind STOP at a documented linearization point; freeze window and drain cutoff. */
    fun bindStop(reason: String): Long {
        check(state == SessionState.OPEN) { "stop already bound" }
        firstValidStopNs = clock.now()
        drainCutoffNs = clock.now() + drainBudgetNs
        state = SessionState.STOP_BOUND_DRAINING
        lastRefusalReason = null
        return firstValidStopNs!!
    }

    /** Bounded drain release; cutoff equality excluded. */
    fun drain(): List<SortKey> {
        check(state == SessionState.STOP_BOUND_DRAINING)
        val released = reorder.drain()
        for (k in released) reservedForBatch[k] = keyToRecord.getValue(k)
        return released
    }

    fun committedEventsInWindow(): Pair<Boolean, List<RecordIdentity>> {
        val winEnd = minOf(deadlineNs, firstValidStopNs ?: return false to emptyList())
        val bad = ledger.committed.mapNotNull { id -> ledger.firstBytes(id)!!.let { if (Legacy50.t0(it.bytes) >= winEnd) id else null } }
        return (bad.isEmpty()) to bad
    }

    /**
     * Commit one variable-sized batch of exactly the reserved records passed in.
     * Reservierter Frontier ist vom dauerhaften Recordfrontier getrennt; Transaktionszähler
     * werden niemals als Recordindex verwendet (P0.2).
     */
    fun commitBatch(batchRecords: List<OwnedRecord>): BatchReceipt {
        check(batchRecords.isNotEmpty()) { "empty batch refused" }
        batchCounter += 1
        val idsDigest = Digest.sha256(batchRecords.sortedBy { it.key }.joinToString("|") { it.digest })
        val batchId = Digest.sha256("BATCH\u0000${scope.scopeKey()}\u0000$batchCounter\u0000$idsDigest").take(32)
        var commitReturned = false
        try {
            store.beginImmediate()
            for (r in batchRecords) store.insertRecord(scope.scopeKey(), r, batchId)
            store.insertBatch(batchId, scope.scopeKey(), idsDigest, batchRecords.size, "COMMITTED", utc())
            store.bumpSnapshotVersion()
            fault.at("BEFORE_COMMIT")
            val outcome = store.commit()
            commitReturned = true
            fault.at("AFTER_COMMIT_BEFORE_ACK")
            if (outcome == CommitState.COMMITTED_CONFIRMED) {
                for (r in batchRecords) ledger.transition(r.identity, ledger.pending, ledger.committed)
                return BatchReceipt(batchId, scope.scopeKey(), batchRecords.sortedBy { it.key }.map { it.identity }, idsDigest, CommitState.COMMITTED_CONFIRMED, "committed")
            }
            for (r in batchRecords) ledger.transition(r.identity, ledger.pending, ledger.unresolved)
            return BatchReceipt(batchId, scope.scopeKey(), emptyList(), idsDigest, outcome, "outcome=$outcome")
        } catch (e: StoreException) {
            var rolledBack = false
            if (store.txActiveVerified()) rolledBack = runCatching { store.rollback() }.isSuccess else rolledBack = true
            for (r in batchRecords) ledger.transition(r.identity, ledger.pending, ledger.unresolved)
            val typed = when {
                commitReturned -> CommitState.UNKNOWN_OUTCOME
                rolledBack -> CommitState.DEFINITELY_FAILED
                else -> CommitState.UNKNOWN_OUTCOME
            }
            return BatchReceipt(batchId, scope.scopeKey(), emptyList(), idsDigest, typed,
                "${e.message}; commitReturned=$commitReturned; rollback_ok=$rolledBack")
        }
    }

    /** Retry an ACTIVE_RETRYABLE commit: transaction still active, COMMIT retried, never re-BEGIN. */
    fun retryCommit(batchId: String, batchRecords: List<OwnedRecord>): BatchReceipt {
        check(store.txActiveVerified()) { "no active transaction to retry" }
        val outcome = store.commit()
        val idsDigest = Digest.sha256(batchRecords.sortedBy { it.key }.joinToString("|") { it.digest })
        return when (outcome) {
            CommitState.COMMITTED_CONFIRMED -> {
                for (r in batchRecords) ledger.transition(r.identity, ledger.pending, ledger.committed)
                BatchReceipt(batchId, scope.scopeKey(), batchRecords.sortedBy { it.key }.map { it.identity }, idsDigest, CommitState.COMMITTED_CONFIRMED, "retry commit confirmed")
            }
            CommitState.ACTIVE_RETRYABLE -> BatchReceipt(batchId, scope.scopeKey(), emptyList(), idsDigest, CommitState.ACTIVE_RETRYABLE, "commit still busy; tx active")
            else -> {
                if (store.txActiveVerified()) runCatching { store.rollback() }
                for (r in batchRecords) ledger.transition(r.identity, ledger.pending, ledger.unresolved)
                BatchReceipt(batchId, scope.scopeKey(), emptyList(), idsDigest, outcome, "retry outcome=$outcome")
            }
        }
    }

    /** Recovery: adopt durable rows after restart into the identity ledger (P0 recovery). */
    fun adoptDurableState(): Int {
        check(state == SessionState.OPEN)
        val rows = store.readbackAll(scope.scopeKey(), rehash = true)
        for (row in rows) {
            val rec = OwnedRecord(row.identity, row.bytes)
            if (!ledger.inU(row.identity)) ledger.admitFirst(rec)
            if (row.identity in ledger.pending) ledger.transition(row.identity, ledger.pending, ledger.committed)
        }
        return rows.size
    }

    /** Retroactive STOP binding at a documented earlier linearization point (R7-C06/R8-D23). */
    fun bindStopAt(ns: Long): Long {
        check(state == SessionState.OPEN)
        firstValidStopNs = ns
        drainCutoffNs = clock.now() + drainBudgetNs
        state = SessionState.STOP_BOUND_DRAINING
        lastRefusalReason = null
        return ns
    }

    /**
     * Reconcile unresolved records against actual durable bytes on a fresh connection before
     * any retry: trust actual BLOB bytes, never the stored digest (P0.6/P0.8).
     */
    fun reconcile(unresolved: List<OwnedRecord>): ReconcileResult {
        val rows = store.readbackAll(scope.scopeKey(), rehash = true)
        val byId = rows.associateBy { it.identity }
        val stillMissing = ArrayList<OwnedRecord>()
        var conflicts = 0
        for (rec in unresolved) {
            val row = byId[rec.identity]
            when {
                row == null -> stillMissing.add(rec)
                row.digest == rec.digest -> {
                    if (!ledger.inU(rec.identity)) ledger.admitFirst(rec)
                    when {
                        rec.identity in ledger.pending -> ledger.transition(rec.identity, ledger.pending, ledger.committed)
                        rec.identity in ledger.unresolved -> ledger.transition(rec.identity, ledger.unresolved, ledger.committed)
                    }
                }
                else -> { conflicts += 1; ledger.markConflict(rec.identity, "RECONCILE_DIGEST_MISMATCH") }
            }
        }
        return ReconcileResult(stillMissing, conflicts)
    }

    data class ReconcileResult(val stillMissing: List<OwnedRecord>, val conflicts: Int)

    /** Fresh independent readback verifying canonical order and byte identity (P0.8). */
    fun independentReadback(): ReadbackResult {
        val rows = store.readbackAll(scope.scopeKey(), rehash = true)
        val mismatched = rows.filter { row ->
            val rec = ledger.firstBytes(row.identity) ?: return@filter false
            rec.digest != row.digest
        }
        val canonicalOrder = rows.map { it.identity } == rows.sortedBy { StoreReadbackSortKey(it.t0, it.identity.stream, it.identity.seq) }.map { it.identity }
        val payloadDigest = Digest.sha256(rows.sortedBy { StoreReadbackSortKey(it.t0, it.identity.stream, it.identity.seq) }
            .joinToString("") { Hex.encode(it.bytes) })
        return ReadbackResult(rows.size, mismatched.map { it.identity }, canonicalOrder, payloadDigest)
    }

    data class ReadbackResult(val count: Int, val mismatches: List<RecordIdentity>, val canonicalOrder: Boolean, val payloadDigest: String)

    /** Canonical terminal receipt; exact bytes are both persisted and returned (P0.4). */
    fun buildReceipt(stateStr: String, snapshotVersion: Long, idsDigest: String, payloadDigest: String, recordCount: Int): TerminalReceiptBytes {
        val json = buildString {
            append("{\"object\":\"NEXUS_SESSION_TERMINAL_RECEIPT\"")
            append(",\"schema\":\"R8R1\"")
            append(",\"scope_key\":\"${scope.scopeKey()}\"")
            append(",\"state\":\"$stateStr\"")
            append(",\"record_count\":$recordCount")
            append(",\"ids_digest\":\"$idsDigest\"")
            append(",\"payload_digest\":\"$payloadDigest\"")
            append(",\"snapshot_version\":$snapshotVersion")
            append(",\"first_valid_stop_ns\":${firstValidStopNs ?: -1L}")
            append(",\"sealed_utc\":\"${utc()}\"}")
        }
        val bytes = json.toByteArray(Charsets.UTF_8)
        return TerminalReceiptBytes(bytes, Digest.sha256(bytes))
    }

    private fun idsDigestOfCommitted(): String =
        Digest.sha256(ledger.committed.sortedBy { id -> SortKey(Legacy50.t0(ledger.firstBytes(id)!!.bytes), id.stream, id.seq) }
            .joinToString("|") { it.toString() + ":" + ledger.firstBytes(it)!!.digest })

    private fun payloadDigestOfCommitted(): String =
        Digest.sha256(ledger.committed.sortedBy { id -> SortKey(Legacy50.t0(ledger.firstBytes(id)!!.bytes), id.stream, id.seq) }
            .joinToString("") { Hex.encode(ledger.firstBytes(it)!!.bytes) })

    /**
     * Seal: all preconditions jointly proven, otherwise refused without any terminal write
     * (P0.3-P0.5). The final transaction binds inventory + header + terminal receipt + fence
     * with a TOCTOU guard; after commit an independent fresh readback is mandatory.
     */
    fun seal(): SealOutcome {
        if (state == SessionState.TERMINAL_SUCCESS) {
            terminalReceipt?.let { return SealOutcome.SEALED_SUCCESS } // idempotent, never rewritten
        }
        if (state == SessionState.TERMINAL_INCOMPLETE) return SealOutcome.TERMINAL_INCOMPLETE
        if (state != SessionState.STOP_BOUND_DRAINING) { lastRefusalReason = "NOT_STOP_BOUND"; return SealOutcome.REFUSED }
        if (firstValidStopNs == null) { lastRefusalReason = "NO_VALID_STOP"; return SealOutcome.REFUSED }
        if (ledger.committed.isEmpty()) { lastRefusalReason = "NO_COMMITTED_RECORDS"; return SealOutcome.REFUSED }
        val expectedStreams = setOf(0, 1)
        if (!flush.complete(expectedStreams)) { lastRefusalReason = "FLUSH_ACKS_INCOMPLETE"; return SealOutcome.REFUSED }
        if (!executor.barrier()) { lastRefusalReason = "DRAIN_BARRIER_NOT_PROVEN"; return SealOutcome.REFUSED }
        if (ledger.pending.isNotEmpty() || ledger.unresolved.isNotEmpty()) { lastRefusalReason = "PENDING_OR_UNRESOLVED_PRESENT"; return SealOutcome.REFUSED }
        if (ledger.stickyConflicts.isNotEmpty()) { lastRefusalReason = "STICKY_CONFLICT"; return SealOutcome.REFUSED }
        if (ledger.stickyOverflow) { lastRefusalReason = "STICKY_OVERFLOW"; return SealOutcome.REFUSED }
        val window = committedEventsInWindow()
        if (!window.first) { lastRefusalReason = "COMMITTED_EVENT_OUT_OF_WINDOW:${window.second.size}"; return SealOutcome.REFUSED }
        val rb = try { independentReadback() } catch (e: Exception) {
            lastRefusalReason = "READBACK_ERROR:${e.message?.take(60)}"; return SealOutcome.NOT_VERIFIED }
        if (rb.count != ledger.committed.size) { lastRefusalReason = "INVENTORY_COUNT_MISMATCH"; return SealOutcome.REFUSED }

        // TOCTOU guard: pre-validated fresh snapshot version, re-verified inside the final transaction.
        val preVersion = store.freshConnection().use { store.snapshotVersionOn(it) }
        val preCheckReceipt = buildReceipt("SEALED_SUCCESS", preVersion, idsDigestOfCommitted(), payloadDigestOfCommitted(), ledger.committed.size)
        fault.at("BEFORE_FINAL_TRANSACTION")
        try {
            store.beginImmediate()
            val inTxVersion = store.snapshotVersion()
            if (inTxVersion != preVersion) {
                store.rollback()
                lastRefusalReason = "TOCTOU_VERSION_MISMATCH"
                return SealOutcome.REFUSED
            }
            // Re-validate inventory inside the exclusive transaction.
            val ps = store.writer.prepareStatement("SELECT COUNT(*) FROM records WHERE scope_key=?")
            ps.setString(1, scope.scopeKey())
            ps.executeQuery().use { it.next(); if (it.getLong(1) != ledger.committed.size.toLong()) { store.rollback(); lastRefusalReason = "TOCTOU_INVENTORY_MISMATCH"; return SealOutcome.REFUSED } }
            val receipt = buildReceipt("SEALED_SUCCESS", inTxVersion, idsDigestOfCommitted(), payloadDigestOfCommitted(), ledger.committed.size)
            if (receipt.bytes.contentEquals(preCheckReceipt.bytes) && preVersion != inTxVersion) {
                // version changed -> receipt would differ; guarded above; defensive only
            }
            store.insertTerminalRow(receipt, utc())
            val outcome = store.commit()
            if (outcome != CommitState.COMMITTED_CONFIRMED) {
                lastRefusalReason = "FINAL_COMMIT_NOT_CONFIRMED:$outcome"
                if (store.txActiveVerified()) store.rollback()
                return SealOutcome.NOT_VERIFIED
            }
        } catch (e: StoreException) {
            if (store.txActiveVerified()) store.rollback()
            lastRefusalReason = "FINAL_TX_FAILED:${e.message}"
            return SealOutcome.NOT_VERIFIED
        }
        fault.at("AFTER_FINAL_COMMIT")
        // Mandatory fresh independent readback of the actual receipt bytes before reporting success.
        val persisted = store.readTerminal()
        if (persisted == null || !persisted.bytes.contentEquals(preCheckReceipt.bytes) || persisted.digest != preCheckReceipt.digest) {
            lastRefusalReason = "POST_COMMIT_RECEIPT_READBACK_FAILED"
            return SealOutcome.NOT_VERIFIED
        }
        state = SessionState.TERMINAL_SUCCESS
        terminalReceipt = persisted
        executor.shutdown()
        return SealOutcome.SEALED_SUCCESS
    }

    /** Authorized terminal-incomplete: separately defined atomic abort contract, never a refused seal. */
    fun markTerminalIncomplete(reason: String) {
        check(state == SessionState.STOP_BOUND_DRAINING || state == SessionState.OPEN)
        lastRefusalReason = reason
        state = SessionState.TERMINAL_INCOMPLETE
    }

    /** Reopen from durable state: identical receipt bytes; mutations blocked on allowed paths. */
    fun reopen(): ReopenResult {
        val persisted = store.readTerminal() ?: return ReopenResult(false, null, "NO_TERMINAL")
        val rb = independentReadback()
        if (rb.mismatches.isNotEmpty()) return ReopenResult(false, null, "READBACK_MISMATCH")
        val receiptText = String(persisted.bytes, Charsets.UTF_8)
        val receiptCount = Regex("\"record_count\":(\\d+)").find(receiptText)?.groupValues?.get(1)?.toIntOrNull()
        if (receiptCount != null && receiptCount != rb.count) return ReopenResult(false, persisted, "INVENTORY_MISMATCH")
        val receiptPayload = Regex("\"payload_digest\":\"([0-9a-f]+)\"").find(receiptText)?.groupValues?.get(1)
        if (receiptPayload != null && receiptPayload != rb.payloadDigest) return ReopenResult(false, persisted, "PAYLOAD_MISMATCH")
        if (persisted.bytes.contentEquals(terminalReceipt?.bytes) || terminalReceipt == null) {
            terminalReceipt = persisted
            state = SessionState.TERMINAL_SUCCESS
            return ReopenResult(true, persisted, "IDENTICAL_RECEIPT")
        }
        return ReopenResult(false, persisted, "RECEIPT_MISMATCH")
    }

    data class ReopenResult(val ok: Boolean, val receipt: TerminalReceiptBytes?, val detail: String)
}

private data class StoreReadbackSortKey(val t0: Long, val stream: Int, val seq: Long) : Comparable<StoreReadbackSortKey> {
    override fun compareTo(other: StoreReadbackSortKey): Int {
        t0.compareTo(other.t0).let { if (it != 0) return it }
        stream.compareTo(other.stream).let { if (it != 0) return it }
        return seq.compareTo(other.seq)
    }
}
