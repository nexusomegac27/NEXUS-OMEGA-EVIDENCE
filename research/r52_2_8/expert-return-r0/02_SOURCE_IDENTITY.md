# SOURCE_IDENTITY — R52_2_8 · Revision r0 (C1_DESCRIPTIVE_ONLY)

**Zeitstempel (UTC, Seal):** 2026-12-17T22:59:40Z
**Order-ZIP SHA-256:** `1d7df93a8601f82e36d1b381bc019ea5f13036d46f6102765ef681389aaee2f6` (Manifest 7/7 OK, CRC PASS)
**Kandidat-Quell-Aggregat SHA-256:** `2626d9b4a610322e5789c5fa2996f68c5839cb5fac76b207927101f01ee9358b`
(Regel: SHA-256 über die Konkatenation der per-Datei SHA-256-Hexstrings aller 12 Kotlin-Quellen in sortierter Pfadfolge)

## Toolchain-Lock

| Komponente | Version / Pin | Nachweis |
|---|---|---|
| JDK | OpenJDK 21 | `java -version` im Sandbox-Host |
| Kotlin | 2.0.21 (gepinnt, `/opt/kotlinc`) | `kotlinc -version` |
| SQLite-JDBC | org.xerial:sqlite-jdbc:3.46.1.3, JAR-SHA-256 `4a4832720a65eaf7f4d6fd7ede52087b994dc5633c076f9e994dc0c8b4b0b4fa` | `sha256sum libs/sqlite-jdbc-3.46.1.3.jar` |
| SQLite-Engine | zur Laufzeit belegt pro Verbindung (`Store.engine`: sqlite_version, journal_mode=delete, synchronous=FULL, busy_timeout, foreign_keys=ON, source-id `org.xerial:sqlite-jdbc:3.46.1.3`) | R8-D01/D09/D10-Läufe |
| Gradle/App-Toolchain | nicht verfügbar (VC29-Originale SOURCE_GAP) | SOURCE_GAP, kein IR2-App-PASS |

## Build-/Ausführungsbefehle (reproduzierbar ab leerer autorisierter Arbeitskopie)

```bash
# Build (zwei Clean Builds liefern byte-identische Klassensets — R8-D01):
kotlinc src -cp libs/sqlite-jdbc-3.46.1.3.jar -d classes

# Vollständige Suite (124 IDs; Ergebnisse: <dir>/HARNESS_RESULTS.json + logs/):
java -cp classes:<kotlin-stdlib.jar>:libs/sqlite-jdbc-3.46.1.3.jar nexus.r8.TestSuiteKt <results-dir>

# Teilsuite:
R8_ONLY=R8-D18,R7-C06 java -cp ... nexus.r8.TestSuiteKt <results-dir>

# T18-Corpus-Replay (AXIOM, unveränderte Originale):
#   Kommando + Adaptervertrag: PipelineT18Docs.corpusReplayUsage() (Ausgabe in results/logs/R8-D28.log)
```

Keine Secrets, keine privaten Rohdaten, keine neuen breiten Produktionsabhängigkeiten. Workspace-Checkpoint nach jedem relevanten Patch (Support.Build.checkpoint/restore, geprüft in R8-D01).

## Quellbestand (Originalpfade, Vorher-/Nachher-Identität)

Der Kandidat ist ein Neuaufbau in `nexus.r8` (Paketpfad `src/nexus/r8/`), da VC29-Originalpfade nicht übermittelt wurden (SOURCE_GAP). Je Datei: Bytes und SHA-256.

| Datei | Bytes | SHA-256 |
|---|---|---|
| `src/nexus/r8/Calib.kt` | 14728 | `4014a50a44fb9db36d342c821c96f6601caee07b16f39bc48190201bbae8865e` |
| `src/nexus/r8/Core.kt` | 5231 | `3880c04ea6ea75bf126da86bf70b3232453a9db3170032bf3c0980148bfe951a` |
| `src/nexus/r8/CrashProbe.kt` | 2376 | `416fe7549a8dd1577e2985465c4520758d1712b2cc378026dec24a2e114a7b3f` |
| `src/nexus/r8/Harness.kt` | 3725 | `98c8e2ab14e99c9b71959e77e7b3e7fb1e957e217229fd866e102387477f2797` |
| `src/nexus/r8/Pipeline.kt` | 5373 | `94ee31ef3ebb8d7a976496afb3c6882a99b6a394c7821b5dadeb7eeb9e807dfb` |
| `src/nexus/r8/Reorder.kt` | 6802 | `b7bde71604d782f4cceaff45f4e9b90fcac33e14a20eed8a1bc51ccb6eae64b0` |
| `src/nexus/r8/Session.kt` | 27646 | `3331d8146432f816cdf193d71b2f60f182614b11d9c0fd9a4af40683235c8636` |
| `src/nexus/r8/Store.kt` | 13751 | `4e45c53dbc78001f18e8a537317d5095020c40e91771857705ee025a9a23f841` |
| `src/nexus/r8/Support.kt` | 4219 | `5f4c964007cfe714bd033848468ba8a4397ebaa9e53a2dc140a73ada0b594d78` |
| `src/nexus/r8/TestSuite.kt` | 601 | `6743f60f5746ebebd5610199b809f1b7a00266ca6916ed48dc305a0621afd6a9` |
| `src/nexus/r8/TestSuiteA.kt` | 28775 | `d7850c0d3988c5e44bcd8f9810836ed6cd4b12d5fc8944fcd7ac1e967457e6f6` |
| `src/nexus/r8/TestSuiteB.kt` | 52954 | `a09258f4b747d60dc9fae537179ab571a948b79139624b8d8603a7c4b2ea617e` |

## Clean-Build-Identität

R8-D01: zwei unabhängige Clean Builds aus demselben Quellstand → byte-identisches Klassenset
(Klassenset-Hash im Ledger-Eintrag `R8-D01`, `results/logs/R8-D01.log`); Workspace-Verlust →
Checkpoint-Restore → identischer Rebuild. App-Toolchain und Originale: SOURCE_GAP.

## Wiederherstellung

Patchbestand = vollständiger Quellstand (dieses ZIP). Wiederanlauf aus Seal über `02_SOURCE_IDENTITY.md`
+ Build-Befehle; kein Dekompilat, keine erfundenen Callpaths.
