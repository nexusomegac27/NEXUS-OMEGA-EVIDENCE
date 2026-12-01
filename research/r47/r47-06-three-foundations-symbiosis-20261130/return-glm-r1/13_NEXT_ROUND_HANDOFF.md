# R47-06 GLM-R1 · 13_NEXT_ROUND_HANDOFF — 2026-12-01

NEXT = AXIOM_ADJUDICATION_ONLY. Diese Datei enthält ausschließlich eine EMPFEHLUNG für R47-07 WIRE; kein automatischer Start, kein Round-Unlock, keine Dispatch-Autorität.

## Empfehlung R47-07 WIRE (nur Vorschlag)

1. **Wire-Format-Vertrag zuerst**: Definiere das binäre/textliche Verdrahtungsformat zwischen den drei Fundamenten (FUSION-Verifikations-Callback, EGASO-Konsolidierungs-API, BORDER-Submission-API) mit versionierten Schemata und Typed-Refusal-Kanälen — so, wie es 04_SYMBIOSIS_PROTOCOL.md Kapseln vorschreibt (jede Kapsel pinnt Quelle, Version, SHA, Authority, Rollback-Quelle, Readback).
2. **Adoption-Gate als eigener Dienst**: SYM06 zeigt CANDIDATE_RECEIPT_VERIFIED als höchsten Zustand; R47-07 sollte den K3→K4-Übergang als separat autorisierten, operatorgebundenen Schritt modellieren (K4 nie autark erreichbar).
3. **Negative Suite vererben**: Alle AB06/SS/SYM-Negative (siehe 09_LABYRINTH_AND_R09_DELTA.json delta_from_this_round) in den R47-7-Testkatalog und den R47-09-Plan übernehmen; append-only, keine inflated counts.
4. **Consistency-Tests normieren**: Verteilungs-/Whiteness-/Cross-Run-Coverage-Tests (FUS06-12) als Pflichtbestandteil jeder Fusion-Schnittstelle in R47-08 SYSTEM.
5. **PCG64-Quelltreue**: Falls Adjudication PCG64-Byte-Replikation verlangt, muss die Ausführungsumgebung numpy bereitstellen oder AXIOM führt den AXIOM-Witness selbst aus (NOT_RUN ehrlich führen).
6. **Offene Limits**: Custodian NOT_ESTABLISHED; Live-Border SOURCE_GAP; ACL 2026.findings-emnlp.1427 Vollpaper SOURCE_GAP; Quarantänen RSEClaw/HAC-DANIS/2609.10750 bleiben.

## Bindungen, die R47-07 erhalten muss

- R47-09-AB (Issue #48): PLANNED_OPERATOR_DIRECTIVE_BOUND_NOT_DISPATCHED; Plan-Anker 54b87aef…f3e3b byte-exakt; nur Planung, kein Dispatch.
- Kette: R47-06 Order 03d53909…6edc5, Parent 4b9b114b…6a25a, Root c0691c7f…6c6c3.
- Claim-Ceiling C1_DESCRIPTIVE_ONLY; FORMAL_CREDIT NONE; physical DESIGN_OR_SYNTHETIC_ONLY; kein Merge, keine Production/live WWW, kein Cursor-Dispatch.

## Übergabe-Objekte (Hash-Anker im 14_FINAL_SEAL.json)

- Preregistration, Runner (2605245f…af40), First-Sealed-Findings, Final Seal; Full-Stack-ZIP + Seal-ZIP mit Sidecars auf dem EVIDENCE-Return-Branch.
