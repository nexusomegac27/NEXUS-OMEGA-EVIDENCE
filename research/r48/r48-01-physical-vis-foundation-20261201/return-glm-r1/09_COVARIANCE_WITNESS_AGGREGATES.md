# R48-01 GLM R1 Return: Physical Covariance Witness 001 (WIT-01 bis WIT-04)

## Was der Witness ist (und was nicht)

Der Witness ist die empirische 3D-Kovarianz der ACC-Werte der Session P02b (11.991 ACC-Ereignisse), berechnet von AXIOM aus den physischen Rohdaten (privat). Diese Rueckgabe **rechnet die Kovarianz nicht nach** (Rohdaten nicht bei GLM) und prueft stattdessen die **Aggregate-Konsistenz** der publizierten Werte untereinander und mit der Ellipsoid-Mathematik.

## Publizierte Werte (Issue #55, Kommentar 7318481602)

- Eigenwerte: 1.7894109387196843e-5, 1.9917102245554687e-5, 7.389154129096381e-5 (m/s^2)^2.
- Gaussian-95-Achsen: 0.01182529475 / 0.01247584605 / 0.02403002891 m/s^2.
- In-Sample: 94.9128513 Prozent; Retrospektiv (erste zu zweiter Haelfte): 97.9983319 Prozent.

## Konsistenzpruefungen

| Pruefung | Ergebnis |
| --- | --- |
| `a_i = sqrt(7.8147279 * lambda_i)` reproduziert die drei Achsen (Tol 5e-10) | MATCH (CHI2-03) |
| Hochpraezise Achsen runden auf Anhang-Tabelle 0,01183/0,01248/0,02403 | MATCH (WIT-03) |
| In-Sample-Werte innerhalb +-0,6pp von 95 Prozent | bestanden, aber NOT_CONFIRMATORY (COV-05) |
| Richtungsabhaengigkeit der Streuung (kleinste zu groesster Achse Faktor ca. 2,03) | deskriptiv dokumentiert |

## Scope-Beschraenkung (WIT-04)

- Die Kovarianz beschreibt die Streuung der Beschleunigungswerte. Sie ist keine Positions-, Haltungs- oder Koerperunsicherheit.
- `BODYTWIN_VALIDATED = NO`, `PHYSICAL_Q_R = NOT_ESTABLISHED`, `PHYSICAL_NIS_NEES = NOT_COMPUTED` bleiben unverändert.
- Die bedingte Gauß-Skalierung bei 95 Prozent setzt einen 3D-Normalzustand voraus; diese Annahme ist selbst Forschungsgegenstand, nicht Ergebnis.

## P02c und P02d

Fuer P02c (0,01163/0,01254/0,02365) und P02d (0,01155/0,01245/0,02792) sind keine Eigenwerte publiziert; die Achsen werden daher nur als Anhang-Aggregate uebernommen, ohne Rekombinationspruefung. Ehrlich registriert.
