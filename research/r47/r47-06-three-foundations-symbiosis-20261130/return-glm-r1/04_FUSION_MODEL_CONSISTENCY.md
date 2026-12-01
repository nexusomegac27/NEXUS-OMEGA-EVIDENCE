# R47-06 GLM-R1 · 04_FUSION_MODEL_CONSISTENCY — 2026-12-01

Status: ACTUAL (synthetische Ausführung, eigener Generator). Meßgröße: Kalibrierung/Konsistenz eines linearen Kalman-Filters mit gemeinsamem Bias-Zustand [x, b] unter variablem dt. Frame: 1D-Position + Bias, Einheiten SI (s, dimensionslose Varianznormierung). Kein Q/R-Identifikations-Claim, keine physische Messung (DESIGN_OR_SYNTHETIC_ONLY).

## Meßmodell und Diskretisierung

- Kontinuierliches Modell: x' = b + w (Prozessrauschen q=0.4), Bias als Random Walk (Var 1), zwei Sensoren (Var 0.08), unabhängige Referenz (Var 0.04) alle 10 Schritte.
- F(dt) via Matrix-Exponential des Augmented-Systems; Qd via Van-Loan-Block: Qd = Φ·exp(M)[0][1] mit M=[[−A, LQcLᵀ],[0, AᵀT]]-Konvention, Vorzeichen/Reihenfolge gebunden (FUS06-02).
- dt-Zyklus [.01,.01,.04,.01,.08,.01] s — KEINE implizite 100-Hz-Annahme; dt-Zyklus als deskriptives Szenario der R47-5/AXIOM-Fixtur, nicht als physikalische Verteilung geclaimt.

## Ergebnisse (Seed 478601, N=20000, T=60; naive-Variante AVG1D)

| Variante | covEnd | covMean | NEES_x | NIS_mean | lag1 | RMSE |
|---|---|---|---|---|---|---|
| korrekt (augmented, actual dt) | 0.9504 | 0.94969 | 1.002619 | 1.002453 | 0.001273 | 0.177673 |
| wrong-dt (fix dt=0.005-Mutant, prereg AMENDMENT-1) | 0.802 | — | 1.830472 | 1.222501 | — | — |
| naive (unabhängig, R-Inflation) | 0.50685 | — | 5.338736 | 0.678391 | 0.823419 | — |

AXIOM-Referenz (numpy/PCG64, Seed 470601): korrekt .94905 / NEES_x .9918471839 / NIS .9988541358 / lag1 −6.9993e-05 / RMSE .1237591798; wrong fixed-dt .908 / 1.3597085695 / 1.1252695331; naive .68365 / 3.8531484262 / .5024968429 / lag1 .6869542454.

Lesart: Ordnungen korrekt > wrong-dt > naive reproduzieren sich in Coverage und NEES strikt; Absolutwerte weichen generatorbedingt (eigener LCG+Box-Muller statt PCG64) ab — vorab als D-REP-Toleranzklasse deklariert, keine Byte-Replikation geclaimt (same seed ≠ independent replication; different generator ≠ source-exact).

## Konsistenz-Tests

- FUS06-12 (Mean-only-Fehlakzeptanz): NIS≡1 besteht Mean-Test (inside=1.0, mean=1.0), versagt Verteilungstest (Tail-Hi 0 vs. 2.5 %) → INCONSISTENT_DISTRIBUTION; χ²(1)-Simulation Mean 1.008148, Coverage .946625; AR(1)-Serie Mean .924038, lag1 .946161 → Whiteness-Test schlägt fehl; Coverage über unabhängige Läufe: korrekt .95008 (im 95 %-CI um .95), überzogener Mutant .74773 (außen). Pre/Post-Gating-Populationen getrennt berichtet; abhängige Zeit nicht als iid gepoolt.
- FUS06-03 (dt-Fehlformate, alle getypt, fail-closed): dt=0 → DT_NOT_POSITIVE; dt<0 → DT_NOT_POSITIVE; NaN/Inf → DT_NOT_FINITE; dt>HORIZON_MAX → DT_EXCEEDS_HORIZON; Lücke ⇒ nur Prädiktion (Zustandsmittel unverändert, Kovarianz wächst — kein erfundenes L0-Sample).
- FUS06-04: Deklariertes vs. tatsächliches Modell per Matrix-Hash identisch (4ed07dc4770547ed); „naive als shared deklariert"-Mutant erkannt (Toleranz 0).
- FUS06-05: Ohne Referenz H-Rang 1 (Bias nicht identifizierbar, exakt); mit Referenz Rang 2; Mutant „Bias ohne Referenz identifizierbar" erkannt.
- FUS06-11: Nicht-Symmetrie (Dev 0.1) → Symmetrisierung + Flag; nonfinite → NONFINITE_COVARIANCE; PSD (Cholesky ok) vs. PD (min-EW 0.827319 > 0) getrennt; semidefinites Cholesky → getyptes CHOLESKY_FAILURE, kein Blind-Jitter.

## Fusion unter Abhängigkeit

- FUS06-06 (bekannte Kreuzkovarianz ρ=0.3): BLUE-Var .9578947 < beste Einzelquelle 1.0 < naive 1.55; CI-Var 1.6 ≥ BLUE-Var (Konservativität exakt).
- FUS06-07 (CI unter unbekannter Abhängigkeit): Coverage über ρ-Sweep [−0.9,−0.45,0,0.45,0.9] = [1, .9999, .9942, .9764, .95375] — stets ≥ nominal (±0.02). NEGATIV: falsch klein deklariertes R → Coverage .6898 (Einbruch erkannt); CI heilt shared bias nicht (Bias-Sweep .8879/.64525/.36975, ciHealsNoBias=false).
- FUS06-08 (SCI-Zerlegung): korrekt begründete Zerlegung → SCI-Var 0.8, Coverage .9509 vs. CI .97185 (schärfer bei gehaltener Coverage); misspecifizierte Zerlegung → Coverage .67505 < nominal−0.02 → Verletzung erkannt.

## Disposition

Alle 12 FUS06-Zeugen PASS (Akzeptanz ALL_PREREG_CHECKS_PASS, Sektionslauf 18/18 mit X00). NIS/NEES hier ausschließlich synthetisch (PHYSICAL_NIS_NEES NOT_COMPUTED). Attitude/SO(3) nicht angetastet (kein gültiger Manifold-Frame vorliegend) — scoped Euclidean Fixture nur. R46-Winkel-/Bias-Vorzeichenkonvention erhalten (q·dt und q·b·dt³/3-Terme nur für das deklarierte Modell).
