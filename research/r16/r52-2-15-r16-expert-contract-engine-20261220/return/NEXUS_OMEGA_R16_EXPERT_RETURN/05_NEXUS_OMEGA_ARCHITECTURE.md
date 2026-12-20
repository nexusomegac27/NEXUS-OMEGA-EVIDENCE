# NEXUS Ω — R16 ARCHITECTURE & CAUSAL ANALYSIS

## 1. Ist-Architektur des Auftragssystems (wie vorgefunden @ b425125)

Kette: Operator (AXIOM) → Auftrag (S01) → Expert-Agent (extern, dieses Return) →
GitHub-Evidence-Repo (`NEXUS-OMEGA-EVIDENCE`, main @ b425125) →
Workflow `.github/workflows/nexus-agent-contract-run.yml` (S02) →
Engine `scripts/nexus_agent_contract.py` (S04: prepare / fetch-assets / preflight /
classify-provider-error / validate-return) →
Provider-Lanes (Gemini-CLI, 3 Versuche mit Backoff 20 s / 60 s und Modell-Fallback) →
unabhängige Synthese (Codex-Action) → Evidence-Gates → Run-Bundle-ZIP →
Ω-Siegel (`nexus_omega_seal.py`, Profil NEXUS_OMEGA_DOCUMENT_IDENTITY_AND_SEAL_V1) →
Upload/Attestation.

Workflow-Kontext: `permissions` read/id-token/attestations; `concurrency`-Gruppe pro
contract_path; Timeout 350 min; `EXECUTE_PROVIDERS`-Schalter; negative Fixtures
(`tests.test_nexus_agent_contract`, `tests.test_nexus_omega_seal`) vor Preflight.

## 2. Grundursache (AI-1) — Kausaldokgramm

    PR 537 merge (10:03:35Z) → commit b425125 auf main
      → push-Trigger → Workflow-Parsing von S02
        → job-level env: block enthält ${{ runner.temp }} (Zeilen 45–47)
          → runner-Kontext existiert zum Parse-Zeitpunkt nicht
            → "Unrecognized named-value: 'runner'" (Annotation, Zeile 45, Col 25)
              → startup_failure, 0 jobs
                → kein Preflight, keine Provider-Lanes, kein Bundle, kein Siegel

Der Defekt liegt in der Parsing-Phase, nicht in der Engine: `environment_preflight`
(S04) hätte fehlende/nicht unter RUNNER_TEMP liegende Pfade (ENV_PATH_MISSING /
ENV_PATH_NOT_RUNNER_TEMP / ENV_PATH_NOT_WRITABLE) sauber als Receipt gemeldet —
er wurde nie erreicht. Der Defekt ist damit strikt vor-lane und deterministisch.

## 3. Checkpoint-Design der Reparatur (AI-4)

Regel: Kontext-Ausdrücke, die einen Runner benötigen, dürfen nicht in job-level `env:`
stehen. Reparaturmuster:

1. Entfernen der drei Zeilen aus job `env:`.
2. Neuer Step "Provision runner-temp workspace directories" direkt nach `actions/checkout@v4`:
   Schreiben von GRADLE_USER_HOME/GH_CONFIG_DIR/XDG_CONFIG_HOME nach `$GITHUB_ENV`
   (unquotierter Heredoc, damit `${RUNNER_TEMP}` zur Step-Laufzeit expandiert;
   `RUNNER_TEMP` ist dort Default-Umgebungsvariable), danach explizites `mkdir -p`.
3. Wirkung: `environment_preflight` erhält die erwarteten Pfade unterhalb RUNNER_TEMP
   und kann seinen Receipt-Evidenzzweck erfüllen.

Diff-Umfang: ausschließlich Workflow-Plumbing (R16-F18); CONTRACT_PATH,
EXECUTE_PROVIDERS, Lane-Logik, Gates und Siegel bleiben unberührt.

## 4. Provider-Fehler-Taxonomie (S04-gebunden, R16-F05)

    429/500/502/503/504 (HTTP-Status im Fehlertext) ODER "UNAVAILABLE" / "NO CAPACITY"
        → RETRY_TRANSIENT_PROVIDER_CAPACITY (retry=true)
    "ACCESSDENIED" / "ACCESS IS DENIED" / "PERMISSION DENIED"
        → BLOCKED_EXECUTION_ENVIRONMENT (retry=false)
    sonst
        → BLOCKED_PROVIDER_NONTRANSIENT (retry=false)

Konsequenz für die Lane-Architektur: nur RETRY_TRANSIENT_Befunde triggern Backoff
(20 s / 60 s) und Modell-Fallback; Umgebungs- und Nicht-Transiente Fehler führen zu
BLOCKED_* ohne Retry. Der gleiche Klassifikator schreibt `claim_ceiling:
C1_DESCRIPTIVE_ONLY` in jedes Classification-Receipt.

## 5. Custody- und Metrologie-Architektur

- Custody: every artifact gets a SHA-256; the return stack carries SHA256SUMS.txt
  (16 entries; identity file 02 excluded by design as NOT_IN_MANIFEST, manifest
  excludes itself); the delivery ZIP carries an external sidecar and a detached
  Ω-seal (RUN_BUNDLE class, seal over canonical JSON body without its own digest —
  non-circular per S07).
- Metrologie (AI-6, definiert, nicht gemessen): primäre Metrik = Workflow-Parsing-Erfolg
  + mindestens ein gestarteter Job am reparierten Workflow; sekundär = Preflight-Receipt
  ohne ENV_PATH_*-Fehler; tertiär = volle Lane bis Gate-Exit 0. Ohne E2E bleibt die
  Metrik ungeprüft (DEVICE_EXECUTION = NO).

## 6. Standards- und Governance-Bindung

- Ω-Siegel-Profil: subject {name, bytes, sha256}, parent-Objekt, sequence im Lineage-Stamm,
  `scientific_truth: NOT_ESTABLISHED_BY_SEAL`, `signature_status:
  DETACHED_HASH_SEAL_NOT_DIGITAL_SIGNATURE` (S07).
- Governance: externes Schreiben default DENY (S08) — Auslieferung als isolierter Branch;
  Konflikt 18 Dateien > 7-Datei-Limit als R16-F11/OPEN-06 deklariert, Entscheidung AXIOM.
- FAIL_CLOSED: beide SOURCE_GAPs blockieren Inhaltsansprüche auf R15-Startstack und R1-Parent.
