# 03_FIRST_SEALED_FINDINGS — R47-07 (GLM-R1-Lane) — 2026-12-01

**Status:** VERSIEGELT. Enthält die vor der Ausführung der restlichen Sektionen festgehaltenen Erwartungen und die verbindliche Interpretation der bereits vorliegenden Befunde.

## Verfahrenshinweis (ehrliche Reihenfolgendarstellung, D-ORDER)

1. Die Präregistrierung (02) wurde vor jeder Witness-Ausführung eingefroren; AMENDMENT-2 (Holdout-Digest aus der materialisierten Fixtur) wurde vor der ersten SO07-Ausführung fixiert.
2. Die Sektion FUS07 wurde VOR der Versiegelung dieses Dokuments ausgeführt (Accepted Run, 10/10). Die FUS07-Befunde sind daher in diesem Dokument als bereits eingetroffen dokumentiert, nicht als blinde Vorhersage. Dies wird offen gelegt; die übrigen Sektionen (X00, WIRE07, SO07, AB07, SYM07, RET) wurden erst NACH dieser Versiegelung ausgeführt.
3. Sämtliche Code-Fixes (D-01 bis D-08, siehe 15_RESULTS.json) geschahen vor dem jeweiligen Accepted Run.

## Versiegelte Erwartungen (vor Ausführung der restlichen Sektionen)

| Sektion | Versiegelte Erwartung |
| --- | --- |
| X00 (6) | Adjudikations-Anker 5aaa373b…484e byte-identisch über zwei Dekodierwege; 17/17 Remote-Return-Dateien von `r47-06-return-glm-r1` hash-gleich; R47-6-ZIP-Bindings (Full-Stack 57051d6c…5ddd, Seal 1c8cc410…e002) MATCH; R47-5/R47-4-Kette (1343cfb6…, 4f440fb0…, b3f636e4…) MATCH; Status-Strings und R47-09-Bewahrung nachweisbar. |
| WIRE07 (6) | Vollständige Evidenzkapsel (13 Pflichtfelder) VALID; jede Feldlöschung → getyptes SCHEMA_INCOMPLETE; unbekannte Schemaversion → SCHEMA_VERSION_REJECTED; Digest-Bindung fälschungssensitiv; Anwendbarkeitsentscheid deterministisch aus dem Vertrag allein; Cross-Round-Anker gebunden. |
| SO07 (8) | Pre-Execution-Verweigerung mit exakt 0 Scorer-Aufrufen; Negativtransfer ohne Wächter strikt negativ, mit Wächter exakt 0; Portabilitätsprüfung vor Ausführung; Kostenclaim nur bei strikt weniger Aufrufen; Budget getypt; gefrorener Holdout-Digest 68189505…13d56; Custodian NOT_ESTABLISHED. |
| AB07 (10) | Alle sieben AXIOM-Gegenprobenklassen (AB-X01..X07) geschlossen; Revisionen immutable mit monotoner Wiederherstellung; Bytes werden zur Wirkungszeit neu gehasht (TOCTOU geschlossen); Pfad-Alias vor Memberliste; Token-Neutralität; verlorener ACK → getyptes UNKNOWN mit idempotentem Retry. |
| SYM07 (4) | G_SYM als strikte Konjunktion G_FUS ∧ G_SO ∧ G_AB ∧ G_AUTH; PENDING + gültige Signatur → DENY; keine Mittelung von Gates (Mittelwert 0,75 würde eine Schwellenprüfung bestehen, die Konjunktion blockiert); Adoptionsautorität (K4) getrennt von Kandidatenmechanik (K3). |
| RET (8) | R47-5/R47-6-Bindings reproduzierbar; Adjudikationsanker stabil; eingebettete R47-6-Defektanker (Orakelzahlen, PENDING-Adoption, Gleichkosten, EGASO-RMSE) im Text nachweisbar. |

## Bereits eingetroffen (FUS07, Accepted Run vor Versiegelung)

10/10 PASS: Linear-Orakel-Exaktheit max |ΔP| = 2,8e-17 (Einzel-Seed) bzw. 3,1e-16 (10 Seeds) bei Grenze 1e-9; Mutanten detektiert (0,164; 2,5e-3); Update/Downdate-Rundtrip 4,4e-16; typisiertes NON_PD_FAILURE; Momentenorakel (2; 1 statt 15; 0 statt 1); Hybrid-Kandidat 0,094 abweichend. Einzelheiten in 04_FUSION_SR_UKF_LINEAR_ORACLE_REPAIR.md.

**Nächster Schritt:** Ausführung der restlichen Sektionen; Abweichungen nur als D-Eintrag; danach Final Seal.
