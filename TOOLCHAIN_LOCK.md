# TOOLCHAIN LOCK — R52_2_8 GLM Version B

| Component | Version | Source / verification |
|---|---|---|
| Kotlin compiler | kotlinc-jvm 2.0.21 | JetBrains/kotlin GitHub release v2.0.21 (downloaded this turn); compile logs in build/ |
| JVM runtime | OpenJDK 21.0.13.1 (Debian) | `java -version` recorded in build_identity.json |
| SQLite JDBC | org.xerial:sqlite-jdbc 3.46.1.3 | Maven Central (repo1.maven.org); sha256 4a4832720a65eaf7f4d6fd7ede52087b994dc5633c076f9e994dc0c8b4b0b4fa |
| SQLite engine (candidate) | 3.46.1 | `sqlite_version()` / `sqlite_source_id()` recorded in each batch receipt |
| Python (oracle only) | 3.12.16, numpy 2.1.3, libsqlite3 3.54.1 | sandbox preinstalled; oracle cross-check only, NOT part of the tested candidate |
| jar packaging | deterministic zipfile (oracle/pack_jar.py) | fixed timestamps 2026-12-17T00:00:00Z; no JDK jar tool present in JRE-only image |

## Reproduction from an empty authorized working copy

```bash
# 1. build (two clean builds + restore check + D01 evidence)
./build.sh
# 2. pre-registered fixture expectations (already bound into T18.kt/CalibRegistry.kt;
#    regeneration is deterministic but changes nothing)
python3 oracle/make_fixtures.py && python3 oracle/make_calib_fixtures.py
python3 oracle/make_calib_registry.py && python3 oracle/bind_registry.py
# 3. official probe run (55 PASS / 0 FAIL / 1 NOT_RUN expected)
java -Dfixtures.dir=fixtures \
  -cp build/out1:<kotlin-stdlib.jar>:<sqlite-jdbc-3.46.1.3.jar> \
  com.nexusomega.r8.probes.ProbesMain all
# 4. mutants (10/10 killed expected)
./run_mutants.sh
# 5. engine cross-check (host libsqlite3)
python3 oracle/sqlite_engine_probe.py
```

No secrets, no credentials, no network access required at runtime (fully offline).
