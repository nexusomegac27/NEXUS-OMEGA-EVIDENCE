# 03 · R8-A — Modellgebundene Prozesskovarianz und Filterintegrität

Status: PASS_CANDIDATE (C1, deskriptiv) · Ausgeführt: ja · Skript: `scripts/r8a_model_binding.py` · Ergebnisse: `results/R8A_results.json`, `results/R8A_golden_fixture.json`

## 1. Exaktes Orakel (R8-P01)

Die Blockmatrix exp([[A, Qc; 0, −Aᵀ]]·Δt) ist für 2-Zustands-Modelle nilpotent (M⁴ = 0); ihr Exponential ist daher ein endliches Polynom. Ich habe Van Loan deshalb **exakt rational** (Fraction-Arithmetik, keine Gleitpunktfehler) implementiert. Für die beiden Modelle mit Δt = 1/100 und Qc = diag(10⁻⁶, 10⁻⁶):

| Modell | A | Q_d,12 (exakt) | Q_d,12 (Gleitpunkt) | Adjudikationswert | MATCH |
|---|---|---|---|---|---|
| Original (θ̇ = −b) | [[0,−1],[0,0]] | −1/20000000000 | −5×10⁻¹¹ | −5×10⁻¹¹ | ja |
| Alternativ (ẋ₁ = +x₂) | [[0,+1],[0,0]] | +1/20000000000 | +5×10⁻¹¹ | +5×10⁻¹¹ | ja |

Q_d gesamt (Original): [[q₁Δt + q₂Δt³/3, −q₂Δt²/2], [−q₂Δt²/2, q₂Δt]] — identisch mit der klassischen analytischen Form. **Befund:** Beide Vorzeichenkonventionen sind unter ihrer jeweiligen Dynamikmatrix korrekt; das Vorzeichen ist an A[0][1] gebunden, nicht an eine allgemeine Regel. Das bestätigt die R46-7-Adjudikation aus eigener, unabhängiger Arithmetik — ein Falsifikationsversuch, der die Gegenbefunde von AXIOM **nicht** falsifizieren konnte.

## 2. Falsche Blockmultiplikation (R8-N02) — Defekt bytegenau reproduziert

Die adjudizierte defekte Formel Φ·U liefert bei Δt=0.01, q=10⁻⁶ exakt:

[[9.999333333333333e-09, −1.5e-10], [5e-11, 1e-08]]

Das ist **Identität auf Gleitpunktniveau** mit dem adjudizierten `original_wrong`. Defektsignatur: Q_d wird asymmetrisch (Q₁₂ = −3·q₂Δt²/2 statt −q₂Δt²/2), und Q₁₁ verliert den q₂Δt³/3-Term. Nachweislich rettet auch Symmetrisierung die Bindung nicht: der symmetrisierte Q₁₂ weicht um 50 % vom wahren Wert ab. Der ursprüngliche R46-6-Defekt lag damit nachweisbar in der Matrixblock-Multiplikation, nicht im Vorzeichen der Dynamik.

## 3. Falsch gebundenes Vorzeichen im Filter (R8-N01)

State-NEES-Monte-Carlo (2 Zustände, nur x₁ beobachtet, dt=1, q₂=10⁻², R=1, 400 Trajektorien × 200 Schritte, Seed 468):

| Wahrheit / Filter-Q₁₂ | NEES-Mittel | Erwartung konsistent |
|---|---|---|
| − / − (korrekt gebunden) | **1.9945** | 2 |
| − / + (falsch gebunden) | **1.6330** | 2 |
| + / + (korrekt gebunden) | 1.9853 | 2 |
| + / − (falsch gebunden) | 1.8342 | 2 |

Interpretation (C1): falsch gebundenes Q₁₂ verletzt die Filterkonsistenz messbar (bei Wahrheit-negativ: ~18 % Deflation, Filter wird überkonfident). Die Verletzung ist auch bei dieser kleinen Geometrie statistisch sichtbar (80.000 Stichproben). Bei den R46-6-Parametern (Δt=0.01, q=10⁻⁶) ist der Einzeleffekt dagegen untergründig — die Bindung ist trotzdem verpflichtend, weil Transferierbarkeit (R8-C) von Modellidentität abhängt, nicht von Einzelszenario-Sensitivität.

## 4. Kovarianzprüfung unter Overflow (R8-N03)

Eingabe [[1e308, 1.5e308], [1.5e308, 1e308]]: der Determinantenbeweis versagt **still** (det = inf−inf = NaN, keine PSD-Aussage möglich). Meine skalierungsrobuste Prüfung (Division durch max|c_ij| = 1e308, dann Eigenwerte) liefert deterministisch INDEFINITE mit eig_min = −5×10⁷, eig_max = +2.5×10⁸; Cholesky verweigert korrekt. PSD vs SPD unterschieden (Halbdefinitheit: [[1,0],[0,0]] → PSD_SEMIDEFINITE). Diese Prüfung ist in den strikten Validator (R8-B) integriert.

## 5. Negative UKF-Gewichte (R8-N04)

Standard-UKF-Parameter (n=2, α=10⁻⁴, β=2, κ=0): λ = α²(n+κ)−n = −1.99999998 → **W₀ᶜ = −99 999 995.497** (echtes, großes negatives Gewicht; Witness erfüllt). Demonstrationen: (a) naive Kovarianz-Zusammenführung mit diesem Gewicht auf einer fast rangedefizienten Sigma-Punkt-Menge erzeugt eine **indefinite** Kovarianz (eig_min < 0); (b) stilles Kürzen des negativen Terms verändert das Ergebnis messbar (Truncation detektierbar); (c) Cholesky-Rank-1-Update gegen direkte Neuberechnung konsistent (SR-Mechanismus-Grundstein). Der vollständige SR-UKF-Downdate-Stream bleibt **NOT_RUN** (keine unabhängige vollständige SR-Implementierung ausgeführt) — kein pauschales SR-Garantiepostulat.

## 6. Korrigierte Golden Fixture

`results/R8A_golden_fixture.json` bindet jedes Ergebnis an: Modell-ID, A, Zustandsordnung [x1, x2], Einheiten, Matrixlayout, Diskretisierungsverfahren, exakte rationale Werte als Strings und erwartete Q₁₂-Vorzeichenklasse. Fixture-SHA-256 ist im Manifest verzeichnet. Bestehende Quellen bleiben unangetastet; die Fixture ist angehängt, nicht ersetzt.

## Restgrenzen

Kein Zugriff auf den R46-6-Originalquellcode (FILE_ABSENT, s. Selbstauskunft); die Identitätsbindung zu `07_EXP_C_FUSION_CANDIDATE.py` beruht auf der Adjudikations-Reproduktion. Keine actual OPPO-Q/R-Bestimmung (Auftragsverbot). Keine nichtlineare UKF-Runde.
