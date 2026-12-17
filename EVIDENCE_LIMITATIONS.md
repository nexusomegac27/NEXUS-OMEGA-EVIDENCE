# EVIDENCE LIMITATIONS — R52_2_8 GLM Version B (R0)

1. **Host layer only.** All executions ran on the JVM (OpenJDK 21) with SQLite via JDBC.
   No Android device, no Android runtime, no real SensorManager, no power-loss. SIGKILL
   is a process-death test, not a power-failure test (filesystem caches may persist).
2. **T18 NOT_RUN_BY_EXPERT.** The historical raw corpus (24,928 records) remains at AXIOM
   custody; the expert had no authorized private access and did not request distribution.
   The corpus adapter (`T18Adapter`) plus the exact replay command (`ReplayMain`) are
   provided so AXIOM can run the unchanged bytes through the identical chain. The synthetic
   corpora match the historical record COUNTS and byte widths by design, but are NOT the
   historical bytes; equality to the published R7 canonical payload hashes is explicitly
   NOT claimed.
3. **VC29 app sources not bound.** The original application source tree was not supplied
   (source capsule is at operator custody). The candidate is a complete, compilable
   Kotlin host-contract layer with typed SOURCE_GAP adapters (NXF1, fusion callpath,
   Android lifecycle). No IR2-PASS on app level is claimed; IR2 is self-assessed PARTIAL.
4. **F0 locators absent.** Original criterion references are null; no thresholds were
   invented; the twelve system gates remain OPEN (F0_CROSSWALK.md).
5. **Simulated faults.** ENOSPC and the commit-fault trigger are injected at the fault
   seam; the SQLITE_BUSY rollback-block against a real reader lock is a genuine engine
   condition. Rollback-failure classification is therefore partly simulated, partly real.
6. **Calibration digital only.** Solver qualification against a pre-registered SVD oracle;
   no physical holdout, no pose geometry, no adoption. sigma=1e-200 is an adversarial
   numeric test, not a physical uncertainty.
7. **Concurrency evidence bounded.** Deterministic latches + 12–20 stress iterations;
   no Lincheck run (optional per order); linearizability argued via sequential spec +
   history recording, not formally proven.
8. **Known internal deviations during the turn.** Two development-time bugs were found
   and fixed during probe iterations (double-hash in readback digest; CrashChild seal
   outside the corpus time domain). Both are documented in CHANGELOG.md with before/after
   hashes; the final revision was re-run in full (55 PASS / 0 FAIL / 1 NOT_RUN).
9. **No new access grants.** No credentials, no private data, no operator custody paths
   were accessed or created. The GitHub connector was used to READ the order (public
   pinned commit) and to publish this return on an expert return branch (no merge).
10. **Model identity.** Executed by GLM (Z.ai) in a sandbox container; the model's own
    limitation: knowledge of exact upstream behavior of sqlite-jdbc 3.46.1.3 was derived
    empirically this turn, not from prior training claims.
