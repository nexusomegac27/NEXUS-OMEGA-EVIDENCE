package nexus.r8

import java.io.File

fun main(args: Array<String>) {
    val outDir = File(if (args.isNotEmpty()) args[0] else "results")
    val h = Harness(outDir)
    TestSuiteA.runPartA(h)
    TestSuiteB.runPartB(h)
    h.writeJson(File(outDir, "HARNESS_RESULTS.json"))
    val pass = h.results.count { it.verdict == Verdict.PASS }
    val fail = h.results.count { it.verdict == Verdict.FAIL }
    val notRun = h.results.count { it.verdict == Verdict.NOT_RUN }
    println("SUMMARY pass=$pass fail=$fail not_run=$notRun total=${h.results.size}")
    if (fail > 0) kotlin.system.exitProcess(2)
}
