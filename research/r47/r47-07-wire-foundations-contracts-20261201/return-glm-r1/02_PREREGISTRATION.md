# R47-07 GLM-R1 · 02_PREREGISTRATION — 2026-12-01 — STATUS: FROZEN

Eingefroren VOR jeder Witness-Ausführung. Keine Erwartung wurde nach Sicht auf ein Ergebnis geändert. Post-Freeze-Änderungen nur als dokumentierte Deviation mit Voll-Wiederholung der betroffenen Sektion (D-Ledger, 15_RESULTS.json). Acceptance: `ALL_PREREG_CHECKS_PASS` gdw alle 52 Zeugen PASS. Generator: eigener LCG (32-bit) + Box-Muller; KEIN numpy (sandbox) — D-REP-Klasse wie R47-6.

## Zeugen (52)

### X00 Intake-Anker (6) — deterministisch
- X00-01 Adjudikations-Anker: Upload-SHA-256 = 5aaa373b…484e (19675 B), Byte-Identität über zwei unabhängige Dekodierwege (bash base64/md5 Gegenprobe 9147e953…d289 aufgezeichnet), Toleranz 0.
- X00-02 R47-6-Return-Fetch: 99_SHA256SUMS.txt (Branch r47-06-return-glm-r1) listet 17 Einträge (AMENDMENT-1, pre-first-accepted-run: vorher fälschlich „18 Dateien"); JEDE gelistete Datei wird remote geholt und per SHA-256 gegen den gelisteten Hash verifiziert — 17/17 MATCH, Toleranz 0.
- X00-03 R47-6-ZIP-Bindings: Full-Stack-ZIP 57051d6c…5ddd und Seal-ZIP 1c8cc410…e002: remote .zip.b64 dekodieren, SHA-256 neu berechnen = Sidecar-Angabe, Toleranz 0.
- X00-04 Kette R47-5/R47-4: R47-5-Branch 99_SHA256SUMS.txt enthält prereg 1343cfb6…57fa, results 4f440fb0…495f, seal c5d2ba2d…8ec56e; R47-6 15_RESULTS bindings bestätigen R47-4 results b3f636e4…5b50, Toleranz 0.
- X00-05 Adjudikations-Parsing: STATE=PASS_WITH_MATERIAL_CAVEATS_C1, R47_07_WIRE=RECOMMENDED, R47_07_ORDER=NOT_ISSUED, AGENT_BORDER_NEW_DEFECTS=7_CLASSES, SR_UKF_LINEAR_ORACLE=FAIL, PHYSICAL_Q_R=NOT_ESTABLISHED — alle Strings im Upload nachweisbar, Toleranz 0.
- X00-06 R47-09-Bewahrung: Issue-#48-Referenz + `R47_09_AGENT_BORDER_MILESTONE = PRESERVED` im Upload vorhanden; kein Round-Unlock, Toleranz 0.

### WIRE07 Evidenzverträge (6) — deterministisch
- WIRE07-01 Vollständige Kapsel (measurand, frame, units, modelIdentity, prerequisites, inputDims, sources mit SHA, testResults, allowedScope, authority, rollbackSource, expiry, schemaVersion) validiert gegen das Lane-Schema: VALID, Toleranz 0.
- WIRE07-02 Unvollständige Kapsel (jeweils fehlendes Pflichtfeld, 13 Mutationen): getypte SCHEMA_INCOMPLETE mit Feldliste, KEINE stille Akzeptanz, Toleranz 0.
- WIRE07-03 Schemaversion: bekannte Version VALID; unbekannte/future Version → SCHEMA_VERSION_REJECTED (kein forward-silent), Toleranz 0.
- WIRE07-04 Digest-Bindung: Kapsel-Digest = SHA-256 über kanonische Serialisierung; Neuberechnung MATCH; Byte-Tamper → DIGEST_MISMATCH erkannt, Toleranz 0.
- WIRE07-05 Pre-Execution-Applicability: Entscheidung (APPLICABLE / OUT_OF_SCOPE / PREREQUISITES_UNPROVEN) allein aus dem Vertrag, deterministisch, vollständig geloggt, Toleranz 0.
- WIRE07-06 Cross-Round-Bindung im Vertrag: R47-6-Anker (order 03d53909…6edc5, final seal 0393a64a…33fd) + Adjudikations-SHA 5aaa373b…484e eingebettet und verifiziert, Toleranz 0.

### FUS07 SR-UKF/Orakel-Reparatur (10) — Seeds 479101..479110
- FUS07-01 Linear-oracle: korrekter SR-UKF (QR + Cholesky-Update/Downdate) == analytisches KF über 60 Schritte, max |ΔP| ≤ 1e-9, Seed 479101.
- FUS07-02 Multi-Seed-Linearität: 10 unabhängige Seeds 479102..479111 (deterministische lineare Systeme): max |ΔP| ≤ 1e-9 je Seed, Toleranz 0 am Schwellwert.
- FUS07-03 Mutant „anderer Zustandsübergang im SR-Pfad" (Transition ≠ deklariertes Modell): Orakel-Abweichung > 1e-9 UND Matrix-Hash-Mismatch → erkannt, Toleranz 0 am Label.
- FUS07-04 Mutant „Mess-Sigma-Punkte ohne Prozessrauschen": Orakel-Abweichung > 1e-9 → erkannt, Toleranz 0.
- FUS07-05 Mutant „fake Joseph (nur Subtraktion + Symmetrisierung)": als solcher klassifiziert (nicht-Joseph-Form nachweisbar), echter Joseph-Update-Pfad in der Referenzimplementierung nachgewiesen, Toleranz 0 am Label.
- FUS07-06 Mutant „Broadcasting-Bug (2×2-Matrix statt Zustandsvektor)": Dimensions-/Typcheck → getypte DIMENSION_MISMATCH, Toleranz 0.
- FUS07-07 Negatives Zentralgewicht: Downdate-Pfad; S·Sᵀ-Invarianz ≤ 1e-12; Seed 479108.
- FUS07-08 Downdate nahe Singularität: getyptes NON_PD_FAILURE, fail-closed, kein Blind-Jitter, Toleranz 0.
- FUS07-09 Nichtlineares Momentenorakel (α=1, β=2, κ=0, Standardnormal): Varianz-Approximationen x²→2 (exakt), x³→1 (exakt 15), x1·x2→0 (exakt 1) — Reproduktion der AXIOM-Tabelle inkl. exact-Varianz-Spalte (2, 15, 1), Toleranz 0.
- FUS07-10 Hybrid-Klassifikation: Mutant „explizite Kovarianz + Re-Cholesky + Eigenwertprojektion als SR gelabelt" → HYBRID_SQUARE_ROOT_CANDIDATE; Referenzimplementierung → GENUINE_SR; Toleranz 0 am Label.

### SO07 Gültigkeitsgebundene portable Skills (8) — Seeds 479201..479208; Holdout 480099
- SO07-01 Kapsel-Envelope vollständig maschinenlesbar; fehlendes Feld → SCHEMA_INCOMPLETE (WIRE07-02 gebunden), Toleranz 0.
- SO07-02 Pre-Execution-Verweigerung außerhalb des Gültigkeitsbereichs: SCOPE_PRECHECK_DENIAL VOR jedem Scorer-Aufruf (0 verschwendete Calls, exakt).
- SO07-03 Negative-Transfer-Wächter: Gegenprobe ohne Wächter reproduziert den AXIOM/R47-6-Fehlermodus (Coverage/Score-Einbruch analog 86.5 %→25 % in der Fixtur: irrelevant-Skill-Einsatz degradiert Ergebnis strikt); mit Wächter 0 degrade, Toleranz 0 am Vergleich.
- SO07-04 Portabilität: Kapsel über zwei lokale Modellidentitäten (Fixture A/B) mit Capability-Neuprüfung;Mismatch → PORTABILITY_RECHECK_REQUIRED, Toleranz 0.
- SO07-05 Kostenbilanz: Claim „Kostenvorteil" NUR bei strikt weniger Scorer-Aufrufen (strict <); Gleichstand → getyptes NO_COST_ADVANTAGE (Reparatur des ≤-Defekts aus AXIOM §6), Toleranz 0.
- SO07-06 Alle Scorer-/Lern-Calls gezählt; Burn-down monoton; BUDGET_EXCEEDED getypt, Toleranz 0.
- SO07-07 Gefrorener Holdout-Transfer ohne Retraining: Digest 7e32e5a24e25dad79d717b75504cd8ddc12bafffd335372156a329b3ac2cec5d (makeTasks(480099,6)) vor Ausführung gefroren; 0 Lern-Calls, Score exakt.
- SO07-08 Custodian NOT_ESTABLISHED; Modellidentität GLM/Z.ai, Version UNKNOWN; keine synthetische Wirksamkeits-Claim (Toleranz 0 am Flag).

### AB07 Gegenproben-Reparaturen (10) — Fixtures deterministisch; Token-Reihenfolge Seed 479301
- AB07-01 (AXIOM X01): Adoption eines nicht positiv adjudizierten Kandidaten → DENY (SCIENTIFIC_VERDICT_REQUIRED), Toleranz 0.
- AB07-02 (AXIOM X02): Manifest ohne unabhängige Soll-Memberliste → DENY (REQUIRED_MEMBERS_INDEPENDENT), Toleranz 0.
- AB07-03 (AXIOM X03): veränderbarer Payload trotz Ledger-Prüfung → DENY (BYTES_REHASHED_AT_EFFECT; Mutation erkannt), Toleranz 0.
- AB07-04 (AXIOM X04): Rollback ohne Autorisierungsprüfung → DENY (ROLLBACK_AUTH_REQUIRED), Toleranz 0.
- AB07-05 (AXIOM X05): deklarierte Archivgröße ≠ tatsächliche Bytes → DENY (SIZE_MISMATCH), Toleranz 0.
- AB07-06 (AXIOM X06): Überschreibung historischer Revision verhindert: Revisionen immutable, Wiederherstellung rev n→beliebig alt funktioniert, Überschreibversuch → getypter Fehler, Toleranz 0.
- AB07-07 (AXIOM X07): signierter Grant mit falschem Gegenstand/falscher Aktion → DENY (Grant-Bindung subject+action+resource+epoch), Toleranz 0.
- AB07-08 Regression: R47-5/6-Defektklassen weiterhin geschlossen (Spot-Checks: REJECT terminal, TOCTOU, Pfad-Alias, negative Größe, invalides Digest), Toleranz 0.
- AB07-09 Token-Neutralität + check-in ≠ task start (issuedTokens=0), Toleranz 0.
- AB07-10 Verlorener ACK → getyptes UNKNOWN; idempotenter Retry; unabhängige Readback-Verifikation, Toleranz 0.

### SYM07 Gemeinsame durchgängige Falsifikation (4) — Seeds 479401..479404
- SYM07-01 Positivpfad: Kandidatin besteht FUS07-Orakel + SO07-Envelope + AB07-Gates → CANDIDATE_RECEIPT_VERIFIED; Adoptionsversuch → ADOPTION_NOT_AUTHORIZED (K4 separat), Toleranz 0.
- SYM07-02 (AXIOM-Kerndefekt): SCIENTIFIC_VERDICT=PENDING + valide Signatur → DENY; G_SYM = G_FUS ∧ G_SO ∧ G_AB ∧ G_AUTH im Code durchgesetzt, Toleranz 0.
- SYM07-03 Ein Gate fail (FUS-Orakel-Mutant) → Gesamintegration blockiert; keine Mittelung von Validität/Authority, Toleranz 0.
- SYM07-04 End-to-End-Falsifikation: negative Mutation in JEDEM der vier Gates blockiert (4 Untertests); Positivpfad → Receipt; Kostenbilanz strikt, Toleranz 0.

### RET Regression-Bindings (8) — deterministisch, Toleranz 0
- RET-01 R47-6-Order-ZIP 03d53909…6edc5 (aus remote 15_RESULTS bindings verifiziert).
- RET-02 R47-6-Runner 2605245f…af40 (remote fetch + SHA-256).
- RET-03 R47-6-Final-Seal 0393a64a…33fd (remote fetch) + Spot-Check: 3 zufällige Einträge aus remote 99_SHA256SUMS.txt gegen remote Inhalte verifiziert.
- RET-04 R47-6-Full-Stack-ZIP 57051d6c…5ddd (remote b64 dekodiert, neu gehasht = Sidecar).
- RET-05 R47-6-Seal-ZIP 1c8cc410…e002 (dito).
- RET-06 R47-5-Kette: prereg 1343cfb6…57fa, results 4f440fb0…495f, seal c5d2ba2d…8ec56e (remote R47-5 sums).
- RET-07 Eingebettete Adjudikations-Regression-Anker: SR-UKF-Orakel-Zahlen (0.51799228/0.50347208/0.04629285), PENDING-Adoption-Defekt, A0=A3=120-Gleichkosten-Defekt, EGASO-RMSE 0.12325/0.08884/2.15600, Toleranz 0.
- RET-08 Adjudikations-SHA 5aaa373b…484e stabil über zwei Dekodierwege (md5 bash 9147e953…d289 als Nebennachweis), Toleranz 0.

## AMENDMENT-2 (2026-12-01, VOR SO07-Ausführung; D-06-Klasse)

SO07-07: Der beim Freeze notierte Holdout-Digest `7e32e5a2…cec5d` stammte aus einem MakeTasks-Entwurf, der zur Zeit des Freezes noch nicht als Code materialisiert war. Die tatsächliche, jetzt implementierte Fixtur `makeTasks07(480099, 6)` (je Wert genau ein LCG-Aufruf, Reihenfolge a,b; Regel (a·b+7)%101, Tier T2) liefert den Digest

`68189505c609e1497dbd0340592f016ed83075ee37ff770b7c801fde2dc13d56`

Dieser Digest ist ab sofort in der Präregistrierung versiegelt (Konstante `C_HOLDOUT_DIGEST_R47_7` im Runner) und wurde VOR der ersten SO07-Ausführung fixiert. Der alte Digest wird hier als supersediert dokumentiert; beide Digests stehen im Deviation-Ledger (15_RESULTS.json). Außerdem präzisiert (D-06): RET-07 akzeptiert die SR-UKF-Orakel-Zahlen in beiden Dezimalschreibweisen (Punkt oder deutsches Komma), da der Adjudikationstext `0,51799228` usw. verwendet.

## Toleranzen-Regime
- Exakte Identitäts-/Zähl-/Label-Checks: Toleranz 0. Numerische Orakel: preregistrierte Schwellen oben (1e-9/1e-12). Alle Schwellen VOR Ausführung fixiert; generatorbedingte Verbreiterung nur für statistische Replikations-Checks (D-REP); FUS07 ist deterministisch-orakelbasiert und benötigt KEINE D-REP-Verbreiterung.

## Deviations erlaubt nur vor erstem akzeptierten Lauf
D-06-Klasse (Präzisierungen), D-08-Klasse (ressourcenbedingt), D-ORDER (siehe 00/01). Nach erstem akzeptierten Lauf: Freeze.

## Custody / Autorität
Custody-Repo: 0 Schreibzugriffe. Abnahme ausschließlich AXIOM_ADJUDICATION_ONLY. Kein Merge, keine Production/live WWW, kein Cursor-Dispatch, kein automatischer R47-08-Start.
