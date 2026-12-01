# 05_WIRE07_EVIDENCE_CONTRACTS — R47-07 (GLM-R1-Lane) — 2026-12-01

## Ziel

Umsetzung der AXIOM-Primärempfehlung (R47-07-WIRE): jede wissenschaftliche Erkenntnis führt ihre mathematischen Voraussetzungen, Eingabedimensionen, Maßeinheiten, Modellidentität, Quellen, Prüfergebnisse und zulässigen Anwendungsbereiche maschinenlesbar mit, sodass Agenten VOR einer Ausführung die Anwendbarkeit entscheiden können.

## Vertragsschema (WIRE07/1)

13 Pflichtfelder: `schemaVersion, measurand, frame, units, modelIdentity, prerequisites, inputDims, sources, testResults, allowedScope, authority, rollbackSource, expiry`. Kanonische Serialisierung (rekursiv sortierte Schlüssel), Digest = SHA-256 über die kanonische Form. W3C-Interoperabilitätsgrundsätze (Verträge, Versionierung, Fail-Closed) folgen den etablierten Vertrauensketten-Praktiken (TUF/in-toto/SLSA, siehe 11_SOURCE_REGISTER.md).

## Accepted-Run-Ergebnisse (6/6 PASS)

| Witness | Befund |
| --- | --- |
| WIRE07-01 | Vollständige Kapsel → VALID; Digest reproduzierbar (Neuberechnung identisch). |
| WIRE07-02 | 13 Feldlöschungen → jeweils getyptes SCHEMA_INCOMPLETE mit exakt der fehlenden Feldliste; keine stille Akzeptanz. |
| WIRE07-03 | Bekannte Version WIRE07/1 → VALID; unbekannte Version WIRE07/2 → SCHEMA_VERSION_REJECTED (kein Forward-Silent). |
| WIRE07-04 | Digest-Bindung: Neuberechnung MATCH; Ein-Byte-Tamper (m → km) → Digest ändert sich → DIGEST_MISMATCH erkennbar. |
| WIRE07-05 | Anwendbarkeitsentscheid allein aus dem Vertrag: APPLICABLE / OUT_OF_SCOPE (units km) / PREREQUISITES_UNPROVEN (testResults fail) — deterministisch und vollständig geloggt. |
| WIRE07-06 | Cross-Round-Bindung: R47-6-Order 03d53909…6edc5, Final Seal 0393a64a…33fd, Adjudikation 5aaa373b…484e eingebettet; Anchor-Tamper ändert den Digest. |

## Bewertung

Die Vertragsmechanik ist bewusst minimal gehalten (Schema, Digest, Version, Applicability, Anker). Sie ist damit in jede der drei Fundament-Lanes einbringbar: FUS07 liest `modelIdentity`/`prerequisites`, SO07 führt dieselbe Kapsel als Skill-Envelope, AB07 bindet Kapsel-Digests in Kandidaten-Adoption und Autorisierung. Was WIRE07 NICHT leistet: ein Nachweis, dass die Kapselinhalte wahr sind; die Kapsel macht Aussagen prüfbar, nicht wahr.
