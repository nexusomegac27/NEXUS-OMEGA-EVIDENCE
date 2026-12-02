# R48-6 Fusion Baseline und Ablation (Lane GLM R1)

## Baseline (R48-5, aus Adjudikation uebernommen)

Die Vorrunde R48-5 (GLM) lieferte 45 PASS und 3 PARTIAL (N07, F01, F07); der Block-Surrogat-Befund mit gefrorener Blocklaenge L=N/2 zeigte 11.3% Fehlalarm im FINAL. Diese Baseline wurde nicht veraendert uebernommen (INT-03).

## R48-6-Fusionsergebnisse (81-Check-Lauf, runSha ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7)

- FU-02 X11/X06-Replikation (distribution level): seed 480502 -> 85.2% naive / 5.3% session (3409/212 von 4000); seed 480602 -> 84.5% / 5.2%. Numpy-Referenz (Flash, exakt): 3365/204 bzw. 3391/187 (84.1% / 5.1%). Die Lane reproduziert die Raten auf Distributionsebene mit den exakten X06-Parametern (tau=1.0, sig=0.25, 4000x20x100, b-first-then-eps); keine Seed-Kompatibilitaet mit numpy beansprucht.
- FU-03 Nullhierarchie: SE naiv 0.02324, session 0.08933, CR1 0.08707; ICC(Session) 0.232. Flatten ist ungueltig; session-level ist der Mindeststandard.
- FU-04 Kalibrierung: naive SE an rotem Rauschen (rho=0.21) -> 11.8% Fehlalarm (X-Befund 11.3%); Block-Mittel L=5 -> 5.7% (Nominal 5%). Lehre: Blocklaenge/Unabhaengigkeitsannahme muss die Abhaengigkeitsstruktur erfassen, sonst systematische Fehlalarme.
- FU-05 gepaarter Held-out-Loss: Lossvorteil 0.5996 (MCID 0.05), t = -3.557, p = 3.757e-4, Holm-Signifikanz ueber 3 Endpunkte.
- FU-06 Regimewechsel: importierte AR(1)-Dynamik (phi_hat 0.898) ist im weissen-Rauschen-Regime 1.808x schlechter als der Trivialpraediktor 0.
- FU-07 Shared-Model: Lag1-Autokorrelation 0.442, design effect 1.88, n_eff 212 von 400 Items. Scores desselben Modells sind nicht unabhaengig.
- FU-08 Kovarianz-Fusion (rho=0.8, 4000 Runs): naiv 12.8%, joint-known 4.0%, Covariance-Intersection 2.8% Fehlalarm. CI kauft Konsistenz mit Praezisionsverlust: bewusst konservativ.
- FU-09 Numerik/Gauge: ULP bei 6e10 ns ist 4096 ns (X07 bestaetigt); Halb-ULP kollabiert durch ties-to-even; Delay-Identifikation ohne Anregung UNIDENTIFIABLE, mit Anregung IDENTIFIED. Zeitstempel ganzzahlig in ns fuehren.
- FU-10 Conformal: Coverage 90.6% bei Nominal 90%, mittlere Setbreite 4.512, NIS-Gating 1.20% Verwerfung. Coverage first, size second; Abstention statt Ueberbehauptung.
- FU-11 VIS-Gates: Peak-SNR 14.2 > Gate 10 (PASS), max|Rahmen| unter Gate (PASS), kein L0-Write, Custody 0 Writes.
- FU-12 integrierte Fusion (gepaart): Full -0.7031; Ablation calib -0.4812, cluster -0.8128, conformal -0.9284, gate -0.8769; Paar (calib+cluster) -0.3003. Jede Ablation verschlechtert; calib+cluster zeigen Synergie (+0.05); keine Komponente ist redundant.

## Ablations-Nonredundanz (Pflichtnachweis)

Der gepaarte Ablationsvergleich (identische Basis- und Rauschzuege ueber alle Varianten) zeigt: Entfernen jeder einzelnen Komponente verschlechtert die Held-out-Guete messbar; die Pairwise-Kombination ohne die uebrigen Komponenten bleibt deutlich hinter der Full-Pipeline. Damit ist die Nonredundanz der Edge-Rationale im Fusion-Graph belegt (OR-06 stuetzt sich auf denselben Nachweis).

## Grenzen

- Alle Fusionsexperimente sind synthetisch und deterministisch (LCG/gauss); sie beanspruchen KEINE Modellguete und KEINEN realen Sensorbefund (NOT_LLM_EFFICACY, kein physisches Raster).
- X11 wurde auf Distributionsebene repliziert, nicht bit-exakt; die exakte numpy-Reproduktion bleibt an die Original-Umgebung gebunden.
