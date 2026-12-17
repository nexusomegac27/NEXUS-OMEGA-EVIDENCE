package nexus.r8

import java.io.File

enum class Verdict { PASS, FAIL, NOT_RUN, SOURCE_GAP, MUTANT_KILLED, MUTANT_SURVIVED, REFUSED_AS_EXPECTED }

data class TestResult(
    val id: String, val area: String, val expected: String, val observed: String,
    val verdict: Verdict, val evidenceClass: String, val fixtureSha256: String,
    val command: String, val limitation: String
)

class Harness(private val outDir: File) {
    val results = mutableListOf<TestResult>()
    val filters: Set<String>
    val verbose = System.getenv("R8_VERBOSE") == "1"

    init {
        outDir.mkdirs()
        val only = System.getenv("R8_ONLY") ?: ""
        filters = if (only.isBlank()) emptySet() else only.split(",").map { it.trim() }.toSet()
    }

    fun shouldRun(id: String): Boolean = filters.isEmpty() || id in filters || filters.any { id.startsWith(it) }

    fun run(id: String, area: String, expected: String, evidenceClass: String = "ACTUAL_EXECUTION", fixtureSha256: String = "", block: () -> String) {
        if (!shouldRun(id)) return
        val started = System.nanoTime()
        val res = try {
            val observed = block()
            val v = if (observed.startsWith("PASS")) Verdict.PASS
            else if (observed.startsWith("FAIL")) Verdict.FAIL
            else if (observed.startsWith("MUTANT_KILLED")) Verdict.MUTANT_KILLED
            else if (observed.startsWith("MUTANT_SURVIVED")) Verdict.MUTANT_SURVIVED
            else Verdict.NOT_RUN
            TestResult(id, area, expected, observed, v, evidenceClass, fixtureSha256,
                "kotlinc build + java nexus.r8.HarnessKt R8_ONLY=$id", "")
        } catch (t: Throwable) {
            TestResult(id, area, expected, "FAIL: uncaught ${t::class.simpleName}: ${t.message}", Verdict.FAIL,
                evidenceClass, fixtureSha256, "kotlinc build + java nexus.r8.HarnessKt R8_ONLY=$id",
                "stack=${t.stackTrace.take(6).joinToString(" <- ") { it.toString() }}")
        }
        results.add(res)
        val ms = (System.nanoTime() - started) / 1_000_000
        if (verbose) println("[${res.verdict}] $id (${ms}ms): ${res.observed.take(220)}")
        File(outDir, "logs").mkdirs()
        File(outDir, "logs/$id.log").writeText("id=$id\nexpected=$expected\nobserved=${res.observed}\nverdict=${res.verdict}\n")
    }

    fun notRun(id: String, area: String, expected: String, reason: String) {
        if (!shouldRun(id)) return
        results.add(TestResult(id, area, expected, "NOT_RUN: $reason", Verdict.NOT_RUN, "SOURCE_GAP", "", "", reason))
    }

    fun writeJson(path: File) {
        val sb = StringBuilder()
        sb.append("{\n  \"harness\": \"nexus-r8-harness-r0\",\n  \"results\": [\n")
        results.forEachIndexed { i, r ->
            sb.append("    {\"id\":\"${j(r.id)}\",\"area\":\"${j(r.area)}\",\"expected\":\"${j(r.expected)}\",")
            sb.append("\"observed\":\"${j(r.observed)}\",\"verdict\":\"${r.verdict}\",")
            sb.append("\"evidence_class\":\"${j(r.evidenceClass)}\",\"fixture_sha256\":\"${r.fixtureSha256}\",")
            sb.append("\"command\":\"${j(r.command)}\",\"limitation\":\"${j(r.limitation)}\"}")
            if (i != results.size - 1) sb.append(",")
            sb.append("\n")
        }
        sb.append("  ]\n}\n")
        path.writeText(sb.toString())
    }

    companion object {
        fun j(s: String): String = s.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n").replace("\r", "")
        fun tmpDir(name: String): File {
            val base = File(System.getProperty("java.io.tmpdir") ?: "/tmp")
            val d = File(base, "nexus-r8-run/$name-${System.nanoTime()}")
            d.mkdirs()
            return d
        }
    }
}
