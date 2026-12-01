# R48-01 GLM R1 Return: Gegenprobe doppelte Evidenz (FUS-01 bis FUS-04)

## Modell

Skalares Bayesian-Update: Prior `theta ~ N(0, 1)`, Beobachtung `x ~ N(theta, 1)`. Die geometrische/dynamische KI-Ausgaben und die orientierungsbezogenen Ausgaben duerfen nicht als unabhaengig angenommen werden, wenn sie aus denselben Kamerabildern stammen (Anhang, Abschnitt 6.2).

## Ergebnisse

| Fall | Posteriorvarianz | Bewertung |
| --- | --- | --- |
| Eine Beobachtung | 0,5 | korrekt (FUS-01) |
| Identische Beobachtung doppelt gezaehlt | 1/3 | **Scheinsicherheit, ungueltig** (FUS-02) |
| Dieselbe Evidenz dedupliziert | 0,5 | korrekt (FUS-02) |
| Zwei UNABHAENGIGE Beobachtungen | 1/3 | zulaessig, aber strikt an Unabhaengigkeit gebunden (FUS-03) |

## Korrelationskontinuitaet (FUS-04)

Zwei Beobachtungen mit Varianz 1 je und Korrelation rho: `Var = 1/(1 + 2/(1+rho))`.

| rho | Posteriorvarianz |
| --- | --- |
| 0 | 0,3333 |
| 0,5 | 0,4286 |
| 0,9 | 0,4872 |
| 0,999 | 0,4998 |
| -> 1 | -> 0,5 (Dedup-Limit) |

Der stetige Uebergang bestaetigt: 1/3 ist kein Fehler an sich; es wird genau dann ungueltig, wenn dieselbe Evidenz zweimal gezaehlt wird. Mit rho->1 verschwindet der Scheingewinn.

## Konsequenz fuer NEXUS-VIS (VIS-06)

- Ein kleiner werdendes Unsicherheitsellipsoid darf nicht durch Mehrfachverwendung derselben Evidenz kuenstlich erzeugt werden.
- Falsifikator: Renderer, der identische Evidenz doppelt einfaedelt, schrumpft die Achse um `1/sqrt(2)` und wird geflaggt; deduplizierender Renderer besteht.
- Das ist die visuelle Entsprechung der Claim-Promotion-Blockade: ungekaufte Sicherheit ist keine Sicherheit.

## Querverweis

- Anhang, Abschnitt 6.2 (0,500 gegen 0,333).
- Issue #55, Kommentar 7318481602: „Synthetic scalar duplicate evidence naive P=1/3 vs dedup1/2".
- GUM-Methodik als Grundlage fuer eine wissenschaftlich begruendete `R = Cov(eps)`-Beschreibung; keine Ableitung von Varianztermen aus Modellvertrauen, Medianfehlern oder Residuen ohne explizites Messmodell.
