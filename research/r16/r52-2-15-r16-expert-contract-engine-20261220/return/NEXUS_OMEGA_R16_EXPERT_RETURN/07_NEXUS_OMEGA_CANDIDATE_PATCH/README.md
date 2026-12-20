# NEXUS Ω — R16 CANDIDATE PATCH (AI-4, KANDIDAT — NICHT ANGEWENDET)

Dieser Patch ist eine Reparaturempfehlung an AXIOM. Er wurde nicht in main
eingespielt (CANONICAL_SOURCE_MUTATION = NO, kein Merge, keine main-Mutation).

## Inhalt

- patch.diff — minimaler Unified-Diff gegen .github/workflows/nexus-agent-contract-run.yml
  @ main b425125a95991e7bfbe7c2b9fdf840f4e8987098 (Git-Blob SHA-1
  cd595da28370a1b2709824fcdb048442d86a1f28); Umfang 1.297 B.
- nexus-agent-contract-run.repaired.yml — vollständiger Zielzustand (repariert).
- nexus-agent-contract-run.under-test.yml — unveränderte Ursprungsfassung als
  negative Fixtur für 08_TESTS (byte-identisch zum gebundenen Blob cd595da…).

## Defekt (AI-1, R16-F01..F03)

Die Zeilen 45–47 des Workflows definieren die drei Verzeichnisvariablen mit
runner-Kontext auf Job-Ebene im env-Block:

    GRADLE_USER_HOME: \${{ runner.temp }}/nexus-gradle-home
    GH_CONFIG_DIR: \${{ runner.temp }}/nexus-gh-config
    XDG_CONFIG_HOME: \${{ runner.temp }}/nexus-xdg-config

Der runner-Kontext steht während der Workflow-Parsing-Phase nicht zur Verfügung;
GitHub weist den Ausdruck zurück ("Unrecognized named-value: 'runner'", Annotation
Zeile 45, Spalte 25) und bricht vor dem Start eines einzigen Jobs ab
(Lauf 50611001588: startup_failure, 0 Jobs).

## Reparatur (R16-F04, R16-F18)

1. Entfernen der drei env-Zeilen.
2. Neuer Step "Provision runner-temp workspace directories" direkt nach
   actions/checkout@v4: Schreiben der drei Variablen nach $GITHUB_ENV mit
   UNQUOTIERTEM Heredoc (<<EOF), damit \${RUNNER_TEMP} zur Step-Laufzeit
   expandiert; danach explizites mkdir -p für alle drei Verzeichnisse.

Der Diff berührt ausschließlich Workflow-Plumbing; CONTRACT_PATH,
EXECUTE_PROVIDERS, Lane-Logik, Gates und Siegel bleiben unberührt (R16-F18).

## Verifikation (durch AXIOM auszuführen; DEVICE_EXECUTION = NO)

- git apply --check patch.diff am gebundenen Base-Commit b425125.
- Statische Prüfung: kein job-level env-Ausdruck mit runner-Kontext mehr
  (siehe 08_TESTS/test_workflow_context_availability.py).
- E2E per workflow_dispatch (execute_providers=false); erwarteter Übergang
  startup_failure → geplante und startende Jobs (Metrik R16-F12).
