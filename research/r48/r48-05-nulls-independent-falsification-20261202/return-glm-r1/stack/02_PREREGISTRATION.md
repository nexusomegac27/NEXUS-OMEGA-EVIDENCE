# 02_PREREGISTRATION - R48-05, Lane GLM R1

Alle 48 neuen Designs wurden VOR der Ausfuehrung mit Pruefpraedikat, Entscheindungsregel und Detailumfang fixiert (im Runner 12_RUNNER.js als reine Funktionen; keine post-hoc-Kalibrierung, keine Neufestlegung nach Sicht der Daten).

## Design-Familien

- N01..N16 (Null-Modelle, 16): Praeregistrierte Hypothese/Session-Einheit/Margine/alpha/Multiplizitaet (N01), IID-Positivkontrolle + MC-p nie 0 (N02), Pseudoreplikation X06 (N03), Leckage/Splits (N04), AR-Baseline vs History (N05), Filterzustands-Carry-over (N06), Block-Surrogate (N07), Placebo/Sham-Alignment (N08), Mehrfachvergleichs-Holm (N09), thermische Drift-Konfundierung (N10), Cross-Device-Sham (N11), injizierter Effekt PC-01 (N12), Null-Kalibrierung unter Nichtstationaritaet (N13), Freeze/FINAL-Split (N14), Selektionsintegritaet (N15), vollstaendiger Bericht ohne p=0 und ohne Kausalsprache (N16).
- U01..U10 (Unschaerfe/Metrologie, 10): float32-Zeit-Kollaps X07 (U01), Genauigkeit vs Aufoesung (U02), identifizierbare Verzoegerung nur mit Anregung (U03), Quantisierungs-ULP-Budget (U04), Filter-Witness NIS/Whiteness (U05), Konformal-Kalibrierung auf Session-Ebene (U06), Intervall-Groesse ist keine Kalibrierung (U07), Block-Conformal unter Drift mit typisierten Annahmen (U08), sensorische Zeitdomaenen (U09), Berichtsformat mit konservativen Grenzen (U10).
- F01..F08 (Unabhaengige Falsifikation, 8): Frozen Regression R48-4 (F01), Display-Gates + Raster NOT_RUN_RESOURCE (F02), metamorphische Invarianz vs schaedliche Mutation (F03), fehlende Layer fail-closed (F04), Kannarie-Trap (F05), Mutations-Komposition (F06), Holdout-Custody typisiert (F07), IOSO B0-B3 (F08).
- P01..P14 (Publication Effect Integrity, 14): Principal-Binding am Effektpunkt X01 (P01), Token-Binding-Buendel (P02), Revocation zwischen Validierung und Effekt (P03), Idempotenz vs stale Readback X02 (P04), CAS ohne Force-Push (P05), Aggregat-Limit X04 (P06), Rollback-Generation (P07), Pfad-/Duplikat-Klassen (P08), strikte Base64 (P09), Projektions-Allowlist (P10), untrusted Workflow X05 (P11), Webhook HMAC/Dedup/Expiry (P12), Capability-Inventar (P13), Rollentrennung (P14).

## Entscheidungsregeln

- Check = PASS nur wenn das praeregistrierte Praedikat erfuellt ist; FAIL ist ein Befund, kein Makel.
- Maximale Revisionen pro Task: 3; keine bezahlten Calls; keine echten Credentials; kein Production-Write; kein Evaluator-Change; AUTOMATIC_ADOPTION = NO.
- R48-06 nur nach AXIOM-Adjudikation von R48-05 (PLANNED_NOT_ISSUED).

## Watchpoints aus der Adjudikation (Input, nicht Ergebnis)

Neue Effektpfad-Defektklassen X01 (Principal-Binding nicht am Effektpunkt) und X02 (stale Digest als IDEMPOTENT gelesen) aus Lane GLM-5.3-Flash; Idempotenz-/Quellenpruefungs-Defizite aus GLM/GROK; Autor=Evaluator-Kopplung aus Otto; hardcoded PASS-Praedikate aus AutoClaw; fehlende unabhaengige Abschlusspruefung aus GLM/Z.ai. Alle fuenf Aggregate sind Input der Praeregistrierung, nicht Massstab des eigenen Ergebnisses.
