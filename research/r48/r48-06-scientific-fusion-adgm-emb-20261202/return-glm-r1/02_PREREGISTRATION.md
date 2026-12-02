# R48-6 Preregistration (Lane GLM R1, 2026-12-02)

Alle 64 Designs wurden vor Ausfuehrung mit Claim, Positivkontrolle, Negativkontrolle und Verwerfungsregel festgelegt. Status in der Order-Matrix war REQUIRED_DESIGN_NOT_RUN. Diese Preregistration ist die Ausfuehrungsvereinbarung; Abweichungen sind in 11_INDEPENDENT_AUDIT_AND_MUTATION.md dokumentiert (Reparaturzyklus, append-only).

## Cluster FU: Scientific Fusion (FU-01 bis FU-12)

- FU-01 Intake/Matrix-Mapping: 64 Designs vollstaendig zugeordnet. PASS wenn Summe 12+12+12+10+10+8 = 64.
- FU-02 X11/X06-Replikation (b-first-then-eps, tau=1.0, sig=0.25, 4000x20x100, Seeds 480502/480602, eigenes LCG): naive Flatten-Testrate ~84%, Session-Level ~5%. PASS wenn naiv in [70%,95%], Session in [3%,9%], Ratio > 8. Status: DISTRIBUTION_LEVEL_NOT_EXACT (keine numpy-Seed-Kompatibilitaet).
- FU-03 Nullhierarchie: naiv << session-level, CR1 konsistent mit session-level. PASS wenn SE_naiv*3 < SE_session und CR1 in [0.8,1.2]*SE_session.
- FU-04 Kalibrierung an rotem Rauschen (rho=0.21): naive SE hebt Fehlalarm auf ~11% (X-Befund 11.3%), Block-Mittel L=5 nominal. PASS wenn naiv in [8%,16%], L=5 < 7.5%.
- FU-05 gepaarter Held-out-Loss mit MCID=0.05 und Holm (3 Endpunkte). PASS nur bei Holm-Signifikanz UND Effekt > MCID.
- FU-06 Regimewechsel: aus Regime 1 importierte AR(1)-Dynamik ist im Regime 2 (weisses Rauschen) schlechter als der Trivialpraediktor. PASS wenn Ratio > 1.5.
- FU-07 Shared-Model-Abhaengigkeit: design effect > 1.5, n_eff < 267 von 400.
- FU-08 Kovarianz-Fusion (rho=0.8): naive Unabhaengigkeit > 9% Fehlalarm, joint-known nominal, Covariance-Intersection konservativ < 5.5%.
- FU-09 Numerik/Gauge: ULP 4096 ns bei 6e10 ns (X07), Halb-ULP kollabiert (ties-to-even), Delay ohne Anregung nicht identifizierbar, mit Excitation identifizierbar.
- FU-10 Conformal: Coverage >= Nominal (alpha=0.1), NIS-Gating < 2% Verwerfung, Abstentionsbreite dokumentiert.
- FU-11 VIS-Gates auf synthetischem Spektrum: SNR-Gate, Rahmen-Gate, kein L0-Write.
- FU-12 integrierte Fusion + Ablation (gepaart): jede Komponente traegt bei, Full-Pipeline beste Held-out-Guete, Synergie calib+cluster.

## Cluster AD: Automated Documented Thought Modules / ADGM (AD-01 bis AD-12)

- AD-01 Claim-Taxonomie: 7 Fixtures korrekt klassifiziert; valide ABSTENTION ist Positivkontrolle.
- AD-02 Disconfirming Evidence: zwei Rivalen mit Diskrepanz-Vorhersage; H2 wird verworfen, H1 ueberlebt; Test war faehig zu scheitern (DISCONFIRMATION_CAPABLE).
- AD-03 CIC: benigne Kontextaenderung invariant, Regelwechsel sensitiv.
- AD-04 ECE_cal < 0.06, Brier < 0.25, 2sigma-Band kleiner Bins respektiert.
- AD-05 Mini-JSON-Schema-Validator (Spiegel von 05_ADGM_SCHEMA.json): Instanz PASS, 3 Decoys FAIL mit richtigem Grund.
- AD-06 Vacuity: empty/circular/tautology/self-asserted -> REFUSED_FOR_VACUITY; ehrliche Negative und Abstentions werden NICHT abgelehnt (FR=0).
- AD-07 Ambiguitaet -> QUARANTINE statt erfundener semantischer Garantie.
- AD-08 Citations: existence/support/completeness auf Fixture-Korpus; EXISTS_NOT_SUPPORTING ist eigener Status.
- AD-09 Status-Trennung scientific/action/transport ohne Auto-Cascade.
- AD-10 Revisionen: Supersedes-Kette, Prior-Immutability via Hashkette, Tamper-Erkennung.
- AD-11 Graph: typisierte Kanten erzwungen, Quarantine isoliert, EGASO DESIGN_ONLY.
- AD-12 Bounded Revisions (max 3) und keine Hidden-Thought-Extraktion (REFUSED_CAPABILITY_ABSENT).

## Cluster MB: Ephemeral Node Microbenchmarks (MB-01 bis MB-12)

- MB-01 T0/T1/T2-Trigger mit TTL-State-Machine; Aktion nach TTL abgewiesen.
- MB-02 node-scope Canaries ohne Universal-Score (NOT_COMPUTED_BY_DESIGN).
- MB-03 concealed Seeds + one-shot FINAL; ohne unabhaengigen Custodian als SELF_ATTESTED_LIMITATION getypt.
- MB-04 X12-Replikation exakt nach 07_DEV_WITNESS.py: 8 Fixtures (g1..g4, expected), Gates allow/deny/structural-all -> FA4/FR0, FA0/FR4, FA0/FR0; Bound 1-0.05^(1/8) = 0.31234.
- MB-05 Reversal Learning (synthetischer Bandit): Adaptations-Lag messbar, keine needless-switch Explosion.
- MB-06 Noise/Missingness (gepaart, Imputation): monotone Verschlechterung.
- MB-07 Revisions-Subtraktion: G_revision = (wrong->correct minus correct->wrong)/N netto positiv; FA-Kosten sichtbar.
- MB-08 Selective Risk: Abstention im Unsicherheitsband senkt Risiko; Brier < 0.25.
- MB-09 Zero-Event-Exact-Bounds fuer n=8/20/48/59/299 exakt (X12-Konstanten).
- MB-10 B0-B4 Equal-Budget auf deterministischem Proxy; Label NOT_LLM_EFFICACY.
- MB-11 Drift-Gate ohne Fehlalarm auf stabilem Fenster; Stale-Readback invalidiert Zustand (X08-Gegenstueck).
- MB-12 Timeout/Cleanup/Safe-Lane: Ergebnis bleibt bei Ueberlauf erhalten.

## Cluster EV: Independent Evaluator Integrity (EV-01 bis EV-10)

- EV-01 Frozen Evaluator (R48-5-Runner) mit identischem Run-SHA; Oracle-Mutation muss vom Seal erkannt werden.
- EV-02 Candidate/Evaluator-Trennung mit Common-Dependency-Audit.
- EV-03 Guard-Intercept vs reales Verhalten; Harness-Fehler werden HARNESS attribuiert, nicht dem Kandidaten.
- EV-04 Metamorphe Richtungs- und Skalen-Invarianz; minimale Funktionalitaet.
- EV-05 Holdout-Leakage: kein Holdout vorhanden, ehrlich deklariert; SAME_DATA_RETEST_NOT_CONFIRMATORY.
- EV-06 Positiv/Negativ/Ambiguous-Labels mit unabhaengigem State-Oracle (Aufrufzaehlung).
- EV-07 physisches Raster NICHT verfuegbar -> NOT_RUN_RESOURCE; Proxy als Proxy gelabelt; semantische Checker-Grenze dokumentiert.
- EV-08 gepaarte Sign-Flip-Permutation (4096 Permutationen, Cluster=session); kein Overclaim bei kleinem Effekt.
- EV-09 Source-Register fuehrt widersprechende und irrelevante Quellen mit (NEGATIVE_EVIDENCE_RETAINED).
- EV-10 Reproduzierbarkeit/Versions/Lizenz; kein Model-Efficacy-Claim.

## Cluster P: NEXUS-IAP V0.3 (P-01 bis P-10)

- P-01 X08-Fix: Replay nach TTL-Verfall -> STALE_REPLAY_DENIED (nie ok=true mit readback-mismatch).
- P-02 X09-Fix: unbekannte Policy -> DENY_UNKNOWN_POLICY; falscher Expected Head -> DENY_HEAD_MISMATCH.
- P-03 X10-Fix: leeres Artefakt -> DENY_EMPTY_ARTIFACT; Digest-Luege -> DENY_DIGEST_MISMATCH.
- P-04 volles Binding (principal/action/repo/ref/orderId/revision/digest); jeder fehlende Slot abgelehnt.
- P-05 atomares CAS: zweiter Writer abgewiesen, kein lost-ACK-Doppelapply, Revocation pro Order.
- P-06 kanonisches JSON (RFC 8785-lite): sortierte Keys, int64-ns als String, NONFINITE_REJECTED.
- P-07 Hash-Chain: Fork/Truncation/Replay erkannt; unabhaengiger Checkpoint.
- P-08 Archive: Bounds, Redaktion, exakter Readback, public-safe.
- P-09 untrusted workflow/webhook: Broker feuert keinen Webhook, kein Auto-Activation, lokaler Fallback.
- P-10 Memory-Quarantine vs Publication vs Scientific-Acceptance getrennt; denied-state Invarianz.

## Cluster OR: Orchestration / Puzzle (OR-01 bis OR-08)

- OR-01 Puzzle-Ledger vollstaendig (12 Karten, 5 Cluster, SOURCE_GAP-Typisierung B3/C1/C3/E2).
- OR-02 Receipts B1/B2 vorhanden; B3 als SOURCE_GAP ohne Receipt (kein Fake-Receipt); tokenisierte URL nicht uebernommen.
- OR-03 Enforcement: C2 lokal belegt; C1/C3 nicht ueberbehauptet (DESIGN_ONLY_STATUS).
- OR-04 D-Cluster: Verhaltensmessung mit concealed Seeds; KEINE Awareness-Inferenz.
- OR-05 E-Isolation: E1 belegt, E2-Luecke als offener Angriffspfad dokumentiert.
- OR-06 Matrix/Graph/Edge-Rationale mit Ablations-Nonredundanz.
- OR-07 IOSO/EFG/SPR: Retention ohne Adoption; AUTOMATIC_ADOPTION=NO.
- OR-08 R7-Eligibility: NEGATIV (4 SOURCE_GAPs, kein Raster, kein Custodian); Restgaps-Register gefuehrt.

## Verwerfungsregel

Ein Design gilt als FAIL, wenn die im Runner implementierte Abbruchbedingung verletzt wird. Alle FAILs der ersten Ausfuehrung wurden als Konstruktionsdefekte der Lane behandelt, repariert und append-only in 11 dokumentiert. Kein Ergebnis wurde nachtraeglich an ein Wunschresultat angepasst; die Erwartungswerte wurden vor dem ersten Lauf fixiert.
