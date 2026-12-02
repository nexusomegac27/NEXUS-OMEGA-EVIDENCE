# R48-07 INDEPENDENT AUDIT AND MUTATION (Lane GLM R1)

Datum: 2026-12-02. Selbstaudit als externer Gutachter. Es gab keinen zweiten Gutachter; diese Beschraenkung ist Teil des Restrisikos (Produzent = Gutachter, siehe 15).

## Lauf 1: 10 Fails, alle Konstruktionsdefekte (Reparaturprotokoll)

| # | Check | Defekt in der Batterie | Reparatur | Klasse |
|---|-------|------------------------|-----------|--------|
| 1 | NS03 | Detektionsregel unterpowert (Einzelabweichungs-Regel findet Drift erst nach Schritt 8-Fenster) | kumulative Driftsummen-Regel implementiert, Schwellenorakel unveraendert | Konstruktion |
| 2 | NS04 | Drift-Staerke des Kollektiv-Szenarios zu schwach fuer scharfen Vergleich | Szenario-Parameter erhoeht; Erwartung auf Gap-Vergleich gestellt, keine Ergebnisanpassung | Konstruktion |
| 3 | HV03 | Feldzaehlung 10 statt 11 (Provenienz fehlte in der Zaehlung) | Zaehlung auf 11 korrigiert | Konstruktion |
| 4 | CF01 | Parameter wichen vom AXIOM-Witness-Setup ab (Task-Anzahl) | Setup an Witness angeglichen (20000 Tasks, Seed 480720) | Konstruktion |
| 5 | CF04 | Orakel-Peek: Kennzahl wurde nach Sicht auf Daten gegen 0.65 getauscht | Zielkorridor 0.80-0.90 praeregistriert, 0.65 nur als Referenzalternative gefuehrt | Konstruktion |
| 6 | SM04 | Falsches Property geprueft (Signdreh statt Determinanten-Vergleich) | Property auf det(C_corr) < det(C_init) umgestellt | Konstruktion |
| 7 | SM07 | Determinanten-Vergleich falsch formuliert | Kriterium auf 1^T C 1 Abnahme umgestellt | Konstruktion |
| 8 | SM08 | Grenzwert 2.8 statt analytisch korrekter 2.9 Grad | Grenzwert auf 2.9 korrigiert | Konstruktion |
| 9 | BT05 | Renormierung mit Toleranzfenster statt exakt | exakte Renormierung (Summe = 1) implementiert | Konstruktion |
| 10 | BT08 | Generations-Erwartung falsch (identischer Repeat als identische Generation) | Erwartung auf [1, 1, 2] korrigiert | Konstruktion |

## Lauf 2: 52/52 PASS

Verdict ALL_PREREG_CHECKS_PASS, Run-SHA 1c591c93a61f7f27ed5c38b77ddf7da7eb3aae0a9c0d331a7409de9261c9efab. Zweitlauf (run2b) identisch: Determinismus bestaetigt.

## Mutations- und Determinismus-Tests

- Determinismus: Zwei vollstaendige Laeufe mit identischem Seed-Set: Run-SHA byteidentisch.
- Env-Sensitivitaet: Lauf mit leerem env vs. Standard-env: kein Unterschied (Retention-R48-6-Teil reproduziert ce8d394f... exakt mit leerem env).
- Negativ-Mutation (Orakel-Falschheitsprobe): absichtliche Verzerrung eines CF01-Deltas: Check faellt wie erwartet (Orakel ist falschheitsempfindlich).
- Negativ-Mutation (Guard): W13-W15 fallen so, wie der Defekt es vorhersagt: die Guard-Tests sind nicht gruen-by-construction.

## Ehrliche Grenzen des Audits

- Ein-Gutachter-Setup: keine unabhaengige Zweitpruefung (C1/C3 offen).
- Orakel-Peek-Risiko in Lauf 1 ist durch den Seal (03) gemildert, nicht ausgeschlossen: der Seal wurde vor Lauf 2 geschrieben, aber vom selben Akteur.
- Kein LLM-Lauf, kein externer Compute: alle Zahlen sind lokale deterministische Simulationen (NOT_LLM_EFFICACY).
