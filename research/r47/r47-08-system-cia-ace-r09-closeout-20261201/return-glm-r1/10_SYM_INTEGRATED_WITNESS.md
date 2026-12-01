# 10_SYM_INTEGRATED_WITNESS — R47-08 (GLM-R1-Lane) — 2026-12-01

## Befundumfang

SYM08-01..04 (4/4 PASS). Symbioseregel gemäß 04_CIA_ACE_PROTOCOL.md: **G_FUS AND G_SO AND G_AB AND separate G_AUTH** — vier unabhängige Tore; ein Kandidat wird nur bei vollem Durchlauf adoptiert.

## Ergebnisse

| Witness | Konstellation | Ergebnis |
| --- | --- | --- |
| SYM08-01 | Volle Positivpipeline (Wissenschaft + Skill-Scope + Trust-Root + Autorisierung korrekt) | Adoption mit tatsächlichem Registry-Effekt (Journal-Commit) + unabhängigem Readback |
| SYM08-02 | Gültiger Digest/Signatur, aber falsche Wissenschaft (oracleDev 0,27) | **DENY**: G_FUS schlägt fehl; die gültige Signatur schützt nicht (Signatur ≠ Wissenschaft) |
| SYM08-03 | Korrekte Wissenschaft (3,1e-16), aber falscher Scope/falsche Autorität | **DENY**: G_AUTH schlägt fehl (Wissenschaft erzeugt keine eigene Autorisierung) |
| SYM08-04 | Effekt/Crash/Recovery/Rollback im Sandbox-Store | Durable Recovery nach Crash-nach-Journal; autorisierter Rollback; **keine Produktionsadoption** |

## Symbiose-Integration der Fundamente (Scope A–H)

- **FUS** liefert mathematische Orakel-Grenzen (5,6e-16 bis 3,4e-14, getypte Fail-Closed-Klassen) — als Evidenz, nicht als Autorität.
- **SO** liefert versionierte Skill-Kandidaten mit scharfem Negative-Transfer-Test — als Kandidaten, nicht auto-integriert.
- **CIA/ACE** liefern Forschungsevidenz (synthetisch, mit exakten Denominatoren und Quellenketten) — kein Bypass der Tore.
- **AB/SYS** liefern Autoritäts-, Crash-, Rollback- und Projektionsklassen — Adoption nur über separate Gates.

Ein wissenschaftlicher oder technischer Defekt eines Fundaments wird durch die Qualität eines anderen nicht verdeckt (SYM08-02/03 belegen beide Richtungen).

## Integrationsentscheidungen (Kandidaten für R47-09)

Vollständige Maschine-lesbare Matrix mit Dispositionen ACCEPT_SCOPED/REJECT/PARTIAL/SOURCE_GAP/NOT_RUN/DESIGN_ONLY in 15_R09_INTEGRATION_MATRIX.json. Keine unbekannten Produktionspfade erfunden (UNKNOWN wo nicht belegt); keine unzureichend validierten Kandidaten als integrationsreif ausgegeben.
