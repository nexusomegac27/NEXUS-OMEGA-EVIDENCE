# R48-01 GLM R1 Return: Physisches Fundament, deskriptiv (WIT-01, WIT-02, SMT-01, SMT-02)

## Status des physischen Roots

Der Root (5.211.407 B, SHA-256 `b97a3edf...077eb35`, 63/63 CRC, 62/62 Manifest) wurde von AXIOM unabhaengig verifiziert; die Rohdaten sind privat und wurden hier **nicht** rehasht. Alle Zahlen dieses Kapitels sind daher Aggregate aus Issue #55, Kommentar 7318481602, deren **interne Konsistenz** geprueft wird.

## Sessions und Abdeckung

| Session | Soll | ACC-Spanne | GYRO-Spanne | ACC n | GYRO n |
| --- | --- | --- | --- | --- | --- |
| P01 | 30 s | 29,960 s | 29,860 s | 3.002 | 2.991 |
| P02b | 120 s | 119,682 s | 119,602 s | 11.991 | 11.862 |
| P02c | 120 s | 119,971 s | 119,892 s | 12.019 | 11.855 |
| P02d | 120 s | 119,563 s | 119,493 s | 11.979 | 11.883 |

- Summe ACC+GYRO = 77.582 Ereignisse (WIT-02, reproduziert).
- Abdeckung: 359,216527821/360 = 99,782368839 Prozent neu gegenueber 195,911971494/360 = 54,419992 Prozent historisch; Delta +45,362377 Prozentpunkte (WIT-01, reproduziert). Deskriptiv, keine kausale Aussage ueber Codeaenderungen.

## SMT-50ms-Kantenluecken-Gate (SMT-01)

| Session | Lead (ms) | max. innere Luecke (ms) | Trail (ms) | Gate |
| --- | --- | --- | --- | --- |
| P01 | 136,0 | 20,0 | 3,8 | FAIL |
| P02b | 105,0 | 59,9 | 292,7 | FAIL |
| P02c | 108,1 | 69,9 | 0,4 | FAIL |
| P02d | 106,6 | 50,0 | 400,7 | FAIL |

Gate-Logik (Lead <= 50 UND inner <= 50 UND Trail <= 50, je Session, ACC/GYRO joint): **0 von 4 bestanden.** Die Pilotgrenze wird nicht nachtraeglich gelockert; die Abweichungen sind Forschungsgegenstand.

- SMT-02: Die Gesamtzahl von 26 inneren GYRO-Luecken ueber 50 ms ist aus den Aggregaten **nicht verifizierbar** (nur Session-Maxima publiziert). Registriert als `NOT_VERIFIABLE_FROM_AGGREGATES`.
- Lead-Zeiten sind aus monotoner Deadline minus Soll-Dauer rekonstruiert; ein separat gebundener tatsaechlicher Startreceipt fehlt (Material Restlimit, Anhang 10.1).

## Negative Versuche (erhalten, nicht ersetzt)

- `P01_NEG_EMPTY`: fehlerhafte Versiegelung nach Prozessneustart, trunkiertes GZIP, 3.604 lesbare Ereignisse.
- `P02a`: falsche Profilkennung (P02 statt SMT-P02), Rueckfall auf ca. 30 s, 5.998 Ereignisse.

## Material Restlimit (aus Anhang 10.1, unveraendert uebernommen)

APK und Quellcode-Diff fehlen; `source_build` in lokalen Messsiegeln leer; keine per-Sensor-Drain-/Restore-Nachweise; terminaler Zustandsreceipt referenziert historische R46-Session; produktive Agent-Border-Aktualisierung fehlt. Diese Luecken zaehlen nicht als bestandene Integrationspruefungen.
