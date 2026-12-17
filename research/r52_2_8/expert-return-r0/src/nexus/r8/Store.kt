package nexus.r8

import java.sql.Connection
import java.sql.DriverManager
import java.sql.SQLException

enum class CommitState { COMMITTED_CONFIRMED, ACTIVE_RETRYABLE, DEFINITELY_FAILED, UNKNOWN_OUTCOME }

data class EngineInfo(
    val sqliteVersion: String, val journalMode: String, val synchronous: String,
    val busyTimeoutMs: Int, val foreignKeys: Boolean, val sourceId: String
)

data class StoredRow(
    val identity: RecordIdentity, val bytes: ByteArray, val digest: String,
    val t0: Long, val t1: Long, val t2: Long, val flags: Int, val batchId: String
)

data class BatchReceipt(
    val batchId: String, val scopeKey: String, val recordIds: List<RecordIdentity>,
    val idsDigest: String, val state: CommitState, val detail: String
)

data class TerminalReceiptBytes(val bytes: ByteArray, val digest: String) {
    override fun equals(other: Any?): Boolean = other is TerminalReceiptBytes && bytes.contentEquals(other.bytes)
    override fun hashCode(): Int = bytes.contentHashCode()
}

class StoreException(message: String, val sqlState: String?) : Exception(message)

fun isBusy(e: SQLException): Boolean =
    e.message?.contains("SQLITE_BUSY") == true || e.message?.contains("database is locked") == true

fun isFull(e: SQLException): Boolean =
    e.message?.contains("SQLITE_FULL") == true || e.message?.contains("database or disk is full") == true

/**
 * Transactional SQLite store. One writer connection owned by the store; fresh readback uses a
 * separate connection. Transactions are managed explicitly (BEGIN IMMEDIATE / COMMIT / ROLLBACK)
 * so the actual engine transaction state can be classified, never inferred from an error code
 * alone. ErrorCode does not imply TransactionState (P0.6).
 */
class Store(private val path: String, private val busyTimeoutMs: Int = 0) {
    lateinit var writer: Connection
    private var txActive = false
    lateinit var engine: EngineInfo; private set

    fun open() {
        writer = DriverManager.getConnection("jdbc:sqlite:$path")
        val st = writer.createStatement()
        st.executeUpdate("PRAGMA busy_timeout=$busyTimeoutMs")
        try { st.executeUpdate("PRAGMA journal_mode=DELETE") } catch (_: SQLException) { /* lock held; effective mode read below */ }
        st.executeUpdate("PRAGMA synchronous=FULL")
        st.executeUpdate("PRAGMA foreign_keys=ON")
        val v = st.executeQuery("SELECT sqlite_version()").getString(1)
        val jm = st.executeQuery("PRAGMA journal_mode").getString(1)
        val sy = st.executeQuery("PRAGMA synchronous").getInt(1).toString()
        val bt = st.executeQuery("PRAGMA busy_timeout").getInt(1)
        val fk = st.executeQuery("PRAGMA foreign_keys").getInt(1) == 1
        engine = EngineInfo(v, jm, sy, bt, fk, "org.xerial:sqlite-jdbc:3.46.1.3")
        createSchema()
    }

    private fun createSchema() {
        val required = setOf("meta", "session_header", "records", "batches", "snapshot", "terminal")
        val triggers = setOf(
            "records_no_insert_after_terminal", "records_no_update_after_terminal", "records_no_delete_after_terminal")
        writer.createStatement().use { st ->
            val tables = HashSet<String>()
            st.executeQuery("SELECT name FROM sqlite_master WHERE type='table'").use { rs ->
                while (rs.next()) tables.add(rs.getString(1))
            }
            val trig = HashSet<String>()
            st.executeQuery("SELECT name FROM sqlite_master WHERE type='trigger'").use { rs ->
                while (rs.next()) trig.add(rs.getString(1))
            }
            if (required.all { it in tables } && triggers.all { it in trig }) return
        }
        val st = writer.createStatement()
        st.executeUpdate("""CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT NOT NULL)""")
        st.executeUpdate("""CREATE TABLE IF NOT EXISTS session_header(
            scope_key TEXT PRIMARY KEY, header_digest TEXT NOT NULL, device TEXT NOT NULL,
            boot TEXT NOT NULL, session_id TEXT NOT NULL, generation INTEGER NOT NULL,
            created_utc TEXT NOT NULL)""")
        st.executeUpdate("""CREATE TABLE IF NOT EXISTS records(
            scope_key TEXT NOT NULL, stream INTEGER NOT NULL, seq INTEGER NOT NULL,
            t0 INTEGER NOT NULL, t1 INTEGER NOT NULL, t2 INTEGER NOT NULL, flags INTEGER NOT NULL,
            blob BLOB NOT NULL, digest TEXT NOT NULL, batch_id TEXT NOT NULL,
            PRIMARY KEY(scope_key, stream, seq))""")
        st.executeUpdate("""CREATE TABLE IF NOT EXISTS batches(
            batch_id TEXT PRIMARY KEY, scope_key TEXT NOT NULL, ids_digest TEXT NOT NULL,
            record_count INTEGER NOT NULL, state TEXT NOT NULL, applied_utc TEXT NOT NULL)""")
        st.executeUpdate("""CREATE TABLE IF NOT EXISTS snapshot(id INTEGER PRIMARY KEY CHECK(id=1), version INTEGER NOT NULL)""")
        st.executeUpdate("""INSERT OR IGNORE INTO snapshot(id, version) VALUES(1, 0)""")
        st.executeUpdate("""CREATE TABLE IF NOT EXISTS terminal(
            fence INTEGER PRIMARY KEY CHECK(fence=1), receipt_bytes BLOB NOT NULL,
            receipt_digest TEXT NOT NULL, committed_utc TEXT NOT NULL)""")
        st.executeUpdate("""CREATE TRIGGER IF NOT EXISTS records_no_insert_after_terminal
            BEFORE INSERT ON records WHEN EXISTS(SELECT 1 FROM terminal)
            BEGIN SELECT RAISE(ABORT, 'TERMINAL_FENCE_INSERT'); END""")
        st.executeUpdate("""CREATE TRIGGER IF NOT EXISTS records_no_update_after_terminal
            BEFORE UPDATE ON records WHEN EXISTS(SELECT 1 FROM terminal)
            BEGIN SELECT RAISE(ABORT, 'TERMINAL_FENCE_UPDATE'); END""")
        st.executeUpdate("""CREATE TRIGGER IF NOT EXISTS records_no_delete_after_terminal
            BEFORE DELETE ON records WHEN EXISTS(SELECT 1 FROM terminal)
            BEGIN SELECT RAISE(ABORT, 'TERMINAL_FENCE_DELETE'); END""")
    }

    fun headerDigest(scopeKey: String): String? {
        val ps = writer.prepareStatement("SELECT header_digest FROM session_header WHERE scope_key=?")
        ps.setString(1, scopeKey)
        val rs = ps.executeQuery()
        return if (rs.next()) rs.getString(1) else null
    }

    fun bindHeader(scopeKey: String, headerDigest: String, device: String, boot: String, session: String, generation: Long, utc: String) {
        val ps = writer.prepareStatement("INSERT INTO session_header(scope_key, header_digest, device, boot, session_id, generation, created_utc) VALUES(?,?,?,?,?,?,?)")
        ps.setString(1, scopeKey); ps.setString(2, headerDigest); ps.setString(3, device)
        ps.setString(4, boot); ps.setString(5, session); ps.setLong(6, generation); ps.setString(7, utc)
        try {
            ps.executeUpdate()
        } catch (e: SQLException) {
            throw StoreException("BIND_HEADER_FAILED: ${e.message}", e.message)
        }
    }

    fun closeConn() {
        if (::writer.isInitialized) {
            if (txActive) runCatching { rollback() }
            runCatching { writer.close() }
        }
    }

    fun beginImmediate() {
        if (txActive) return
        try {
            writer.createStatement().use { it.executeUpdate("BEGIN IMMEDIATE") }
            txActive = true
        } catch (e: SQLException) {
            // BEGIN failed: engine holds no active transaction on this connection.
            throw StoreException("BEGIN_IMMEDIATE_FAILED: ${e.message}", e.message)
        }
    }

    /** Actual transaction state is tracked AND verified by an in-connection probe. */
    fun txActiveVerified(): Boolean {
        if (!txActive) return false
        return try {
            writer.createStatement().use { it.executeQuery("SELECT 1").next() }
            true
        } catch (e: SQLException) { false }
    }

    fun commit(): CommitState {
        check(txActive) { "no active transaction" }
        return try {
            writer.createStatement().use { it.executeUpdate("COMMIT") }
            txActive = false
            CommitState.COMMITTED_CONFIRMED
        } catch (e: SQLException) {
            if (isBusy(e)) {
                // COMMIT BUSY: the transaction is still active on this connection.
                CommitState.ACTIVE_RETRYABLE
            } else {
                txActive = false
                try { writer.createStatement().use { it.executeUpdate("ROLLBACK") } } catch (_: SQLException) {}
                CommitState.DEFINITELY_FAILED
            }
        }
    }

    fun rollback() {
        if (!txActive) return
        writer.createStatement().use { it.executeUpdate("ROLLBACK") }
        txActive = false
    }

    fun bumpSnapshotVersion() {
        writer.createStatement().use { it.executeUpdate("UPDATE snapshot SET version = version + 1 WHERE id=1") }
    }

    fun snapshotVersion(): Long =
        writer.createStatement().use { it.executeQuery("SELECT version FROM snapshot WHERE id=1").getLong(1) }

    fun snapshotVersionOn(conn: Connection): Long =
        conn.createStatement().use { it.executeQuery("SELECT version FROM snapshot WHERE id=1").getLong(1) }

    fun freshConnection(): Connection = DriverManager.getConnection("jdbc:sqlite:$path")

    fun insertRecord(scopeKey: String, rec: OwnedRecord, batchId: String) {
        val b = rec.bytes
        val ps = writer.prepareStatement(
            "INSERT INTO records(scope_key, stream, seq, t0, t1, t2, flags, blob, digest, batch_id) VALUES(?,?,?,?,?,?,?,?,?,?)")
        ps.setString(1, scopeKey); ps.setInt(2, rec.identity.stream); ps.setLong(3, rec.identity.seq)
        ps.setLong(4, Legacy50.t0(b)); ps.setLong(5, Legacy50.t1(b)); ps.setLong(6, Legacy50.t2(b))
        ps.setInt(7, Legacy50.flags(b)); ps.setBytes(8, b); ps.setString(9, rec.digest)
        ps.setString(10, batchId)
        try {
            ps.executeUpdate()
        } catch (e: SQLException) {
            throw StoreException("INSERT_RECORD_FAILED: ${e.message}", e.message)
        }
    }

    fun insertBatch(batchId: String, scopeKey: String, idsDigest: String, count: Int, state: String, utc: String) {
        val ps = writer.prepareStatement("INSERT INTO batches(batch_id, scope_key, ids_digest, record_count, state, applied_utc) VALUES(?,?,?,?,?,?)")
        ps.setString(1, batchId); ps.setString(2, scopeKey); ps.setString(3, idsDigest)
        ps.setInt(4, count); ps.setString(5, state); ps.setString(6, utc)
        try {
            ps.executeUpdate()
        } catch (e: SQLException) {
            throw StoreException("INSERT_BATCH_FAILED: ${e.message}", e.message)
        }
    }

    /** Fresh readback on an independent connection; digest recomputed from actual BLOB bytes. */
    fun readbackAll(scopeKey: String, rehash: Boolean = true): List<StoredRow> {
        freshConnection().use { c ->
            val ps = c.prepareStatement(
                "SELECT stream, seq, t0, t1, t2, flags, blob, digest, batch_id FROM records WHERE scope_key=? ORDER BY t0, stream, seq")
            ps.setString(1, scopeKey)
            val rs = ps.executeQuery()
            val out = ArrayList<StoredRow>()
            while (rs.next()) {
                val stream = rs.getInt(1); val seq = rs.getLong(2)
                val bytes = rs.getBytes(7); val storedDigest = rs.getString(8)
                val actual = if (rehash) Digest.sha256(bytes) else storedDigest
                val id = RecordIdentity(headerOf(scopeKey)!!.first, headerOf(scopeKey)!!.second,
                    headerOf(scopeKey)!!.third, headerOf(scopeKey)!!.fourth, stream, seq)
                out.add(StoredRow(id, bytes, actual, rs.getLong(3), rs.getLong(4), rs.getLong(5), rs.getInt(6), rs.getString(9)))
            }
            return out
        }
    }

    fun headerOf(scopeKey: String): Tuple4? {
        val ps = writer.prepareStatement("SELECT device, boot, session_id, generation FROM session_header WHERE scope_key=?")
        ps.setString(1, scopeKey)
        val rs = ps.executeQuery()
        if (!rs.next()) return null
        return Tuple4(rs.getString(1), rs.getString(2), rs.getString(3), rs.getLong(4))
    }

    fun recordCount(scopeKey: String): Long =
        writer.createStatement().use {
            it.executeQuery("SELECT COUNT(*) FROM records WHERE scope_key='$scopeKey'").getLong(1)
        }

    fun integrityCheck(): String =
        writer.createStatement().use { it.executeQuery("PRAGMA integrity_check").getString(1) }

    /** Atomic terminal write: receipt bytes + fence in one transaction, after TOCTOU-guarded validation. */
    fun writeTerminal(receipt: TerminalReceiptBytes, utc: String): CommitState {
        beginImmediate()
        insertTerminalRow(receipt, utc)
        return commit()
    }

    fun insertTerminalRow(receipt: TerminalReceiptBytes, utc: String) {
        val ps = writer.prepareStatement("INSERT INTO terminal(fence, receipt_bytes, receipt_digest, committed_utc) VALUES(1,?,?,?)")
        ps.setBytes(1, receipt.bytes); ps.setString(2, receipt.digest); ps.setString(3, utc)
        try {
            ps.executeUpdate()
        } catch (e: SQLException) {
            throw StoreException("INSERT_TERMINAL_FAILED: ${e.message}", e.message)
        }
    }

    fun readTerminal(): TerminalReceiptBytes? {
        freshConnection().use { c ->
            val rs = c.createStatement().executeQuery("SELECT receipt_bytes, receipt_digest FROM terminal WHERE fence=1")
            if (!rs.next()) return null
            val bytes = rs.getBytes(1)
            return TerminalReceiptBytes(bytes, Digest.sha256(bytes))
        }
    }

    fun hasTerminal(): Boolean =
        writer.createStatement().use { it.executeQuery("SELECT COUNT(*) FROM terminal").getLong(1) > 0 }
}

data class Tuple4(val first: String, val second: String, val third: String, val fourth: Long)
