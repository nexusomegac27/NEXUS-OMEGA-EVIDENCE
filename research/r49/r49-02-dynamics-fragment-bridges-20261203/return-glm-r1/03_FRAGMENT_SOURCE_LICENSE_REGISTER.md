# R49-02 Return: Fragment-, Quellen- und Lizenzregister (03)

## Atomare Fragmentvertraege (12)

Jedes Fragment mit Eingabe, Ausgabe, Einheiten, Annahmen und Falsifikator (Receipt FR04):

1. FRAG-ISS: |x[k]|<=|a|^k|x0|+delta(1-|a|^k)/(1-|a|), Amplitude, |a|<1
2. FRAG-SATFB: u=clip(-x,-u_max,u_max), Stellgroesse
3. FRAG-DTMC-N: N=(I-T)^-1, h=N r_s, Wahrscheinlichkeit/Schritte
4. FRAG-DIFFID: h'-h=N'[(T'-T)h+(r_s'-r_s)], Wahrscheinlichkeit
5. FRAG-QSCALE: Q=D Q0 D^T + eps I, Kovarianz
6. FRAG-VANLOAN: Qd via Matrixexponential-Integral, Kovarianz pro Schritt
7. FRAG-DWELL: stabil falls mu*exp(-a*tau)<1, dimensionslose Multiplikator
8. FRAG-CAS: MUST/MAY/FORBID/UNKNOWN + tatsaechliche Wirkung
9. FRAG-ENVELOPE: E-Menge oder typed empty/unknown
10. FRAG-HAZARD: empirische Hazard-Funktion mit deklarierter Zensierung
11. FRAG-SALTATION: Sensitivitaetsmatrix S an Sprungmap
12. FRAG-NEES: NEES nur mit bekannter Truth

## Quellen- und Lizenzregister (10 Eintraege, Receipt FR03)

| ID | Pin | Lizenz |
| --- | --- | --- |
| SontagWang1995 | doi.org/10.1016/S0167-6911(94)00050-6 | Artikel: Verlag; Mathematik: oeffentliches Faktum |
| SontagIngalls2002 | doi.org/10.1016/S0016-0032(02)00022-4 | Artikel: Verlag; Mathematik: oeffentliches Faktum |
| TraceToChain | arXiv:2604.24579v1 | Artikel: CC BY 4.0; Code: separiert |
| RAUKF | doi.org/10.3390/s18030808 | Artikel: Open Access (Sensors) |
| KC-UKF | zenodo.org/records/19506045 v0.1.0 | Code: Import erst nach Lizenzpruefung (gesperrt) |
| MA-UKF | arXiv:2603.04360v1 | Artikel: arXiv-Lizenz zu verifizieren |
| HKB1985 | doi.org/10.1007/BF00336922 | Artikel: Verlag |
| BrinkPNAS2024 | doi.org/10.1073/pnas.2400687121 | Artikel: CC BY-NC-ND; Datensatz separiert |
| SaltationKong | arXiv:2306.06862 | Artikel: arXiv |
| FRC841100 | NOT_LOCATED | QUARANTINED |

Hinweis: Diese Pins wurden aus dem Order-Text uebernommen und NICHT unabhaengig aufgeladen (kein Web-Zugriff im Prueflauf). Offene Publikation ist keine Code-Lizenz. KC-UKF-Import bleibt bis zur Lizenzpruefung gesperrt.

## Abhaengigkeitsgraph (Receipt FR05)

11 typisierte Kanten (SOURCE_SUPPORTS, VERIFIED_BRIDGE, ASSUMPTION_REQUIRES, HYPOTHESIZED_BRIDGE, INCOMPATIBLE) ueber Fragment-, Quellen- und X22-Knoten. Zyklusfreiheit per DFS geprueft: cycles=false. Alle Kantenendpunkte existieren im Knotenraum. Keine leere Kante.

## Ersetzbarkeit (Receipt FR06)

Jedes Fragment hat eine deklarierte Alternativimplementierung oder typisiertes N/A (12/12), u.a. exakte closed-form Bound, Monte-Carlo-First-Passage, brute-force h-Rekombination, multiple Lyapunov-Funktionen, Coverage-Check. Offline-Faehigkeit gilt fuer die mathematischen Fragmente.
