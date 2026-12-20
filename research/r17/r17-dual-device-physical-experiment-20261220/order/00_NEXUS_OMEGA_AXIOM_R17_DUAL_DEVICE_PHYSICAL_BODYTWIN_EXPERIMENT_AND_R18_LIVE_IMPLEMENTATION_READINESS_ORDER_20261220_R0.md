# NEXUS Ω — R17 Dual-Device Physical Bodytwin Experiment and R18 Live-Implementation Readiness Order

> **NEXUS Ω — ORDER**  
> `Ω-ID NEXUS_OMEGA_AXIOM_R17_DUAL_DEVICE_PHYSICAL_BODYTWIN_EXPERIMENT_AND_R18_LIVE_IMPLEMENTATION_READINESS_ORDER_20261220_R0`  
> `PARENT NEXUS_OMEGA_R16_VERIFIED_RETURN_20261220_R1`  
> `PARENT SUBJECT SHA256 196f00e82c025fb2d2fd526397a5ce1a91b4ed1d7150c6ddd083c284afeadfcd`  
> `CLAIM_CEILING C1_DESCRIPTIVE_ONLY`  
> `TRANSFER GITHUB_ONLY`  
> `HASH DOES NOT ESTABLISH SCIENTIFIC TRUTH`

## 1. Auftrag und Endzustand

R17 ist die letzte externe Expertenrunde vor der schrittweisen Live-Implementierung in R18. Sie muss die Nexus-App auf zwei realen Geräten wissenschaftlich kontrolliert ausführen, physische Mess- und Kalibrierungsdaten mit dem Operator als physischem Bodytwin erzeugen, die gesamte Messkette falsifizieren und eine konkrete, priorisierte R18-Implementierungsvorlage liefern.

R17 ist kein weiterer reiner Entwurfs- oder Literaturdurchgang. Reale Geräteausführung ist durch den Operator autorisiert. Wissenschaftlich notwendige Einschränkungen bleiben erhalten; pauschale Holds, künstliche Dateiblocker und eine erneute abstrakte Forschungsrotation sind untersagt.

```text
PRIMARY_OUTCOME = DUAL_DEVICE_PHYSICAL_EXPERIMENT_EXECUTED_AND_DOCUMENTED
SECONDARY_OUTCOME = R18_INCREMENTAL_LIVE_IMPLEMENTATION_PLAN_WITH_BOUND_PATCHES
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
CLAIM_PROMOTION = NO
CALIBRATION_ADOPT_DURING_R17 = FALSE
DEVICE_IO = AUTHORIZED_WITHIN_THIS_ORDER
APP_ACCESS = AUTHORIZED_FOR_NEXUS_APP_AND_APP_OWNED_EVIDENCE
CURSOR_ACTION = NONE
HOSTINGER_WRITE = NO
WWW_WRITE = NO
MAIN_BRANCH_DIRECT_WRITE = NO
```

## 2. Operative Autorisierung und Grenzen

Der Operator autorisiert für R17:

1. ADB-Inventarisierung und kontrollierte Nexus-App-Ausführung auf beiden benannten Geräten.
2. Lesen von Geräte-, Sensor-, Paket-, Prozess-, Temperatur-, Batterie- und Nexus-App-Diagnosedaten.
3. Installation oder Aktualisierung ausschließlich einer gebundenen Nexus-App-Kandidaten-APK, wenn Paketname, Signatur, Version und SHA-256 vor der Installation protokolliert sind und keine Deinstallation oder Datenlöschung erforderlich ist.
4. Starten der Nexus-App über ihre vorgesehene Bedienoberfläche, Test-Harness oder Instrumentation. Eine Produktions-Activity darf nicht nur zur ADB-Bequemlichkeit exportiert werden.
5. Erzeugen und Abziehen ausschließlich app-eigener Mess-, SQLite-, Envelope-, Manifest- und Log-Artefakte.
6. Niedrigriskante, operatorgeführte Bewegungs- und Ruheblöcke entsprechend Abschnitt 9.

Nicht autorisiert sind Root, Bootloader-Unlock, Factory Reset, OS-Update, Deinstallation bei Signaturkonflikt, Löschen fremder App-Daten, Zugriff auf private Konten oder Medien, Mikrofon-/Kameraaufzeichnung, medizinische Diagnose, verdeckte Hintergrundmessung oder Änderung von Hostinger/WWW.

Der Operator kann jeden physischen Block sofort stoppen. Unwohlsein, Sturzrisiko, Geräteüberhitzung, beschädigtes Kabel oder eine unsichere Umgebung beenden nur den betroffenen Block; bereits gültige Evidenz bleibt erhalten.

## 3. Gebundene Geräte- und ADB-Wege

| Rolle | Erwartete Geräteidentität | ADB-Weg | Bekannter Selektor | Laufzeitbindung |
|---|---|---|---|---|
| DEVICE_PIXEL | Google Pixel 9a | USB | `58201JEBF06640` | `adb devices -l`, Hersteller, Modell, Product, Android-Build und Paketstatus erfassen |
| DEVICE_OPPO | OPPO CPH2219 | Wireless Debugging im geschlossenen Operator-Hotspot-WLAN | `adb-93bd1037-WQ21VM._adb-tls-connect._tcp` | mDNS-Ziel auf tatsächliche Laufzeit-Serial/IP:Port auflösen und anschließend dieselben Identitätsfelder erfassen |

Die bekannten Selektoren sind Erwartungen, keine aktuelle Zustandsbehauptung. Bei Abweichung darf kein anderes Gerät stillschweigend substituiert werden. Dynamische IP-Adressen und Pairing-Codes gehören nicht in öffentliche Returns.

Paketname: `com.nexusomega.maps`. Erwarteter Kandidat aus R52.2.14-R1: versionCode `30`, versionName `1.3.24-r52-2-14-measurement-calibration-r0`, APK `23,261,700` Bytes, SHA-256 `75f38ca8582f7588df9678ef24d02ddecedd65dae4145a998355622c7d934022`. Dieser Descriptor ist vor Verwendung gegen reale Bytes zu prüfen. Ein anderer Build ist nur zulässig, wenn er neu gebaut, vollständig bezeichnet, signiert, gehasht und als Abweichung dokumentiert wird.

## 4. Kleine Evidenz statt 166-MB-Pflichtpaket

Der R1-Parent mit `166,902,614` Bytes und SHA-256 `5a31f90a78b8508e9b9285c4c9e46a4d621a3d83b32700a69237c122aa6ead14` ist ab R17 ein `COLD_CUSTODY_ONLY`-Objekt.

```text
FULL_PARENT_DOWNLOAD_REQUIRED = FALSE
FULL_PARENT_CONTENT_REQUIRED_FOR_RESEARCH = FALSE
FULL_PARENT_ABSENCE_IS_NOT_A_HOLD_REASON = TRUE
PARENT_IDENTITY = BYTE_COUNT + SHA256 + VERIFIED_R16_CUSTODY_RECEIPT
```

Es gilt die dreistufige Evidenzarchitektur:

- **Tier 0, Core Capsule:** Auftrag, Maschinenvertrag, Device-Matrix, Quellenregister und der 128,603-Byte-R16-Verified-Return. Jeder Agent muss Tier 0 verarbeiten können.
- **Tier 1, Lane Slices:** Nur die für eine Lane erforderlichen Repository-Dateien, Logs, Datenbankauszüge oder ZIP-Mitglieder. Jeder Slice besitzt Parent-ID, Member-Pfad, Größe und SHA-256.
- **Tier 2, Cold Custody:** Große historische Archive und Rohdaten. Sie werden nicht in Prompts oder Standard-Returns eingebettet. Zugriff erfolgt nur bei konkret benanntem Bytekonflikt oder durch einen Device-/Custody-Worker, der daraus kleine Tier-1-Slices erzeugt.

Quellcode wird aus `nexusomegac27/NEXUS-OMEGA-EVIDENCE` an einem festgeschriebenen Commit pfadweise oder mit `git clone --filter=blob:none --sparse` geladen. Ein Agent darf keine vollständige Archivkopie verlangen, wenn die zu prüfenden Dateien im Git-Tree oder als gehashter Slice verfügbar sind.

Benötigt eine Lane zusätzliche Bytes, erzeugt sie `ASSET_REQUEST.json` mit `asset_id`, `required_member_or_path`, `reason`, `maximum_expected_bytes` und `blocking_scope`. Die übrigen Lanes laufen weiter. Nur ein Hashkonflikt an tatsächlich verwendeten Bytes darf die betroffene Aussage sperren.

## 5. Arbeitsprinzip gegen künstliche Holds

Ein terminales `HOLD` ist nur zulässig bei einem der folgenden belegten Gates:

1. `OPERATOR_STOP_OR_SAFETY`
2. `DEVICE_IDENTITY_MISMATCH`
3. `APK_SIGNATURE_OR_HASH_MISMATCH_REQUIRING_DESTRUCTIVE_RECOVERY`
4. `RAW_EVIDENCE_INTEGRITY_FAILURE`
5. `SINGLE_CAPTURE_OWNER_NOT_ESTABLISHED`
6. `MISSING_EXPLICIT_AUTHORITY_FOR_A_NEW_HIGH_IMPACT_ACTION`

Provider-Kapazität, fehlender Vollarchiv-Download, ein nichtkritischer Lane-Ausfall, fehlende optionale Metadaten oder ein reparierbarer ADB-Verbindungsabbruch sind keine globalen Holds. Sie erhalten einen begrenzten Wiederholungs-/Recovery-Versuch, werden als Incident dokumentiert und die unabhängigen Lanes werden fortgesetzt. Jeder Hold muss Gate-ID, beobachtete Evidenz, betroffenen Scope und kleinste Recovery-Aktion nennen.

## 6. Expertenrollen

| Lane | Mandat | Pflichtausgabe |
|---|---|---|
| AI-1 | Custody, kompakter Evidenzgraph, Parent-/Slice-Bindung | vollständiger verwendeter Asset-Graph; keine Vollarchivpflicht |
| AI-2 | Android-/ADB- und Zeitbasisprüfung | Dual-Device-Inventar, Laufzeit-Serials, Clock-Mapping, Verbindungsincidents |
| AI-3 | Physisches Versuchsdesign und Metrologie | präregistrierter Blockplan, Einflussgrößen, Wiederholbarkeit, Unsicherheitsbudget |
| AI-4 | Nexus-App-Capture- und Implementierungsprüfung | Single-Capture-Owner, APK-Provenienz, Lifecycle-, SQLite- und Exportnachweise |
| AI-5 | Oppo-/Pixel-Vergleich und Soft-/Hard-Kalibrierung | gerätegetrennte und gemeinsame Kennwerte, Kandidatenparameter, keine stille Adoption |
| AI-6 | Packager, Reimport und Replay | atomare Pakete, Hash-/Manifestprüfung, Reimport, deterministischer Replay |
| AI-7 | Adversarielle Falsifikation und Datenschutz | Gegenproben, Ausfallinjektionen, Datenminimierung, negative Evidenz |
| AI-8 | Unabhängige Synthese | separate Provider-Familie; Terminalurteil und R18-Implementierungsprioritäten |

AI-1 bis AI-7 dürfen koordiniert arbeiten. AI-8 muss eine andere Provider-Familie und Provider-Instanz verwenden und darf seine Unabhängigkeit nicht aus einem frei gewählten Label ableiten.

## 7. Kausale Phasen und Gates

### G0 — Compact Intake

- Tier-0-Dateien und `SHA256SUMS.txt` rehashen.
- R16-State `PASS_WITH_CAVEATS_C1_R16_ENGINE_HARDENING_MERGED_VALIDATION_ONLY_VERIFIED` binden.
- Den 166-MB-Parent nur als Descriptor registrieren; kein Downloadgate.
- Verwendete Repository-Dateien an einen Commit und Blob-/Dateihash binden.

### G1 — Dual-ADB Preflight

- Pixel über USB und Oppo über das geschlossene Hotspot-WLAN gleichzeitig beobachten.
- `adb devices -l`, `getprop`, Paketversion, PID, Batterie, Temperatur, verfügbare Sensoren und App-Datenpfadberechtigung protokollieren.
- Start- und Endinventar vergleichen. Transportwechsel und Reconnects als Ereignisse erfassen.
- Host-Wallclock, Host-Monotonic und je Gerät `elapsedRealtimeNanos` durch wiederholte Mapping-Paare verbinden; keine Gleichheit der Geräteuhren annehmen.

### G2 — Build, Signatur und Capture-Owner

- APK-Bytes, Signaturzertifikat, DEX/ABI, versionCode/versionName und Source-/Build-Digest erfassen.
- Installation nur nach positiver Provenienzprüfung und ohne Deinstallation/Datenlöschung.
- Genau einen physischen Sensor-Capture-Owner nachweisen. Parallele `registerListener`-Pfade sind vor Experimentbeginn zu entfernen oder technisch zu deaktivieren.
- TwinLab und Visual Bodytwin bleiben Beobachter/Consumer und dürfen keinen konkurrierenden Hardware-Listener aktivieren.

### G3 — Baseline und Soft-Kalibrierung

- Geräte zunächst auf stabiler Oberfläche und anschließend in dokumentierten Orientierungen messen.
- Mindestens drei Wiederholungen pro gewähltem Zustand; gleiche Halterung, Ort und kurze Zeitspanne für Wiederholbarkeit.
- Rohbeschleunigung, Gyroskop, Magnetometer soweit vorhanden, Sensor-Accuracy, Event-Timestamps, Empfangszeiten, Temperatur, Batterie und App-Lifecycle mitschreiben.
- Bias, Streuung, Norm der Gravitation, effektive Samplingrate, Jitter, Lücken, Duplikate, Reordering und Sättigung gerätegetrennt berichten.

### G4 — Physischer Bodytwin und dynamische Hard-Kalibrierung

Nach Operator-Startsignal werden sichere, alltagsnahe Blöcke mit identischer Gerätebefestigung ausgeführt:

1. sitzende Neutralruhe,
2. stehende Neutralruhe,
3. normales Gehen auf freier, ebener Strecke,
4. kontrollierte Richtungswechsel links/rechts,
5. wiederholtes, langsames Aufstehen und Hinsetzen,
6. kontrollierte Geräteachsen-Rotationen außerhalb einer Körperbelastung.

Jeder Block erhält eindeutige Run-ID, Start-/Endmarker, Geräteposition, Wiederholungsnummer und Abbruchgrund. Laufen, Springen, maximale Anstrengung oder riskante Gleichgewichtsmanöver sind nicht Teil dieses Auftrags. Bodytwin-Ausgaben sind visuelle/deskriptive Ableitungen und keine medizinischen Aussagen.

### G5 — Cross-Device Analyse

- Zeitachsen nur über dokumentierte Clock-Mappings zusammenführen.
- Rohdaten unverändert bewahren; Korrekturen als separate Derived-Layer mit eigener ID erzeugen.
- Gerätebias, Skalen-/Achsenabweichung, zeitliche Drift, Inter-Device-Lag und Blockwiederholbarkeit berichten.
- Kandidatenkoeffizienten mit Unsicherheit und Gültigkeitsbereich ausgeben. `CALIBRATION_ADOPT=FALSE` bleibt bis zur R18-Adjudikation bestehen.

### G6 — Export, Reimport, Replay und Gegenproben

- SQLite, Envelope und Manifest atomar paketieren und jede Datei hashen.
- Export erneut importieren und Sample-Anzahl, IDs, `accuracy`, Inventar, Quality, Derived-Layer, APK- und Source-Digest prüfen.
- Replay zweimal ausführen und Ergebnisdigest vergleichen.
- Mindestens folgende Mutanten müssen fail-closed sein: fehlende Datei, falscher Hash, stale Session, Raw/Derived-ID-Kollision, Duplikat-ID, nichtmonotone Zeit, ungebundener APK-Digest und konkurrierender Capture-Owner.

### G7 — R18-Implementierungsreife

Die Experten liefern keine neue Framework-Roadmap. Sie liefern eine kleine, geordnete Umsetzungsliste:

- `P0_NOW`: Änderungen, die in R18 unmittelbar live und reversibel implementiert werden können.
- `P1_AFTER_FIRST_LIVE_BLOCK`: Änderungen nach dem ersten R18-Messblock.
- `RESEARCH_ONLY`: nicht implementierungsreife Hypothesen.
- Für jede Änderung: Quelldatei, Patch/Diff, Test, Rollback, erwartete Messwirkung und Evidenz-ID.

## 8. Wissenschaftliche Auswertung

Android-Sensor-Timestamps sind je Sensor monoton und verwenden dieselbe Zeitbasis wie `SystemClock.elapsedRealtimeNanos()`; die angeforderte Samplingperiode ist nur ein Hint. Deshalb sind reale Intervallverteilungen, Empfangslatenz und Clock-Mappings zu messen statt Nominalraten zu behaupten.

Messgrößen und Einflussgrößen werden vor Auswertung definiert. Wiederholbarkeit wird unter gleichen Bedingungen, Reproduzierbarkeit über Gerät/Transport/Block als veränderte Bedingung berichtet. Für jedes Ergebnis sind Methode, Rohdatenbezug, Korrekturen, Unsicherheitskomponenten und Einheiten so zu dokumentieren, dass die Rechnung unabhängig wiederholt werden kann.

Keine Schwelle darf nach Sichtung der Ergebnisse rückwirkend erfunden werden. Technische Invarianten wie Hashgleichheit, eindeutige IDs, monotone Zeit und vollständige Pflichtdateien bleiben harte Gates; empirische Kalibrierungswerte werden mit Intervallen und Stichprobengröße berichtet.

## 9. Return-Vertrag

Der zentrale Return darf ohne Rohdaten höchstens `5 MiB` groß sein. Große Messdaten werden in einzeln adressierten Chunks von höchstens `25 MiB` abgelegt und im Return nur durch URI, Bytes, SHA-256, Run-ID, Geräte-ID und Content-Type referenziert.

Pflichtdateien:

```text
00_EXECUTIVE.md
01_HANDSHAKE.txt
02_MACHINE_RETURN.json
03_SOURCE_AND_ASSET_REGISTER.csv
04_DEVICE_INVENTORY_BEFORE_AFTER.json
05_ADB_AND_CLOCK_MAPPING.jsonl
06_PREREGISTERED_EXPERIMENT_PLAN.md
07_EXECUTION_LOG.jsonl
08_RAW_DATA_INDEX.json
09_SOFT_CALIBRATION_RESULT.json
10_HARD_CALIBRATION_RESULT.json
11_CROSS_DEVICE_ANALYSIS.md
12_COUNTEREVIDENCE.md
13_REIMPORT_REPLAY_RESULT.json
14_CASE_MATRIX.csv
15_R18_IMPLEMENTATION_DELTA.md
16_PATCHES/
17_TESTS_AND_PROOFS/
18_INCIDENTS.jsonl
19_ASSET_REQUESTS/
SHA256SUMS.txt
OMEGA_SEAL.json
```

Jeder Pflichtstatus ist `PASS`, `FAIL`, `PARTIAL`, `NOT_RUN` oder `NOT_APPLICABLE` mit Evidenz-ID und Begründung. Fehlende Dateien dürfen nicht durch Prosa ersetzt werden. `HASH_MATCH` bleibt von wissenschaftlicher Validität getrennt.

## 10. GitHub-Übergabe und Ausführung

1. Ein Auftrag, ein eindeutiger `run_id`, eine chronologische Pipeline.
2. Arbeitsbranch `expert/r17-<provider>-<run_id>`; keine direkten Writes auf `main`.
3. Provider-Versuche, Reconnects und Teilfehler bleiben im Heartbeat/Incident-Log sichtbar.
4. Return als PR plus kompakter Return-ZIP und detached SHA-256-Sidecar.
5. Rohdaten-Chunks als Workflow-Artefakte oder Release-Assets, nie base64-kodiert im Git-Tree.
6. AI-8 synthetisiert erst nach Abschluss der Lanes und erzeugt genau ein terminales Maschinenurteil.

## 11. Quellenfundament

- Android `SensorEvent`: Timestamp in Nanosekunden und gemeinsame Zeitbasis mit `elapsedRealtimeNanos()`.
- Android `SensorManager`: Samplingperiode ist ein Hint; Events können schneller oder langsamer eintreffen; FIFO/Report-Latency sind gesondert zu erfassen.
- Git Partial Clone und Sparse Checkout: nur benötigte Blobs und Pfade werden materialisiert.
- GitHub Artifact Attestations: Provenienz verbindet Artefakt, Workflow, Repository und Commit; Attestation ersetzt keine wissenschaftliche Bewertung.
- JCGM 100:2008: Messgröße, Methode, Einflussgrößen, Wiederholbarkeit, Unsicherheitskomponenten und nachvollziehbare Rechnung.

Direktquellen und Abrufdaten stehen im Quellenregister des Übergabepakets.

## 12. Terminale Entscheidungsform

```text
OBJECT = NEXUS_OMEGA_R17_EXPERT_RETURN_<PROVIDER>_<RUN_ID>
STATE = <PASS|PASS_WITH_CAVEATS|PARTIAL|FAIL>_C1_<SPECIFIC_RESULT>
DUAL_DEVICE_ADB = <PASS|PARTIAL|FAIL>
PHYSICAL_EXPERIMENT = <EXECUTED|PARTIAL|NOT_RUN>
SINGLE_CAPTURE_OWNER = <TRUE|FALSE|NOT_ESTABLISHED>
RAW_EVIDENCE_INTEGRITY = <PASS|FAIL>
SOFT_CALIBRATION = <EXECUTED|PARTIAL|NOT_RUN>
HARD_CALIBRATION = <EXECUTED|PARTIAL|NOT_RUN>
CALIBRATION_ADOPT = FALSE
R18_IMPLEMENTATION_READINESS = <READY_BOUNDED|PARTIAL|NOT_READY>
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
CURSOR_ACTION = NONE
NEXT = AXIOM_R17_ADJUDICATION_AND_R18_INCREMENTAL_LIVE_IMPLEMENTATION
```
