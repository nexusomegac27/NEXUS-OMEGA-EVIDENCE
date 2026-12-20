# NEXUS Ω — R16 SOURCE REGISTER

Alle gebundenen Quellen mit Commit-, Blob- bzw. Datei-Hashes. Zeitanker: 2026-12-20T11:42:32Z.
Zugriffspfad: GitHub-Connector, main @ b425125a95991e7bfbe7c2b9fdf840f4e8987098.

## Primärquellen (byte-verifiziert)

| # | Quelle | Identität | Custody | Nutzung |
|---|--------|-----------|---------|---------|
| S01 | Auftragsdatei R52_2_~1.TXT | 15.265 B; SHA-256 a29dfd768749051ee2aaafd7d4dcad29edb3c852220bb125546cc18eb31a5785 (zweifach unabhängig gehasht) | INTAKT (Upload) | Auftragsrahmen, Hartkonstanten, §7-Returnstruktur |
| S02 | Workflow `.github/workflows/nexus-agent-contract-run.yml` @ main b425125 | Git-Blob SHA-1 cd595da28370a1b2709824fcdb048442d86a1f28 (independenter Re-Hash über `blob <len>\0` + Inhalt bestätigt; byte-identisch am PR-537-Head 98fcca3b6317e321e8e56d95a2faf8a23504cc3b) | INTAKT | Defekthaltige Zeilen 45–47, Reparaturbasis, 07_PATCH/08_TESTS |
| S03 | GitHub-Actions-Lauf 50611001588 (Push b425125 auf main, 2026-12-20T10:03 UTC) | startup_failure, 0 jobs; Annotation "Invalid workflow file … (Line: 45, Col: 25): Unrecognized named-value: 'runner'" (Zeilen 45–47, `runner.temp`) | Beobachtet (Run-Seite/Annotation) | AI-1 Grundursache |
| S04 | Engine `scripts/nexus_agent_contract.py` @ main | 26.145 B; enthält `classify_provider_error` (TRANSIENT_HTTP ∩ {429,500,502,503,504} bzw. "UNAVAILABLE"/"NO CAPACITY" → RETRY_TRANSIENT_PROVIDER_CAPACITY; AccessDenied/"PERMISSION DENIED" → BLOCKED_EXECUTION_ENVIRONMENT; sonst BLOCKED_PROVIDER_NONTRANSIENT) und `environment_preflight` (prüft ENV_PATH_MISSING/NOT_RUNNER_TEMP/NOT_WRITABLE für GRADLE_USER_HOME/GH_CONFIG_DIR/XDG_CONFIG_HOME) | INTAKT (gelesen) | Taxonomie-Bindung (04_FINDINGS R16-F05), 08_TESTS |
| S05 | PR 536 (Contract Engine; merged 2026-12-20T09:36:28Z; head 1000fc4f2fcd588d671743530ad36ac3bef8d6b0, base bae15a4aeb0aee77319397ab9bbf13b224707d52) | PR-Metadaten | Beobachtet | Historie |
| S06 | PR 537 (Ω-Identität + Siegel; merged 2026-12-20T10:03:35Z → b425125) | PR-Metadaten | Beobachtet | Historie; einführende Commits der defekten Zeilen |
| S07 | Ω-Identitätsprofil `omega-document-seal-v1.schema.json` (Klassen u. a. ADJUDICATION, RUN_BUNDLE; subject {name,bytes,sha256}; seal_sha256 über kanonischen Body ohne eigenes Digest) | Schema-Bindung | Beobachtet (via PR 537 / Schemareferenz) | 02_IDENTITY, ZIP-Siegel |
| S08 | Governance `EXTERNAL_AGENT_WRITE_SLOTS_V1.json` | externes Schreiben default DENY; max. 7 Dateien; kein Root-Create; kein Auto-Merge | Beobachtet (Referenz im Auftrag/Repo) | R16-F11 / OPEN-06 |

## SOURCE_GAP-Register (FAIL_CLOSED)

| # | Objekt | Erwartung | Empfangen | Folge |
|---|--------|-----------|-----------|-------|
| G01 (T02) | R15-Startstack | 81.457 B; SHA-256 c881b54fb636277af43bf990a3f273328b56c014e437c4b6e52f290faa626926 | NIE | Keine Inhaltsansprüche; FAIL_CLOSED |
| G02 | R1-Parent | 166.902.614 B; SHA-256 5a31f90a78b8508e9b9285c4c9e46a4d621a3d83b32700a69237c122aa6ead14 | NIE | Keine Inhaltsansprüche; FAIL_CLOSED |

## Vergangenheits-Custody (historisch, verlorener Lauf :R0:2)

Manifest SHA-256 971c1e6b1014118f4ac8c919a9ee3266b99147279b5f6c356d287936efa66e4f (1.731 B);
Identity-Siegel 2a720cd43356d7a7a922ef9b9daf257359b125fab621b1137767f398dd9be979;
ZIP SHA-256 290f21617bd54eeff9c950d9b6f5cf10ebf10366a877c1b991e3c0d617d3120d (100.197 B,
base64-dekodiert und gegenläufig via Sidecar verifiziert). Diese Hashes beschreiben den
verlorenen Lauf, nicht den vorliegenden Return.
