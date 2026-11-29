# NEXUS Ω OMEGA — R47-01 PREREGISTRATION (GLM R1, FROZEN BEFORE RUNNER EXECUTION)

OBJECT = NEXUS_OMEGA_AXIOM_R47_01_GLM_R1_RETURN_FULL_STACK_20261129_R0
FROZEN = 2026-11-29, vor jeder Runner-Ausführung, vor Einsicht in Peer-R47-01-Returns (keine vorhanden).
BINDUNG: 00_SELF_DISCLOSURE.md; 01_INTAKE_INTEGRITY.json (alle Anker MATCH); 04_RETURN_CONTRACT.json (15 Pflichtdateien).
Der Runner (14_WITNESSES_RUNNER.js) wird erst nach Abschluss dieser Datei ausgeführt und berechnet deren SHA-256 (W-00a); jede spätere Änderung invalidiert W-00a.

## Geltungsbereich

Deskriptive C1-Analyse auf AXIOM-Aggregaten (03_EMPIRICAL_AGGREGATES.json, SHA e9172edf…466602). KEIN Rohdaten-Zugriff (RAW_REPLAY = NOT_RUN/SOURCE_GAP). Alle synthetischen Rechnungen mit fixierten LCG-Seeds. Die Analyse der Aggregate ist eine rechnerische Reproduktion/Prüfung, KEINE unabhängige physische Replikation. Kein Claim oberhalb C1_DESCRIPTIVE_ONLY; formal_credit=NONE; do_not_sum=true.

## Witness-Liste (preregistriert, 36 gesamt)

### W-00 — Intake-Bindung (3)
- W-00a: Runner berechnet SHA-256 von 02_PREREGISTRATION.md und 00_SELF_DISCLOSURE.md und bindet sie ins Ergebnis.
- W-00b: Vier Anker (order_zip, order, navigation, entry_adjudication, manifest) gegen 01_INTAKE_INTEGRITY.json.
- W-00c: SHA-256- ("abc"-Vektor ba7816bf…) und CRC32-Testvektoren (cbf43926).

### A — Provenienz und Eingangsmetrologie (4)
- W-A1: Provenienzgraph R46→R47-00→R47-01 vollständig klassifiziert (Originaldatensatz/Produzentenbericht/rechnerische Reproduktion/unabhängige physische Replikation/synthetisch/Design/fehlend) mit Evidenzklasse je Objekt; mindestens 8 Knoten.
- W-A2: Hash-Integrität ≠ wissenschaftliche Gültigkeit: strukturierte Aufstellung, welche Teilmengen der outer/inner Archive durch welche Hashes gedeckt sind (outer ZIP 48 CRC ohne vollständiges Top-Level-SHA-Manifest = G-0005-Bindung).
- W-A3: Inner-manifest trap: `acc_hz_measured_last`/`gyro_hz_measured_last` = 0 darf nicht als gemessene Nullrate interpretiert werden; Event-Span-Rate (n−1)/(last−first) ist der valide Schätzer; Metadaten-Wall-Denominator ist von Event-Zeit zu trennen.
- W-A4: Geräte-/Label-Opaque-Regel: aus `icm4x6xx`/Gerätelabel folgt keine physische Identität; Build-Bindung bleibt PARTIAL (vc15 ≠ Tree, source_build leer).

### B — Erfassungsvollständigkeit und zeitliche Falsifikation (8) — Primärlane R47-01
- W-B1: Interne Konsistenz aller 36 (6 Streams × 6 Kennzahlen) Aggregatwerte: rate_hz == (n−1)/duration_s je Stream (rel. < 1e-12).
- W-B2: Trunkierungs-Rechnung: 195.911971494/360 = 0.5441999… → 54.42 %; Sessionanteile 72.53/27.36/63.37 % (Order: 72.5/27.4/63.4); keine Session erreicht 120 s;_deadline_minus_last_event 32.970137613/87.195844502/43.980033228 s übernommen und als REPORTED_DEVICE_SEAL klassifiziert.
- W-B3: 80·dt-Struktur der vier GYRO-Lücken: jede Lücke ≈ 80 × dt_median derselben Session (S01: 3 Lücken, S02: 1); max. relative Abweichung < 1e-4; Interpretation: deterministisches Puffer-/Batch-Muster (80-Sample-Granularität) als prüfende Hypothese, NICHT als Ursachennachweis; konkurrierende Hypothesen (HAL/FIFO, Scheduling, Power, Lifecycle, Writer, Uhrabbildung, Weglassen von Samples) bleiben offen mit Diskriminatoren.
- W-B4: GYRO-Zähldefizit-Analyse: erwartete Ereignisanzahl bei Median-Cadence (duration/dt_median + 1) vs. n; Defizit je Stream; Residualdefizit nach Abzug der 80·dt-Lücken; ACC-Defizit ≈ 0 (Vollständigkeit relativ zur Median-Cadence), GYRO S01/S02/S03 material defizitär; Residual liegt in Sub-Threshold-Intervallen (< 5×median), untere Schranke der Anzahl solcher Intervalle angegeben. Kein Imputing, keine Loss-Zählung ohne Sequenznummern (nur gebundene Schranken).
- W-B5: Streams intern streng monoton (duplicate=0, backward=0 je Stream REPORTED), merged file order 82/28/62 Rücksprünge: Ereigniszeit vs. Serialisierungsreihenfolge getrennt; kein stiller Cross-Stream-Sort; stabile Tie-Regel + bounded out-of-sequence policy als Replay-Kontrakt (Design).
- W-B6: wall_delta-Quantile (2…1889 ms) sind NICHT kalibrierte End-to-End-Latenz; Wall-Zeit darf nicht als physische Beobachtungszeit verwendet werden (Fixture: verschobene Wall-Uhr wird erkannt).
- W-B7: Stop-Ursache NICHT ableitbar: APP_UI/STOPPING-Seal + letzte Beobachtung vor Deadline + fehlender Watchdog-Receipt → vorzeitiges Ende bleibt offen; static-True-STOP-Gegenbeispiel wird konstruiert und gefangen.
- W-B8: Pflicht-Gegenbeispiele (B): (i) gleiche Median-Rate mit einer langen Lücke; (ii) vorzeitiger Stopp bei vollständiger In-Window-Cadence; (iii) stream-monothon, merged out-of-order; (iv) verschobene Wall-Uhr; (v) static True STOP witness — je einer wird konstruiert und durch den entsprechenden Check gefangen (mutation-of-the-test).

### C — Stochastische Charakterisierung (7)
- W-C1: Exakte Second-Moment-Identität je Stream: sd²(‖x‖) == trace(Σ̂) + n/(n−1)·(‖μ̄‖² − mean(‖x‖)²); max. Rel.-Residuum über 6 Streams < 1e-6 (Interne Konsistenz von μ̄, Σ̂, norm_mean, norm_sd, n — über alle 6 Streams simultaneously).
- W-C2: Alle 6 Kovarianzmatrizen SPD (Cholesky ohne Fehler); Konditionszahl je Matrix berichtet (Deskriptiv).
- W-C3: Aus Σ̂ identifizierbar: Korrelationsmatrix; NICHT identifizierbar: R, Qc, physikalische Einheiten/Frame; Korrelationsmatrizen je Stream berechnet und berichtet.
- W-C4: Lag-1-Definition (Pearson adjacent-pair) reproduziert und vom Cursor-Schätzer begrifflich getrennt; ESS-Schätzung unter AR(1)-Annahme: ESS ≈ n(1−ρ)/(1+ρ) für ACC-Z je Session; SE-Inflationsfaktor berichtet (Deskriptiv, Modell-conditional).
- W-C5: Session-Heterogenität ACC-Z lag-1 (0.8922 vs 0.8640 vs 0.1458): Fisher-z-Kontrast; naive SE UND konservative ESS-korrigierte SE; beide ergeben Entscheidung gegen Homogenität (naive z > 20, konservativ > 10); Caveat: ESS-Formel gilt exakt nur für AR(1); block-bootstrap für R47-03 preregistriert, hier NICHT ausgeführt.
- W-C6: Gleiche-Fenster-Sensitivität: geplante Within-Run-Fenster-Analyse als Design (nicht ausführbar ohne Rohdaten); Unterfälle: ungleiche Fenster, unregelmäßige Samples, Lückenpolitik.
- W-C7: Kein physikalisches Q/R aus diesen Daten: strukturelle Check, dass kein Produkt/Kennzahl Q oder R behauptet; NIS/NEES = NOT_COMPUTED bleibt.

### D — Operator/Umwelt (3)
- W-D1: R47-OBS-0001 als OPERATOR_ATTESTATION ohne zeitliche Bindung; keine nachträgliche Zuordnung von Ereignissen; CAUSAL_ATTRIBUTION = NOT_ESTABLISHED.
- W-D2: Kontroll-Design-Matrix: leere-Raum-Kontrolle, standardisierte Fernvibration, Referenz-Accelerometer, Zeitmarker, Randomisierung, matched app/power/pose, Wiederholungssessions, preregistrierte Kontraste, unabhängiger Holdout — je mit Diskriminator und Falsifikator.
- W-D3: Nullmodell: unter H0 (keine Kopplung) sind Session-Statistiken austauschbar; definierte Prüfvorschrift für R47-05; keine physische Ausführung.

### E — Modell-/Falsifikationsfundament (3)
- W-E1: NIS-Vorbedingungen als Regression (negatives NIS → typisiert INVALID; fehlende InnovationEvidence → INVALID; NEES ohne unabhängige Wahrheit → NOT_COMPUTED) — Regression aus R46-9, jetzt gegen R47-06 gebunden.
- W-E2: Qd-Orakel-Trennung als Regression: |Q00(q·I-Modell) − Q00(Qc00=0-Modell)|/Q00 ≈ 30001 (R46-9-W-A7-Wert); Verbot der Verschmelzung gebunden.
- W-E3: Naive vs. korrelationsbewusste SE: synthetisches AR(1)-Fixture (n=1000, ρ=0.9, Seed fixiert): naive SE des Mittels unterschätzt wahre Streuung um Faktor ≈ sqrt((1+ρ)/(1−ρ)); Falsifikator gegen „eine Statistik ersetzt Modellwahl".

### F — Live-Recherche (2)
- W-F1: Budget: ≤ 12 Suchanfragen, ≤ 20 Primärobjekte, ≤ 2 Retries; HAC-DANIS (arXiv:2611.03477) bleibt QUARANTINE (Preprint ohne Peer-Review-Evidenz, direkt geprüft).
- W-F2: Direkt abgerufene Primärquellen mit Abrufdatum: Android SensorEvent-Referenz (inkl. Feld firstEventAfterDiscontinuity als relevanter Diskriminator für Lücken), AOSP Batching-Seite (non-wake-up + Suspend-Verhalten als GYRO-Lücken-Kontext), BIPM/JCGM (GUMsuite:2026 — materialles Delta: GUM ist mehrteilig reorganisiert, JCGM 100:2008 bleibt gelistet), BodyTwin-Live-Seite (V8.4.5, last_verified 2026-09-12, unverändert → NO_MATERIAL_DELTA), arXiv 2512.18508 (NIS-Gating-Kontraktion — materialles Delta für R47-06).

### G — Kausal-kanonische Navigation (4)
- W-G1: Falscher Parent-Hash → QUARANTINE (fail-closed), fehlender Vorgänger → scoped SOURCE_GAP (Test-Harness mit mutierten Registry-Objekten).
- W-G2: Wiederverwendete/doppelte ID und falsche Rundenzuordnung → fail-closed Detektion.
- W-G3: Doppelte Hashes gleicher Quelle → Dedup, keine Unabhängigkeit; Korrekturzyklus append-only (/r01 verweist auf Superseded-Objekt, Original-Hash bleibt).
- W-G4: Registry-Kette R47-00…R47-10 konsistent (active=01, states, rule „planned parent is route only"); vorzeitiger Folgeauftrag (R47-02 vor Adjudikation) wird blockiert.

### H — Return und Unabhängigkeit (2)
- W-H1: Self-Disclosure-Digest gebunden; alle benötigten Stack-Dateien vorhanden (15 Pflichtdateien + Runner/Results).
- W-H2: Gates unverändert (physical14=0/14, canonical_negative=0/24, quorum=0/3, full_science=0/10), do_not_sum=true, formal_credit=NONE, Claim-Ceiling C1; First-Seal vor Peer-Review dokumentiert; Custody-Repo unberührt.

## Annahmekriterium

ALL_PREREG_CHECKS_PASS gdw. jeder Witness PASS liefert (preregistrierte typisierte Fehler gelten als PASS des Checks selbst). Jeder FAIL wird wörtlich in 15_RESULTS.json mit Divergenzklasse berichtet. Deviationen werden im deviations-Abschnitt von 15_RESULTS.json vor allen anderen Inhalten aufgeführt.

## Abweichungsvorbehalte

Sandbox-Laufzeit (D-01), Kein-Rohdaten (strukturell), Event-Span-Rate als Cadence-Referenz (Annahme dokumentiert), alle synthetischen Rechnungen mit Seed und exakten Parametern im Runner.
