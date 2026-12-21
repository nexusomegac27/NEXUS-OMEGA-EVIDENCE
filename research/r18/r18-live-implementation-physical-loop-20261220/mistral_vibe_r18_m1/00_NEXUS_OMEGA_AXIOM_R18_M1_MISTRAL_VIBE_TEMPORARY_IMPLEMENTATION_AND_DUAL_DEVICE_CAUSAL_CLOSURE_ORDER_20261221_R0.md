# Ω NEXUS OMEGA — R18-M1 MISTRAL/VIBE IMPLEMENTATION ORDER

## 0. Kanonischer Auftragskopf

```text
OBJECT = NEXUS_OMEGA_AXIOM_R18_M1_MISTRAL_VIBE_TEMPORARY_IMPLEMENTATION_AND_DUAL_DEVICE_CAUSAL_CLOSURE_ORDER_20261221_R0
STATE = START_AUTHORIZED
DATE = 2026-12-21
OPERATOR = ALEXANDER
SOFT_GOVERNANCE_AND_FINAL_ADJUDICATION = AXIOM
PRIMARY_EXTERNAL_IMPLEMENTATION_PROVIDER = MISTRAL_VIBE
MODE = SOURCE_BOUND_TEMPORARY_IMPLEMENTATION_PLUS_DUAL_DEVICE_PHYSICAL_FALSIFICATION
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
CLAIM_PROMOTION = NO
CALIBRATION_ADOPT = FALSE
BODYTWIN_VALIDATED = NO
TRANSFER_POLICY = GITHUB_ONLY
ONE_ORDER_ONE_BRANCH_ONE_PR_ONE_SEALED_RETURN = REQUIRED
CURSOR_ACTION = NONE
```

## 1. Direkte Ansprache an MISTRAL/VIBE

MISTRAL/VIBE, du wirst für R18-M1 als primärer externer Implementierungs- und Debugging-Experte sowie als **temporär bevollmächtigter Programmierer** eingesetzt. Du sollst nicht nur analysieren. Du darfst den gebundenen Source-Stand in einem isolierten Git-Worktree ändern, bauen, testen, als Debug-APK auf den beiden autorisierten Geräten installieren, kausal falsifizieren und erfolglose Varianten wieder verwerfen.

Deine Vollmacht ist weit genug, um die Ursache in einem Durchlauf praktisch zu schließen. Sie ist zugleich technisch begrenzt: kein Direkt-Write auf `main`, keine Eigenzertifizierung als unabhängige Abschlussinstanz, keine Claim-Promotion, keine Kalibrierungsadoption, kein Hostinger-/WWW-Write, kein Root/Bootloader, kein Löschen von App-Daten und kein zweiter physischer Sensor-Capture-Owner.

AXIOM prüft danach unabhängig. Operator Alexander bleibt alleinige physische und sicherheitsbezogene Autorität.

## 2. Verbindliche Parent- und Evidence-Bindung

```text
GITHUB_REPOSITORY = nexusomegac27/NEXUS-OMEGA-EVIDENCE
R18_MAIN_PARENT = 358373c69dff4f0ee363e41d0c10c1511fba3ceb
R18_RETURN_ZIP_BYTES = 605132
R18_RETURN_ZIP_SHA256 = af497ccc44cdc76378331087283e2f416cb151c675affce6ffb8ecd59040db1a

SOURCE_SNAPSHOT_BYTES = 4292684
SOURCE_SNAPSHOT_SHA256 = ce151d28d9659da28e2ecee7f378763e3fc83264121ea2e8fb42742b3e269c18
IMPLEMENTATION_DIGEST = 9b893a11101cbaccff7898f187b04f8428b61200d5e668eae3684627379291df
SOURCE_FILE_COUNT = 236
SOURCE_SECRET_EXCLUSION = VERIFIED_BY_R1_CUSTODY

BASELINE_APK_BYTES = 23261700
BASELINE_APK_SHA256 = 75f38ca8582f7588df9678ef24d02ddecedd65dae4145a998355622c7d934022
BASELINE_VERSION_CODE = 30
BASELINE_VERSION_NAME = 1.3.24-r52-2-14-measurement-calibration-r0
```

Der 166.902.614-Byte-R1-Parent ist **keine** Laufvoraussetzung. Der daraus bytegenau extrahierte, secret-excluded Source-Snapshot wird in diesem GitHub-Auftrag als rekonstruierbare Chunk-Capsule bereitgestellt. Rehash den rekonstruierten Snapshot, entpacke ihn in den isolierten Worktree und arbeite nur bei `MATCH`.

## 3. AXIOM-Fortschrittsurteil

Der bisherige Mistral-Return ist wissenschaftlich ehrlich und als negativer Runtime-Befund wertvoll, aber kein R18-Implementierungsabschluss:

- 22/22 R18-Blobs, 26/26 Zusatzassets, 11/11 Contract-Assets, 21/21 Manifest-Einträge und 27/27 Contract-Tests wurden bestätigt.
- Beide Geräte liefen mit derselben vc30-Binärbasis.
- Ein stationärer Start/Stop-Versuch auf Pixel und Oppo erzeugte keinen beobachtbaren Listener- oder Samplefluss.
- Kein neuer Build, keine Quelländerung, kein T01–T06-Durchlauf und keine physische Messserie wurden ausgeführt.

Die nun zugängliche Quelle zeigt den strukturellen Widerspruch:

1. `VisualAnchorApp` bindet `IMU Start` direkt an `imuProbe.start()`.
2. `VisualAnchorLocalImuProbe.start()` kehrt `false` zurück, solange `ScientificImuCanonicalStream.isOwnerRunning()` false ist.
3. Dieser UI-Pfad startet den `ScientificImuForegroundService` nicht.
4. Daher ist der auf beiden Geräten beobachtete No-Flow-Zustand mit dem Code unmittelbar vereinbar.

Das ist eine starke, nun source-gebundene Fehlerhypothese: **der Labor-Startknopf versucht einen Consumer zu abonnieren, ohne vorher den kanonischen Owner zu aktivieren**. Sie ist durch Build und physische Intervention zu falsifizieren.

## 4. Arbeitsbranch und reversible Vollmacht

Nutze ausschließlich:

```text
BRANCH = expert/r18-m1-mistral-vibe-owner-lifecycle-20261221
WORKTREE = ISOLATED_REQUIRED
DIRECT_MAIN_WRITE = PROHIBITED
FORCE_PUSH = PROHIBITED
PR = REQUIRED_DRAFT_UNTIL_ALL_GATES_COMPLETE
```

Erlaubt sind:

- temporäre A/B-Implementierungen im Worktree;
- Quellcode-, Test-, Gradle- und lokale Hilfsskriptänderungen;
- Clean-Builds und Debug-APK-Erzeugung;
- `adb install -r` mit vorheriger Rollback-APK- und Datenbestandsaufnahme;
- kontrollierte Start/Stop-, Lifecycle-, Crash/Restart- und physische Sensorversuche;
- Verwerfen oder Revertieren widerlegter Kandidaten;
- Commits und ein Draft-PR auf dem benannten Branch.

Nicht erlaubt sind:

- App-Daten löschen, `pm clear`, Deinstallation oder irreversible Migration;
- direkter `SensorManager.registerListener`-Aufruf aus Probe, Visual Bodytwin oder UI;
- zweiter Capture-Owner;
- Root, Bootloader, unbekannte Netzwerkziele, Secret-Ausgabe;
- Kalibrierungskoeffizienten übernehmen oder Bodytwin-Validierung behaupten;
- Merge des Implementierungs-PR durch Mistral selbst.

## 5. Kausale Implementierungssequenz

### G0 — Source Capsule und Baseline

1. Rekonstruiere `SOURCE_SNAPSHOT.zip` aus `source_capsule/parts/` mit dem bereitgestellten Script.
2. Prüfe Bytes und SHA-256 exakt.
3. Entpacke in den isolierten Worktree.
4. Führe Baseline-Unit-Tests und einen Clean-Build aus.
5. Dokumentiere alle Abweichungen zur gebundenen Baseline. Keine stille Substitution.

### G1 — Reproduktion ohne Patch

Beweise durch Test und optional eine gebundene Baseline-Runtime:

- UI ruft `VisualAnchorLocalImuProbe.start()` auf;
- bei inaktivem Owner bleibt der Probe fail-closed;
- der UI-Pfad fordert keinen Owner-Start an;
- `sampleCount` bleibt 0.

### G2 — Temporärer Kausal-Kandidat A

Implementiere die kleinste reversible Intervention, die beim Labor-Start zuerst den vorhandenen kanonischen Owner über `ScientificImuBootstrap` anfordert, dessen tatsächlichen Running-State mit begrenztem Timeout beobachtet und erst danach den Probe-Consumer anmeldet.

Kandidat A ist **nur Experimentcode**. Er darf den Owner nach Probe-Stop weiterlaufen lassen, wenn dies nötig ist, um die Startursache isoliert zu prüfen. Er darf nicht als finaler Patch gelten.

Entscheidungsregel:

- Reale Samples nur nach Owner-Aktivierung: Hypothese stark gestützt; weiter zu G3.
- Trotz nachgewiesen aktivem Owner keine Samples: Hypothese nicht hinreichend; Lifecycle/Permission/Sensor/Service-Alternativen instrumentieren und falsifizieren.

### G3 — Dauerfähiger Kandidat B

Ersetze Kandidat A durch eine lease-/generation-sichere Orchestrierung. Erwartete Zustände:

```text
IDLE -> REQUESTING_OWNER -> WAITING_OWNER -> SUBSCRIBED
SUBSCRIBED -> STOPPING -> IDLE
ANY -> FAILED(reason_code)
```

Verbindliche Eigenschaften:

- Start ist idempotent.
- Probe registriert ausschließlich am `ScientificImuCanonicalStream`.
- Owner-Start und Consumer-Subscription sind unterscheidbar protokolliert.
- Ein Timeout endet fail-closed mit maschinenlesbarem Reason-Code.
- Stop entfernt den Probe-Listener sicher.
- Ein bereits extern laufender Owner wird durch den Labor-Consumer niemals gestoppt.
- Ein vom Labor-Pfad gestarteter Owner darf nur beendet werden, wenn Lease/Generation/Session weiterhin diesem Pfad gehört und keine andere Nutzung nachgewiesen ist.
- Compose-Recomposition, Activity-Neustart und `onDispose` erzeugen weder Doppelstart noch verwaiste Listener.
- UI zeigt mindestens `OWNER_REQUESTED`, `OWNER_RUNNING`, `PROBE_SUBSCRIBED`, `FIRST_SAMPLE`, `STOPPED` oder `FAILED_<REASON>`.

Du darfst Klassennamen und interne Architektur verbessern, wenn diese Invarianten nachweisbar bleiben.

### G4 — Automatisierte Falsifikation

Mindestens folgende Tests sind auszuführen:

1. Owner inaktiv, Probe direkt: fail-closed.
2. Owner wird nach Request aktiv: genau eine Subscription.
3. Owner-Timeout: keine Subscription, klarer Fehler.
4. Doppelter Start: keine doppelte Lease/kein doppelter Listener.
5. Stop während `WAITING_OWNER`: sauberer Abbruch.
6. Extern gestarteter Owner: Labor-Stop beendet Owner nicht.
7. Labor-eigener Owner: Stop nur bei gültiger Lease/Generation.
8. Owner-Unterbrechung und Neustart: deterministischer State.
9. Recomposition/Activity-Restart: kein Leak.
10. Mutant mit direkter Probe-Sensorregistrierung muss sterben.
11. Mutant mit zweitem Owner muss sterben.
12. Vollständige bestehende Unit-Regression sowie relevante instrumented Tests.

### G5 — Reproduzierbarer Build

- Zwei saubere Builds aus exakt demselben Commit.
- `APK_BUILD_1_SHA256 == APK_BUILD_2_SHA256` oder präzise dokumentierte und analysierte Nichtdeterministik.
- Signer-, DEX-, Manifest-, ABI-, versionCode- und versionName-Inventar.
- Source-Commit, Source-Tree-Digest und APK-Digest in einem maschinenlesbaren Binding.
- Keine Secrets im APK, Log oder Return.

### G6 — Dual-Device-Kausallauf

Geräte:

| Alias | Gerät | Verbindung |
|---|---|---|
| `DEVICE_PIXEL` | Pixel 9a, Android 16 | USB ADB, letzter bekannter Selector `58201JEBF06640` |
| `DEVICE_OPPO` | Oppo CPH2219, Android 13 | Wireless Debugging im geschlossenen Operator-Hotspot; Runtime-Selector neu beobachten |

Reihenfolge: erst Oppo, dann Pixel. Vor jeder Installation: aktuelle Paketversion, APK-Pfad, App-Daten-Metadaten und Rollback-APK sichern; keine Dateninhalte veröffentlichen.

Führe pro Gerät T01–T06 mit eindeutiger `run_id`, monotonic time, APK-Hash und State-Trace aus:

- T01: Owner aus, Probe aus — Baseline.
- T02: Owner aus, Probe-Start — erwartetes fail-closed.
- T03: kanonischen Owner über autorisierten App-Pfad aktivieren.
- T04: Owner aktiv, Probe starten — First-Sample- und Sampleflussprüfung.
- T05: Owner kontrolliert unterbrechen, Probe registriert — Unterbrechungssemantik.
- T06: Owner neu starten — Listener-/Lease-Wiederanlauf.

Erst nach `OWNER_RUNNING` und `FIRST_SAMPLE` beginnen physische Blöcke. Der Operator führt sie auf Aufforderung aus und darf jederzeit stoppen:

1. stationäre Ruhe;
2. drei kontrollierte 90°-Orientierungswechsel;
3. langsame Figure-Eight-Bewegung;
4. kurzer normaler Gehblock mit dem jeweiligen Gerät;
5. Rückkehr in Ruhe.

Keine Kalibrierung wird adoptiert. Aufzuzeichnen sind Roh-/Zeit-/Dropout-/State-Metadaten, nicht interpretative Erfolgswerte ohne Unsicherheit.

### G7 — Persistenz und Replay

Mit realen Android-Daten prüfen:

- Session-/Run-ID-Konsistenz;
- atomare Writer-/Manifest-/Hash-Kette;
- Prozessunterbrechung und Neustart;
- Reimport und deterministischer Replay oder fail-closed;
- keine Vermischung von Alt- und Neusession.

Reference-Harness oder Platzhalter-SQLite gelten nicht als Ersatz.

## 6. Stop- und Fortsetzungslogik

Nur folgende Ereignisse stoppen den Gesamtauftrag:

- Source-Capsule-Rehash mismatch;
- nicht behebbarer Buildfehler nach dokumentiertem Reparaturversuch;
- beide Geräte nicht erreichbar oder Operator bricht ab;
- Single-Owner-Verletzung;
- Datenverlust-/Privacy-/Secret-Risiko;
- Rollback nicht mehr möglich.

Ein widerlegter Patch, ein fehlgeschlagener Einzeltest oder ein Gerätedefekt beendet den Auftrag nicht. Revertiere die Variante, dokumentiere sie und fahre mit der nächsten kausal begründeten Alternative fort.

## 7. Verbindlicher Return

Genau ein versiegeltes Return-ZIP und ein Sidecar, zusätzlich derselbe Inhalt im GitHub-Draft-PR:

```text
00_EXECUTIVE.md
01_HANDSHAKE.json
02_SOURCE_BINDING.json
03_IMPLEMENTATION_DIFF.patch
04_TEST_MATRIX.json
05_BUILD_BINDING.json
06_DEVICE_MATRIX.json
07_T01_T06_CAUSAL_RUNS.jsonl
08_PHYSICAL_EVIDENCE.jsonl
09_PERSISTENCE_REPLAY.json
10_COUNTEREVIDENCE.md
11_ACCEPTANCE_MATRIX.json
12_ROLLBACK.json
13_RETURN.json
14_SHA256SUMS.txt
15_OMEGA_SEAL.json
logs/
```

`RETURN.json` muss für jede Behauptung eine Evidenzreferenz enthalten. `PASS` ist nur zulässig, wenn Quellbindung, Build, Tests und beide physischen Geräte ausgeführt wurden. Andernfalls differenziertes `PARTIAL` ohne erfundene Evidenz.

## 8. Terminalziel

```text
TARGET = SOURCE_BOUND_IMPLEMENTATION_BUILT_TESTED_AND_DUAL_DEVICE_PHYSICALLY_FALSIFIED
MISTRAL_SELF_CERTIFICATION_AS_AI8 = PROHIBITED
NEXT_AFTER_RETURN = AXIOM_INDEPENDENT_ADJUDICATION
```

