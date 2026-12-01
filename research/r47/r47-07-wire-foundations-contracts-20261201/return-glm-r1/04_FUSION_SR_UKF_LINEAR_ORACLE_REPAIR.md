# 04_FUSION_SR_UKF_LINEAR_ORACLE_REPAIR — R47-07 (GLM-R1-Lane) — 2026-12-01

## Ausgangslage (AXIOM-Zwischenadjudikation R47-06)

AXIOM hatte den gelieferten SR-UKF gegen ein unabhängiges analytisches Ein-Schritt-Kalman-Orakel geprüft und gemessen (dt = 80 ms):

| Verfahren | Posterior-Kovarianz P11 |
| --- | --- |
| Analytisches KF-Orakel | 0,51799228 |
| Gelieferte Kovarianzform | 0,51799228 |
| Gelieferter SR-UKF | 0,50347208 |

Maximale absolute Abweichung über die Kovarianzmatrix: 0,04629285. Diagnose aus der Quellprüfung: anderer Zustandsübergang im SR-Pfad, fehlendes Prozessrauschen in den Mess-Sigma-Punkten, als "Joseph" beschriftete einfache Kovarianzsubtraktion, Array-Broadcasting-Defekt. Einordnung: hybrider Square-Root-Kandidat, `SR_UKF_LINEAR_ORACLE = FAIL`; die isolierte Cholesky-Downdate-Komponente war dagegen reproduzierbar (`SCOPED_PASS`).

## Reparaturansatz

Generischer, orakelexakter SR-UKF (Sigma-Punkte, QR-Orthonormalisierung über Householder, Cholesky-Rank-1-Update/Downdate) auf dem definierten Shared-Bias-Modell (x = [Position, Bias], F = [[1, dt], [0, 1]], H = [1, 0]), validiert gegen einen analytischen Joseph-Form-Kalmanfilter auf identischen Daten. Prozessrauschen Q aus der Van-Loan-Blockmatrix ([Van Loan 1978](https://www.semanticscholar.org/paper/Computing-integrals-involving-the-matrix-Loan/6ceff7123e7e666c271a85b161e7993789dffb9d)); SR-UKF-Architektur nach [van der Merwe & Wan 2001](https://www.semanticscholar.org/paper/The-square-root-unscented-Kalman-filter-for-state-Merwe-Wan/ac3ccaf58ba543fd8d7b787cf939e55345b1659f) und [Carlson 1973](https://www.semanticscholar.org/paper/Fast-triangular-formulation-of-the-square-root-Carlson/090989ac3bacf307e3bf7e9a22e145506d9af9b0).

## Accepted-Run-Ergebnisse (10/10 PASS)

| Witness | Befund | Wert |
| --- | --- | --- |
| FUS07-01 | Linear-Orakel-Exaktheit, Seed 479101, 60 Schritte | max ΔP = 2,8e-17 (Grenze 1e-9) |
| FUS07-02 | Multi-Seed 479102..479111, je 40 Schritte | worst ΔP = 3,1e-16 |
| FUS07-03 | Mutant: anderer Zustandsübergang (dtAlias 0,02) | ΔP = 0,1638; Matrix-Hash-Mismatch → TRANSITION_MISMATCH |
| FUS07-04 | Mutant: Mess-Sigma-Punkte ohne Prozessrauschen | ΔP = 2,5e-3 → erkannt |
| FUS07-05 | Mutant: "fake Joseph" (Subtraktion + Symmetrisierung) | algebraisch äquivalent für Skalarmessungen (Δ = 5,6e-17) → Defektklasse METHOD_MISLABELING |
| FUS07-06 | Mutant: Broadcasting-Defekt (2×2 statt Vektor) | getyptes DIMENSION_MISMATCH, fail-closed |
| FUS07-07 | Update/Downdate-Rundtrip auf chol([[2,0.3],[0.3,1]]) | 4,4e-16; Negativgewichts-Routing dokumentiert |
| FUS07-08 | Downdate nahe Singularität | getyptes NON_PD_FAILURE, kein Blind-Jitter |
| FUS07-09 | Momentenorakel (α=1, β=2, κ=0) | x²→2 (exakt); x³→1 statt 15; x1·x2→0 statt 1 — AXIOM-Falsifikation reproduziert |
| FUS07-10 | Genuine vs Hybrid | genuine 2,8e-17 (GENUINE_SR); Hybrid 0,0941 (HYBRID_SQUARE_ROOT_CANDIDATE) |

## Materielle Reparaturerkenntnis (D-04)

Die ursprüngliche Implementierung baute die Sigma-Punkte aus den ZEILEN der unteren Dreiecksmatrix S statt aus den SPALTEN. Zeilenweise Konstruktion ergibt SᵀS statt SSᵀ = P und erzeugt exakt die Klasse von Orakelabweichungen, die AXIOM am gelieferten SR-UKF gemessen hat (Posterior-Kovarianz systematisch daneben, hier bis 0,27 in der Kreuzkovarianz). Nach Spalten-Korrektur ist der Filter auf dem linearen Modell exakt orakelidentisch (≤ 3,1e-16). Damit ist der AXIOM-Befund `SR_UKF_LINEAR_ORACLE = FAIL` im Replikat auf eine konkret benennbare, reparierbare Ursache zurückgeführt.

## Neue wissenschaftliche Ausschärfung (FUS07-05)

Für Skalarmessungen gilt P − K·Pxzᵀ = P − K·S·Kᵀ exakt: die "einfache Subtraktion + Symmetrisierung" ist algebraisch DIE Joseph-Form. Gemessen: Δ = 5,6e-17 (nur Fließkomma-Rundung). Der von AXIOM dokumentierte Defekt ("angeblich Joseph-Update, tatsächlich einfache Subtraktion") ist deshalb eine Methoden-Fehlbeschriftung (integritätsrelevant), kein numerischer Divergenzbefund. Für Vektormessungen und in extremen Konditionen bleibt die Joseph-Form die numerisch überlegene Referenz ([FM 2019, Quantitative Verification of Numerical Stability for Kalman Filters](https://www.prismmodelchecker.org/papers/fm19kf.pdf)).

## Grenzen

- Gilt für das definierte lineare 2D-Modell; keine Aussage über beliebige Modelle (FUS07-09 zeigt, dass UKF-Näherungen modellabhängig scheitern können).
- Synthetische Sandbox, deterministische Generatoren (D-REP); kein numpy/PCG64-Vergleichslauf.
- Kein physischer Bezug; PHYSICAL_NIS_NEES = NOT_COMPUTED; keine Q/R-Identifikation.
