# R49-02 Return: WP3 Kovarianz und UKF (06, Receipts UK01-UK08)

Alle acht Checks: PASS.

## Ergebnisse

- UK01 (X26): identische Amplitude 1, Varianz 0 (konstant) vs 1 (alternierend); ISS-Restwert nach 100 Schritten 0.499999999898 gegen Schranke 0.5.
- UK02 (Diskretisierung): exakte Skalarform Qc(1-exp(-2 lam dt))/(2 lam) vs naive Uebergabe Qc*dt; relativer Fehler im O(dt)-Bereich, exakte Variante kleiner.
- UK03 (Bias vs Varianz): Drift-Szenario mit Anker; Tracker mit kleiner Q lagert nach, Innovationsmittelwert zeigt systematische Verschiebung. Identifizierbarkeit aus Innovationen allein: nein (typisiert). Beide Modellvarianten passen die Innovationsvarianz an.
- UK04 (PSD-Erhalt): D Q0 D^T + eps I erhaelt Kreuzglieder exakt 1.6, Hadamard-Produkt loescht sie auf 0; PSD bleibt erhalten (minEig 0.3078 > 0). Korrektur: die Pruefung verglich zuvor 1.601, die eps-Addition betrifft aber nur die Diagonale.
- UK05 (Nominal bei delta=0): erzwungene Null verfaelscht Nominal-Q; Abweichung von Nominal mit Einheiten ist die korrekte Formulierung.
- UK06 (statisch vs adaptiv vs robust): Manoeverburst ab t=100: adaptives Q (RMSE 0.1173) schlaegt statisches Q (0.4961). Huber-Gate (0.3/|innovation|) daempft die Ausreisserspitze bei t=150 und bleibt mit adaptivem Q kombiniert unter 0.35. Korrektur: Huber-Gating ohne adaptive Q kompensiert auch legitime Manoever-Innovationen und verschlechtert den RMSE auf 1.24; robuste R und adaptive Q sind hier gemeinsam zu nutzen.
- UK07 (Fake-Konsistenz): aufgeblahte Q senkt NIS unter die untere Chi-Quadrat-Grenze; Modellfehler wird als Konsistenz fehlgelesen.
- UK08 (korrelierte Sensorstoerung, rho=0.8): Unabhaengigkeitsannahme blaehrt NIS; Kompensation (+2*0.8*0.0625 in S, Gewinn 0.1) senkt NIS in Richtung Erwartung.

## Grenzen

Kein echtes Geraet, keine echten Sensorplaene; alle Filter sind Skalar- bzw. 2x2-Emulationen mit deterministischen Seeds. NEES/ NIS-Aussagen gelten fuer diese Emulationen, nicht fuer Produktcode.
