# R47-06 GLM-R1 · 06_SO_SKILL_CONSOLIDATION_AND_ROUTING (R47-SO-06) — 2026-12-01

Status: ACTUAL (synthetische Fixtures, deterministisch; KEIN LLM im Loop). EGASO V0.4 / EGRR V0.1 gemäß 04_SYMBIOSIS_PROTOCOL.md. Custodian NOT_ESTABLISHED; keine synthetische Wirksamkeits-Claim; Modellidentität GLM/Z.ai, Version UNKNOWN.

## Skill-Kandidaten (IDs, kein Registry-Mutation)

- NS001..010: unverändert aus R47-4/R47-5 als Kandidaten-Identitäten erhalten; NS005 (shared-bias T0005-Korrektur 0.25*(v+4·u_b²)) bleibt SCOPED auf den FUSION-Kontext, nicht generalisiert (SO06-08: out-of-scope → SCOPE_MISMATCH; Transfer erfordert Re-Verification, kein freier Ride).
- NS011 finite covariance (FUS06-11-Anker), NS012 known joint covariance (FUS06-06), NS013 conservative unknown cross-dependence (FUS06-07), NS014 statistical consistency (FUS06-12), NS015 skill routing (SO06-02/06), NS016 immutable exact rollback (AB06-05), NS017 nonvacuous evidence+authority (SYM06-02/03), NS018 consolidation and resource efficiency (SO06-05/SYM06-04).

## K-Reifegrade (lokal zu EGASO; ersetzen NICHT Sensor-L0..L3 oder Claim C1)

- K0 Original-Evidenz → K1 reproduzierter scoped Finding → K2 ausführbarer Kandidat → K3 unabhängiger Transfer → K4 separat autorisierte Integration. Alte vorgeschlagenen L0..L4-Maturity-Labels sind auf K0..K4 abgebildet, nicht umbenannt/verworfen. In dieser Lane erreichte Maximalstufe: K2 (SYM06-01); K3 nur als Testdesign (SO06-04), K4 nie.

## Zeugenergebnisse (SO06, Seeds 478101..478108)

- SO06-01 Kontrast (length-matched, Signal-or-Noise-Design): no-skill 0, irrelevanter Skill 0 (gleiche Textlänge), passender Skill 1 — strikt; |irrelevant−no-skill| = 0 ≤ 0.05.
- SO06-02 Scope-Routing: im Scope wirkt der Skill; außerhalb → getyptes SCOPE_MISMATCH, Agent nach Verweigerung nicht aufgerufen, kein Nutzen; Fehlbindung erkannt (Toleranz 0).
- SO06-03 Paired Vergleiche: equal-budget (6 Calls je Arm; Skill 1 vs. no-skill 0) UND equal-quality (no-skill-Ziel im Budget NOT_ATTAINABLE) getrennt berichtet; A1 = 0 Lern-Feedback-Aufrufe (exakt); alle Scorer-Aufrufe gezählt.
- SO06-04 Gefrorener Holdout: Digest 14b07e81749d16684456d353054989675cc3e9a46457f152196fdc749493c798 vorab versiegelt; Transfer ohne Retraining Score 1, 0 Lernaufrufe; lokale Retention erhalten; globale Namespace-Kollision degradiert Retention (wie R47-5 SO05-06, neue Seeds).
- SO06-05 Dedup/Konsolidierung: Doppelquelle → duplicate=true, distinct bleibt 1; echter neuer Payload → distinct 2; kein False-Dedup (Payload-Hash-Vergleich exakt).
- SO06-06 EGRR-Routing E0..E4 nach bekannter Evidenzverfügbarkeit (nicht hidden truth): q1→E0 (exact-verified-reuse NUR mit proven Preconditions; blockierte Preconditions → E2-Fallback), q2→E1, q3→E2, q4→E3, q5→E4; Reopen monoton (Revision 1→2); Counter-Evidence invalidiert scoped reuse. Timing p50/p95/p99 lokal, 40er Sample (D-08-Klasse, op-budget): p50=p95=p99=0 (Timer-Auflösung — kein p95≤1s-Claim möglich, Ziel bleibt proposed only); OVERLOAD_TYPED.
- SO06-07 Custody: Custodian NOT_ESTABLISHED geflaggt; kein Query im finalen Training geclaimbar.

## EGRR-Vertrag (V0.1, beobachtbar implementiert)

- Route nach BEKANNTER Evidenzverfügbarkeit: E0 exact-verified reuse (Preconditions bewiesen) → E1 analytische Herleitung → E2 Primärquellen → E3 Experiment → E4 unabhängige Adjudication bei proposed adoption. Kein zwingender sequenzieller Aufstieg; Quarantine/Abstain bei Unzulänglichkeit; unabhängige Final-Verifikation unabhängig von der Route; Cache-Key pinnt task-model-harness-skill-evaluator-source-authority-Versionen; keine globale Optimierung, kein rekursiver autonomer Task-Start.

## Deskriptiver Pilot (PL, Arm-Mechanik; NOT_LLM_EFFICACY)

- Matched Fixtures über Arme (Task-Seeds identisch: C00=479001, C01=479002, C10=479003, C11=479004, L-0002); Holdout-Digest 264e5b8b…6b8b vor Ausführung gefroren (makeTasks(479099,6)).
- Scorer-Aufrufe: A0=16, A1=16, A2=20, A3=20; Lernaufrufe: A0/A1=0, A2/A3=4; verScore nur A2/A3=1. Holdout: A0=0, A1=A2=A3=1. Dev-Seeds 479011..479014, Holdout-Seeds 479021..479024.
- Lesart (rein deskriptiv, deterministische Fixture, kein Modellurteil): Arme mit Evidence+Verifier-Route (A2/A3) lösen Holdout; feedback-freie Kandidaten-Edits (A1) ohne Scorer im Lernen lösen hier auch, aber ohne gelernte Verbesserung; fixed baseline (A0) nicht. Budget-Überschreitung getypt (BUDGET_EXCEEDED), Burn-down monoton (PL-06); Routing vollständig geloggt (PL-05, 6 Zugriffe); Stale-Revision verweigert (PL-04, STALE_REVISION_DENIED).
