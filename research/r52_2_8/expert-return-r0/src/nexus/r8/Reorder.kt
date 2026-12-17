package nexus.r8

import java.util.TreeSet

/**
 * Identity ledger: U = C disjoint-union R disjoint-union P disjoint-union X over concrete
 * immutable identities with owned bytes. Invalid/foreign attempts are audited separately and
 * never enter U. Sticky conflicts are not clearable by retries.
 *
 * P0.7 contract. debugInject is a TEST-ONLY hook used by R8-D05 to prove the validator is
 * set-based (not count-based); it is never called by production paths.
 */
class IdentityLedger {
    /** U: first admissible identities with their owned first bytes. */
    private val first = LinkedHashMap<RecordIdentity, OwnedRecord>()
    val committed = LinkedHashSet<RecordIdentity>()    // C
    val rejected = LinkedHashSet<RecordIdentity>()     // R
    val pending = LinkedHashSet<RecordIdentity>()      // P
    val unresolved = LinkedHashSet<RecordIdentity>()   // X
    val attempts = LinkedHashMap<RecordIdentity, Int>()
    /** sticky conflicts: identity -> reason; survives retries, STOP and terminal state */
    val stickyConflicts = LinkedHashMap<RecordIdentity, String>()
    /** invalid/foreign syntax-scope attempts (separate audit domain, not in U) */
    val invalidAudit = LinkedHashMap<String, String>()
    val stickyOverflow: Boolean get() = _stickyOverflow
    private var _stickyOverflow = false

    fun markOverflow() { _stickyOverflow = true }

    fun firstBytes(id: RecordIdentity): OwnedRecord? = first[id]
    fun inU(id: RecordIdentity): Boolean = first.containsKey(id)
    fun uSize(): Int = first.size
    fun uIds(): Set<RecordIdentity> = first.keys

    fun auditInvalid(key: String, reason: String) { invalidAudit[key] = reason }

    /** First admission of a valid identity. Returns false if identity already in U. */
    fun admitFirst(rec: OwnedRecord): Boolean {
        if (first.containsKey(rec.identity)) return false
        first[rec.identity] = rec
        attempts[rec.identity] = 1
        pending.add(rec.identity)
        return true
    }

    /** Retry of an already known identity: counts separately, never re-enters P as new first. */
    fun countRetry(id: RecordIdentity) {
        attempts[id] = (attempts[id] ?: 0) + 1
    }

    fun markConflict(id: RecordIdentity, reason: String) {
        stickyConflicts[id] = reason
        countRetry(id)
    }

    fun transition(id: RecordIdentity, from: MutableSet<RecordIdentity>, to: MutableSet<RecordIdentity>): Boolean {
        if (!from.remove(id)) return false
        return to.add(id)
    }

    /** Pairwise-disjoint set-based invariant over concrete immutable identities. */
    fun validateDisjoint(): List<String> {
        val errs = ArrayList<String>()
        val classes = linkedMapOf("C" to committed, "R" to rejected, "P" to pending, "X" to unresolved)
        val seen = HashMap<RecordIdentity, String>()
        for ((name, cls) in classes) {
            for (id in cls) {
                val prev = seen.put(id, name)
                if (prev != null && prev != name) errs.add("OVERLAP: $id in $prev and $name")
            }
        }
        val all = seen.keys
        for (id in all) if (!first.containsKey(id)) errs.add("NOT_IN_U: $id")
        for (id in first.keys) if (id !in all) errs.add("U_MEMBER_WITHOUT_CLASS: $id")
        return errs
    }

    /** TEST-ONLY: inject an overlap with balanced counts (R8-D05). */
    internal fun debugInjectOverlap(id: RecordIdentity) {
        pending.add(id); rejected.add(id)
    }

    /** TEST-ONLY: balanced overlap — idKeep lands in P and R, idDrop leaves R; totals still match U. */
    internal fun debugInjectBalancedOverlap(idKeep: RecordIdentity, idDrop: RecordIdentity) {
        rejected.remove(idDrop)
        pending.add(idKeep)
        rejected.add(idKeep)
    }

    /** TEST-ONLY: count-only replacement used by mutant M6. */
    internal fun countOnlyValidate(): List<String> {
        val total = committed.size + rejected.size + pending.size + unresolved.size
        return if (total == first.size) emptyList() else listOf("COUNT_MISMATCH")
    }
}

enum class ReorderAdmit { ADMITTED_RESERVED, LATE_REJECTED, DUPLICATE_RETRY, OVERFLOW_REJECTED }

/**
 * Bounded per-event reorder core. Highwater H is updated per event in arrival order,
 * release is inclusive T0 <= H - W. Late is decided against the complete reserved/emitted
 * frontier K. Reservation is not a commit. No backward release on unclear store state.
 */
class ReorderCore(private val windowNs: Long, private val capacity: Int) {
    private val reserved = TreeSet<SortKey>()
    private val releasedKeys = ArrayList<SortKey>()
    private var highwater: Long = Long.MIN_VALUE

    fun size(): Int = reserved.size
    fun reservedKeys(): List<SortKey> = reserved.toList()
    fun releasedKeys(): List<SortKey> = releasedKeys.toList()

    private fun frontier(): SortKey? {
        val r = if (reserved.isEmpty()) null else reserved.first()
        val e = releasedKeys.minOrNull()
        return when {
            r == null && e == null -> null
            r == null -> e
            e == null -> r
            else -> minOf(r, e)
        }
    }

    /**
     * Per-event admission decision (arrival order is owned by the caller). Late iff the key is
     * below the released frontier, or more than W behind the reserved frontier. Within the
     * bounded window, gap-filling arrivals stay admissible (permutation invariance at large W).
     */
    fun decide(key: SortKey): ReorderAdmit {
        val minReleased = releasedKeys.minOrNull()
        if (minReleased != null && key < minReleased) return ReorderAdmit.LATE_REJECTED
        val minReserved = reserved.firstOrNull()
        if (minReserved != null && key.t0 < minReserved.t0 && (minReserved.t0 - key.t0) > windowNs)
            return ReorderAdmit.LATE_REJECTED
        if (reserved.contains(key)) return ReorderAdmit.DUPLICATE_RETRY
        if (reserved.size >= capacity) return ReorderAdmit.OVERFLOW_REJECTED
        reserved.add(key)
        highwater = maxOf(highwater, key.t0)
        return ReorderAdmit.ADMITTED_RESERVED
    }

    /** Per-event release: inclusive T0 <= H - W, emitted in canonical K order. */
    fun releaseOnEvent(key: SortKey): List<SortKey> {
        highwater = maxOf(highwater, key.t0)
        return releaseUpTo(highwater - windowNs)
    }

    /** Bounded drain release of everything still reserved. */
    fun drain(): List<SortKey> {
        val out = releaseUpTo(Long.MAX_VALUE)
        return out
    }

    private fun releaseUpTo(limit: Long): List<SortKey> {
        val out = ArrayList<SortKey>()
        while (true) {
            val k = reserved.firstOrNull() ?: break
            if (k.t0 > limit) break
            reserved.remove(k)
            releasedKeys.add(k)
            out.add(k)
        }
        return out
    }
}
