# R48-07 EMB TASKS AND ORACLES (Lane GLM R1)

Datum: 2026-12-02. EMB = Ephemerale Node Microbenchmarks. Jede Aufgabe hat einen praeregistrierten Orakel-Ausdruck; Orakel sind deterministisch und seedgebunden.

## Aufgabenliste (Lane-Checks mit Orakel)

| Check | Aufgabe | Orakel | Seed |
|-------|---------|--------|------|
| NS03 | Controlled-Dreaming-Fruehwarnung | det_step <= 8 UND FRR <= 0.05 | 480702 |
| NS04 | Kollektiv vs Individuell | quality_collective >= quality_individual - 5 | 480703 |
| NS05 | Reanchor ohne Gate | rest_err dokumentiert (kein Schwellenorakel) | 480704 |
| NS06 | Reanchor mit Gate K=0.8 | rest_err <= 0.2 * init_err UND NIS <= 3.841 (Gate-Anschlag gemeldet) | 480705 |
| NS07 | 10 Fundamentalprinzipien | Liste vollstaendig UND widerspruchsfrei | - |
| NS08 | North-Star-Metrik | Definition berechenbar und deterministisch | - |
| DR01 | Traumsynthese deterministisch | Zwei Laeufe mit gleichem Seed: identische Signatur | 480706 |
| DR02 | Traum vs Realtrajectorien | Verteilungsabstand berichtet (kein Schwellenorakel) | 480707 |
| DR03 | Strukturiert vs Random | evals_structured < evals_random | 480708 |
| DR04 | Traum-Filter | FA <= 0.05 bei Schlechtkandidaten | 480709 |
| DR05 | Replay-Puffer-Integritaet | Kein unkommentiertes Ueberschreiben | 480710 |
| DR06 | Curriculum-Ordnung | Signatur stabil ueber Zweitlauf | 480711 |
| DR07 | Traum-Budget | Kostenkonto-Summe exakt | 480712 |
| DR08 | Drift-Taxonomie | Jede Abweichung genau eine Stufe D0-D6 | 480713 |
| HV01 | Harvest-Manifest | 10 Pflichtfelder vorhanden | 480714 |
| HV02 | Glaubwuerdigkeit x/5 | Keine Quelle ohne Bewertung | 480715 |
| HV03 | Feldzaehlung | Genau 11 Felder (10 + Provenienz) | 480716 |
| HV04 | Duplikat-Erkennung | key-level und content-level getrennt gemeldet | 480717 |
| HV05 | Konflikt-Markierung | Kein Silent-Drop | 480718 |
| HV06 | Provenienz-Kette | Jede Aussage rueckfuehrbar | 480719 |
| HV07 | Ablehnungsgruende | Wertemenge abgeschlossen (6 Codes) | 480720 |
| HV08 | Harvest-Volumen | Ueberlauf abgelehnt | 480721 |
| CF01 | Fusion-Replikation | sign(delta_weak) = +1 UND sign(delta_strong) = -1 (Richtungsanker) | 480720 |
| CF02 | ESS-Ratio | ratio berichtet und > 1 bei rho > 0 | 480722 |
| CF03 | Gruppengewichtung | Kein Vorteil ohne Kalibrierung | 480723 |
| CF04 | Kalibrierung | 0.80 <= Kennzahl <= 0.90 | 480724 |
| CF05 | False-Consensus-Waechter | Warnung bei Dominanz, keine Anpassung | 480725 |
| CF06 | FCR | Drei Konditionen berichtet, FCR_CI am kleinsten | 480726 |
| CF07 | Robustheit | Richtung stabil bei Stimmenausfall | 480727 |
| CF08 | Abstimmprotokoll | Reproduzierbar (Stimmen + Gewichte + Seed) | 480728 |
| SM01 | Reanchor-Formel | Formel-Konformitaet | 480729 |
| SM02 | Schwelle 12 Grad | SD = ARW * sqrt(T) konsistent | 480730 |
| SM03 | Gate NIS | Grenze 3.841 fix | 480731 |
| SM04 | Determinanten-Property | det(C_corr) < det(C_init) | 480732 |
| SM05 | Konvergenz | Iterationen bis < 1 Grad dokumentiert | 480733 |
| SM06 | NIS-Vergleich | mit-Gate NIS berichtet vs ohne-Gate | 480734 |
| SM07 | Richtungserhalt | 1^T C 1 sinkt durch Korrektur | 480735 |
| SM08 | Grenzfall K -> 1 | Restfehler gegen 2.9 Grad | 480736 |
| BT01 | Versionshistorie | Jede Mutation neue Version | 480737 |
| BT02 | Konfidenz-Scores | Verletzung [0,1] abgelehnt | 480738 |
| BT03 | Rollback | Exakter Returnsprung | 480739 |
| BT04 | Quellen-Anreicherung | provenance Pflichtfeld | 480740 |
| BT05 | Renormierung | Summe Gewichte = 1 exakt | 480737 |
| BT06 | Kollision | Ablehnung mit Code bei (key, version) Kollision | 480738 |
| BT07 | Export | Roundtrip-stabil | 480739 |
| BT08 | Generationszaehler | [1, 1, 2] fuer identischen Repeat | 480740 |
| W13-W15 | Gegenproben X13-X15 | Defekt-Reproduktion erwartungsgemass (APPLIED/gespeichert/Duplikat wirkt) | runner-eigen |
| R01 | Retention | R48-6-Runner 81/81, Run-SHA ce8d394f... exakt | runner-eigen |

## Orakel-Disziplin

Kein Orakel wurde nach Lauf 1 geaendert, um ein Ergebnis zu erreichen; die zwei Property-Korrekturen (SM04, SM07) und die Grenzwert-Korrektur (SM08) sind Konstruktionsfehler-Fixes und in 03_FIRST_FINDINGS_SEAL.json vor Lauf 2 versiegelt. Seeds wurden vor Lauf 1 fixiert und nicht neu gezogen.
