# 06_SO_SKILL_CONSOLIDATION_AND_ROUTING — R47-07 (GLM-R1-Lane) — 2026-12-01

## Ausgangslage

AXIOM-Adjudikation R47-06: mechanischer Fähigkeitstransfer SUPPORTED, tatsächlicher LLM-Lernvorteil NOT_ESTABLISHED; Gleichkosten-Defekt (A0 = A3 = 120 Scorer-Aufrufe, dennoch Kostenvorteil via `<=` deklariert); Negativtransfer (86,5 % → 25 % Intervallüberdeckung bei Einsatz außerhalb des Gültigkeitsbereichs).

## Reparaturen in dieser Runde

1. **Pre-Execution-Verweigerung:** Anwendbarkeitsentscheid ausschließlich aus dem WIRE07-Vertrag, VOR jedem Scorer-Aufruf; außerhalb des Gültigkeitsbereichs exakt 0 Aufrufe (SO07-02).
2. **Negativtransfer-Wächter:** Ohne Wächter ist der Einsatz des falschen Skills strikt schlechter als kalibrierte Enthaltung (Penalty-Scoring: −1 je Fehlantwort, hier −20 auf 20 T3-Aufgaben); mit Wächter exakt 0 Degradation (SO07-03).
3. **Kostenclaim strikt:** `COST_ADVANTAGE` nur bei strikt fewer Aufrufen; Gleichstand (120 = 120) → getyptes `NO_COST_ADVANTAGE`. Damit ist der AXIOM-Gleichkosten-Defekt (`<=`) strukturell geschlossen (SO07-05).
4. **Portabilität:** Kapsel über Modellidentitäten transportierbar; bei Kapazitätsfehlstand → `PORTABILITY_RECHECK_REQUIRED` vor Ausführung (SO07-04).
5. **Budget-Accounting:** monotone Aufrufabfolge, getyptes `BUDGET_EXCEEDED` exakt am Limit (SO07-06).
6. **Gefrorener Holdout:** `makeTasks07(480099, 6)`, Digest 68189505c609e1497dbd0340592f016ed83075ee37ff770b7c801fde2dc13d56, VOR Ausführung versiegelt (AMENDMENT-2); Transfer ohne Retraining, 0 Lernaufrufe, Score 6/6 gegen Enthaltungs-Baseline 0 (SO07-07).

## Accepted-Run-Ergebnisse (8/8 PASS)

| Witness | Kernbefund |
| --- | --- |
| SO07-01 | Envelope-Vollständigkeit über den WIRE07-Validator gebunden (SCHEMA_INCOMPLETE bei Feldlöschung). |
| SO07-02 | 12/12 T3-Aufgaben → SCOPE_PRECHECK_DENIAL, Scorer-Aufrufe = 0 exakt. |
| SO07-03 | Ohne Wächter Score −20 (strikt negativ), mit Wächter 0 Degradation. |
| SO07-04 | FIXTURE_B ohne Capability → PORTABILITY_RECHECK_REQUIRED (12/12); mit Capability → voller Score. |
| SO07-05 | Gleichstand → NO_COST_ADVANTAGE; strikt weniger (90 < 120) → COST_ADVANTAGE. |
| SO07-06 | Budget 100, Aufruf 101 blockiert, getypt, burn-down monoton. |
| SO07-07 | Holdout-Digest MATCH, 0 Lernaufrufe, 6/6. |
| SO07-08 | Custodian NOT_ESTABLISHED, Modellversion UNKNOWN, keine synthetische Wirksamkeits-Claim. |

## Grenzen

Deterministische Fixture-Mechanik (Tier-2-Regel (a·b+7)%101, falscher Skill (a·b+8)%101 trifft nie), kein LLM-Lernexperiment; die Aussage "tatsächliche LLM-Selbstoptimierung" bleibt NOT_ESTABLISHED; Holdout-Verwahrung producer-seitig, Custodian NOT_ESTABLISHED.
