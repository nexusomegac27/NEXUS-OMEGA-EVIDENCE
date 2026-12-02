# 04 SOURCE REGISTER, SPR UND PUZZLE LEDGER (R48-08, Lane GLM R1)

## Quellen dieser Runde (inspiziert)

| Quelle | Glaubwuerdigkeit (x/5) | Zuletzt aktualisiert | Verwendung |
|---|---|---|---|
| Order-ZIP (Issue #68, commit 1c3673c9...) via github_app | 5/5 | 2026-12-02 | Vollauftrag, Testmatrix, Dev-Witness, Parity-Contract |
| R48-7-Runner (PR505-Branch r48-07-return-glm-r1, Datei 08) via github_app | 5/5 | 2026-12-02 | Retention-Fundament; SHA-256 02a3096c... verifiziert |

Beide Quellen wurden in dieser Sitzung unmittelbar ueber den GitHub-Connector gelesen und per Hash verifiziert. Keine Web-Recherche wurde fuer Kernergebnisse verwendet (EXPOSURE_LEDGER.webSearchUsedForCoreResults=false).

## Order-zitierte Quellen (NICHT unabhaengig inspiziert; Status PENDING_INDEPENDENT_CHECK)

Diese Quellen sind in 00_ORDER.md / 02_SOURCE_REGISTER.md der Order zitiert. Diese Runde uebernimmt sie als Design-Anker ohne Eigenverifikation:

- Android SensorEvent (monotone ns-Zeitbasis) - PENDING_INDEPENDENT_CHECK
- AOSP Batching (Verzoegerung aendert event timestamp nicht) - PENDING_INDEPENDENT_CHECK
- Offline-first-Pattern (kein last-write-wins fuer Evidenz) - PENDING_INDEPENDENT_CHECK
- Instrumented tests / managed devices (Emulator != Geraet) - PENDING_INDEPENDENT_CHECK
- Room-Migrationen (destruktive Fallback-Migrationen verboten) - PENDING_INDEPENDENT_CHECK
- Sensor-Typen (frames / rotation vector) - PENDING_INDEPENDENT_CHECK
- Lamport 1978, DOI 10.1145/359545.359563 (kausal != physikalische Zeit) - PENDING_INDEPENDENT_CHECK
- OpenVINS ICRA 2020, DOI 10.1109/ICRA40945.2020.9196524 (Kandidat ohne Uebernahme) - PENDING_INDEPENDENT_CHECK

Deep-Links werden bewusst nicht gesetzt, solange keine unabhaengige Inspektion erfolgt ist (R48-7-Lektion: Blockierte Quellen nicht verlinken).

## Carryover-Quellen R48-7 (Status aus Vorhand)

- Inspeziert in R48-7: arXiv 2601.06115, PMLR v306/hao26e, arXiv 2610.17869, ACL 2026.emnlp-main.2642, arXiv 2611.04805, pypi wsidrift - bleiben mit damaligem Status (keine neue Inspektion in dieser Runde).
- Blockiert/partiell in R48-7: nature s41467-026-78228-y, openreview 81PJ2KPnmK, developer.android.com - bleiben BLOCKIERT/PARTIAL.
- R7-Quellen als Quarantaene-Kandidaten fuer R9 markiert (Order-Weisung): HLR/FRR-W und SMT-bezogene Annahmen muessen in R9 unabhanging re-verifiziert werden.

## Puzzle-Karten (SPR-Ledger, Erhaeltlich ueber R9)

| Karte | Status | Note |
|---|---|---|
| X16-Vertrag (NIS als Filter, nicht Referenzauthentifizierung) | REPRODUCED + FALSIFIED-AS-AUTH | Blindzone 16 Grad akzeptiert / 0 Grad verworfen |
| X17-Empfaengervertrag (REPLAY/CONFLICT) | REPRODUCED | effects bleibt invariante; in-memory only |
| W13-W15 Guard-Defektklassen | REPRODUCED (3/3) | content-dup wirkt erneut; CAS-los ueberschreibt; invalid manifest wird gespeichert |
| ESNR-Inversion (94.99 vs. 0.75) | REPRODUCED (synthetisch) | H-Vektor loest Inversion auf; Schwelle NOT_ESTABLISHED |
| SMT 0/4 | UNveraendert | 0_OF_4_PRESERVED |
| R5-Parent-Discrepanz | OPEN | ba6e376a... vs. bae07b23... |
| Parity-Receipt (18 Felder) | SCHEMA_COMPLETE | Beispiel-Receipts generiert; physisch DESIGN_ONLY |

## Source-Gaps

- Kein unabhaengiger Holdout-Custodian (C1/C3 bleibt typisierte Luecke).
- ESNR-Schwelle nicht etabliert (nur Inversion demonstriert).
- Keine physischen Geraeteevidenzen (DESIGN_ONLY, NOT_RUN_RESOURCE).
- B3/C1/C3/E2-Register aus R48-7 bleiben offen, kein neues Verschwinden behauptet.
