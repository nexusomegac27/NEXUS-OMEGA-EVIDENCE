# Ω NEXUS OMEGA — R18 GitHub-bound Live Implementation and Physical Research Order

```text
OBJECT = NEXUS_OMEGA_AXIOM_R18_GITHUB_BOUND_LIVE_IMPLEMENTATION_PHYSICAL_RESEARCH_ORDER_20261220_R0
STATE = AUTHORIZED_TO_START_C1_INCREMENTAL_IMPLEMENTATION_AND_PHYSICAL_FALSIFICATION
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
PARENT = NEXUS_OMEGA_AXIOM_R17_FINAL_CAUSAL_ADJUDICATION_20261220_R0
PARENT_MAIN_COMMIT = 7bf7a343caf589754de2fada61141afae1082a50
CALIBRATION_ADOPT = FALSE
BODYTWIN_VALIDATED = NO
R18_MODE = ONE_ORDER_CAUSAL_CHRONOLOGICAL_EXECUTION
CURSOR_ACTION = NONE
NEXT = EXECUTE_R18_EXPERT_AND_PHYSICAL_LANES_FROM_GITHUB
```

## 1. Auftrag

R18 setzt die in R17 lokalisierte Capture-Owner-Regression schrittweise in einer gebundenen Live-Implementierung um. Quellcode, Build, Tests, APK und physische Dual-Device-Messungen bilden ab jetzt einen gemeinsamen Evidenzzyklus. Theoretische Analyse ohne ausgewiesenen physischen Status ist unvollständig; physische Beobachtung ohne gebundenes Modell, Build und Messprotokoll bleibt rein deskriptiv.

Der Auftrag wird in einem Durchlauf kausal-chronologisch abgearbeitet. Provider dürfen Zwischenstände anlegen und fortsetzen, aber keinen neuen Auftrag verlangen, nur weil eine einzelne Lane `PARTIAL` oder `NOT_RUN` ist. Ein lokaler Defekt blockiert ausschließlich abhängige Aussagen.

## 2. Fundament und Ausgangshypothese

R17 etablierte:

- Pixel und Oppo besitzen bytegleich das vc30-APK `1.3.24-r52-2-14-measurement-calibration-r0`, SHA-256 `75f38ca8582f7588df9678ef24d02ddecedd65dae4145a998355622c7d934022`.
- vc22 registrierte den Probe unmittelbar beim `SensorManager`; vc30 konsumiert ausschließlich `ScientificImuCanonicalStream`.
- Der vc30-Probe startet den kanonischen Owner nicht selbst und gibt bei inaktivem Owner `false` zurück.
- Der kanonische Foreground-Service-/Capture-Engine-Pfad ist vorhanden und ohne Owner fail-closed.
- Pixel und Oppo wurden unter vc30 als `IDLE/no samples` beobachtet.

Primärhypothese:

`H18-01 = MISSING_CAPTURE_OWNER_LIFECYCLE_ORCHESTRATION`

Diese Hypothese ist stark statisch und beobachtend gestützt, aber noch nicht durch T01–T06 experimentell bestätigt. R18 muss sie durch minimalen Quellpatch plus physische Intervention entweder bestätigen oder falsifizieren.

## 3. Neue Grundregel: Theorie und Physis als gekoppelter Regelkreis

Jede R18-Aussage führt zwingend:

1. `theory_claim_id`
2. `source_or_model_binding`
3. `physical_evidence_status = PASS | FAIL | PARTIAL | NOT_RUN | NOT_APPLICABLE`
4. `physical_run_ids[]`
5. `device_scope = PIXEL | OPPO | BOTH | NONE`
6. `counterevidence[]`
7. `residual_uncertainty`

Eine theoretische Aussage ohne physischen Lauf bleibt `PREDICTION_NOT_PHYSICALLY_TESTED`. Ein physischer Befund darf eine Theorie widerlegen oder einschränken, aber ohne kontrollierte Intervention keine alleinige Kausalität begründen. Künftige Theoriearbeit muss vorhandene physische Daten aktiv einlesen, Widersprüche registrieren und daraus die nächste falsifizierbare Intervention ableiten.

## 4. Autorisierte Ausführung

### GitHub-Ebene

- Lesen des vollständigen R18-Pakets aus `nexusomegac27/NEXUS-OMEGA-EVIDENCE`.
- Partial Clone/Sparse Checkout oder direkte Repository-Dateien; kein 166-MB-Parent als allgemeine Voraussetzung.
- Quellgebundene Minimalpatches P01–P07, Build, Unit-/Instrumented-Tests, Mutanten und unabhängige Synthese.
- Branch/PR statt direktem Main-Write; GitHub Checks und Readback sind verbindlich.
- Workflow-/Release-Artefakte müssen gehasht und nach Möglichkeit attestiert werden.

### Physische Ebene

- Nexus-App-Zugriff und wissenschaftlich begrenzte Experimente auf Pixel und Oppo sind autorisiert.
- Pixel 9a: USB-ADB, erwarteter Selector `58201JEBF06640`.
- Oppo CPH2219: Wireless Debugging im geschlossenen Operator-Hotspot; Runtime-Selector muss bei jedem Lauf neu beobachtet werden. Keine IP, Pairing-Codes oder WLAN-Zugangsdaten in GitHub/Returns.
- Nicht-destruktives `adb install -r` eines zuvor gehashten, signaturgeprüften Debug-Kandidaten ist nach gesichertem Rollback-Datensatz zulässig.
- Verboten: Uninstall, `pm clear`, Datenlöschung, Bootloader-/Root-Änderung, Umgehung von Sicherheitsdialogen, synthetische Samples als physische Evidenz.
- Operator kann jeden Bewegungsblock stoppen. Sicherheit und Wohlbefinden haben Vorrang.

## 5. Materiales Source-Gate

Der kanonische Kotlin-Source-to-Binary-Bind ist zum Start noch nicht öffentlich auf GitHub etabliert. Das ist kein globaler Forschungs-HOLD, aber ein reales Gate vor Patchanwendung und APK-Build:

```text
EXPECTED_SOURCE_SNAPSHOT_BYTES = 4292684
EXPECTED_SOURCE_SNAPSHOT_SHA256 = ce151d28d9659da28e2ecee7f378763e3fc83264121ea2e8fb42742b3e269c18
EXPECTED_IMPLEMENTATION_DIGEST = 9b893a11101cbaccff7898f187b04f8428b61200d5e668eae3684627379291df
```

AI-1 muss einen gezielten GitHub-Asset-Pfad für dieses 4,29-MB-Source-Slice herstellen oder einen bereits existierenden bytegleichen Pfad nachweisen. Der 166.902.614-Byte-R1-Parent bleibt Cold Custody und darf nicht zur Standardvoraussetzung werden. Bis zum Source-Bind laufen Literatur-, Binär-, Testdesign-, Physik- und Gegenhypothesen-Lanes weiter; P01–P04 bleiben `SOURCE_GAP` statt erfundener Implementierung.

## 6. Kausal-chronologische Expertenlanes

### AI-1 — Custody, Source und Reproduzierbarkeit

- Rehash aller GitHub-Paketdateien.
- Bindung von Repository, Commit, Source-Snapshot, Gradle-Konfiguration und vc30-Binärartefakt.
- Veröffentlichung ausschließlich des gezielten Source-Slice als privates/autorisiertes GitHub-Asset, falls nicht im Repo zulässig.
- Erzeugung `SOURCE_BINDING.json` und `SOURCE_TREE_SHA256SUMS.txt`.

### AI-2 — P01/P02: Capture Owner und Observability

- Minimalpatch: bestehenden Foreground-Service-Owner anfordern, starten oder wiederverwenden.
- Probe bleibt reiner `SampleListener`; keine direkte Sensorregistrierung.
- Zustände mindestens `REQUESTED`, `WAITING_FOR_OWNER`, `CAPTURING`, `STOPPED`, `ERROR_*`.
- Jeder Start endet beobachtbar aktiv oder terminal begründet; silent `IDLE` ist unzulässig.

### AI-3 — P03/P04: Lease, Lifecycle und Regression

- Genau ein Owner je Capture-Domain.
- Atomare Lease/Generation und Consumer-Refcount.
- RT-01 bis RT-16 plus benannte Mutanten gegen zweiten Owner, silent IDLE, unbalancierte Lease und nichtmonotone Zeit.
- Unit-, Instrumented- und Lifecycle-Tests am real gebundenen Build.

### AI-4 — Physische Kausalintervention T01–T06

- Ausführung zunächst Pixel, anschließend Oppo, danach kontrollierter Vergleich.
- Ownerzustand, OS-Sensorregistrierungen, Canonical-/Probe-Samplecount, UI-Zustand, Fehler, Lifecycle, APK-Hash und Run-ID getrennt erfassen.
- Entscheidungsregel: deutlich positiver Samplefluss in T04 gegenüber T02 bei verifiziert aktivem Einzel-Owner stützt H18-01. Kein Fluss trotz aktivem Owner erzwingt alternative Hypothesen.

### AI-5 — P05/P08: laufende physische Bodytwin- und Messschicht

- Physische Messungen werden nicht nur am Ende, sondern nach jedem relevanten Patch wiederholt.
- Je Gerät getrennte Baseline, Zeitstempelmonotonie, Rate/Jitter, Dropouts, Stop/Restart, Retention und Export/Reimport.
- Sichere Bewegungsblöcke: stabile Fläche, definierte Orientierung, Sitzen, Stehen, normales Gehen, kontrollierte Richtungswechsel und langsames Sit-to-Stand.
- Keine Kalibrierkoeffizientenadoption. P08 bleibt Readiness-Forschung mit Typ-A/Typ-B-Unsicherheitsbudget.

### AI-6 — P06: Persistenz, Atomizität und Replay

- Reale Android-Writer-Prüfung mit `V_package = V_hash ∧ V_count ∧ V_sequence ∧ V_schema ∧ V_commit`.
- Crash vor/nach Commit, Missing File, Wrong Hash, stale Session, Duplicate ID, Restart und deterministischer Doppel-Replay.
- Originale und produktive Queue bleiben erhalten; unvollständige Transaktionen werden quarantänisiert.

### AI-7 — P07, Sicherheit und Gegenbeweise

- Source, Ressourcen, DEX, native Artefakte und finale APK nach statischen Credentials prüfen.
- Dummy-Canary muss CI fail-closed auslösen und anschließend entfernt werden.
- Keine Secrets, Secret-Hashes, dynamischen Endpunkte oder Pairingdaten im Return.
- Alternative Ursachen aktiv testen: Berechtigung, Sensorverfügbarkeit, Lifecycle, Prozesszustand, OEM-Verhalten, Thermal-/Power-Zustand, Streamunterbrechung.

### AI-8 — unabhängige Synthese

- Andere Providerfamilie als AI-1 bis AI-7.
- Quellen, Patch, Build, Tests und physische Rohbelege unabhängig prüfen.
- Keine Eigenzertifizierung eines Single-Provider-Returns.
- Terminalurteil trennt strikt `SOURCE_IMPLEMENTATION`, `AUTOMATED_TEST`, `PHYSICAL_RUNTIME`, `METROLOGY`, `SECURITY` und `PROVENANCE`.

## 7. P01–P07-Reihenfolge und Zwischenabnahme

| Schritt | Patch | Mindestbeweis vor Fortsetzung |
|---:|---|---|
| 1 | P01 | gebundener Source-Patch, Build PASS, genau ein Owner |
| 2 | P02 | kein silent IDLE; explizite first-sample-/owner-/interruption-Fehler |
| 3 | P03 | Concurrent Start/Stop/Recreate bewahrt Owner-Eindeutigkeit |
| 4 | P04 | RT-01–RT-16 und Mutanten am Kandidaten |
| 5 | P05 | T01–T06 und physischer Samplefluss auf beiden Geräten |
| 6 | P06 | realer Writer/Crash/Restart/Reimport/Replay |
| 7 | P07 | CI-Canary, Artefaktscan und administrativ getrennte Credential-Behandlung |

Jeder Schritt erzeugt ein installierbares, rückrollbares Zwischenartefakt. Ein negativer physischer Befund stoppt nur die betroffene Patchfolge, wird als Gegenbeweis gesichert und löst die vorregistrierte Alternativhypothese aus.

## 8. Pflichtoutputs

Der Expertenreturn enthält mindestens:

- `RETURN.json`
- `SHA256SUMS.txt`
- `fix.patch`
- `build.log`
- `tests.log`
- `candidate_apk.json`
- `device_matrix.json`
- `physical_evidence.jsonl`
- `causal_intervention.json`
- `theory_physics_ledger.jsonl`
- `R18_ACCEPTANCE_MATRIX.json`
- `counterevidence.md`
- `evidence.sqlite`
- `golden.txt`
- `OMEGA_SEAL.json`

Rohmessungen werden als separate hashadressierte GitHub Actions-/Release-Artefakte abgelegt, nicht als Base64 oder große Binärdatei im Git-Tree. Der zentrale Return bleibt kompakt und verweist auf Run-ID, Bytes, SHA-256, Attestation und Downloadpfad.

## 9. Abschlusskriterien

R18 darf nur `PASS` für die Live-Implementierung führen, wenn:

1. Source-to-binary vollständig gebunden ist.
2. P01/P02 am realen Source umgesetzt, gebaut und getestet wurden.
3. genau ein Capture-Owner nachgewiesen ist.
4. T01–T06 auf Pixel und Oppo reale Samples und explizite Zustände liefern oder die Hypothese sauber falsifizieren.
5. alle theoretischen Claims einen physischen Status und Run-Links besitzen.
6. Regression, Persistenz, Replay und Security getrennt bewertet sind.
7. AI-8 unabhängig prüfte.

Ein Return darf `PASS_WITH_MATERIAL_CAVEATS_C1_R18_PARTIAL` führen, wenn nicht abhängige Lanes abgeschlossen sind und offene physische/Source-Lanes präzise `PARTIAL`, `NOT_RUN` oder `SOURCE_GAP` tragen. `HASH_MATCH` ist niemals wissenschaftliche Wahrheit.

## 10. Harte Grenzen

```text
CLAIM_PROMOTION = NO
CALIBRATION_ADOPT = FALSE
BODYTWIN_VALIDATED = NO_UNTIL_PHYSICAL_ACCEPTANCE
DIRECT_PROBE_SENSOR_REGISTRATION = PROHIBITED
SECOND_CAPTURE_OWNER = PROHIBITED
SYNTHETIC_PHYSICAL_EVIDENCE = PROHIBITED
UNINSTALL_OR_DATA_CLEAR = PROHIBITED
HOSTINGER_WRITE = NO
WWW_WRITE = NO
DIRECT_MAIN_WRITE = NO
```

