# R48-07 PREREGISTRATION (Lane GLM R1)

Objekt: R48-07-O-0001 / Auftrag: AXIOM R48-07 North Star, Controlled Dreaming & Collective Learning
Datum: 2026-12-02. Alles vor der Ausfuehrung fixiert; keine Schwellen- oder Orakel-Aenderung nach Lauf 1.

## Batterie: 48 Designs + 3 Zeugen + 1 Retention = 52 Lane-Checks

## NS (North Star, 8)
- NS01 Harvester-Rolle: erzeugt keine Wahrheit, nur Kandidaten (Rolle-Assertion).
- NS02 V0.1-Konsensdatenbank: Schema rein deskriptiv, kein Merge ohne Quorum.
- NS03 Controlled-Dreaming-Fruehwarnung: Seed 480702, Detektion spaetestens Schritt 8, FRR <= 5%.
- NS04 Kollektiv vs Individuell: Seed 480703, kollektive Loesungsqualitaet >= individuell - 5 Punkte ODER fruehere Konvergenz.
- NS05 Reanchor ohne Gate: Seed 480704, Restfehler dokumentiert (bekannt unterkorrigiert).
- NS06 Reanchor mit Gate K=0.8: Seed 480705, Restfehler <= 20% des Ausgangsfehlers, NIS <= 3.841 (chi2, df=1).
- NS07 10 Fundamentalprinzipien: Vollstaendigkeit und Widerspruchsfreiheit der Liste.
- NS08 North-Star-Metrik: Definition eindeutig, berechenbar, deterministisch.

## DR (Controlled Dreaming, 8)
- DR01 Traumsynthese-Pipeline: deterministisch bei fixem Seed.
- DR02 Traum-Kandidaten vs Realtrajektorien: Verteilungsabstand gemessen und berichtet.
- DR03 Strukturiertes Sampling vs Random: Evaluationsbedarf (Anzahl Eval.) als Primaermetrik.
- DR04 Traum-Filter: Falschakzeptanz <= 5% bei bekannten Schlechtkandidaten.
- DR05 Replay-Puffer-Integritaet: keine unkommentierte Ueberschreibung.
- DR06 Curriculum-Ordnung: Reihenfolge deterministisch, Signaturen stabil.
- DR07 Traum-Budget: Kostenkonten summen exakt.
- DR08 Drift-Taxonomie D0-D6: jede beobachtete Abweichung genau einer Stufe zugeordnet.

## HV (Harvest, 8)
- HV01 Harvest-Manifest: 10 Pflichtfelder, alle vorhanden oder Ablehnung.
- HV02 Quellen-Glaubwuerdigkeit x/5: Skala angewandt, keine unbewertete Quelle.
- HV03 Feldzaehlung: genau 11 Felder im erweiterten Schema (10 + Provenienz).
- HV04 Duplikat-Erkennung: key-level und content-level getrennt.
- HV05 Konflikt-Markierung: widersprechende Eintraege beide erhalten, kein Silent-Drop.
- HV06 Provenienz-Kette: jede Aussage auf Quelle rueckfuehrbar.
- HV07 Ablehnungsgruende: maschinenlesbar, abgeschlossene Wertemenge.
- HV08 Harvest-Volumen: Budgetgrenze respektiert, Ueberlauf abgelehnt.

## CF (Collective Fusion, 8)
- CF01 Synthetische Fusion-Replikation (AXIOM-Witness): Seed 480720, schwach +Delta_pp, stark -Delta_pp, Richtungsankeraus AXIOM (+26.21 / -9.70).
- CF02 ESS-Ratio bei korrelierter Evidenz: berichtet, Threshold nur deskriptiv.
- CF03 Gruppengewichtung vs naive Mehrheit: kein Vorteil ohne Kalibrierung.
- CF04 Kalibrierungskennzahl: Zielkorridor 0.80-0.90, Wert vor Lauf fixiert.
- CF05 False-Consensus-Waechter: Dominanz einer Gruppe erzeugt Warnung, keine Anpassung.
- CF06 False-Coverage-Rate je Kondition: berichtet (naiv/joint/CI).
- CF07 Robustheit: Ausfall einzelner Stimmen aendert Richtung nicht.
- CF08 Abstimmprotokoll: vollstaendig reproduzierbar (Stimmen + Gewichte + Seed).

## SM (Scalar Reanchor, 8)
- SM01 Reanchor-Formel: K-gewichtete Korrektur, Formel vorab fixiert.
- SM02 Detektionsschwelle 12 Grad: SD-Konsistenz SD = ARW * sqrt(T).
- SM03 Gate NIS: Chi-Quadrat-Grenze 3.841 (df=1) vorab fixiert.
- SM04 Zustands-Property: Determinante des korrigierten Systems < Determinante des Ausgangssystems.
- SM05 Konvergenz: Iterationen bis Restfehler < 1 Grad dokumentiert.
- SM06 NIS-Vergleich mit/ohne Gate: berichtet.
- SM07 Richtungserhalt: Korrekturveraenderung senkt 1^T C 1 (nicht |Det|).
- SM08 Grenzfall K -> 1: Restfehler gegen 2.9 Grad (Analytischer Grenzwert).

## BT (Belief-Tracking, 8)
- BT01 Versionshistorie: jede Mutation erzeugt neue Version.
- BT02 Konfidenz-Scores in [0,1]: Verletzung abgelehnt.
- BT03 Rollback: Returnsprung exakt.
- BT04 Quellen-Anreicherung: provenance-Feld pflicht.
- BT05 Renormierung: nach Merge Summe der Gewichte = 1 (exakte Renormierung, kein Approximationstoleranz-Fenster).
- BT06 Kollision: gleiche (key, version) -> Ablehnung mit Code.
- BT07 Export: Serialisierung roundtrip-stabil.
- BT08 Generationszaehler: erwartet [1, 1, 2] fuer identischen Repeat als neue, nicht als identische Generation.

## Zeugen W13-W15 (Gegenproben zu AXIOM X13-X15, gegen quellenexeakte R48-6-Guard)
- W13 = X13 identischer Repeat: key-level geschuetzt, content-level Duplikat wirkt erneut (bekannter Defekt, Reproduktion erwartet, Generationen [1,1,2]).
- W14 = X14 Ueberschreiben ohne erwarteten Head (CAS-los): Reproduktion erwartet (APPLIED, version hochgezaehlt).
- W15 = X15 invalid Manifest-Eintrag: Reproduktion erwartet (Speichern trotz invalid).

## Retention
- R01: quellenexeakt eingebetteter R48-6-Runner laeuft in-process: 81/81 PASS, Run-SHA ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7 exakt reproduziert (leeres env).

## Seeds
480701 (AXIOM-Fusion-Witness), 480702-480740 Lane-Designs (je Design fix vergeben), Retention ohne Seed (Runner-eigen).

## Reparatur-Politik (wie R48-6)
Lauf 1 = Konstruktionstest. Nur Konstruktionsdefekte der Batterie (falsche Schwellenimplementierung, falsche Feldzaehlung, falsche Erwartung) werden repariert; Befund-Inhalte werden nie an ein gewuenschtes Ergebnis angepasst. Lauf 2 = Praeregistrierter Finallauf; dessen Zahlen sind die berichteten Zahlen. Ein dritter Lauf ist nur bei Infrastrukturfehler erlaubt und muss dokumentiert werden.
