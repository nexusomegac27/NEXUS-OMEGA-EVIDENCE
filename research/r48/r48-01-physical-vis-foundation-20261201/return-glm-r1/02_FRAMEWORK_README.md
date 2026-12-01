# R48-01 GLM R1 Return: Framework-README

## Zweck

Der Runner (`12_RUNNER.js`) fuehrt 53 vorab registrierte Pruefungen (Prereg) zum R48-01-Grundlagenforschungsauftrag aus. Er ist reines JavaScript ohne I/O, ohne Netzwerk und ohne Zufall aus der Umgebung; alle synthetischen Daten stammen aus einem fest verdrahteten LCG.

## Entrypoint

```js
new Function(runnerSource + '\nreturn { run_r48_1 };')().run_r48_1()
```

Ergebnis: `{ record, checks }` mit `record.acceptance = 'ALL_PREREG_CHECKS_PASS'` bei 53/53 PASS.

## Modulkarte (53 Checks)

| Modul | Anzahl | Inhalt |
| --- | --- | --- |
| FW | 9 | Framework-Selbstbeschraenkung (Determinismus, Typisierung, kein I/O, Custody 0 Writes, C1-Deckel, kein Merge) |
| INT | 7 | Intake (Anhang-Hash, Root-Identitaet, Forschungsdokumente, Issue-#55-Anker, Parent-Kette, Lane-Trennung, NEXT_ALLOWED_DELTA) |
| GRAV | 4 | Gravitationsbeobachtbarkeit: Rang 2, Kernraum = Gravitationsachse, Gegenprobe, Reproduktion der Anhang-Befunde |
| COV | 5 | Chi-Quadrat-Quantil, 1-Sigma-Masse, Achsenkonsistenz P02b, RFC-7459-Negativkontrolle, In-Sample-Vorbehalt |
| FUS | 4 | Doppelte Evidenz: 0,5 / naiv 1/3 ungueltig / unabhaengig 1/3 zulaessig / Korrelationskontinuitaet |
| VIS | 12 | VIS01 bis VIS12 als lokale Falsifikationsdesigns mit Falsifikator und Positivpartner |
| WIT | 4 | Physical Covariance Witness 001 (Aggregate-Konsistenz) und Scope-Beschraenkung |
| SMT | 2 | 50ms-Kantenluecken-Gate-Logik 0/4; 26-Luecken-Anzahl als nicht aus Aggregaten verifizierbar registriert |
| GATE | 2 | G_VIS-Konjunktion; Lane-Unabhaengigkeit |
| EVID | 4 | Evidenzklassen, Promotions-Schutz, kein Stale-Smoothing, keine Render-Rueckschreibung |

## Determinismus

Zwei Laeufe in derselben Umgebung ergeben byte-identische Records und Check-Listen (`FW-08`). Der Run-Rekord (`13_RUN_RECORD.json`) ist zeitfrei; Zeitstempel stehen ausschliesslich in `19_REPRODUCIBLE_ENTRYPOINT_AND_LOGS.md`.

## Prüfphilosophie

Jeder pruefbare Befund des Anhangs wird als Falsifikator mit Positivpartner gebaut: Die falsche Variante muss erkannt werden, die korrekte muss bestehen. Nicht aus Rohdaten reproduzierbare Aggregate (privat) werden als `AGGREGATE_CONSISTENCY_ONLY` beziehungsweise `NOT_VERIFIABLE_FROM_AGGREGATES` registriert und niemals als eigene Messung ausgegeben.
