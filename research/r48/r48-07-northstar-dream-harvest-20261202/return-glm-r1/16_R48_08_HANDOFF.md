# R48-08 HANDOFF (Lane GLM R1)

Datum: 2026-12-02. R48-08 ist PLANNED_NOT_ISSUED: gesperrt bis AXIOM-Adjudikation von R48-07. Dieser Text ist eine Vorbereitung, kein Auftrag.

## Uebergabe an AXIOM

1. R48-07 Return: 52/52 PASS (praeregistrierter Lauf 2), Retention 81/81 (R48-6 in-process, Run-SHA ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7 exakt).
2. Adjudikationsbedarf:
   - Parent-Discrepancy (R5-Hash bae07b23... vs. AXIOM-Rehash ba6e376a...): Klaerung oder Reparatur vor R48-08.
   - Guard-Defekte W13 (content-level-Duplikat), W14 (CAS-los), W15 (invalid Manifest): Reparatur in einer neuen Guard-Version oder dokumentierte Akzeptanz.
   - NS04-Negativbefund (kollektiv nicht besser): Entscheidung, ob das Kollektiv-Szenario scharf gestellt oder verworfen wird.
   - ESNR-Schwelle (B3), Custodian (C1), Holdout (C3), externe Replikation (E2): Ressourcen-Entscheidung.
3. Zustellung: vollstaendiger Stack (19 Dateien) als ZIP + Draft-PR auf neuem Branch (main unberuehrt, OPEN_DRAFT_NOT_MERGED).

## Vorschlag R48-08 (nicht verbindlich, DESIGN_ONLY)

- Guard v2: content-level-Deduplizierung (Hash ueber normalisierten claim_text) + CAS-Pflicht (expected_head Pflichtfeld) + Manifest-Validierung vor Guard-Annahme (Schliessen von W13-W15).
- ESNR-Normierung: relativ zur Rauschen-Baseline (SD = ARW * sqrt(T)) statt absolut, damit B3 schliessbar wird.
- Scharfes Kollektiv-Szenario: heterogene Stimmenqualitaet + Kalibrierung auf, damit CF03/CF04 trennschaerfer werden.
- Retention R48-7: 52/52 mit Run-SHA 1c591c93a61f7f27ed5c38b77ddf7da7eb3aae0a9c0d331a7409de9261c9efab als neuer Anker.

## Struktur des naechsten Returns (wie R48-6/R48-7)

00_SELF_DISCLOSURE, 01_INTAKE_INTEGRITY, 02_PREREGISTRATION, 03_FIRST_FINDINGS_SEAL, 04_SOURCE_SPR, 05_FUSION_BASELINE, 06_ADGM_SCHEMA, 07_EMB_TASKS, 08_RUNNER, 09_VISUAL_OUTPUTS, 10_PAIRED_METRICS, 11_AUDIT_AND_MUTATION, 12_CONTRACT, 13_MOCK_RECEIPTS, 14_RETENTION, 15_GAP_REGISTER, 16_HANDOFF, 17_FINAL_SEAL, 99_SHA256SUMS. ZIP: kleine Dateien sortiert, Runner als letzter lokaler Eintrag, b64-wrapped-76 + SHA-256-Sidecar.
