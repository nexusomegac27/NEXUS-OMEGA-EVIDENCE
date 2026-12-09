# 04_FALSIFICATION_MATRIX · R51.3 Experten-Return

Statuswerte: EXECUTED (hier tatsächlich ausgeführt), PARTIAL (teilweise, mit Grenze), DESIGN (nur Entwurf, zählt null Evidenz), NOT_RUN (nicht ausgeführt, mit Grund), NOT_VERIFIABLE (hier nicht entscheidbar).

| # | Position | Status | Evidenz hier | Widerlegungsbedingung |
|---|---|---|---|---|
| P1 | Paketintegrität R51_3 (SHA256, Größe, Manifest 14/14) | **EXECUTED** | `logs/verification_log.txt` | Ein einzelner MISMATCH beim Nachhashen würde P1 fallen. |
| P2 | Elternpaket R51_2 inkl. internem Manifest | **EXECUTED** | 8/8 MATCH | Wie P1. |
| P3 | PR-510-Rohbytes (15.517 B / 890 B) am Head `347b3124…` | **EXECUTED** | Rohdownload + Hash | Abweichender Hash am Head oder Merge/Änderung des Drafts wäre Protokollierung, keine Widerlegung der seinerzeitigen Bytes. |
| P4 | R2-400-Experimente aus `probe.py` reproduzierbar | **EXECUTED** | alle Mediane auf 1e-4 g identisch, Zählwerte identisch | Jede nicht zufällig erklärte Abweichung bei gleichem Seed und deklarierter Umgebungstoleranz. |
| P5 | SVD/QR-Gegenprobe, MSE-Modell, 1e-8-Fixtur | **EXECUTED** | `02` §1–§2 | Analytikfehler in §2-Herleitung wäre Widerlegung. |
| P6 | Generator-Determinismus `plan 513` | **EXECUTED** | Doppel-Lauf bitidentisch | Zwei Läufe mit gleichem Seed und verschiedenen Hashes. |
| P7 | `identity.py` Strukturvalidator + 6 Negativtests | **EXECUTED** | 6/6 abgewiesen; 19/19 gültig | Ein akzeptierter Mutant. |
| P8 | Bibliographie inkl. K7 (TPAMI-DOI) | **EXECUTED** | 9 Quellen primär abgerufen | Ein widerlegter Nachweis (404 bei bestehender Behauptung eines konkreten Titels). |
| P9 | SC3-Versuch, 192 echte Modellsitzungen | **NOT_RUN** | Grund: EXPOSED (siehe 03) | Erst echte, verblindete Sitzungen können P9 belegen. |
| P10 | 22 schädliche Nullprognosen (QWEN) — Fallaufklärung | **NOT_RUN** | Daten nicht im Paket; Zahl bleibt REPORTED | Ohne Falldaten ist die Ursachenfrage unentscheidbar. |
| P11 | Kausaler Monitor (R05): Fehlalarm, Verzögerung, Neulernen | **NOT_RUN** | kein Monitor-Artefakt im Paket | Design (WP2) zählt null Evidenz. |
| P12 | Dream-Blackbox-Isolation (R07, SC1) | **DESIGN** | WP1 selbst: kein Beleg für Exportkontrolle | Nur ein genehmigter Isolationskanal mit Replay-Gleichheit könnte P12 heben. |
| P13 | Selektive Quarantäne (R08, SC4): Graph validiert | **PARTIAL** | Werkzeuge/Begriffe strukturell geprüft; keine externe Graphvalidierung | Ein fehlschlagender Abhängigkeitstraversal-Test am echten Graph. |
| P14 | Eigenes Orakel + verdeckte neue Fälle (R09) | **NOT_RUN** | Orakel nicht Bestandteil des Pakets | — |
| P15 | F51 Observability-Gated Self-Calibration | **PARTIAL** | 400-Experiment-Evidenz synthetisch reproduziert (rank ≠ observability) | Ein gerätebasiertes Gegenbeispiel mit vollem Rang und gültiger Korrektur ohne Prüfblock. |
| P16 | F52 Spatiotemporal Symbiotic Coupling | **PARTIAL** | SO(3)-Uhrsynthese (301/3/1-Lösungen, +230 ms) reproduziert | Reale Starrheit/Hebelarm/Zeitversatz-Messung fehlt; jeder reale Widerspruch wäre Widerlegung. |
| P17 | F53 Collective Metrological Complementarity | **PARTIAL** | MSE-Analytik + MC reproduziert | Reale Gerätefusion fehlt; Formelfehler wäre Widerlegung. |
| P18 | F54 Autonomous Calibration Continuity | **PARTIAL** | UCE-Probe (Reihenfolge-Digests, 5 Neun-Byte-Mutanten) reproduziert | Kein Persistenz-/Wiederherstellungslauf; Design zählt null Evidenz. |
| P19 | Instanz-Unabhängigkeit der Transferkette (PR 510, Returns) | **NOT_VERIFIABLE** | Single-account provenance dokumentiert (06 §3) | Nur ein von der Operator-Instanz getrennt attestierter Kanal könnte P19 heben. |
| P20 | Identitäts-Selbstauskünfte (inkl. „GPT-6“) | **NOT_VERIFIABLE** | Struktur prüfbar, Identität nicht (identity.py-Eigenaussage) | Nur EXTERNAL_ATTESTATION mit `proof_sha256` könnte P20 heben. |

## Bewertung F51–F54 (Empfehlung, nicht Adjudikation)

Alle vier bleiben **Kandidaten**. Die hier reproduzierte Evidenz ist ausschließlich synthetisch (P15–P18). Ω und k* bleiben unverändert. Der kleinste evidenzproduzierende nächste Schritt je Kandidat steht in `07_R51_MINIMAL_DELTA.md`. Diese Matrix erhebt keinen Anspruch auf Adjudikation — R10 ist zuständig (AXIOM nach Empfang).
