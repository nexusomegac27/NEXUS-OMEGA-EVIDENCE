# R46-8 PREREG — GLM-Lane R1 (vorgefroren vor Ausführung; einzige Nachtrag: D06, ebenfalls vor Ausführung)

OBJECT = NEXUS_OMEGA_VIBE_R46_8_END_TO_END_EVIDENCE_TRANSFER_EXPERT_RETURN_GLM_R1_20261129_R0
ORDER = Issue #485 / Draft-PR #486 @ HEAD 92596bf50e63d3d65c9c381db9d4e4e31b03818d, ZIP SHA-256 b23bf61d… (bei Gefrierpunkt bereits verifiziert, siehe 01_INTAKE_INTEGRITY.json)
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY · FORMAL_GATE_CREDIT = NONE · NEW_PHYSICAL_CAPTURE = NO

## 0. Acceptance-Regel
- Alle als EXECUTED registrierten Witnesses müssen PASS liefern, sonst Gesamtstatus PREREG_CHECKS_FAIL mit dokumentierten Divergenzen.
- Als NOT_RUN deklarierte Designs blockieren nicht; sie dürfen nachträglich nicht in EXECUTED umdeutend gezählt werden.
- Jede Abweichung vom Gefrorenen erfordert einen neuen Divergenzeintrag D0n mit Begründung. Nachträgliche Schwellenänderungen sind unzulässig.
- do_not_sum: Teilergebnisse dürfen nicht zu Gate-Krediten summiert werden.

## 1. Divergenzen (vor Ausführung deklariert)
- D01: Python 3.13.5 steht nicht zur Verfügung; 05_REFERENCE.py (SHA 47baa996…) wird als treue TypeScript-Portierung repliziert, nicht als Original ausgeführt. Gleichheitsziel: Canonical-Wire-Digest 0322b647c3c80f3b078df381a0413d4c50ac2de27d624ed60415ef4694dd1e42 byteidentisch.
- D02: SQLite/WAL/Power-Loss nicht verfügbar; die zwei „Datenbanken" sind isolierte transaktionale In-Memory-Stores mit Staging/Commit/Rollback und Verlustinjektion. Semantik-Äquivalenz der 14 AXIOM-Prüfungen ist das Ziel, keine Byte-Äquivalenz der DB-Dateien.
- D03: Kein Netzwerk in der Sandbox; HTTP-Loopback/304 wird typgetreu auf Transport-Simulationsebene modelliert (Transportzustand ≠ Beobachtungsalter), klar getrennt und als Simulation gekennzeichnet.
- D04: Java/Kotlin/Browser/Android-Laufzeiten nicht verfügbar → R8-F-Anteile und Browser-UI-Tests NOT_RUN (explizit, nicht stillschweigend).
- D05: Keine R21-Q/R-Kalibrierung; historische Aggregate bleiben NOT_COMPUTED (NIS/NEES), keine erfundenen Werte.
- D06 (Nachtrag, noch vor Ausführung): Der Van-Loan-Vergleich zu AXIOMs berichteter scipy-Matrix (02_ADJUDICATION „scipy_expm_local") ist als numerischer Vergleich mit exakt berechneter Referenz (Reihen-Expm, nilpotente Dynamik, analytisches Integral) ausgelegt. Weicht AXIOMs berichtete Qd00 vom exakten Wert ab, wird dies als quantifizierter Befund berichtet, nicht als Fehler von AXIOMs Schlussfolgerung (Vorzeichenbefund bleibt unberührt).

## 2. RNG- und Zeitkonventionen
- LCG: s = (imul(s,1664525)+1013904223)>>>0; u = (s+0.5)/2^32.
- Normalverteilte Paare: Box-Muller-Polarmethode mit u1=2u−1, u2=2u−1 (vorzeichenbehaftet).
- witnessSeed(i) = ((imul(46606,104729)>>>0) + imul(7919,i) + 13)>>>0.
- Monte-Carlo-Anzahlen: E1 M=2000, E3 M=200000 (Gate-Statistik, τ=χ²₂(0,99)=9,210340372), die übrigen Witnesses sind deterministisch oder M≤20000. Zeitmessung: Date.now-Deltas, als Beobachtung, nicht als Leistungsanspruch.

## 3. Witness-Register
### Block A — Mathematische Modellbindung
- W00 (EXECUTED): SHA-256-Selbsttest (FIPS-Vektoren: „abc", leer, 1.000.000×„a" entfällt → stattdessen 8-Vektor-Satz), CRC32-Selbsttest („123456789" → 0xCBF43926), Base64-Roundtrip, UTF-8-Roundtrip (Ω, ✦, Pinyin).
- W01 (EXECUTED): Eingangsintegrität: ZIP-SHA == Sidecar; 10/10 CRC; 9/9 Mitglieder-SHA == 99-Liste; MANIFEST-SHA == f81c28b2…; Ref-SHA == 47baa996…; HEAD == 92596bf5…
- W-A1 (EXECUTED, R8-P01): Van-Loan A_neg=[[0,−1],[0,0]], Qc=diag(1e-6,1e-6), dt=0.01: Series-Expm (4×4, Taylor 30 Termauswertung mit Skalierung) vs. analytisches Integral Φ(s)QcΦ(s)ᵀ ≤ 1e-15 rel; Symmetrie ≤1e-18; Cholesky-SPD; Semigroup Φ(dt)² == Φ(2dt) ≤1e-15.
- W-A2 (EXECUTED, R8-N01 als Negativprobe): Modellbindung: Qd01-Vorzeichen muss zu A[0][1]-Vorzeichen passen; Falschpaarung (A_pos mit Qd_neg und umgekehrt) wird typisiert abgelehnt (BINDING_SIGN_MISMATCH).
- W-A3 (EXECUTED, R8-N02): Qd = U·Φᵀ (korrekt) vs. Φ@U (defekt): Defekt wird quantifiziert und durch den Verträglichkeitstest (Qd muss integralidentisch sein) erkannt.
- W-A4 (EXECUTED): R7A-Golden-Fixture-Rekonstruktion: A positiv gebunden + Qd01 negativ → muss BINDING_SIGN_MISMATCH liefern; korrigierte Fixture (A positiv + Qd01 positiv) → PASS.
- W-A5 (EXECUTED): Vergleich mit AXIOMs berichteter scipy-Matrix (negative/positive/original_wrong), Diskrepanz quantifiziert (siehe D06).
- W-A6 (EXECUTED, R8-N03): [[1e308,1.5e308],[1.5e308,1e308]]: skalierte Cholesky/Eigen-Prüfung → typisiert INDEFINITE (det<0 auch nach Skalierung); PSD-nicht-SPD-Fall [[1,0],[0,1e-20]] → SEMIDEFINITE (toleranzbasiert, Toleranz 1e-12·max|a|); reine Determinanten-PSD-Aussage bei Überlauf wird verboten (negativer Kontrollpfad mit 1e308-Determinanten-Überlauf → TYPED_INDETERMINATE statt PASS).
- W-A7 (EXECUTED, R8-N04): UKF n=2, α=1e-3, β=2, κ=0: Wm0≈−1 (downdate-aktiv), Wi≈+250000; linearer Konsistenzfall UKF vs. exaktes KF ≤1e-9; Defektvariante „negative Gewichte stillschweigend auf 0 geklemmt" weicht nachweislich ab (>1e-6) → Klemm-Truncation ist detektierbar.

### Block B — Strikte Intake-Validierung
- W-B1 (EXECUTED): Bytegenauer Strict-JSON-Parser: doppelte dekodierte Schlüssel (a + \u0061) REJECT; gleicher Schlüssel in verschiedenen Objekten OK; „NaN is a string" (Substring im Stringwert) OK ohne Fehlablehnung; NaN/Infinity/-Infinity-Literale REJECT (NONFINITE); einsames Surrogat \ud801 REJECT (STRICT_UTF8); Tiefe>32 REJECT (DEPTH); Zahlen >2^53 als exakte Dezimalstrings behandelt; Trailing-Commas REJECT.
- W-B2 (EXECUTED): Dezimalstring-Regeln: „1\n" REJECT, „-0" REJECT, „--1" REJECT, „9223372036854775808" (Long-Überlauf) REJECT, „9223372036854775807" OK, führende +/Leerzeichen REJECT, Unicode-Ziffern REJECT.
- W-B3 (EXECUTED, R8-N05/N06/N07/N08/N13/N28): Public-Entrypoint (Schema-Diskriminator zuerst): Basis-Record OK; Schema-Bypass (Helfer akzeptiert, Entrypoint lehnt unbekanntes Schema ab) → REJECT; kind=HISTORICAL_PHYSICAL mit synthetischer Quelle → REJECT_UNVERIFIABLE_SOURCE_CLASS; Tick „1\n" → REJECT; Offset „--1" → REJECT; NIS ohne Innovationsevidenz → typed NOT_COMPUTED und Feld-REJECT; Quelle „invented" nicht in Trust-Registry → REJECT_SOURCE_UNKNOWN.
- W-B4 (EXECUTED, R8-N14): Clock-Mapping-Gültigkeitsfenster getrennt von Quellenalter-TTL: abgelaufenes Mapping (valid≤now) → AMBIGUOUS (auch wenn Alter FRESH wäre); gültiges Mapping + altes Ereignis → STALE; Mapping valide, Alter im Intervall → FRESH. Die vier Fälle müssen paarweise unterschiedliche Status liefern.
- W-B5 (EXECUTED, R8-N15/N27): L3-Projektion: private_note und verschachtelte private/raw-Felder rekursiv entfernt; nichtfinale Werte (Infinity/NaN nach Operation) → REJECT; willkürliche sensor_class ohne Registry → REJECT; no-data-numerisch (Wert ohne Evidenzklasse) → REJECT; private Pfade/Digests/Gerätekennungen in L3 → REJECT; Positivprobe: vollständige saubere Projektion OK.
- W-B6 (EXECUTED): Parser-Differential: eigener Strict-Parser vs. JSON.parse über ≥40 Fixtures; jede Abweichung muss einer deklarierten, beabsichtigten Strictness-Regel zuzuordnen sein (Tabelle im 04_RESULTS), sonst FAIL.

### Block C — Evidenztransfer (TS-Port der AXIOM-Referenz)
- W-C1 (EXECUTED, R8-P03): Reproduktion der 14 AXIOM-Prüfungen in identischer Reihenfolge/Semantik mit zwei isolierten Stores + separatem Observer; Ergebnis-Digest-Gleichheit: before/after.public digest == 0322b647c3c80f3b078df381a0413d4c50ac2de27d624ed60415ef4694dd1e42; freshness FRESH→STALE; private_absent true; 14/14 true.
- W-C2 (EXECUTED, R8-N16/N18): Idempotenzschlüssel bindet principal/action/scope/epoch/payload; gleicher Schlüssel + anderer Digest → CONFLICT; verlorener ACK: Sender bleibt pending, Retry → DUPLICATE ohne neuen Effekt; Retry nach neuer Generation rollt nicht zurück.
- W-C3 (EXECUTED, R8-N19/N20, simuliert): Pre-Commit-Fehlschlag (Injektion vor Commit) → ROLLED_BACK, Beobachter sieht nichts; Post-Commit-verlorener-ACK-Absturz (Injektion nach Commit, vor ACK) → Empfänger committed, Sender pending, Retry idempotent; kein doppelter Effekt. Echte Prozess-/Power-Loss-Tests: NOT_RUN (D02).
- W-C4 (EXECUTED, R8-N21): Stale-Generation: verspätete Generation (CAS-Miss) → HOLD_ORDER/GENCE, aktueller Zeiger unverändert.
- W-C5 (EXECUTED, R8-N23/N24): STOP/Lease-Ablauf zwischen Validierung und Commit → HOLD_ORDER ohne Effekt; Aggregat-Budget-Erschöpfung → typed HOLD mit Reservierungsrückgabe.
- W-C6 (EXECUTED): Wire-Kanonik: eigene wire()-Kanonisierung (sort_keys, ‚,',':', allow_nan=false) muss für alle Testobjekte byteidentisch zur Python-Referenzsemantik sein; Negativprobe NaN-Wert → WIRE_REJECTED.
- W-C7 (EXECUTED): Tampering: Snapshot-Manipulation → Observer HOLD_MISMATCH (Digest/Body-Vergleich); Payload-Manipulation unterwegs → Digest-Miss bei Intake.

### Block D — Zeitfundament und Transportsemantik
- W-D1 (EXECUTED, R8-N25): 304-Transportrevalidierung ändert Quellen-Erfassungszeit nicht: Beobachtungsalter aus Ereignisintervall, Transportzustand separat; Assertion: freshness unverändert, transport_state=REVALIDATED.
- W-D2 (EXECUTED, R8-N26): Abruffehlschlag → typed UNKNOWN; explizit kein „Outage"-Schluss; getrennte Statuscodes.
- W-D3 (EXECUTED): Ereignis/Empfang/Veröffentlichung/Abruf-Zeiten: BigInt-ns-Intervall-Arithmetik (age=[now_lo−event_hi, now_hi−event_lo]) → Klassen FRESH/STALE/AMBIGUOUS/UNKNOWN/INVALID_FUTURE/INVALID; 20.000 Zufallsinvarianten (Klassen disjunkt, Monotonie in now, Invalid_future präzedenziert).
- W-D4 (EXECUTED, Designregister): Android-WorkManager/Sensor-Lifecycle/Android-17-QPR3-Beta4-Quellenrevision als Quellenereignisse mit Anwendbarkeit API33 = NOT_ESTABLISHED; Laufzeittests NOT_RUN (D04).

### Block E — Statistische Evidenztreue
- W-E1 (EXECUTED): NW-HAC AR(1) ρ=0,9, N=200, b=floor(4·(N/100)^(2/9))=4: Ablehnungsrate bei nominal 0,05 innerhalb [0,30;0,45] (Reproduktion der R7-Größenordnung 0,36–0,384).
- W-E2 (EXECUTED): Bandbreiten-Sweep (b∈{1,2,4,8,16,32,64}) an E1-Daten: minimum-rate + Selektionsbias dokumentiert; unabhängiger Holdout verbessert die nominelle Größe NICHT auf ≤0,10 (Falsifikation der „Nachoptimierung heilt Größe").
- W-E3 (EXECUTED): Gate-Selektionsstatistik: τ=9,210340372, M=200000, selectedMeanNis innerhalb 1 % von Theorie (2−(τ+2)e^{−τ/2})/0,99 ≈ 1,906966; postCount ≥ 0,985·M.
- W-E4 (EXECUTED): Geteilte-Komponenten-Kompensation: identische Uhr-/Mapping-/Gain-Bindung → Residualkorrelation ≈0 (|ρ|≤0,05); Mismatch in einem Element → Korrelation >0,3 (kompensiert nicht).
- W-E5 (EXECUTED, R8-P06): NIS/NEES für historische Aggregate → typed NOT_COMPUTED (Voraussetzungen fehlen); Positivprobe getypter Enthaltung.

### Block F — Cross-Runtime
- W-F1 (EXECUTED in JS): eigener Fixturkorpus (alle B-Gegenproben + 4 Transfer-Envelopes), korpus-sha protokolliert; Entrypoint auf identischen Bytes doppelt ausgeführt → deterministisch identisch (Output-Hash gleich).
- W-F2 (EXECUTED): drei Laufszeiten-Parität: Python/Java/Kotlin NOT_RUN (D01/D04) — als getypte Einträge, keine behaupteten Pässe (R8-N30: „missing runtime claimed pass" wird als Negativdesign bestätigt: Behauptung ohne Laufzeit wird im Register verweigert).
- W-F3 (EXECUTED): Serialisierungsdomäne: Float-Kanonik (−0, Exponentenform), String-Escapes; absichtliche Ablehnungen vs. Bugs getrennt protokolliert.

### Block G — Integration (Design-only)
- R8-G1..G6 (DESIGN_ONLY/NOT_RUN): Quellen-zu-Modul-Matrix, App-Capture-Lifecycle/STOP, Outbox-Adapter, Browser-Steuerung (isoliert synthetisch falls verfügbar, sonst NOT_RUN), R46-9-Acceptance/Rollback-Map. Keine Geräteinteraktion.

### Block H — Live-Recherche
- W-H1 (EXECUTED außerhalb des Runners): ≥8 primäre Abrufe mit UTC-Beobachtungszeit, exaktem Zitat/Kernpassage, Konflikt-/Anwendbarkeitsbewertung; mindestens ein materieller neuer Befund ODER ehrliches NO_MATERIAL_DELTA. Ergebnisse in 07_SOURCES.md; der Runner registriert die Hashes der Beobachtungsregister (keine erfundenen Bytes).

## 4. Getypte Resultatscodes (Kontrakt)
OK, DENIED, CONFLICT, HOLD_ORDER, HOLD_MISMATCH, DUPLICATE, ROLLED_BACK, COMMITTED_LOCAL, VERIFIED_MOCK, UNKNOWN, NOT_COMPUTED, NOT_RUN, REJECT_* (mit Ursachencode), NO_DATA, FRESH, STALE, AMBIGUOUS, INVALID, INVALID_FUTURE.

## 5. Umfangsdeckel (aus Auftrag, als Ziele)
12 abgesetzte Suchanfragen, 20 Primärobjekte, 2 Transient-Retries/Route, 1 integrierte Implementierung (03_WITNESSES_RUNNER.js), 1 defektgetriggerte Korrektur erlaubt.

## 6. Historische Halter (unverändert übernommen)
physical14 0/14 · canonical_negative 0/24 · quorum 0/3 · full_science 0/10 · ALT_D ACTIVE · E23 HOLD · W1 OPEN · B01–B05 OPEN · cursor PROHIBITED_UNTIL_R46_9_CLOSEOUT · do_not_sum true · formal_gate_credit NONE.

Gefroren: 2026-11-29, vor Ausführung von 03_WITNESSES_RUNNER.js.
