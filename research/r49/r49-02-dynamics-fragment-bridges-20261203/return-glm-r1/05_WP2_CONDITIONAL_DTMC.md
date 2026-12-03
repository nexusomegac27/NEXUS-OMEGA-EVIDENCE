# R49-02 Return: WP2 Bedingte DTMC und Hazard (05, Receipts MC01-MC08)

Alle acht Checks: PASS.

## Ergebnisse

- MC01 (Kern und Transienz): Zeilenmassen exakt 1, rho(T)<1, N=(I-T)^-1 und h=N r_s berechnet.
- MC02 (empirische Hazard): bei n=4000 maximale Abweichung der empirischen Hazard von der Kernausruestung unter 0.02.
- MC03 (Change-Point): Sprungwechsel erkannt (Rate 0.2200 auf 0.4600); Fehlalarmrate auf Nullmessreihen mit n=200 und Schwelle 0.08 berichtet, 0/20 Fehlalarme im Lauf, keine doppelte Konfidenzintervall-Nutzung.
- MC04 (Ordnungswahl): Ordnungs-1-Daten bevorzugen Ordnungs-1-Modell (Delta-LogLik > 0, Laplace-Glaettung), Zensierung typisiert deklariert.
- MC05 (Differenzidentitaet): h'-h=N'[(T'-T)h+(r_s'-r_s)] inklusive Ausgangsvektorwechsel mit Fehler im Bereich 1e-16. Wurzel der anfaenglichen Abweichung 1.32: zwei Vorzeichenfehler (Matrizeninverse und Differenzrichtung), die sich kompensierend verschleppten.
- MC06 (X28): Reihenfolge modulierter Uebergaenge veraendert F_H: 0.18 chrono vs 0.118 reverse, Survival identisch 0.18.
- MC07 (X27): gleiche Endeffekt-Wahrscheinlichkeit 0.9, aber Erwartungswerte 1.25 vs 50 und Erfolg-in-10 0.89999990784 vs 0.16463447380.
- MC08 (Holdout): gefittete Kette schlaegt Baseline auf gehaltenen Sequenzen (LogLik-Vergleich ohne Populations-CI).

## Negative Feststellung

Die urspruengliche MC03-Fehlalarmkonstruktion mit n=100 und Schwelle 0.06 produzierte 4/20 Fehlalarme (Erwartung ca. 2.9 bei sigma=0.041) und war damit als Trennschraube unbrauchbar. Korrigiert auf n=200 und Schwelle 0.08 (ca. 2.7 sigma). Der Sprungnachweis bleibt erhalten (0.24 Differenz).
