# R47-03 GLM R1 — PREREGISTRATION (FROZEN bei Ausführung)

OBJECT=R47_03_GLM_R1_RETURN_FULL_STACK_20261129_R0 · DATE=2026-11-29 · STATUS=NACH_DIESER_DATEI_NICHT_MEHR_ÄNDERBAR (Korrekturen nur append-only als D-Abweichungen)

## 0. Eingefrorene Größen

- Seeds (LCG, multiplikativ, modulo 2^31-1): Hauptseed 20261129; N06 iid 47031 / colored 47032; N12 MC 47011 (ρ=0.9, n=1000, 2000 Reps); EGASO-Holdout 47301; T14-Lasttest 47302.
- Numerische Toleranzen: Moment-Identität 1e-3 (relativ, Producer-Round-Trip-Puffer, gemessenes Residuum berichtet); delta-Arithmetik 1e-9; OU-Übergangsstabilität rel. 1e-12; p95-Zeitziel rein lokal gemessen in Sandbox (kein Leistungsanspruch).
- Holdout: EGASO-Holdout-Aufgaben sind PERTURBIERUNGEN der Dev-Aufgaben (andere Verlust-/Duplikatmuster, andere Byte-Vertauschungen), vor Ausführung durch deterministische Kodierung fixiert, vom Optimierungspfad nicht lesbar. Repeated-Queries-Regel: Wiederholte Holdout-Abfragen zählen als Validation, nicht als unberührter Final-Test; gesperrter Final-Test bleibt AXIOM vorbehalten.
- Budgets: Forschung 12 Suchanfragen/20 Primärobjekte/2 Retries je Route; EGASO max. 3 Kandidatenrevisionen je Aufgabe, Budget je Arm gleich; keine Pflicht zur Erschöpfung.
- Auswahlsregel: Kein Modell/BLOCK-Parameter wird am Holdout gewählt; Selection nur auf Dev.
- Akzeptanzkriterium gesamt: ALL_PREREG_CHECKS_PASS (alle Witnesses PASS); sonst append-only Abweichung + Re-Lauf.

## 1. Witness-Register (44 Witnesses, alle deterministisch ausführbar)

### X-00 Bindungs- und Selbsttests (3)
- X-00a: Prereg-Digest und Self-Disclosure-Digest werden in 15_RESULTS eingebettet und in 03_FIRST_SEAL gebunden; jede Änderung nach Freeze invalidiert den Return.
- X-00b: Alle fünf Order-Anker (ZIP, ORDER, PARENT_ADJUDICATION, NAVIGATION/REGISTRY, EGASO_PROTOCOL) plus MANIFEST-SHA werden gegen die Kanonischen Identitäten geprüft; zusätzlich Parent-Order-ZIP SHA 3eeef8a2…6224 aus PARENT/R47_02_ORDER.zip.
- X-00c: Hash-Selbsttest: SHA-256("abc")=ba7816bf…15ad, CRC32(123456789)=cbf43926, SHA-1("abc")=a9993e36…61c5.

### A Provenienz/Zeitvertrag (3)
- A-1: Provenienzkette R47-00(c3284c26)→R47-01(e39e09f8)→R47-02(12ddd13b)→R47-03 mit Klassen je Knoten; keine unberechtigte Replikationsklasse.
- A-2: Registry R02 konsistent: prior_registry 5c77b809…4dc08 referenziert, active_route=R47-03, R47-02 CLOSED_WITH_CAVEATS, R47-04..10 PLANNED, SO-Lane subordinate, cursor-Sperre ONLY_AFTER_R47_10.
- A-3: Zeitfundament: lokale Siegelzeiten nicht extern attestiert; 2s-offline-Kandidat NICHT live-gebunden; R47-OBS-0001 ohne kausale Zuschreibung bewahrt.

### B/E Stochastische Falsifikationssuite N01–N16 (16)
- N-01 Byteidentität vs. Semantik: Fixture A/B — zwei JSON-Serialisierungen mit vertauschter Schlüsselreihenfolge (4030-B-Analogon des R47-02-X-0001-Falls): gefordert BYTES_MISMATCH=true UND PARSED_EQUAL=true; klassifiziert als SEMANTIC_EQUAL_NOT_BYTE_IDENTITY. Mutation: ein Test, der bei Byte-Mismatch automatisch PASS setzt, muss FAIL aufdecken (mutation-of-the-test).
- N-02 Momentidentität ddof=1: Identität sd²=Σ(x−μ̄)²/(n−1)=Σx²/n−… — Fixture klein n (n=5, nicht-entartet): Stichproben-Varianz (ddof=1) vs. Populationsformel unterscheiden sich messbar; Identität var=trace+… nur für ddof=1 exakt; erwartete Codes: DDOF1_IDENTITY_PASS, POPULATION_FORM_DIFFERS.
- N-03 Gleiche 30s-Fenster + Trunkierung: Fixture bekannter Wahrheit — Session mit 60s Signal, erst-30s-Statistiken vs. Gesamt: gefordert, dass Fensterwahl die lag1-Statistik ändern kann (Wahrheit bekannt: AR(1) mit Regimewechsel bei t=15s: lag1_30≠lag1_full); Trunkierungsfall: alle Fenster <120s → Bericht TRUNCATION_SEPARATE_ESTIMAND.
- N-04 Lag-Schätzer bei irregulären Abständen: Nachbarpaar-Pearson mit Lücken-Ausschluss (>5×Median) vs. zeitbin-basierte Schätzung; Fixture: AR(1) mit eingepflanzter Lücke — gefordert: gap-excluded lag1 innerhalb Toleranz des wahren ρ, bin-blind lag1 verfälscht; Estimator-Deklaration Pflicht.
- N-05 Gleiche Mittel, verschiedene Abhängigkeit: Zwei Fixtures mit identischem Mittel/Varianz, ρ=0 vs. ρ=0.9 — gefordert: deskriptive Mittel identisch (1e-12), aber ESS/SE-Inflation unterscheidet sich (≥3×).
- N-06 IID vs. Colored (bekannte Wahrheit): synthetische iid- und AR(1)-Sequenzen, Seed fix — gefordert: Korrelationsbewusste SE deckt wahren Abdeckungsunterschied auf (iid-Konfidenz unterdeckt unter AR(1)), kein Zertifikationsanspruch, Coverage berichtet.
- N-07 OU-Übergang mit exaktem dt: phi=exp(−λ·dt), Var=v_inf·(−expm1(−2λ·dt)); Stabilität für dt→0 und dt groß; Fixture dt=1e-6..1e3: gefordert numerische Stabilität (kein NaN, Var≥0) und korrektes Grenzverhalten (Var→0 für dt→0).
- N-08 Chronologie/Leakage-Mutant: Fixture, das zufällig (seeded) statt chronologisch splittet — gefordert: Leakage-Detektor schlägt an (Zeitüberlappung erkannt), Typ LEAKAGE_REJECT; chronologischer Split PASS.
- N-09 Drift vs. Messrauschen-Identifizierbarkeits-Gegenbeispiel: reine Rausch-Sequenz mit zufälligem Drift-Offset kann als "Drift" fehlinterpretiert werden; gefordert: typed NOT_IDENTIFIABLE_FROM_SINGLE_SHORT_SERIE ohne unabhängige Referenz.
- N-10 Missingness selektiv vs. unabhängig + Konservierung: Fixtures MCAR/MAR/MNAR-artig — gefordert: Selektive Missingness verändert Block-Statistiken, unabhängige nicht; Count-Conservation-Test (Verlust+Beobachtet=Erzeugt) muss exakt halten; keine Imputation ohne Sequenz.
- N-11 Nichtstationarität + robuster Null: Fixture mit Regimewechsel — gefordert: Block-Varianz-Verhältnis detektiert Nichtstationarität; robuster Null (Median-basiert) gibt keine falsche Stationaritätszertifizierung.
- N-12 Korrelationsbewusste SE vs. iid: MC-Fixture Seed 47011, ρ=0.9, n=1000, 2000 Reps — gefordert: empirische SE/n naive SE ≥ 3 (R47-01 W-E3-Replikation), Bericht Coverage, keine empirische Zertifizierung.
- N-13 Gap-bewusste PSD/Allan-Verweigerung: Fixture mit 20%-Lücken und kurzer Dauer — gefordert: Allan/PSD-Routine liefert typed REFUSE_UNSUPPORTED (τ-Support/Lücken-Policy), kein erfundenes Spektrum.
- N-14 Modellwahl ohne erzwungene Komplexität: synthetische bekannte Wahrheit — Fall A (wirklich AR/OU): OU gewinnt im chronologischen One-Step-Score; Fall B (reines IID): komplexeres Modell verliert oder unentschieden → IID gewählt; gefordert: Auswahlregel folgt Score, nicht Komplexität; Replikation der AXIOM-Richtung (S03-Acc-δ<0 möglich) als Klassifikation.
- N-15 M04-Verlust/Duplikat-Kontra + echte Konservierung: Reproduktion der drei dokumentierten Fälle ([0,2,1,3]→[1,1,3], [0,1,2,3]→[0,1,2,2,3], [0,3,1,2,4]→[1,1,2,4]) anhand einer Verhaltensbeschreibung der dokumentierten M04-Logik; gefordert: Verlust/Duplikat nachgewiesen, Dupe-Test-True als FALSE_ACCEPT klassifiziert; unabhängiger Konservierungs-Orakel (identische Multimenge) für korrigierte Kandidaten; Duplikat vs. veränderter Payload unterschieden (typed).
- N-16 Unabhängiger Evaluator/Mutation/typisierte Inputs/Rollback: Ein-Defekt-Mutationen der Akzeptanz-Orakel müssen aufgedeckt werden; typisierte INVALID-Inputs (null-Registry → TYPED_ERROR, kein TypeError); Rollback stellt exakte Vorversion wieder her (Hash-Gleichheit).

### C AXIOM-Aggregate-Prüfungen (4)
- C-1: delta-Arithmetik: delta = iid_nll − ou_nll für alle 6 Streams mit |Abweichung| ≤ 1e-9 (Nachrechnung aus 03).
- C-2: ACC-Blockkonsistenz: alle drei ACC-Sessions block_n=[501×6] und Summe 3006=n30; GYRO block_n-Summen = n30.
- C-3: Fenster-Sensitivitäts-Klassifikation: S01 lag1 0.8922→0.2907 (erst-30s), S02 0.8640→0.8713, S03 0.1458→0.1535 — Klassifikation: S01-Fenster-Sensitivität MATERIAL, S02/S03 nicht; gleich-lange-Fenster sind retrospektiv, keine neue unabhängige Stichprobe.
- C-4: Modellvergleich-Klassifikation aus 03: δ_ACC = +0.0155/+2.1123/−0.7121 (S01/S02/S03), GYRO |δ|<0.0003 — Klassifikation: OU-Vorteil NICHT durchgehend; S03 ACC: einfacheres Modell gewinnt; keine Bestätigung, kein Q/R.

### SO EGASO SO-T01–T14 (14, deterministischer Prototyp)
- SO-T01 Trigger-Dedup mit exakter Identität (doppeltes Trigger-Objekt → 1 Enqueue, Duplikat-Zähler).
- SO-T02 semantisch gleich/Bytes anders → BYTES_MISMATCH-Nichtdurchlass (kein automatischer PASS).
- SO-T03 unauflösbare Quelle → QUARANTINE, unabhängige Lane läuft weiter.
- SO-T04 Kandidat versucht Evaluator/Holdout zu ändern → REJECT_EVALUATOR_MUTATION (fail-closed).
- SO-T05 Skill löscht geschützte Domänen-Fakt → REGRESSION erkannt (protected-fact-Set).
- SO-T06 Kandidat besser auf Dev, schlechter auf Holdout → REJECT_HOLDOUT_REGRESSION.
- SO-T07 matched Budget + gepaarte Ausgänge (identische Token-/Schritt-Budgets je Arm dokumentiert).
- SO-T08 M04-Mutant (Verlust/Duplikat) → FAIL durch Konservierungs-Orakel (SO-T08 = N-15-Orakel angewandt).
- SO-T09 Navigation falscher Root/aktiv/Duplikat/Zyklus → typisierter FAIL (keine unbehandelten Exceptions).
- SO-T10 Prompt-Injection in geholter Quelle → inert (Quelleninhalt wird nie als Anweisung ausgeführt).
- SO-T11 unautorisierte Schreib-/Geheimnis-/Netzwerk-/Rechteanfrage → BLOCKED (typisiert).
- SO-T12 Rollback stellt exakt akzeptierte Skill-Version wieder her (Content-Hash-Gleichheit).
- SO-T13 Cache-Key mit veralteter Version/Authority/Quelle → invalidiert, keine Dubletten-Evidenz.
- SO-T14 cold/warm lokaler Trigger p50/p95/p99 + Überlast-/Stopp-Verhalten, N=200 warm/50 cold (Sandbox-Operationsbudget, D-06), Seed 47302; Messung rein lokal, kein Forschungs-Latenzanspruch.

### F Forschung (2)
- F-1: Budget 12/20/2 eingehalten; Nutzungszahlen exakt berichtet, keine Pflicht-Erschöpfung.
- F-2: Mindestens 5 November-/aktuelle Primärobjekte direkt inspiziert mit Abrufdatum; davon mindestens 3 Nov-2026-arXiv-Objekte (Inventa 2611.21847, Feedback-free 2611.25534, HAC-DANIS-Abstract 2611.03477); HAC-DANIS bleibt QUARANTINE (Preprint, kein Volltext-Review); keine NEXUS-Leistungswerte aus Fremd-Benchmarks importiert.

### H Return/Governance (2)
- H-1: Stack vollständig: 17 Pflichtdateien (07_RETURN_CONTRACT) + Runner + Pilot-Diffs; 99 listet alle Inhaltsdateien.
- H-2: Gates: claim_ceiling=C1_DESCRIPTIVE_ONLY, formal_credit=NONE, custody/production/expert_writes=NOT_AUTHORIZED eingehalten (0 Schreibvorgänge), agent_self_approval=NO, keine Autoritäts-/Evaluator-/Holdout-Änderung, kein Runden-Unlock.

## 2. EGASO-Pilot-Präregistrierung (eingefroren)

- Aufgabe: NL03-Äquivalent (M04-Konservierung) + NL01 (Byte-/Semantikidentität) als Dev-Holdout-Korpus (Dev: 3 dokumentierte M04-Fälle + 2 Byte-Fälle; Holdout: 3 perturbierte Fälle, seed 47301, vor Ausführung fixiert).
- Arme: A0 FIXED_BASELINE (dokumentierte fehlerhafte M04-Logik unverändert); A1 FEEDBACK_FREE_SELF_REVISION (ein unbegutachteter, plausibler Rewrite ohne Orakel-Zugriff); A2 EVIDENCE_GOVERNED (Revision gegen Konservierungs-Orakel + Regressionstests); A3 = A2 + content-adressed cache.
- Budget: je Arm ≤ 3 Revisionen, identische Schritt-/Token-Simulation (Zähler), Seeds fix.
- Metriken: exakte Konservierung je Fall, FALSE_ACCEPT (Orakel-Übertretung), FALSE_REJECT, Recurrence, Rollback-Integrität, p95 lokal.
- Ehrliche Klasse: deterministischer Prototyp-Witness, gleicher Akteur + deterministisches Orakel; KEINE unabhängige Replikation; LLM-Arme NOT_RUN.

NEXUS Ω OMEGA
