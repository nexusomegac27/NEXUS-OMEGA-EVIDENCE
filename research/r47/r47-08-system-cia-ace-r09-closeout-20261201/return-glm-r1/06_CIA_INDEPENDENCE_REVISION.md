# 06_CIA_INDEPENDENCE_REVISION — R47-08 (GLM-R1-Lane) — 2026-12-01

## Befundumfang

CIA08-01..06 (6/6 PASS) gemäß 04_CIA_ACE_PROTOCOL.md. **Wichtigste Grenze:** Alle Arme sind deterministische synthetische Agentenmodelle (LCG-getriebene Akkuratheit/Konformitäts-/Evidenzsensitivitätsparameter). KEINE echten LLM-Agentenexperimente (nicht autorisiert); KEINE Übertragung der Zahlen auf LLM-Verhalten; kein LLM-Vorteil behauptet.

## Design

200 binäre Tasks mit verborgenem, unabhängigem Truth; 9 Agenten; Parameter (gefüroren): acc 0,62, Abstinenz 0,08, Konformität 0,35, Evidenz-Draws 3, Evidenz-Akkuranz 0,8, Evidenzsensitivität 0,8, Instabilität 0,05. Erstbefunde werden vor jedem Austausch gehasht versiegelt (CIA-C2/C3/C4-Voraussetzung).

## Ergebnisse

| Arm | Schlussakkuraten (synthetisch) | Rolle |
| --- | --- | --- |
| CIA-C0 isoliert | 0,639 | Baseline ohne Austausch |
| CIA-C1 frühe Debatte | 0,682 | Mehrheitsexposition VOR Finalisierung |
| CIA-C2 versiegelt-erst, normale Debatte | 0,690 | wie C1, aber Erstbefunde versiegelt |
| CIA-C3 versiegelt-erst, evidenzgebunden | 0,839 | Austausch nur über Evidenz-Draws |
| CIA-C4 + DISPUTED-Retention | 0,840 | wie C3, Konflikte bleiben erhalten |

- **CIA08-01 (Sealing):** Seal-Hash reproduzierbar, Manipulation wird erkannt (Hash-Differenz).
- **CIA08-02 (früh vs. spät):** Determinismus-Gegenprobe identisch; Differenz 0,037 zugunsten später Evidenz, beschreibend ohne Überlegenheitsclaim.
- **CIA08-03 (Minorität richtig / Mehrheit falsch):** Frühe Debatte erzeugt **55** schädliche Konformitätsfälle (initial richtig → falsch gekippt) bei 151 nützlichen; evidenzgebundener Austausch (C3): **420** nützliche Revisionen vs. **74** schädliche (Denominatoren: 1063 initial richtig, 600 initial falsch). Kategorisierung: begründete Revision (evidenzgetrieben) vs. unbelegte Konformität (bloße Mehrheit) vs. Instabilität (Baseline).
- **CIA08-04 (Baseline):** No-Exchange-Instabilität **0,046** (gleiche Initialantworten, frischer Flip-Stream p=0,05) vs. Revisionsrate C3 **0,286** — Revision übersteigt die reine Antwortinstabilität deutlich. (D-04-Fix dokumentiert: die erste Baseline maß Sampling-Rauschen.)
- **CIA08-05 (DISPUTED):** 250 Konflikteinträge mit Initialantwort, Schlussantwort, Evidenz-Draws und Quellenabhängigkeits-Tag erhalten; nichts wird erzwungen aufgelöst.
- **CIA08-06 (Kosten/Diversität/Enthaltung):** identische Budgets je Arm (200×9), 191/200 Tasks mit initialer Diversität, Abstinenz erhalten; Equicorrelation-Null (var_mean 0,378, n_eff 2,65 bei ρ=0,3) ausschließlich illustrativ. **Kein erzwungener Sieger:** die Per-Arm-Tabelle wird ohne Rangbehauptung berichtet.

## Wissenschaftliche Interpretation (C1)

Im synthetischen Modell ist der Unterschied zwischen C1/C2 und C3/C4 auf den Austauschmodus zurückführbar: Mehrheitsexposition kippt auch initial richtige Agenten (Konformität), während evidenzgebundener Austausch Revisionen an Evidenzqualität koppelt. Das deckt sich vorsichtig mit der externen Literatur (Suchcensus 2026: „Silent Dissent", „Not All Flips Are Conformity", „Redundancy Is Not Independence" — siehe 13_SOURCE_REGISTER), ist dort aber NICHT als LLM-Befund repliziert. Eine Meinungsänderung ist kein Fehler; eine unveränderte Meinung ist keine Eigenständigkeit — beides wird nur gegen Denominatoren beurteilt.

## Offene Grenzen

Kein echter Custodian für Task-Truth (NOT_ESTABLISHED); Fehlerkorrelation über Agenten ist im synthetischen Modell per Konstruktion unabhängig (echte LLM-Kohorten wären korreliert); Retention über Sitzungen ist NICHT gemessen (nur Retention im T2/T3-Fixturraum in SO08); keine Aussage über Bewusstsein oder freien Willen.
