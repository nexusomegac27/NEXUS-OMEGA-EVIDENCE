# Ω NEXUS OMEGA — R18 FINALER KAUSALER CHECKPOINT

## 0. Kanonischer Status

```text
OBJECT = NEXUS_OMEGA_AXIOM_R18_FINAL_CAUSAL_CHECKPOINT_20261221_R0
STATE = R18_CLOSED_TO_R19_WITH_IMPLEMENTATION_BREAKTHROUGH_AND_BOUND_OPEN_INTEGRITY_GATES
DATE = 2026-12-21
OPERATOR = ALEXANDER
PRIMARY_EXTERNAL_PROVIDER = MISTRAL_VIBE
AXIOM_ROLE = SOFT_GOVERNANCE_AND_INDEPENDENT_ADJUDICATION
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
CLAIM_PROMOTION = NO
CALIBRATION_ADOPT = FALSE
BODYTWIN_VALIDATED = NO
R18_FURTHER_EXECUTION = CLOSED
R19_START = AUTHORIZED_BY_OPERATOR
```

R18 wird als Forschungs- und Implementierungsphase geschlossen, nicht als vollständige physikalische oder metrologische Validierung. Die Phase hat ihren Hauptzweck erreicht: Der zuvor tote Labor-IMU-Pfad wurde source-gebunden repariert, deterministisch gebaut und auf beiden realen Geräten aktiviert. Gleichzeitig hat die reale Ausführung einen bislang unsichtbaren Datenvollständigkeits- und Integritätskomplex freigelegt. Dieser wird ohne Reset vollständig nach R19 übertragen.

## 1. Gebundene Kette

| Stufe | Objekt | Bindung |
|---|---|---|
| R17 Abschluss | `NEXUS_OMEGA_AXIOM_R17_FINAL_CAUSAL_ADJUDICATION` | GitHub `7bf7a343caf589754de2fada61141afae1082a50` |
| R18 Grundlagenauftrag | GitHub-bound live implementation | GitHub `358373c69dff4f0ee363e41d0c10c1511fba3ceb` |
| R18-M1 Mistral-Auftrag und Source-Capsule | temporäre Programmierer-Vollmacht | GitHub `970b95f456af6b83de20c3f388709b4814c33cae` |
| Source-Baseline | 236 Dateien | ZIP 4.292.684 B, SHA-256 `ce151d28d9659da28e2ecee7f378763e3fc83264121ea2e8fb42742b3e269c18`; Tree `9b893a11101cbaccff7898f187b04f8428b61200d5e668eae3684627379291df` |
| Mistral B2 | 243 Dateien, 17 kausale Änderungen | Tree `0a8df2a618571326e1d48314f554d5747015cd097861502e7bcb35e59d332141`; Patch 62.161 B, SHA-256 `97f651f4839aa3963f83a6c097ccc3c46b34129324727d76225c296b2fb17764` |
| B2 APK | zwei bytegleiche Clean-Builds | 23.278.084 B, SHA-256 `4eae92bf53bedd8198a62c2e04262747312d033dbe1b9cf1897c63780d0bd808` |
| Mistral Return | inneres kanonisches Return-ZIP | 54.231 B, SHA-256 `99ca0478f5eb2bc4829cdf292da5308428bfe1c7dba4b73a78bddb65c9bc3bbf` |
| Operator-Transport | äußeres Wrapper-ZIP | 110.081 B, SHA-256 `11e6a18bb8d681df3703e4cafa3bb8496b4bf990b2467367890b512b7d44faae` |
| historische Gegenprüfung | Abacus R1, keine R19-Rolle | 17.907 B, SHA-256 `72741d0f66ffd10ce8fcf3a44bcf8e7af370bb0d415efb774fcc9248927f81a7` |

## 2. Wissenschaftlich und technisch erreicht

### 2.1 Source und Patch

- Source-Capsule und Baseline-Digest wurden bytegenau bestätigt.
- Der B2-Patch ist ein anwendbarer Unified Diff; `git apply --check` und vollständige Rekonstruktion ergaben 243 Dateien und null Byteabweichungen.
- Die Source-Kausalität ist nachvollziehbar: `VisualAnchorApp` startete zuvor nur einen Consumer, während `VisualAnchorLocalImuProbe` ohne aktiven kanonischen Owner fail-closed blieb.
- B2 implementiert eine session- und generation-gebundene Owner-Orchestrierung mit Zuständen, Timeout, Lease-Prüfung, Schutz eines extern gestarteten Owners und maschinenlesbaren UI-/Logzuständen.
- Der Probe bleibt Consumer des `ScientificImuCanonicalStream`; es entstand kein zweiter physischer Sensor-Owner.

### 2.2 Falsifikation und Reparatur

- Kandidat B erzeugte auf dem Pixel einen realen Stop-Pfad-Crash in `R52ReorderGate.release`.
- Mistral bewahrte den Fehler als Gegenevidenz, statt ihn als Erfolg umzudeuten.
- Die Ursache wurde mit Concurrency-Tests reproduziert (`ConcurrentModificationException`/`ArrayIndexOutOfBoundsException`).
- B2 synchronisiert Reorder- und authoritative sample path boundaries; die neuen Concurrency-Tests bestanden.

### 2.3 Tests und Build

- 54 XML-Testdateien, 478 Tests, 0 Failures, 0 Errors, 0 Skipped.
- Zwei saubere Builds aus demselben B2-Working-Tree waren bytegleich.
- APK-Signer v2 und Debug-Zertifikat wurden bestätigt; DEX-, Manifest- und ABI-Inventar sind gebunden.
- Einschränkung: Der Build ist an Source-Capsule + Patch + Tree-Digest gebunden, nicht an einen vollständigen Source-Commit. Einige Tests referenzieren externe GOLDEN-Fixtures, die nicht Teil der Source-Capsule sind.

### 2.4 Reale Geräte

Auf beiden Geräten wurde exakt die B2-APK installiert und nach der Installation rehashed:

| Gerät | Plattform | Ergebnis |
|---|---|---|
| Pixel 9a | Android 16 | Owner request, kanonischer Start, Subscription, First Sample, laufende Samples, Stop ohne neuen Crash, danach 0 aktive Sensorregistrierungen |
| Oppo CPH2219 | Android 13 / ColorOS | isolierter korrigierter Lauf mit Owner request, First Sample und Samplefluss; Stop, danach 0 aktive Sensorregistrierungen |

Abacus bestätigte später beide installierten APKs und den realen Start/Stop-Pfad unabhängig. Diese Gegenprüfung bleibt historische Evidenz und begründet keine weitere Beauftragung von Abacus.

## 3. Neue durch R18 sichtbar gewordene Befunde

### R18-F01 — deklarierte Zähler entsprechen nicht den geschriebenen Zeilen

Die vc30-Laborsegmente zeigen auf beiden Geräten eine erhebliche Differenz:

| Gerät | Segment | deklarierte Acc/Gyro | Datei Acc/Gyro |
|---|---|---:|---:|
| Oppo | `seg_labor_299863419_1_0001` | 2990 / 2980 | 462 / 452 |
| Pixel | `seg_labor_214526575_1_0001` | 5179 / 5179 | 956 / 956 |

Ältere Vergleichssegmente zeigen Ratio ≈ 1,00. Der Befund ist damit nicht als allgemeiner Parserfehler erklärbar und bleibt `OPEN_DATA_COMPLETENESS`.

Die source-gebundene Arbeitshypothese für R19 lautet:

1. `accCount`/`gyroCount` werden im Sensor-Callback vor der asynchronen Authoritative-Path-Zulassung und vor dem tatsächlichen `writeLine` erhöht.
2. Jeder Sample-Callback erzeugt einen Auftrag für einen einzelnen Single-Thread-Offload-Pfad mit persistenter R52-Arbeit.
3. Beim Stop wird der Executor zwar `shutdown()` gesetzt, das Ergebnis des auf acht Sekunden begrenzten `awaitTermination` jedoch nicht als Gate ausgewertet.
4. Danach wird das Segment unabhängig vom verbliebenen Queue-Rückstand versiegelt.
5. Deshalb können Callback-Zähler alle eingegangenen Samples darstellen, während die Datei nur die bis zum Seal tatsächlich abgearbeiteten Samples enthält.
6. Alte Offload-Aufträge referenzieren globalen Segmentzustand; nach Neustart besteht zusätzlich ein Kontaminationsrisiko zwischen Segmentgenerationen.

Diese Kette ist eine begründete Hypothese, kein bereits geschlossener Befund. R19 muss sie instrumentieren und falsifizieren.

### R18-F02 — Sidecar-/Datei- und Gzip-Widerspruch

Das Pixel-Segment `seg_labor_202469004_1_0001` wurde zweimal identisch, aber abweichend vom eigenen Meta/Sidecar abgezogen:

```text
META_BYTES = 33954
OBSERVED_BYTES = 34097
META_SHA256 = 98ea1afc31ae4f4c2036029c148fcf6eb77bfdec9755137b1118239789e2656e
OBSERVED_SHA256 = 8018633b0792ed62aa15d0fa632d6f798cdca5a954c85061dfe1059c908b59f7
GZIP = INVALID_DISTANCE_TOO_FAR_BACK
```

Dieses Segment ist nicht replayfähig. Die Wiederholbarkeit des abweichenden Abzugs schließt einen einmaligen Transferfehler weitgehend aus.

### R18-F03 — vollständige Source-Commit-Bindung offen

Der vollständige Source-Stand enthält Altbestandspfade und externe Fixture-Abhängigkeiten. Mistral stoppte den Vollcommit und setzte das Staging zurück. Das war korrekt; der R19-Weg ist eine zusammengesetzte Buildidentität aus Baseline-Snapshot, anwendbarem Patch, Fixture-Manifest und Buildrezept — nicht das unkontrollierte Publizieren eines schmutzigen Vollbaums.

### R18-F04 — physikalische und Replay-Gates offen

Nicht ausgeführt bzw. nicht etabliert:

- vollständiges T01–T06 auf beiden Geräten;
- kontrollierter Prozessabbruch und realer Android-Reimport/Replay;
- Cross-Device-Clock-Mapping;
- Bewegungsblöcke B1–B6;
- vollständige Datenretention;
- Soft-/Hard-Kalibrierung;
- Kalibrierungsadoption oder Bodytwin-Validierung.

## 4. R18-Adjudikation

```text
SOURCE_BINDING = PASS_COMPOSITE_BASELINE_PLUS_APPLICABLE_PATCH
OWNER_LIFECYCLE_REPAIR = PASS_DESCRIPTIVE_DUAL_DEVICE
SINGLE_CAPTURE_OWNER = PRESERVED_IN_OBSERVED_RUNS
LOCAL_TESTS = PASS_478_OF_478_WITH_FIXTURE_CAVEAT
REPRODUCIBLE_APK = PASS_TWO_EQUAL_BUILDS_WORKING_TREE_ONLY
DUAL_DEVICE_SAMPLE_FLOW = PASS_DESCRIPTIVE
POST_STOP_REGISTRATIONS = ZERO_BOTH_DEVICES
FULL_DATA_RETENTION = FAIL_NOT_ESTABLISHED
SEGMENT_ATOMICITY = FAIL_OPEN_INTEGRITY_FINDING
FULL_T01_T06 = NOT_EXECUTED
PHYSICAL_BLOCKS = NOT_EXECUTED
REAL_ANDROID_REPLAY = NOT_EXECUTED
CALIBRATION_ADOPT = FALSE
BODYTWIN_VALIDATED = FALSE
```

R18 ist damit **kausal erfolgreich, aber metrologisch unvollständig**. Der Owner-/Probe-Fehler ist geschlossen. Der Writer-/Seal-/Retention-Komplex wird zum primären R19-Forschungsobjekt.

## 5. Provider-Entscheidung für R19

Bis auf Widerruf gilt:

```text
R19_PRIMARY_EXTERNAL_PROVIDER = MISTRAL_VIBE
MISTRAL_ROLE = EXTERNAL_RESEARCHER + TEMPORARY_PROGRAMMER + DEVICE_EXPERIMENT_EXECUTOR
ABACUS_R19_ASSIGNMENT = NONE
OTHER_PROVIDER_ASSIGNMENT = NONE_BY_DEFAULT
ESCALATION_AUTHORITY = AXIOM
```

Eine weitere Instanz wird nur durch AXIOM hinzugezogen, wenn eine echte Sackgasse belegt ist: zwei materiell verschiedene, sauber falsifizierte Reparaturwege ohne Fortschritt; widersprüchliche Primärevidenz; fehlende Werkzeugfähigkeit; oder ein Sicherheits-/Integritätsproblem, das eine zusätzliche Spezialdisziplin erfordert.

## 6. Übergabe nach R19

R19 übernimmt vollständig:

- Baseline-Snapshot- und B2-Patchidentität;
- alle B2-Tests, Builds und Gerätebefunde;
- R18-F01 bis R18-F04;
- die nicht ausgeführten T01–T06-, B1–B6-, Replay- und Kalibrierungslanes;
- C1- und Nichtadoptionsgrenzen;
- die Dreierstruktur Operator Alexander ↔ Mistral/Vibe ↔ AXIOM.

Es gibt keinen Rücksprung zu R18 und keinen Cursor-Zwischenschritt.

