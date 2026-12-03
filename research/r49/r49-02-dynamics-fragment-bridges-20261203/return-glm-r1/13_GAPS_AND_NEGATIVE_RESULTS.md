# R49-02 Return: Luecken und negative Ergebnisse (13)

## Ehrliche Luecken

1. Anchors A-D: nur Hashes deklariert, Quellbytes NOT_AVAILABLE. Inhaltliche Unabhaengigkeit der Anchor-Quellen nicht pruefbar.
2. Kein unabhaengiger Custodian (VA04): INDEPENDENT_CUSTODIAN=NOT_ESTABLISHED, Produzent=Gutachter in dieser Lane. Offen fuer AXIOM-Adjudikation.
3. Kein echtes SQLite / kein Geraet: X20 und die Migrationschecks sind LOCAL_PERSISTENT_EMULATION; physische Arbeit NOT_RUN_RESOURCE. MP07 ist ein deklarierter Vertrag, kein Geraetenachweis.
4. SMT-Beweise: 0 von 4. Kein formaler Beweis in dieser Lane; alle Aussagen C1_DESCRIPTIVE_ONLY.
5. Quellenpins nicht unabhaengig aufgeladen: die Register-Pins stammen aus dem Order-Text; kein Web-Zugriff im Prueflauf. KC-UKF-Import gesperrt, MA-UKF-Lizenz offen.
6. GLM-R0-Quellrunner nicht verfuegbar; alle R0-Bezugnahmen bleiben Rekonstruktionen.
7. Seeds sind fest gewaehlt und offen dokumentiert; die Simulationen sind deterministisch, aber die Seed-Wahl ist eine Freiheitsstelle des Gutachters.
8. Der First-Seal-Wert wurde nach Padding-Fix neu berechnet (c05760fe...). Der urspruenglich notierte Wert war mit dem defekten Padder entstanden. Das Ereignis ist in 00 offengelegt; die Inhaltsidentitaet der versiegelten Datei ist gewahrt.

## Negative Ergebnisse (Receipt VA06, erweitert)

1. Amplitude bestimmt keine eindeutige Kovarianz (X26): identische Amplitude, Varianz 0 vs 1.
2. Stabilitaet ist nicht kompositionsmonoton (X25): einzeln stabil, Paar rho=1.4571>1; Dwell rettet nur die Instanz.
3. Wiederholung ist nicht Unabhaengigkeit (VA03): Wilson-CI ueber 13 eindeutige Faelle deutlich breiter als ueber 273 Duplikate; Populations-CI aus Duplikaten verboten.
4. Durchschnitts-T-Ersetzung ist unzulassig (BR02): geordnete Bewertung mit Onset unterscheidet sich messbar.
5. Amplitudenschranke allein ist unzureichend (DY03): gleiche Amplitude, Energie 500 vs 1.
6. Huber-Gating allein zerstoert Manoevertracking (UK06): robuste R benoetigt adaptive Q.
7. Innovationsanalyse allein identifiziert Bias vs Varianz nicht (UK03): Anker oder Truth erforderlich.
8. FRC-841.100-Benchmark unbelegt: Quarantaene bleibt bestehen.

## Nicht-Spruenge

Kein R49-03-Autostart (R49_03_AUTOMATIC_START=NO). Kein Cursor-Handoff ohne Operator-Freigabe (CURSOR_NEW_ACTION=NONE). Keine Adoption (AUTOMATIC_ADOPTION=NO). TRUTH_AUTHORITY=NONE.
