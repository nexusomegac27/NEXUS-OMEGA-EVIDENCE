# 16_R09_CURSOR_HANDOFF_DRAFT — R47-08 (GLM-R1-Lane) — 2026-12-01

**PLANNING ONLY.** Kein Cursor-Dispatch, keine Schnittstellen-Freeze, keine Implementierung. Finalisierung ausschließlich nach R47-09-Adjudikation (gemäß 03_R09_CLOSEOUT_CURSOR_CHECKPOINT.md). Zustandstrennung bleibt strikt:

```
SCIENTIFIC_CANDIDATE_ACCEPTED ≠ CURSOR_IMPLEMENTATION_COMPLETED ≠ INDEPENDENT_RUNTIME_VERIFIED ≠ WWW_DEPLOYMENT_VERIFIED
```

## Kandidatenstapel für CUR-01/CUR-02 (aus 15_R09_INTEGRATION_MATRIX.json)

| Kandidat | Disposition | Cursor-Zielpfad | Prio |
| --- | --- | --- | --- |
| FUS: SR-UKF reparierter Kern (Spaltenkonvention, getypte SR-Grenzen) | ACCEPT_SCOPED | UNKNOWN (Produktionspfad via CUR-00-Recherche; plausible Familie: FUSION-Modul des NEXUS-Codes; kein Pfad erfunden) | 1 |
| SYS/WIRE: Strict-Parser + Raw-Key-Scan + Ceiling-/NOT_RUN-Gates | ACCEPT_SCOPED | UNKNOWN (WIRE-Validierungsmodul) | 1 |
| SYS: Transactionaler Journal-Store (E2E-Pipeline, Crash/Rollback/Lost-ACK) | ACCEPT_SCOPED | UNKNOWN (Intake-/Registry-Dienst; CUR-03 muß SQLite/HTTP echt replizieren) | 2 |
| ACE: Capsule-Vertrag (Locator/Span/Experiment/Einheit/Inferenz, append-only) | ACCEPT_SCOPED | UNKNOWN (Evidence-Extraktionsdienst) | 3 |
| SO08-Fixturen + EGRR bounded trigger | PARTIAL | UNKNOWN (Skill-Registry/Queue-Dienst) | 4 |
| CIA-C0..C4-Protokollarchitektur | DESIGN_ONLY | UNKNOWN (Agentenorchestrierung) | 5 |
| BodyTwin-Checkpoint-Vertrag (BT08) | DESIGN_ONLY | Dokumentpfad, kein Code | — |
| Physische Q/R-/NIS/NEES-Zeile | NOT_RUN | keiner | — |

## CUR-00..05-Zuordnung (Vorschlag)

- **CUR-00:** Unabhängiger Rehash dieses Returns (19 Dateien + ZIPs), Quellencensus, tatsächliche Produktionspfad-Entdeckung (alle UNKNOWN auflösen oder UNKNOWN belassen), Working-Tree-Backup.
- **CUR-01:** Freeze der ACCEPT_SCOPED-Schnittstellen (Wire-Schema `R47-08-WIRE-1`, Store-API, Capsule-Vertrag), Testmatrix aus 02_PREREGISTRATION, Rollback-Plan.
- **CUR-02:** Isolierter Branch; Implementierung nur der ACCEPT_SCOPED-Kandidaten als reversible Diffs (kein Blindcopy: Quelle ist Beschreibung + Runner, nicht Patch).
- **CUR-03:** Echte E2E-Replikation (SQLite + HTTP), Negativmutationen aus SYS08-02..10, Crash/Recovery/Rollback, byte-exakter Readback.
- **CUR-04:** Agent-Border-Aktualisierung gemäß 17_R09_AGENT_BORDER_DELTA.md und Issue #48 (nur nach separater Autorität).
- **CUR-05:** Abschlussreceipts; BodyTwin-/Symbiose-Checkpoint-Bindung nur nach R47-09.

## Pflichtregressionen für CUR-03

R46 AX01..21, M04, R47-05 NULLS, R47-06 FUS/SYM, R47-07 X00-04/AB07/SO07/FUS07, R05/R06 AB-X+SS, R07 all-NOT_RUN/C2, R47-08 SYS08-02..12 (alle Negative als permanente Testsuite).

## Offene Übergabelücken (ehrlich)

Alle `candidate_path_or_UNKNOWN = UNKNOWN` brauchen CUR-00-Pfaddiscovery; echte HTTP/SQLite-Replikation fehlt (CE-01); NONE-Arm-Fixtur-Schwäche (CE-02) vor CUR-02 beheben; keine unzureichend validierten Kandidaten werden als integrationsreif deklariert.
