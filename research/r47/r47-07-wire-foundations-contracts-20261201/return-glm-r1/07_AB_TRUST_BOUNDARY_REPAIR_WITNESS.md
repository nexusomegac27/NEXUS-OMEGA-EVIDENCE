# 07_AB_TRUST_BOUNDARY_REPAIR_WITNESS — R47-07 (GLM-R1-Lane) — 2026-12-01

## Ausgangslage

AXIOM hat in R47-06 sieben neue Defektklassen an den gelieferten Agent-Border-Referenzimplementierungen nachgewiesen (AB-X01 bis AB-X07); `AGENT_BORDER_DIRECT_INTEGRATION = REJECTED`. Die Defekte betreffen die lokalen GLM-Referenzimplementierungen, nicht die produktive Oberfläche.

## Geschlossene Defektklassen (Accepted Run, 10/10 PASS)

| AXIOM-Klasse | Defekt | Reparatur | Witness |
| --- | --- | --- | --- |
| AB-X01 | Adoption trotz `SCIENTIFIC_VERDICT = PENDING` | Gültige Signatur ersetzt KEINE positive wissenschaftliche Adjudikation; Adoption prüft das Urteil erneut | AB07-01 |
| AB-X02 | Manifest ohne unabhängige Soll-Mitgliederliste | Pflichtfeld `requiredMembers` (unabhängige Liste), exakter Mengenabgleich | AB07-02 |
| AB-X03 | Veränderbarer Payload trotz Ledger-Prüfung | Bytes werden zur Wirkungszeit neu gehasht (TOCTOU geschlossen): Tamper → `BYTES_REHASHED_AT_EFFECT` | AB07-03 |
| AB-X04 | Rollback ohne Autorisierungsprüfung | Rollback erfordert Grant mit `action=rollback`, an `subject+resource+epoch` gebunden | AB07-04 |
| AB-X05 | Deklarierte Archivgröße ≠ tatsächliche Bytes | `SIZE_MISMATCH` (auch bei negativer Größe) | AB07-05 |
| AB-X06 | Historische Revision nach Überschreibung verloren | Revisionen immutable; Wiederherstellung erzeugt monotone NEUE Revision mit `restoredFrom`; Überschreibversuch → `REVISION_IMMUTABLE` | AB07-06 |
| AB-X07 | Signierter Grant mit falschem Gegenstand/Aktion akzeptiert | Grant-Bindung subject+action+resource+epoch; jede Abweichung → getypte Ablehnung | AB07-07 |

Zusätzlich (Regression und Robustheit): Pfad-Alias (`../evil`) wird VOR der Memberlistenprüfung abgelehnt; Wiederholungsprüfungen bleiben zuverlässig; invalides Digest bei gültiger (über den korrupten Digest gebundener) Signatur → `DIGEST_MISMATCH` (AB07-08); Token-Neutralität (Check-in ist kein Task-Start, `issuedTokens = 0`) (AB07-09); verlorener ACK → getyptes `UNKNOWN`, idempotenter Retry, Wirkungszähler exakt 1, Readback-Verifikation (AB07-10).

## Bewertung

Alle sieben AXIOM-Klassen sind in der Referenzimplementierung geschlossen, mit deterministischen, getypten Ablehnungen (fail-closed, kein Blind-Jitter, keine stillen Korrekturen). Grenzen: lokale Fixture-Implementierung, synchrone Semantik, kein Verteiltheits-/Concurrency-Nachweis; die produktive Live-Oberfläche wurde nicht geprüft oder verändert.
