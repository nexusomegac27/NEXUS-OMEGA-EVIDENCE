# 08_EGASO_TRANSFER_RETENTION — R47-08 (GLM-R1-Lane) — 2026-12-01

## Befundumfang

SO08-01..04 (4/4 PASS). Fixturmechanik identisch zur R47-7-Familie (makeTasks08: LCG, je Wert genau ein u(), Reihenfolge a,b; T2-Antwort (a·b+7)%101, T3-Fixtur (a·b·2+7)%101; Penalty-Scoring +1/−1/0). Neue Seed-Familie 480401..480405.

## Ergebnisse

- **SO08-01 (Arme + Ressourcen):** 60 Calls je Arm (identisches Budget); APPLICABLE 60, NONE 60, IRRELEVANT −60, ABSTAIN 0. Train-Konsistenz (40 Tasks) verifiziert.
  **Ehrliche Fixtur-Limitation (CE-02 im Ledger):** Der NONE-Arm nutzt dieselbe Mechanik wie APPLICABLE und unterscheidet sich daher NICHT; die Differenzierung leistet nur der IRRELEVANT-Arm (−60: trifft nie). Die Fixtur misst Skill-Mechanik, keine LLM-Fähigkeit.
- **SO08-02 (Retention / Novel Transfer / Negative Transfer):** T2-Retention 50/50; T3-Transfer mit T2-Skill −50/50 (der T2-Skill trifft die T3-Fixtur strukturell nie: (ab+7) ≡ (2ab+7) mod 101 ⟺ ab ≡ 0 mod 101, mit a,b ≤ 21 unmöglich) → vollständige Negative-Transfer-Schärfe des Frozen-Novel-Transfers dokumentiert; T3-Konsistenz verifiziert.
- **SO08-03 (Konsolidierung/Rollback):** Dedup nach (Formel+Scope): NS001-dup → NS001 gemerged (Original erhalten), zwei distinkte Skills überleben; versionierter Rollback NS002 v3 → v2 mit append-only-Historie; kein geschützter Faktverlust.
- **SO08-04 (EGRR bounded trigger + Overload):** 200 Receipts klassifiziert (O(1)); 10 RESEARCH-Anfragen enqueued, 10 bei Queue-Bound 10 überlastet/deferriert; **null** inline-Full-Research-Ausführungen; p95≤1s bleibt ausdrücklich HYPOTHESE (deterministisches Einheitsmodell, keine gemessene LLM-Latenz).

## EGASO-Kontext (gemäß Order E)

Bestehende Strukturen werden erhalten, nicht ersetzt: Versuchsarme A0–A3, Wissensreifung K0–K4, EGRR E0–E4, Skill-Kandidaten NS001..018. In diesem Run neu belegt: NS001-Kandidat (T2-Mechanik) mit scharfem T3-Negative-Transfer; NS002 (Shared-Bias-Transfer) als Kandidat an FUS08-06 gekoppelt. Kein Auto-Integrate; alle Kandidaten nur RESEARCH_CANDIDATE bis R47-09-Adjudikation.

## Grenzen

Deterministische Prototypen dürfen nicht als nachgewiesene LLM-Selbstoptimierung ausgegeben werden (Order E). Tatsächliche LLM-Agentenexperimente wären nur innerhalb vorhandener Autorisierung zulässig und sind hier NOT_RUN. Der NONE-Arm-Befund ist eine Fixtur-Schwäche und wird in R47-09 mit einem distinct-mechanics-NONE-Arm nachgebessert (Empfehlung, keine Pfadbehauptung).
