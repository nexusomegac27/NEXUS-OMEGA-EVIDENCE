package nexus.r8

import java.io.File
import java.sql.DriverManager

/** Build identity, migration/rollback and permutation helpers. */
object Build {
    data class BuildResult(val ok: Boolean, val classHash: String, val log: String)

    fun compile(srcDir: File, outDir: File, cp: String = "/workspace/nexus-r8/libs/sqlite-jdbc-3.46.1.3.jar"): BuildResult {
        outDir.mkdirs()
        val kotlinc = listOf("/opt/kotlinc/bin/kotlinc", srcDir.absolutePath, "-cp", cp, "-d", outDir.absolutePath)
        val p = ProcessBuilder(kotlinc).redirectErrorStream(true).start()
        val log = p.inputStream.bufferedReader().readText()
        val exit = p.waitFor()
        if (exit != 0) return BuildResult(false, "", log)
        val classes = outDir.walkTopDown().filter { it.isFile && it.extension == "class" }
            .map { it.relativeTo(outDir).path to Digest.sha256(it.readBytes()) }
            .sortedBy { it.first }.toList()
        return BuildResult(true, Digest.sha256(classes.joinToString("|") { "${it.first}:${it.second}" }), log.take(2000))
    }

    fun checkpoint(src: File, out: File): File {
        out.mkdirs()
        val cp = File(out, "src")
        src.copyRecursively(cp, overwrite = true)
        return cp
    }

    fun restoreCheckpoint(checkpoint: File, out: File): File {
        out.mkdirs()
        val cp = File(out, "src")
        checkpoint.copyRecursively(cp, overwrite = true)
        return cp
    }
}

/** Migration V1 (legacy, no batches/snapshot tables) -> V2 with inventory comparison and rollback. */
object Migration {
    data class MigResult(val ok: Boolean, val detail: String)

    fun createV1(path: File, recordBytes: ByteArray): File {
        path.parentFile?.mkdirs()
        path.delete()
        val c = DriverManager.getConnection("jdbc:sqlite:${path.absolutePath}")
        c.createStatement().use {
            it.executeUpdate("CREATE TABLE records(seq INTEGER PRIMARY KEY, blob BLOB NOT NULL)")
            it.executeUpdate("PRAGMA journal_mode=DELETE")
            val ps = c.prepareStatement("INSERT INTO records(seq, blob) VALUES(1, ?)")
            ps.setBytes(1, recordBytes)
            ps.executeUpdate()
        }
        c.close()
        return path
    }

    fun migrateV1toV2(dbFile: File): MigResult {
        val backup = File(dbFile.parentFile, dbFile.name + ".backup")
        dbFile.copyTo(backup, overwrite = true)
        val c = DriverManager.getConnection("jdbc:sqlite:${dbFile.absolutePath}")
        c.createStatement().use {
            it.executeUpdate("CREATE TABLE IF NOT EXISTS batches(batch_id TEXT PRIMARY KEY, scope_key TEXT NOT NULL, ids_digest TEXT NOT NULL, record_count INTEGER NOT NULL, state TEXT NOT NULL, applied_utc TEXT NOT NULL)")
            it.executeUpdate("CREATE TABLE IF NOT EXISTS snapshot(id INTEGER PRIMARY KEY CHECK(id=1), version INTEGER NOT NULL)")
            it.executeUpdate("INSERT OR IGNORE INTO snapshot(id, version) VALUES(1, 0)")
        }
        c.close()
        return MigResult(true, "migrated with backup ${backup.name}")
    }

    fun rollbackToBackup(dbFile: File, backup: File): MigResult {
        if (!backup.exists()) return MigResult(false, "backup missing")
        backup.copyTo(dbFile, overwrite = true)
        return MigResult(true, "restored ${backup.name}")
    }

    fun readInventory(dbFile: File): List<String> {
        val c = DriverManager.getConnection("jdbc:sqlite:${dbFile.absolutePath}")
        val out = ArrayList<String>()
        val rs = c.createStatement().executeQuery("SELECT seq, blob FROM records ORDER BY seq")
        while (rs.next()) out.add("${rs.getLong(1)}:${Digest.sha256(rs.getBytes(2))}")
        c.close()
        return out
    }
}

/** Canonical STOP->drain sequence: advance clock past the event window, bind stop, count exact flush ACKs, drain. */
fun stopAndDrain(s: IntegratedSession) {
    s.clock.advance(1_000_000)
    s.requestFlush(setOf(0, 1))
    s.bindStop("T")
    s.onFlushAck(0)
    s.onFlushAck(1)
    s.drain()
}

fun <T> permute(items: List<T>): List<List<T>> =
    if (items.size <= 1) listOf(items)
    else items.flatMapIndexed { i, x -> permute(items.filterIndexed { j, _ -> j != i }).map { listOf(x) + it } }
