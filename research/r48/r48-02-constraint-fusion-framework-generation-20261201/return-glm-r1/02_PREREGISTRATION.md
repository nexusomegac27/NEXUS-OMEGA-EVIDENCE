# 02 PREREGISTRATION (R48-02, GLM R1)

30 neue Pruefdesigns aus der Order werden 1:1 uebernommen und als preregistrierte Checks implementiert. Kein Design wurde nach Sicht der Ergebnisse geaendert. Erstversiegelung (03) liegt zeitlich vor dem Finalaudit mit den zurueckgehaltenen 9 Mutationen (F-06).

## Constraint-Designs C01..C12 (als T-01..T-12)
| Design | Thema | Check-ID | Positivpartner/Kontrolle |
|---|---|---|---|
| C01 | Negativer Eigenwert typisiert ablehnen | T-01 | indefinite 2x2-Matrix; Reparatur wuerde stillschweigend nullen |
| C02 | Rang-1 mit Unterstuetzung, 1 dof | T-02 | Rang-1-Kovarianz; 3-dof-Skalierung abgelehnt |
| C03 | Transport J P J^T mit Kreuztermen | T-03 | Monte-Carlo-Orakel N=20000 |
| C04 | Quaternion statt Euler-Differenz | T-04 | Wrap-Gegenbeispiel 350 deg / 10 deg |
| C05 | Rang-2-Gravitation (Regression R48-1) | T-05 | Gier-Spur nicht unterstuetzt |
| C06 | Ellipsoid mit korrektem dof | T-06 | chi2_3 vs chi2_2-Defektklasse |
| C07 | Dedup + korrelierte Evidenz | T-07 | Duplikat + rho=0.5-Paar |
| C08 | Keine IID-Signifikanz | T-08 | AR(1)-Block, Lag-1 im AXIOM-Band |
| C09 | Cross-Session-Transfer retrospektiv | T-09 | synthetische 3-Sessions-Statistik |
| C10 | Rahmungs-IDs statt Byteverkettung | T-12 | {100:200|200:250} vs {100:250} |
| C11 | Zeitpruefung int ns / Fenster / Verkettung | T-11 | reversed, out-of-window, 2 kurze Streams |
| C12 | CI-Konsistenz statt ungultiger Union | T-10 | Konfliktfall -> typisierte Ablehnung |

## Visual-Audit-Designs V01..V10 (Check-IDs V-01..V-10, V-11/V-12 als Kontrollen)
- V-01 Amplitudenmutation, V-02 kleine Halbachse, V-03 Ellipsenmittelpunkt, V-04 entfernter UNKNOWN-Marker, V-05 entfernter Massstab, V-06 versetzte Datenluecke, V-08 SVG-Inertheit (kein aktiver Inhalt), V-09 gefaelschte Flags gewaehren keine Freigabe, V-10 typisierte Schnittstellenvertraege (COV_NONE), V-07 Konjunktion der drei Pruefebenen MATH/SEMANTIC/DISPLAY. Kontrollen: V-11 sauberer Match -> RELEASE, V-12 alle 9 AXIOM-Mutationen -> BLOCK.

## Generation-Designs F01..F08 (Check-IDs F-01..F-08)
- F-01 Anforderungs-Freeze mit Zaehler (Denominator 57), F-02 Quellen-Ledger mit Status-Trennung inkl. Verweigerung erfundener API, F-03 Lane A vs B auf identischen Aufgaben, F-04 Ablation C (Vertrauen in eigene Flags -> 9/9 Fehlannahmen), F-05 Status-Trennung im Ledger, F-06 frische gepaarte Audits mit Versiegelungsordnung, F-07 Read-Only-Invarianz, F-08 Replay-Determinismus.

## Regressionen und Pruefkörper
- 12 prior-VIS-Regressionen (VIS-01..VIS-12) aus R48-01, gebunden wiederholt.
- 9 AXIOM-SVG-Mutationen als eigene Pruefkoerper: Jede Mutation wird angewandt, das Manifest wird vom Mutanten NEU versiegelt, der unabhaengige Auditor muss BLOCKEN (Reproduktion des 0/9-Musters unter Korrektur).
- 6 AXIOM-Python-Defektklassen als D-01..D-06.

## Governance-Versprechen
- Maximal 3 Kandidatenrevisionen pro Aufgabe; Kandidat B r00, keine Revisionen benoetigt.
- Erstversiegelung vor Finalaudit; keine neuen bezahlten Aufrufe; keine physischen Geraete; C1_DESCRIPTIVE_ONLY.
