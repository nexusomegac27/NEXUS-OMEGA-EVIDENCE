# R48-09 Plattform-Parity- und Release-Contract, Lane GLM R1

## SMARTPHONE_PARITY_REQUIRED_V1 (nichtkompensierbar)

Die NEXUS_SMARTPHONE-SENSORIK APP und der BodyTwin sind verbindliche Bestandteile des wissenschaftlichen Gesamtsystems. Jedes der 15 Module erhaelt einen Android-Integrationsvertrag (MP01); die 19 mobile_required-Felder aus 07_FINAL_RETURN_AND_PARITY_CONTRACT.json sind verpflichtend je Komponente.

## Paritaets-Receipts (Typisierung, keine FALSE_PARITY)

| Plattform | Receipt | installed_identity |
| --- | --- | --- |
| Android | DESIGN_ONLY (Blaupause) | DEFERRED_TO_CURSOR_AUTHORIZED |
| Desktop | DESIGN_ONLY | DEFERRED |
| Backend | DESIGN_ONLY | DEFERRED |
| WWW | DESIGN_ONLY | DEFERRED |

Emulator-Evidenz ist eine eigene Evidenzklasse und ist nie eine Geraete-Evidenz (MP08). Physische Abnahme: OPPO CPH2219 und Pixel 9a als vorgesehene Pruefkandidaten, NOT_RUN_RESOURCE.

## Release- und Synchronisationsanforderungen

- Persistente Outbox mit Konfliktquarantaene; Erfolgsstatus erst nach aktuellem, verifizierbarem, zum Ereignis passendem Readback (X19/M P04).
- Event-ID, Intent-ID, Content-SHA-256 und Receipt-ID sind getrennte Identitaeten; inhaltsadressierte Speicherung darf Messereignisse nicht verschwinden lassen (X18/MP02).
- Nichtdestruktive Migration und Rollback mit Receipts (MP06, CL07); destructive Fallbacks, die Daten loeschen, sind unzulaessig.
- Golden Replay Fixtures mit eingefrorenen Toleranzvertraegen (MP07, 06).
- release identity: build_sha256, config_sha256, algorithm_version, schema_version sichtbar in der App selbst (Order 6.1).

Alle Produktions- und Geraeteevidenzen bleiben nach R9 bei Cursor und erfordern Operator-Autorisierung (CL05, CL08).
