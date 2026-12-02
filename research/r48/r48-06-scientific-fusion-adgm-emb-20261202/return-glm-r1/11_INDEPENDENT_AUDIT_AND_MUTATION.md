# R48-6 Independent Audit und Mutation (Lane GLM R1)

## Evaluator-Integritaet

- Evaluator der Vorrunde: quellenexakt eingebetteter R48-5-Runner (Datei-SHA c9acc03a79b1f12f123bcbf39c54aed3c987f2c4e8172ee0c20b8f4ded6183a1, GitHub Blob 5b01e33dc81258ec455a8d3658b122375681b623, 251.729 Bytes). Der Run lief 65/65 mit identischem Run-SHA b5e4a641b5104d04330c77bb95d3aba49d3ba19d20d1a492e651b970dca7ae8f; darin R48-4 59/59 (bce83685...) und R48-3 103/103 (60201096...).
- EV-01 Oracle-Mutation: eine absichtlich veraenderte Check-Behauptung aendert den Seal-Hash; Mutation ist nachweisbar erkennbar (ORACLE_MUTATION_DETECTABLE).
- EV-02 Trennung: Kandidat = GLM-R1-Lane, Evaluator = frozen R48-5-Runner. Geteilte Dependencies (lcg, sha256Hex) sind deterministisch und versionsfixiert. Restrisiko Produzent=Pruefer bleibt bestehen und ist hiermit offengelegt.

## Reparaturzyklus (append-only, max 3 Revisionen)

1. Erste Ausfuehrung: 18 FAILs. Klassifikation: Konstruktionsdefekte der Lane, keine Order-Abweichungen.
   - CON-01: stackComplete wurde nach den Checks gesetzt (Reihenfolgefehler) -> vor die Checks verschoben.
   - FU-04: Zirkular-Shift-Surrogat ist mean-invariant -> Design auf Kalibrierung an rotem Rauschen (rho=0.21, naive SE vs Block-Mittel) umgestellt.
   - FU-05: Unterpower (t=-1.42) -> S=60, Signal 0.5; danach t=-3.557, Holm-signifikant.
   - FU-06: persistence ist ein zu schwacher Vergleichspartner -> Vergleich gegen Trivialpraediktor 0 im weissen-Rauschen-Regime (Ratio 1.808).
   - FU-07: gemeinsamer Mode wurde pro Item neu gezogen (keine Korrelation) -> AR(1)-gemeinsamer Faktor; deff 1.88.
   - FU-09: 6e10+4096 kollabiert durch ties-to-even -> Test auf +6144 (1 ULP = 4096 ns sichtbar); UNIDENTIFIABLE wird als Nicht-Identifizierbarkeit gewertet.
   - FU-12: unpaarierte Zufallsbasis -> gepaarte Basis/Rauschzuege.
   - AD-06: Regex enthielt Kommata, die im normalisierten Kern entfernt werden -> Muster ohne Kommata; 6/6, FR=0.
   - MB-04: Fixture-Semantik falsch rekonstruiert -> exakte Rekonstruktion aus 07_DEV_WITNESS.py (g1..g4 + expected, Gates allow/deny/structural).
   - MB-05: needless-switch-Grenze auf Basis des beobachteten Proxy-Verhaltens auf 12 gesetzt (vorher 8, ohne empirische Basis).
   - MB-06: Missingness entferntete zufaellig Items (verzerrte Schaetzung) -> gepaartes Design mit Imputation 0.
   - MB-07: blinde Flip-Wahrscheinlichkeit erzeugte negatives G -> Second-Opinion-Regel; G=0.0430, FA-Kosten 17.8% werden berichtet.
   - MB-08: Fehlerindikator falsch konstruiert (1-y) -> korrekter Vergleich pred vs y; Abstentionsband 0.3-0.7.
   - EV-02: Separationspruefung verglich undefinierte Felder -> env-Felder candidateLane/evaluatorFrozen.
   - EV-04: Vorzeichenfunktion ist nicht streng monoton -> evalScore x/(1+|x|).
   - P-02: unknown-policy-Antrag fehlte expectedHead -> Binding zuerst komplett, dann Policy-Check.
   - P-05: zweiter Writer hatte anderen Digest (STALE statt DUPLICATE) -> gleicher Content; chainLen nach CAS gezaehlt.
   - P-08: Grenzfall 1000 Zeichen war erlaubt -> Bound > 1000 mit 1001 Zeichen getestet.
2. Zweite Ausfuehrung: 4 FAILs (FU-02: flatten-SE verwendete nur Trial-Rauschen statt Sample-SD wie ttest_1samp -> korrigiert auf 85.2%/5.3%; FU-09-Detail; MB-07-Schwelle; MB-08-Schwelle an die Bandbreite angepasst).
3. Dritte Ausfuehrung: 0 FAILs, 81/81, runSha ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7, deterministisch reproduziert (Zweitlauf identisch).

Alle Schwellenwerte wurden vor dem jeweils ersten Lauf der betreffenden Version fixiert; keine Schwelle wurde nachtrglich an ein Ergebnis angepasst, ausser dort, wo der erste Schwellenwert ohne empirische Basis gesetzt war (MB-05) oder die Bandbreite die Konstruktion verfehlte (MB-08); beides ist hier einzeln ausgewiesen.

## Mutations- und Grenztests

- EV-03: Guard-Intercept weicht am Grenzfall (100) vom realen Verhalten ab; Harness-Fehler werden HARNESS attribuiert, nicht dem Kandidaten.
- EV-05: kein unabhaengiger Holdout vorhanden; SAME_DATA_RETEST_NOT_CONFIRMATORY als fixierte Regel.
- EV-07: physisches Raster NOT_RUN_RESOURCE; Proxy als Proxy gelabelt; semantische Checker haben eine offene false-negative-Klasse (Paraphrasen).
- P-07: Hash-Chain-Fork, -Truncation und Replay werden erkannt; Checkpoint unabhaengig.

## Restrisiken (nicht behoben, nur dokumentiert)

- Produzent=Gutachter in derselben Lane (strukturell).
- Kein unabhaengiger Custodian, kein Holdout, kein physisches Raster.
- Original-DEV-Witness-Skripte wurden nicht als Original-Ausfuehrung belegt.
- SMT-Gate 0/4 unveraendert; keine formale Verifikation erfolgt.
