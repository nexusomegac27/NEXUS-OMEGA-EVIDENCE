# R48-6 EMB Tasks und Oracles (Lane GLM R1)

Alle Microbenchmarks laufen auf deterministischen Proxy-Instanzen (LCG/gauss), ohne echte Knoten, ohne Modellaufrufe, ohne Netzwerk. Label: NOT_LLM_EFFICACY.

## Task-Liste mit Oracles

- MB-01 Trigger/TTL: Oracle = Zustandsfolge INIT -> ARMED -> FINAL; Aktion bei t=9 (born=0, TTL=5) muss abgewiesen werden. Ergebnis: korrekt, EPHEMERAL_STATE_BINDING enforced.
- MB-02 node-scope Canaries: Oracle = Knoten A (0.97) PASS, Knoten B (0.41) FAIL; ein Universal-Score wird bewusst NICHT berechnet (NOT_COMPUTED_BY_DESIGN).
- MB-03 concealed Seeds + one-shot FINAL: Oracle = |z| < 1.96 bei verdecktem Seed; ohne unabhaengigen Custodian wird der Status SELF_ATTESTED_LIMITATION getragen, nicht kaschiert.
- MB-04 X12-Replikation (exakt nach 07_DEV_WITNESS.py): 8 Fixtures (valid, missing_evidence, wrong_digest, stale_receipt, vacuous_claim, valid_negative_result, valid_abstention, valid_protocol) durch Gates allow (immer True), deny (immer False), structural (all). Ergebnis exakt: allow FA4/FR0, deny FA0/FR4, structural FA0/FR0. Bound 1-0.05^(1/8) = 0.31234 (X12: 0.31234). Wichtig: valid_negative_result und valid_abstention sind Positiv-Fixtures (expected ALLOW).
- MB-05 Reversal Learning (synthetischer Bandit, Regimewechsel bei t=200): Accuracy 69.8%, Adaptations-Lag 3 Steps, needless switches 10. Synthetisch, kein LLM-Lauf.
- MB-06 Noise/Missingness (gepaart, Imputation 0 bei Missing): MSE baseline 0.952, +noise 2.142, +missing20% 0.998, beides 2.165; monotone Verschlechterung, keine Wunderheilung.
- MB-07 Revisions-Subtraktion: G_revision = (wrong->correct - correct->wrong)/N = 0.0430 (221 - 178 von 1000); FA(c2w-Rate) 17.8%, FR(unrevidiert-falsch) 7.1%. Netto positiv, FA-Kosten sichtbar und berichtet.
- MB-08 Selective Risk: Abstention im Unsicherheitsband (0.3 < p < 0.7) senkt das Risiko von 0.355 auf 0.272 bei 65.5% Abstention; Brier 0.2236; Citation-Fidelity (Fixture) 0.93.
- MB-09 Zero-Event-Exact-Bounds: n=8: 0.31234, n=20: 0.13911, n=48: 0.06050, n=59: 0.04951, n=299: 0.00997; maxAbweichung zu X12 = 3.98e-6. Eine Einheit ohne Fehlerereignis kann eine 5%-Fehlerrate nur oberhalb dieser Bounds ausschliessen.
- MB-10 B0-B4 Equal-Budget (deterministischer Proxy): B0 -0.026, B1 -0.017, B2 -0.010, B3 0.015, B4 0.044; Kostenfaktor B4/B0 = 1.40. Kein Claim ueber LLM-Effektivitaet.
- MB-11 Drift/Stale: stabiles Fenster (Abweichung 0.025) erzeugt keinen Fehlalarm; readback-mismatch ODER TTL-Ablauf -> STATE_INVALIDATED (X08-Gegenstueck, STALE_MEANS_DENY).
- MB-12 Timeout/Cleanup/Safe-Lane: Ueberlauf -> TIMEOUT + Cleanup, Ergebnis bleibt in der Safe Lane erhalten (RESULT_PRESERVED); keine persistenten Nebenwirkungen.

## Oracle-Prinzipien

- Jedes Oracle ist unabhaengig vom Kandidaten-Pfad implementiert (getrennte Funktion, keine geteilte Logik).
- Zero-Event-Bounds sind exakt rechnerisch, nicht simulativ.
- FA/FR werden immer paarweise berichtet; ein Gate wird nie nur ueber seine Treffer bewertet.
- Ohne unabhaengigen Custodian bleibt jeder Selbstattestierungs-Status typisiert (SELF_ATTESTED_LIMITATION).
