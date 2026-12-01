# R48-01 GLM R1 Return: Mathematische Evidenz Kovarianz und Ellipsoide (COV-01 bis COV-05)

## 1. Chi-Quadrat-Grundlagen

- CDF mit 3 Freiheitsgraden: `F(x) = P(3/2, x/2)` (regularisierte untere unvollstaendige Gammafunktion, Serie mit 1e-15 Abbruchkriterium).
- Quantil per Bisektion (200 Iterationen).
- `chi2_{3;0.95} = 7.8147279...` (COV-01, Tol 1e-5; Anhang nennt ca. 7,8147).
- `F(1) = 0.198748...`: Ein unskaliertes 1-Sigma-Ellipsoid enthaelt im idealisierten 3D-Gauss-Modell rund 19,87 Prozent der Wahrscheinlichkeitsmasse (COV-02; Anhang: 0,198748).

## 2. Achsenformel und Witness-Konsistenz

`a_i = sqrt(chi2_{3;0.95} * lambda_i)` fuer vollrangigen 3D-Normalzustand.

Reproduktion aus den in Issue #55 (Kommentar 7318481602) publizierten P02b-Eigenwerten:

| lambda_i ((m/s^2)^2) | publizierte Achse (m/s^2) | berechnete Achse (m/s^2) |
| --- | --- | --- |
| 1.7894109387196843e-5 | 0.01182529475 | 0.011825294... (MATCH, Tol 5e-10) |
| 1.9917102245554687e-5 | 0.01247584605 | 0.012475846... (MATCH, Tol 5e-10) |
| 7.389154129096381e-5 | 0.02403002891 | 0.024030029... (MATCH, Tol 5e-10) |

Die hochpraecisen Achsen runden exakt auf die Anhang-Tabelle (P02b: 0,01183 / 0,01248 / 0,02403; WIT-03).

## 3. RFC-7459-Negativkontrolle (COV-04)

Die im Forschungsdokument angefuehrte RFC-7459-Achsenformel besitzt eigene Unabhaengigkeits- und Verteilungsannahmen. Negativkontrolle: Werde jede Achse einzeln mit ihrem 95-Prozent-Quantil skaliert (unabhaengige Achsen), ergibt die gemeinsame Abdeckung der Box unter Unabhaengigkeit `0.95^3 = 0.857375`, nicht 0,95. Die gemeinsame Gauss-Ellipsoidformel und die per-Achsen-Rechtecksformel sind daher nicht austauschbar; der Anhang warnt zu Recht vor Gleichsetzung.

Quelle: RFC 7459 (IETF, Februar 2015), „Representation of Uncertainty and Confidence in the Presence Information Data Format Location Object"; im Source-Register mit Vertrauensnote gefuehrt.

## 4. In-Sample-Vorbehalt (COV-05)

Die In-Sample-Anteile innerhalb der modellierten 95-Prozent-Ellipsoide liegen bei 94,91 Prozent (P02b, Praezisionswert 94.9128513), 94,77 Prozent (P02c) und 94,73 Prozent (P02d), Retrospektiv (erste zu zweiter Haelfte) 97.9983319 Prozent. Weil dieselben Daten die Kovarianzen erzeugten, ist dies **keine unabhaengige Bestaetigung der Kalibrierung**. Der Check verlangt die Kennzeichnung NOT_CONFIRMATORY; erst R48-3 (ungeoeffnet) koennte unabhaengige Gegenproben bringen.

## 5. Scope

Die Kovarianz beschreibt die Streuung der aufgezeichneten Beschleunigungswerte (deskriptiv, empirisch, P02b mit 11.991 ACC-Ereignissen). Sie ist keine Positions-, Haltungs- oder BodyTwin-Unsicherheit und begruendet keine physische Q/R (NOT_ESTABLISHED), keinen NIS/NEES (NOT_COMPUTED).
