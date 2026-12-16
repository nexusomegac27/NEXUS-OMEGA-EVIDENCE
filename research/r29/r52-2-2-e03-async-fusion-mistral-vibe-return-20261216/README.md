# README — E03 Return Stack (MISTRAL/VIBE)

**Return:** `NEXUS_OMEGA_AXIOM_R52_2_2_E03_RETURN_MISTRAL_VIBE_R0`
**Auftrag:** R52_2_2 · Targeted External Expert Stabilization · Element E03 (P0) — Asynchrone Sensorfusion, SR-UKF und DIAG
**Gutachter:** MISTRAL/VIBE (Vibe Code, Modell `zai-glm-5-3-flash-vibe-free`) · **Operator:** Alexander
**Claim-Deckel:** `C1_DESCRIPTIVE_ONLY` · **Verdict:** `PASS_C1_E03_LINEAR_REFERENCE_WITH_ONE_ORACLE_REFUTATION_AND_SR_UKF_NOT_EXECUTED`

## Inhalt

| Datei | Zweck |
|---|---|
| `R52_2_2_ORDER_ATTACHMENT_ORIGINAL.txt` | Auftragsanlage in Byte-Kustodie (41.152 B, SHA-256 `c2c02588…15056`) |
| `docs/ORACLE_DEFINITIONS.json` | **Vor Ausführung fixierte** Orakel (6 positiv + 5 adversarial + SR-UKF-Ausschluss) |
| `docs/RESEARCH_LOG.md` | 6 dokumentierte Forschungsrunden (DIN ISO 690), Connector-Nutzung/Nicht-Nutzung |
| `docs/ASYNC_FUSION_ARCHITECTURES.md` | 4-Architektur-Vergleich + Mathematik + Kernbefunde |
| `docs/LAB_RESULTS_E03.json` | Vollständige Laborergebnisse + Orakelverdicts + Supplement-Metriken |
| `docs/FALSIFICATION_DESIGNS.json` | Positive/adversariale Designs, Executed/Prepared-Trennung, Hypothesen H-A/H-B/H-C |
| `docs/IMPLEMENTATION_RECOMMENDATIONS_CURSOR.md` | R1–R8, konkrete Cursor-Empfehlungen |
| `docs/GATE_IMPACT_MATRIX.json` | Materielle Auswirkungen auf die Abnahmegates |
| `docs/SOURCE_LEDGER.json` | Quellen (DIN ISO 690), Connector-Register, NOT_IN_CUSTODY-Register |
| `docs/EXPERT_REPORT.md` | Gutachten (Hauptdokument) |
| `docs/MACHINE_VERDICT.json` | Maschinenlesbares Verdict |
| `docs/RETURN_MANIFEST.json` | Manifest (Dateien, Hashes, Grenzen, Transport) |
| `lab/linear_reference_lab.py` | Linear-Referenz-Labor (reines Python, deterministisch, SHA-256 `99ff336a…d911d`) |
| `SHA256SUMS.txt` | Manifest-Hashes (enthält sich selbst NICHT) |
| `NEXUS_OMEGA_AXIOM_R52_2_2_E03_RETURN_MISTRAL_VIBE_R0.zip` + `.sha256` | Versiegeltes Archiv + Sidecar |

## Replikation

```bash
python3 lab/linear_reference_lab.py   # überschreibt docs/LAB_RESULTS_E03.json deterministisch
```

Keine externen Abhängigkeiten (reines Python 3, keine numpy/scipy). Seeds fixiert (424242-Domäne); Orakel laut `ORACLE_DEFINITIONS.json` — eine nachträgliche Orakeländerung wäre eine Protokollverletzung.

## Statusklassen

- **LAB_SYNTHETIC_EXECUTED:** Linear-Referenz, 4 Architekturen, 5 Szenarien, 11 Orakel (10 PASS / 1 FAIL — FAIL = Refutation der Lag-Metrik, dokumentiert).
- **PREPARED (nicht ausgeführt):** SR-UKF-Validierung, exakte OOSM-Lösung (Bar-Shalom), Larsen-Extrapolations-Variante, T18-Rohdaten-Replay.
- **DEVICE_EXECUTED:** keins.

## Grenzen (unverändert)

F2 = HOLD · TYPE_C LOCKED · kein Device-IO/ADB/APK · CALIBRATION_ADOPT = FALSE · NEW_RUNTIME_FRAGMENTS = NO · R53 = NOT_AUTHORIZED · TRUTH_AUTHORITY = NONE.
