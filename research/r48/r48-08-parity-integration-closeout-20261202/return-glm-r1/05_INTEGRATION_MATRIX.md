# 05 INTEGRATION MATRIX (Capability-Registry, R48-08)

Modulare Integration laut Order Abschnitt B. 14 Registry-Eintraege (11 aktiv + 3 historisch), je 8 Pflichtfelder (mod, platform, io, fallback, ceiling, migration, rollback, gaps). Negativkontrolle (fehlendes Feld) wird vom Validierer erkannt (IN05).

## Aktive Komponenten

| Modul | Plattform | I/O | Fallback | Ceiling | Migration | Rollback | Gaps |
|---|---|---|---|---|---|---|---|
| CORE | both | pure | n/a | deterministic local | none | none | - |
| NF | both | pure | n/a | deterministic local | none | none | - |
| VIS | both | pure | n/a | deterministic local | none | none | - |
| ADGM | both | pure+outbox | NOT_ESTABLISHED | synthetic only | v1v2 | receipt | ESNR-Schwelle nicht etabliert |
| EMB | both | outbox+scorer | NOT_ESTABLISHED | synthetic only | v1v2 | receipt | kein externer Scorer, keine TTL-Custody |
| IOSO | both | pure | n/a | deterministic local | none | none | - |
| NORTHSTAR | both | pure+sensor-in | x16 contract | synthetic only | none | none | physische Sensordaten fehlen (DESIGN_ONLY) |
| DREAM | both | isolated-write | L0 immutable | budgeted per episode | none | session-scoped | - |
| HARVEST | both | outbox | quarantine | synthetic only | none | none | delayed labels im Feld nicht modelliert |
| IAP | both | outbox+policy | deny | synthetic only | v1v2 | receipt | kein Revocation-Geraetetest |
| BODYTWIN | both | sensor-in+labels | x16 gate | synthetic only | none | session-scoped | BODYTWIN_VALIDATED=NO |

## Historische Komponenten (plattform: none, NOT_APPLICABLE_REVIEWED)

| Modul | Status |
|---|---|
| EGASO (hist) | superseded, design-only heritage |
| EFG (hist) | superseded, design-only heritage |
| SPR (hist) | superseded, design-only heritage |

## Integrations-Vertraege (aus den 64 Designs)

- Kern (CORE/NF/VIS/IOSO) ist pure (keine Plattform-I/O); Adapter decken sensor-in (NORTHSTAR, BODYTWIN) und outbox (ADGM, EMB, HARVEST, IAP) ab (MP03).
- Versionsvektor ueber 11 aktive Komponenten: schema_version=2, algorithm_version=r8.0.0, config_sha256 je Komponente; gemischte Schema-Versionen werden als Inkompatibilitaet erkannt (IN07).
- Versions-Gate: config-Verschiedenheit bei gleicher release_id blockiert wissenschaftliche Vergleiche, Rohdatensammlung bleibt erlaubt (MP04).
- Ein Release-Kohort (R48-08-COHORT-1) umfasst alle 11 aktiven Komponenten inkl. mobiler Funktionen; Komponenten ausserhalb werden gezielt blockiert (MP08).
- Durable Outbox + atomarer Empfaenger als gemeinsamer Effektkanal (SY01-SY08); kausale Sequenz je device/boot/session (SY05, SY08).
- DREAM schreibt nie L0 (BT01); BodyTwin-Labels 5-Klassen-getrennt (BT02); Lineage-Pflicht (BT03).
