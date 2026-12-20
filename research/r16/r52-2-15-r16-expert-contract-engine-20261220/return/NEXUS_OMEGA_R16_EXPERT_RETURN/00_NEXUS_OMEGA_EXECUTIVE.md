# NEXUS Ω — R16 EXPERT RETURN (EXECUTIVE)

Auftrag: R52_2_15_R16 — AUTONOMOUS EXPERT CONTRACT ENGINE, DOCUMENT IDENTITY AND EVIDENCE PROCESSING
Rolle: Externer wissenschaftlich-neutraler Agent (NEXUS OMEGA), Arbeitsbereich GitHub
Revision: R0 (REGeneration R0:3 nach Environment-Datenverlust, siehe 10_CONTINUITY)
Zeitanker: 2026-12-20T11:42:32Z
Claim-Ceiling: C1_DESCRIPTIVE_ONLY — wissenschaftliche Wahrheit wird durch diesen Return NICHT etabliert.

## Auftragsrahmen (aus Auftragsdatei, SHA-256 a29dfd76…a5785, 15.265 B)

- CLAIM_CEILING = C1_DESCRIPTIVE_ONLY; CLAIM_PROMOTION = NO
- TRUTH_AUTHORITY = NONE; FAILURE_POLICY = FAIL_CLOSED
- TRANSFER_POLICY = GITHUB_ONLY; CANONICAL_SOURCE_MUTATION = NO
- CURSOR_ACTION = NONE; DEVICE_EXECUTION = NO
- Mindestens 10 Forschungsrunden F01–F10; adversarieller Katalog T01–T24 mit vorab fixierten Erwartungen; 8 Mandate AI-1…AI-8; AI-8 unabhängig.
- Return-Struktur §7: 11-teiliger Stack (00–10) + SHA256SUMS.txt; ZIP mit externem SHA-256-Sidecar und separatem Ω-Siegel (nicht-zirkulär).

## Kernergebnis (AI-1 — Grundursache, etabliert an gebundener Evidenz)

Der GitHub-Actions-Lauf 50611001588 (Push von Commit b425125a95991e7bfbe7c2b9fdf840f4e8987098 = Merge von PR 537 auf main, 2026-12-20T10:03 UTC) scheiterte als **Startup Failure mit 0 Jobs**. Die GitHub-Annotation lautet: "Invalid workflow file … (Line: 45, Col: 25): Unrecognized named-value: 'runner'" — betreffend die Zeilen 45–47 des Workflows `.github/workflows/nexus-agent-contract-run.yml` (Blob cd595da28370a1b2709824fcdb048442d86a1f28, byte-identisch am PR-537-Head 98fcca3b6317e321e8e56d95a2faf8a23504cc3b):

    GRADLE_USER_HOME: ${{ runner.temp }}/nexus-gradle-home
    GH_CONFIG_DIR: ${{ runner.temp }}/nexus-gh-config
    XDG_CONFIG_HOME: ${{ runner.temp }}/nexus-xdg-config

Der `runner`-Kontext ist auf Job-Ebene in `env:` nicht verfügbar; die Workflow-Parsing-Phase wertet `env:` aus, bevor ein Runner existiert. Damit scheitert der gesamte Lauf vor dem Start eines einzigen Jobs — kausal konsistent mit "startup_failure / 0 jobs".

## Minimalreparatur (07_CANDIDATE_PATCH)

Die drei Variablen werden aus dem Job-`env:` entfernt und nach dem Checkout über einen `GITHUB_ENV`-Schritt provisioning (dort ist `RUNNER_TEMP` als Default-Umgebungsvariable verfügbar); Verzeichnisse werden explizit angelegt. Der Reparatur-Patch (patch.diff, 1.297 B) und das vollständige reparierte YAML sind beigefügt. E2E-Ausführung unterblieb (DEVICE_EXECUTION = NO).

## Mandate

- AI-1 Grundursache: ABGESCHLOSSEN (Startup-Failure-Kausalkette, Annotation + Blob gebunden)
- AI-2 Quelle/Register: ABGESCHLOSSEN (03_SOURCE_REGISTER; 2 SOURCE_GAPs deklariert)
- AI-3 Adversarieller Katalog: ABGESCHLOSSEN (T01–T24 in 06_COUNTEREVIDENCE)
- AI-4 Reparatur: ABGESCHLOSSEN als Kandidat (nicht in main; kein Merge)
- AI-5 Testarchitektur: ENTWORFEN (08_TESTS), nicht in CI ausgeführt
- AI-6 Metrologie: definiert, nicht gemessen (E2E fehlt)
- AI-7 Custody/Hygienik: ABGESCHLOSSEN (Manifest, Siegel, Sidecar)
- AI-8 Unabhängige Adjudikation: ZURÜCKGEGEBEN AN AXIOM (F15/deferred) — dieselbe Instanz hat AI-1…AI-7 ausgeführt; Selbstadjudikation ist ausgeschlossen.

## Terminzustand

READY_FOR_AXIOM_ADJUDICATION_C1 mit materiellen Vorbehalten:

1. SOURCE_GAP ×2: R15-Startstack (erwartet 81.457 B, SHA-256 c881b54f…6926) und R1-Parent (erwartet 166.902.614 B, SHA-256 5a31f90a…ead14) wurden nie empfangen → Inhaltsansprüche FAIL_CLOSED.
2. E2E des reparierten Workflows nicht ausgeführt.
3. Testsuite entworfen, aber nicht in CI ausgeführt.
4. Metrik nicht gemessen.
5. Governance-Konflikt EXTERNAL_AGENT_WRITE_SLOTS_V1 (externes Schreiben default DENY, max. 7 Dateien) vs. 18-teiliger Return → als Befund R16-F11 / OPEN-06 an AXIOM deklariert. Auslieferung erfolgte daher auf isoliertem Branch ohne main-Mutation, ohne Auto-Merge.

## Regenerationshinweis (Datenverlust)

Ein früherer, verifizierter Stack-Stand dieser Ausarbeitung (Identity-Sequenz :R0:2, Manifest-SHA-256 971c1e6b…66e4f, ZIP-SHA-256 f1350e82…/290f2161…) ging durch einen Fehler der Ausführungsumgebung verloren, nachdem alle 16 Manifest-Dateien hash-verifiziert und das ZIP dekodiert und gegenläufig geprüft waren. Der vorliegende Stack wurde vollständig aus den intakten Primärquellen regeneriert (Auftragsdatei, GitHub-Evidence) und als Sequenz :R0:3 neu gesiegelt. Details: 10_CONTINUITY.
