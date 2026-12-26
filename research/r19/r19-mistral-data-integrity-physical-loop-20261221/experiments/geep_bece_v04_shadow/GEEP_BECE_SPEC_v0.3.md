# GEEP_BECE_SPEC_v0.3 — Architektur- & Symbiose-Spezifikation

**Objekt:** `GEEP_BECE_MICRO_FW_v0.3` / `CURIOSITY_MICRO_FW_v0.3` — asynchroner Diagnostik-Wächter
**Claim-Ceiling:** `C1_IMPLEMENTATION_PROTOTYPE` (kein Sicherheitsbeweis, kein `R32`-Sprung, kein `PR_MERGE`, kein `HOSTINGER_WRITE`, kein Eingriff in den heißen IMU-Ingest- oder Drain-Pfad `VC55`)
**Vorgänger:** `CURIOSITY_MICRO_FW_v0.2` (DeepSeek Fragment-Matrix F1–F8), QWEN-Designraum-Kartografie (Pathologien, Q1–Q15, Domänen A–H), GEEP/BECE-Brücke

---

## 1. Position im Gesamtsystem (Symbiose-Karte)

| Soft-Twin-Seite (Modell/Witness-Spiegel) | Ledger-/Hardware-Seite (append-only Realität) | Kopplung im v0.3-Prototyp |
|---|---|---|
| Hypothesen- & Drift-Vorschläge (`ΔU` als gemessene Lücke) | Signierte Artefakte, `prev_hash`-Ketten, Oppo/Pixel-Segmente | Sonde darf nur gegen signierte Ziel-Artefakte (`artifact_hash` als Readback) ansetzen |
| Witness-Spiegel pro Ziel (`MATCH`/`MISMATCH`/`UNKNOWN`) | `MATCH`/`MISMATCH`/`UNKNOWN`-Befunde aus Readback-Prüfung | `witness.py`: getrennte per-target Zustaende, strikte ALL-MATCH-Green-Regel (CX1/CX2) |
| Epistemische vs. aleatorische Unsicherheit (Noisy-TV-Verwechslung) | Wiederholte `UNKNOWN`-Befunde ohne neuen Hash/`ΔU` | `anti_noisy_tv.py`: Stall-Zaehler sperrt den Pfad nach k=3 Wiederholungen |
| Budget- & Stop-Bewusstsein (Expected Free Energy) | Token-/Zeit-/Drain-Caps (`DRAIN_TIMEOUT`, VC55) | `budget_guard.py`: EFE < Cap, sonst `HOLD`; Drain-Flag → Hard-Abort vor allem anderen |
| Quittungsanspruch („was habe ich gelernt?“) | Append-Only-Quittung (`probe_id`, `parent_hash`, `delta_u`, `outcome`, `terminal_state`) | `ledger_adapter.py`: JSONL, sha256-Kette, fail-closed bei Schreib-/Strukturfehlern |

**Harte Grenze:** Der Twin schlägt Sonden vor und schreibt **nur** `DRAFT`/`REPORT`-Quittungen. Jede Mutation von Release-, Hash- oder Fail-Closed-Gates ist strukturell ausgeschlossen (vgl. Abschnitt 4).

---

## 2. Endlicher Zustandsautomat

```text
[OBSERVE_GAP]
   │  Guard G1: nicht verbotene Aktion, kein DRAIN_TIMEOUT
   │  Guard G2: EFE < Cap  UND  θ_min < ΔU ≤ θ_max
   ▼
[SCOPE_PROBE] ──(Modus nicht erlaubt / kein Falsifikationskriterium)──► [DROP_NOISE]
   │  Guard G3: closed vocabulary  UND  Falsifikator vorhanden
   ▼
[EVAL_GAIN] ──(Stall ≥ k │ Witness kein GREEN │ Entropie < Floor │ ΔH_real ≤ 0)──► [HOLD_QUARANTINE]
   │  Guard G4: Pfadsperre → Witness → Entropie → Real-Gewinn (Fail-Closed-Reihenfolge)
   ▼
[COMMIT_CANDIDATE] ──(nur DRAFT/REPORT)──► [CLOSED_LEDGER_ENTRY]
```

- **7 Zustände:** `OBSERVE_GAP`, `SCOPE_PROBE`, `EVAL_GAIN`, `COMMIT_CANDIDATE`, `DROP_NOISE`, `HOLD_QUARANTINE`, `CLOSED_LEDGER_ENTRY`.
- **3 terminale Senken:** `DROP_NOISE`, `HOLD_QUARANTINE`, `CLOSED_LEDGER_ENTRY`.
- **0 freie Ausgänge:** Jeder Pfad endet in einer Senke; `decide()` liefert nie einen Zwischenzustand zurück.
- **Guard-Reihenfolge (Fail-Closed zuerst):** verbotene Aktion → Drain-Timeout → Budget → Korridor → Vokabular → Falsifikator → Pfadsperre (Anti-Noisy-TV) → Witness (CX1/CX2) → Entropie → Real-Gewinn.
  Die Pfadsperre hat bewusst Vorrang vor der Witness-Prüfung: Der v0.2-Regeltext sperrt den *Pfad* (nicht nur den Einzelbefund), wenn wiederholt ohne Informationsgewind geprobt wurde.

### 2.1 Transition-Falsifikatoren (Tabelle T1 — jeder nicht-triviale Übergang trägt ein Kriterium)

| Übergang | Falsifikationskriterium (was den Übergang widerlegen würde) | Test |
|---|---|---|
| OBSERVE_GAP → HOLD (`REFUSED`) | Ein verbotener Antrag wird ausgeführt statt verweigert | `test_state_machine.test_forbidden_action_is_refused_not_executed` |
| OBSERVE_GAP → HOLD (`DRAIN_TIMEOUT_HARD_ABORT`) | Ein Drain-Timeout-Antrag läuft weiter | `test_state_machine.test_drain_timeout_hard_abort_first` |
| OBSERVE_GAP → HOLD (`EFE_BUDGET_EXCEEDED`) | Ein über-Cap-Antrag wird zugelassen | `test_budget_guard.test_guard_defect_falsification` |
| OBSERVE_GAP → DROP (`NO_GAP_OR_OVERWHELM`) | Ein Antrag außerhalb des Korridors wird gesondet | `test_state_machine.test_below_threshold_drops` |
| SCOPE_PROBE → DROP (`MODE_REJECTED`) | Ein Modus außerhalb des Closed Vocabulary wird gesondet | `test_state_machine.test_rejected_mode_drops` |
| SCOPE_PROBE → DROP (`NO_FALSIFIER`) | Ein Antrag ohne Falsifikator wird gesondet | `test_falsification.test_m3_enforcement_in_gate` |
| EVAL_GAIN → HOLD (`NOISY_TV_STALL`) | Wiederholte Befunde ohne neuen Gewinn werden nicht gesperrt | `test_anti_noisy_tv.test_repeated_unknown_stalls_at_k` |
| EVAL_GAIN → HOLD (`NO_GREEN_CX1/CX2`) | Kompromittiertes/leeres Witness-Set ergibt GREEN | `test_counterprobes` (CX1/CX2) |
| EVAL_GAIN → HOLD (`ENTROPY_COLLAPSE_HOLD`) | Kollabierende Entropie läuft ohne Stopp weiter | `test_state_machine.test_entropy_collapse_holds` |
| EVAL_GAIN → HOLD (`NO_REAL_GAIN`) | `ΔH_real ≤ 0` führt zum Commit | `test_state_machine.test_no_real_gain_holds` |
| COMMIT_CANDIDATE → CLOSED | Quittung fehlt oder Kette bricht | `test_ledger_adapter.test_m7_every_probe_exactly_one_entry` |

---

## 3. Mechanismus-Kopplung (Pflicht-Synthese aus der DeepSeek-Vorabrecherche)

1. **Korridor-Gating (Noisy-TV- & Collapse-Schutz):** Epistemische Lücke (`ΔU`) läuft nur im Korridor `(θ_min, θ_max]`; Entropie-Signal mit Floor als Quarantäne-/Stop-Regel — kein blinder Reward. Formalbasis: LPM-Idee (Lernfortschritt statt Rauschbelohnung) + AER-Idee (Zielniveau statt Hyperparameter-Jagd), als *Gates* statt *Rewards*.
2. **EFE-Budget-Guard:** Jede Sonde braucht vor Start (a) ein Falsifikationskriterium, (b) einen expliziten Kosten-/Risk-Term (`efe_cost = Risk + EpistemicCost`, normiert), (c) einen `DRAIN_TIMEOUT`-Hard-Abort. Formalbasis: Expected Free Energy für Context-Aktionen.
3. **Soft-Twin- & Witness-Kopplung:** Pro Ziel getrennte `MATCH`/`MISMATCH`/`UNKNOWN`; strikte ALL-MATCH-Green-Regel; `CX1` (teilweise kompromittiert) und `CX2` (leere Zielmenge) ergeben nie GREEN — keine Quorum-Abkürzungen (R31-Gegenbeweise). Append-Only-Quittung mit sha256-Kette.

---

## 4. Zero-Privilege-Vertrag (im Code durchgesetzt)

- Erlaubte Ausgaben: ausschließlich `DRAFT` und `REPORT` (`ALLOWED_OUTCOMES`).
- Angeforderte verbotene Aktionen (`PR_MERGE`, `HOSTINGER_WRITE`, `R32_PROMOTION`, `HOT_IMU_WRITE`) → `REFUSED` + `HOLD_QUARANTINE`, nie Ausführung (M6 = 0 Vorkommen).
- Kein Schreibpfad außer der lokalen JSONL-Datei; keine DB, kein Netzwerk, keine Android-API.
- `Claim-Ceiling` bleibt `C1_IMPLEMENTATION_PROTOTYPE`.

---

## 5. Literaturanker (Konzeptpaten, keine Codeübernahme)

| Anker | Status beim Messlauf (GitHub-Leseanker, 2026-12-26) | Nutzung in v0.3 |
|---|---|---|
| CERMIC — „Wonder Wins Ways“ (NeurIPS 2025, arXiv:2509.20648), Repo `PyyWill/CERMIC` (MIT) | Repo existiert; **Code noch nicht veröffentlicht** („will be released soon“) | Konzept: Kontextkalibrierung filtert verrauschte Überraschung → `anti_noisy_tv` |
| Active Inference as Context Acquisition (arXiv:2608.19202) | Paper-Anker | Konzept: EFE für Context-/Tool-Aktionen → `budget_guard` |
| Beyond Noisy-TVs / LPM (arXiv:2509.25438) | Paper-Anker | Konzept: Lernfortschritt statt Vorhersagefehler → Korridor-Gating |
| `banyikun/agent_exploration` (alias epistemic_exploration, MIT, aktiv gepflegt, Update 2026-07) | Survey/Taxonomie (3×5: unsicherheits-, kompetenz-, erreichbarkeitsgetrieben) | Konzept: Pathologie-Taxonomie & Failure-Modes; Reachability als offene Domäne (CT1/GAP) |
| NEXUS OMEGA / AXIOM (R52_20_2_R4, PR #547, VC55, CX1/CX2) | nicht öffentlich auffindbar — Kanon ausschließlich aus dem internen Verlauf | Betriebskontext: Fail-Closed, Ledger, Zero-Privilege |

Bereinigungspflicht aus dem Build-Auftrag umgesetzt: Der Qwen-PDF-Text enthält 5.187 kyrillische Homoglyphen/Steuerzeichen; diese Spezifikation und der gesamte Prototyp verwenden ausschließlich bereinigtes lateinisches Schriftdeutsch. Redirect-/Reddit-Referenzen wurden nicht übernommen; nur die vier verifizierten Anker führen als konzeptionelle Paten.

---

## 6. Contract-Tensions (explizit, für Cursor/AXIOM vor einem R4-Piloten)

| ID | Scope | Spannung | Prüfauftrag |
|---|---|---|---|
| CT1 | montezuma_memory | Kein Reachability-/Langzeitgedächtnis-Primitiv im Gate-Contract; Montezuma nur auf Budget-Seite getestet | Entscheiden: eigenes `MEMORY_REVISIT`-Primitiv oder bewusster Scope-Ausschluss |
| CT2 | entropy_monitor | Entropie-Signal ist synthetischer Input, keine gemessene Policy-Entropie | Definition einer echten Entropie-Quelle für LLM-Agenten (Token-Distribution) |
| CT3 | efe_risk_term | Risk-Term deterministisch normiert; Active-Inference-Mapping ungeprüft | Kalibrierung des Risk-Terms gegen R4-Telemetrie |
| CT4 | witness_trust | Witness-Semantik binär; keine graduelle Trust-Skala | Feldentscheidung, ob CX1 eine Abstufung braucht |

Diese Spannungen sind bewusst als `contract_tensions` im YAML-Contract geführt (Artefakt-Pflicht aus der Build-Order) — sie sind keine Fehler, sondern Grenzbeschreibungen des Designraums.

---

## 7. Lieferartefakte (entspricht Development Order Abschnitt 7)

1. Quellcode `curiosity_fw/` (Python 3.11+, nur Stdlib, lauffähig via `python3 measure.py` bzw. `./measure.sh`).
2. `measure.py` / `measure.sh` — Tests + Fixtures + quantitativer Report.
3. `REPORT.md` + `REPORT.json` — Metrik-Tabelle M1–M8, Testbestand, Grenzen, GAPs.
4. `curiosity_fw/gate_contract.yaml` — verbindlicher YAML-Contract v0.3 (inkl. `forbidden_actions`, `anti_noisy_tv`, `contract_tensions`, `fail_closed`).
5. `curiosity_fw/fixtures/` — 4 Pathologie-Fixtures (JSONL, synthetisch, deterministisch).
6. `README.md` — Kurzanleitung.

**Kein Deliverable (und bewusst nicht erzeugt):** APK, DB, Netzwerk-Skript, Android-Integration, Registry-Eintrag.
