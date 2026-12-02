# R48-09 Preregistration, Lane GLM R1

## Pruefumfang (vor Ausfuehrung festgelegt)

48 finale Abnahmedesigns R48-09-T-0001 bis 0048 (IJ/SY/AE/MP/PB/CL je 8) aus 03_TEST_MATRIX.json (SHA b9817700...), plus 4 Witness-Receipts W18-W21 zur X18-X21-Reproduktion. Gesamt 52 Checks in der NEW-Phase.

## Verfahren

1. First Seal (Erstgutachten, f042b748...) VOR Ausfuehrung irgendeines neuen Checks versiegelt.
2. RET-Phase: eingebettete R48-8-Kette (R48-7-Runner 02a3096c... mit R48-6-Kette) in-process ausfuehren und gegen Anchors verifizieren (1c591c93..., b3f468d7..., kombiniert 6df6a918..., R48-6 ce8d394f...).
3. NEW-Phase: alle 52 Checks mit deterministischen, wanduhrfreien Orakeln; Run-SHA zirkularitaetsfrei ueber Record ohne runSha plus alle Checks.
4. Zweitlauf-Pflicht: NEW zweimal ausfuehren, Run-SHA muss identisch sein.

## Preregistrierte Marginen und Entscheidungsregeln

- X21-Analytik: Abweichung zur AXIOM-Zahl 0.8449468426293338 unter 1e-9 (PASS-Kriterium).
- SY03: gepaarte Verbesserung muss preregistrierte Margin 0.03 im unteren 95%-CI ueberschreiten.
- MP07: Golden-Replay-Toleranz eingefroren auf 1e-9; Versionsabweichung fuehrt zu REJECT.
- AE02: im deklarierten 6-Achsen-Rekonstruktionsmodell genau 63/64 zusammengesetzt und 1/64 (v63) fuer die volle Familie.
- Kein Kompensationspfad: kritische Integritaetsverstoesse erzwingen FAIL unabhaengig vom aggregierten Score.
- Evidenzklassen werden je Check typisiert (DESIGN_ONLY, STATIC, LOCAL_SYNTHETIC, LOCAL_SYNTHETIC_RECONSTRUCTED, LOCAL_PERSISTENT_EMULATION, LOCAL_RETENTION, ANALYTIC, BLOCKED_DESIGN_ONLY).

## Vorab deklarierte Erwartungen (aus dem versiegelten Erstgutachten)

X18/X19-Defekte reproduzieren sich im rekonstruierten Modell; X21-Zahl reproduziert exakt; S3 (Auswahl) schlaegt S5 (Deliberation) in mindestens einem ressourcenbereinigten Kontrollfall; NIS bleibt als Referenzauthentifikator REJECT; Abschluss ohne Geraeteevidenz nur C1_DESCRIPTIVE_ONLY.
