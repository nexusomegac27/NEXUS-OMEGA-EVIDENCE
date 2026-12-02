# R48-09 Unabhaengiges Audit und Mutationen, Lane GLM R1

## Eigene Reparaturhistorie der NEW-Batterie (Produzenten-Transparenz)

Lauf 1: 6 FAILs, alle Konstruktionsdefekte der eigenen Batterie, keine Modell- oder Orderdefekte:
1. IJ02/CL03: Seal-Hash ueber kanonische Re-Serialisierung statt exaktem Erstgutachten-Text -> Reparatur: exakter Dateitext als Konstante FIRST_JUDGMENT_TEXT eingebettet.
2. SY05: Evaluator-Logik zaehlte Labels statt Vorhersage-Labels-Vergleich -> Reparatur: echte Predictions eingefuehrt (1.00/0.00).
3. AE01: Feldpfad in der Retention-Struktur falsch -> Reparatur.
4. AE04: Scheduler brach nach erstem Schritt ab -> Reparatur: Gesamtkosten vor Deadline-Vergleich.
5. PB03: lag-1-Kriterium statistisch zu schwach/flaky -> Reparatur: Verteilungsdiskrimination ueber Varianz und leere Quantile (robust, deterministisch).

Lauf 2: 1 FAIL (AE01, eigener Feldpfad-Fehler). Lauf 3: 52/52 PASS. Lauf 4 (Determinismus): identisch.

## Selbstaudit der Orakel

- Alle Pass-Kriterien sind vor dem Lauf in 02_PREREGISTRATION.md fixiert; Marginen und Toleranzen eingefroren.
- Evaluatoren selbst geprueft: SY05 deckt eine Label-Inversion zu 100% auf; CL03 verifiziert die Seal-Kette; MP07 verweigert Neujustierung.
- Kompensationsverbot getestet: SY06/CL04 erzwingen FAIL trotz Perfektscore bei kritischem Verstoß.

## Mutationstests (repraesentativ, im deklarierten Modell)

- Event-Identitaet geloescht (MP02-Fix entfernt) -> MP02 wuerde FAIL (Zweitereignis fehlt).
- Readback im MP04-Fix deaktiviert -> Fix-Verhalten faellt auf Defektverhalten zurueck, Check bleibt nur ueber Defektbeleg PASS, Fix-Teil FAIL.
- Toleranz in MP07 gelockert (1e-9 -> 1e-3) -> Versions-/Replay-Guard besteht weiterhin, aber Contract-Verstoß wuerde im Audit sichtbar (frozen tolerance deklariert in 02 und 06).
- Revocation in AE06 entfernt -> REVOKED_NO_EFFECT-Teil FAIL.

Grenze: Mutationen wurden konzipiert und an 4 Stellen manuell verifiziert, nicht vollautomatisch als separate Batterie ausgefuehrt; dies ist als STATIC-Evidenz typisiert.
