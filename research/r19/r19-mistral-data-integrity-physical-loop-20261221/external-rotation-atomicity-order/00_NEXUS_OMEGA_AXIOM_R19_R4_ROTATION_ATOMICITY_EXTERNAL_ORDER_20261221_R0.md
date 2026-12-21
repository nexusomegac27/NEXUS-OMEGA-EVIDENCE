# Ω NEXUS OMEGA — R19/R4 ROTATION-ATOMICITY EXPERTENAUFTRAG

## 0. Kanonischer Auftragskopf

```text
OBJECT = NEXUS_OMEGA_AXIOM_R19_R4_ROTATION_ATOMICITY_EXTERNAL_ORDER_20261221_R0
STATE = START_AUTHORIZED_CONTINUE_R19_NO_RESET
DATE = 2026-12-21
OPERATOR = ALEXANDER
FINAL_ADJUDICATION = AXIOM
PRIMARY_EXTERNAL_PROVIDER = MISTRAL_VIBE
MISTRAL_ROLE = EXTERNAL_RESEARCHER + TEMPORARY_PROGRAMMER + PHYSICAL_EXPERIMENT_EXECUTOR
ABACUS_ASSIGNMENT = NONE
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
CALIBRATION_ADOPT = FALSE
BODYTWIN_VALIDATED = NO
R19_COMPLETION = NO
```

MISTRAL/VIBE, setze R19 kausal am R4-Befund fort. Keine Grundsatzwiederholung, kein neuer Frameworkbau und kein manuelles Timing. Die bereits in der App vorhandenen AI-Agent-Testbuttons `30`, `120`, `600` und `3600` Sekunden sind ab jetzt der autoritative Laufzeitpfad.

## 1. Gebundener R4-Befund

Der exakte R2/R4-Kandidat (`source commit 9c56043`, APK SHA-256 `55d09a821fe03231a9844e8b32bcad368660e4b6fe411f9621d2e88d689c36f0`) wurde auf dem Pixel 9a installiert und über den automatischen 600-Sekunden-Pfad ausgeführt:

| Größe | Beobachtung |
|---|---:|
| Anforderung / effektive Laufzeit | 600.000 / 600.000 ms |
| Start / manueller Stop | 1 / 0 |
| Sessionfenster | 600.005,274862 ms |
| Segment 1 | 300.068 ms / 69.727 Zeilen |
| Segment 2 | 299.746 ms / 69.715 Zeilen |
| Segmentzeilen gesamt | 139.442 |
| SQLite / Envelope | 139.441 / 139.441 |
| Verlust | genau 1 akzeptiertes Acc-Sample |

Das fehlende Sample ist `(stream=acc, sequence=69727, segment=2)`. Es steht in der Segmentdatei, aber nicht in SQLite/Envelope. SQLite meldet `integrity_check=ok`, die Session jedoch korrekt `SEALED_INCOMPLETE`, `sticky_loss=1`, `sticky_reasons=DROP,DROP`.

Die code- und datenkompatible Kausalkette lautet:

1. Callback wird akzeptiert und für die aktuelle Generation eingereiht.
2. `R52AuthoritativeSamplePath.admit` erhöht `pathAdmitted` vor vollständigem Reorder-Drain.
3. `R52ReorderGate.release` stuft den später eintreffenden Acc-Key mit gleicher Eventzeit nach bereits emittiertem Gyro als late ein.
4. `handleLate` entfernt den gehaltenen Key und setzt Sticky-DROP.
5. Der bereits zugelassene Offload schreibt dennoch die NDJSON-Zeile.
6. Segment und SQLite/Envelope divergieren.

R4 ist wissenschaftlich wertvoll, aber `G5=NOT_PASSED`. Der automatische 600-Sekunden-Lauf hat den Rotationsfehler sichtbar gemacht; ein manueller Stop hätte die Intervention vermischt.

## 2. Forschungsfrage und Nullhypothesen

**Primärfrage:** Wie muss Admission, Reorder, Segmentzuordnung und SQLite-/Envelope-Persistenz linearisiert werden, damit jedes akzeptierte Sample über eine Rotation genau einmal und in allen autoritativen Stores identisch erscheint?

Zu falsifizieren:

- H0-A: Der Verlust ist ein einmaliger Geräteausreißer und nicht kausal an Rotation/Reorder gebunden.
- H0-B: Ein Zähler-/Reportingfehler erklärt die Divergenz ohne tatsächlichen Store-Unterschied.
- H0-C: Ein größerer Reorder-Cap allein beseitigt das Problem ohne Änderung des Commit-/Ownership-Modells.
- H0-D: Ein nachgelagerter Reparaturscan genügt und echte atomare Ownership ist unnötig.

## 3. Implementierungsziel

Implementiere die kleinste robuste Lösung. Erlaubte Kandidaten sind unter anderem:

- ein einziger sequenzierter Writer-/Commit-Bereich, in dem Segmentzeile erst nach finaler Reorder-Annahme geschrieben wird;
- ein kanonisches Event-Ledger als zuerst dauerhaft geschriebene Wahrheit, aus der Segment und SQLite/Envelope deterministisch abgeleitet werden;
- eine atomare Rotationsbarriere mit eindeutiger Event-Ownership vor jedem Sink-Write.

Die konkrete Wahl ist Forschungsaufgabe. Sie muss gegen mindestens eine ernsthafte Alternative verglichen werden. Ein bloßer Timeout-, Cap- oder Retry-Anstieg ist keine ausreichende Reparatur.

Verbindliche Invarianten:

```text
accepted_key -> exactly_one_generation
accepted_key -> exactly_one_segment
accepted_key -> ALL_DURABLE_STORES | NO_DURABLE_STORE
late_classification precedes segment_write
rotation_close waits for reorder_flush + authoritative_commit
segment_keys == sqlite_keys == envelope_keys
accepted == authoritative_committed == segment_rows
sticky_loss > 0 => publish forbidden and PASS impossible
```

Die Plattformgrundlagen stützen diese Richtung: Android kann Sensorereignisse auf einen angegebenen `Handler` zustellen; Java garantiert ein Happens-before nur entlang klarer Executor-Submission-/Completion-Kanten; SQLite garantiert atomare Änderungen innerhalb einer Transaktion. Daraus folgt nicht automatisch eine Atomizität zwischen NDJSON-Datei und SQLite — diese muss die App explizit durch ein gemeinsames Commit-/Ownership-Protokoll herstellen.

## 4. Lokale Forschungs- und Falsifikationsmatrix

Vor jeder Geräteinstallation verpflichtend:

1. deterministic same-event-time Acc/Gyro an Rotation `-1 ns`, `0`, `+1 ns`;
2. vertauschte Arrival-Reihenfolge um die Grenze;
3. Callback parallel zur Rotationsbarriere;
4. Queue-Backlog plus absichtlich verzögertes SQLite-Commit;
5. Fault-Injection zwischen geplantem Segmentwrite und DB-Commit;
6. Prozessabbruch vor, während und nach Rotation;
7. 2× und 5× synthetischer Durchsatz;
8. Cross-Generation- und Duplicate-Key-Mutanten;
9. Mutant, der den R4-Pfad `admit -> offload write -> late drop` wiederherstellt;
10. exakter Replay-Vergleich Segment ↔ SQLite ↔ Envelope.

Alle Negativmutanten müssen sterben. Zwei Clean Builds müssen bytegleich sein oder die Abweichung muss vollständig erklärt und gebunden werden. Erst danach darf ein exakter APK-Hash installiert werden.

## 5. Autoritatives Button-Protokoll

Manueller Start/Stop ist für die Laufzeitmessung verboten. Pro Lauf genau ein Button-Tap; die App stoppt durch ihre interne Deadline. Ein Host-Watchdog beobachtet nur und darf den wissenschaftlichen Stop nicht ersetzen.

| Stufe | Zweck | Rotationsanforderung | Aufstiegskriterium |
|---|---|---|---|
| 30 s | Smoke, Binding, Deadline, Nullmutanten | keine erforderlich | vollständige Invarianten |
| 120 s | Wiederholung, Queue-/Stop-Stabilität | keine erforderlich | vollständige Invarianten in Wiederholung |
| 600 s | primäre Rotationsfalsifikation | mindestens eine reale Rotation | alle Stores exakt identisch |
| 3600 s | Endurance und wiederholte Rotation | mehrere reale Rotationen | jede Rotation und Gesamtsession exakt |

Für jeden Lauf müssen Button-ID, angeforderte Dauer, Intent-/Run-Card-Wert, effektive Dauer und Manifestdauer übereinstimmen. Jede Abweichung ist FAIL_CLOSED.

### Gerätereihenfolge

1. Pixel 9a: 30 → 120 → 600 → 3600 Sekunden.
2. Oppo CPH2219: 30 → 120 → 600 → 3600 Sekunden.
3. Nicht parallel ausführen; so bleibt Host-/ADB-Kontention ausgeschlossen.
4. Bei erster Invariantenverletzung keine längere Stufe starten: Evidenz sichern, Ursache isolieren, reparieren, lokale Matrix erneut vollständig ausführen und bei 30 Sekunden neu beginnen.

ADB-Ziele:

```text
PIXEL_SERIAL = 58201JEBF06640
PIXEL_MODEL = Pixel 9a
PIXEL_TRANSPORT = USB
OPPO_SERIAL = adb-93bd1037-WQ21VM._adb-tls-connect._tcp
OPPO_MODEL = CPH2219
OPPO_TRANSPORT = CLOSED_HOTSPOT_WLAN_ADB
```

## 6. Kontinuierliche Vollmacht

Ohne erneutes Chat-Ping-Pong erlaubt:

- isolierte temporäre Sourceänderungen und Vergleichsprototypen;
- Unit-, Property-, Stress-, Fault- und Mutantentests;
- Clean Builds und reversible `adb install -r`-Installation des exakt gebundenen APK;
- die acht seriellen Button-Läufe auf Pixel und Oppo;
- read-only Pull, SQLite-Prüfung, Replay und sanitiserte GitHub-Dokumentation;
- weitere temporäre Interventionen innerhalb der Primärfrage, sofern sie reversibel, geloggt und falsifizierbar sind.

Verboten bleiben Datenlöschung, Root/Bootloader, Factory Reset, zweiter Capture-Owner, direkter Main-Write, Force-Push, Selbst-Merge, Veröffentlichung privater Rohdaten, Kalibrierungsadoption, Bodytwin-Validierungsclaim und Claim-Promotion.

## 7. Evidence- und GitHub-Vertrag

Öffentliches GitHub enthält nur Auftrag, sanitiserte Aggregate, Patches, Tests, Mutanten, Manifeste, Ledger und Receipts. Rohsensorik, SQLite, Logcat, UI-/Gerätebelege und komplette private Returns bleiben außerhalb des öffentlichen Repositories.

Implementierung erfolgt auf einem neuen `expert/r19-mistral-rotation-atomicity-*`-Branch und als Draft-PR. Kein Merge. Der bestehende AXIOM-PR #547 bleibt die öffentliche Auftragskette.

Private Intake-Minima:

- R1 ZIP + Sidecar: Binding-/Duration-Reparatur;
- R4 ZIP + Sidecar: aktueller 600-Sekunden-Befund und R2-Rotation-Patch;
- R2 nur bei gewünschtem historischen Zwischenstand; R4 enthält die maßgeblichen R2-Reparaturartefakte.

## 8. Pflicht-Return

Der Return muss mindestens enthalten:

```text
00_EXECUTIVE.md
01_INTAKE_AND_REHASH.json
02_CAUSAL_MODEL_AND_ALTERNATIVES.md
03_IMPLEMENTATION_PATCH.diff
04_SOURCE_AND_BUILD_BINDING.json
05_LOCAL_TEST_MATRIX.csv
06_MUTANT_MATRIX.csv
07_BUTTON_PROTOCOL_RUNS.json
08_PIXEL_RESULTS.json
09_OPPO_RESULTS.json
10_ROTATION_LEDGER.jsonl
11_REPLAY_AND_CROSS_STORE_IDENTITY.json
12_COUNTEREVIDENCE.md
13_GITHUB_DRAFT_PR_RECEIPT.json
14_SHA256SUMS.txt
15_OMEGA_SEAL.json
```

Jede Dauer/Gerät-Kombination erhält `PASS`, `FAIL`, `PARTIAL` oder `NOT_RUN`; fehlende Evidenz ist niemals PASS. Rohdaten werden privat versiegelt, nicht öffentlich committed.

## 9. Terminalkriterien

```text
PASS_REQUIRES = LOCAL_MUTANTS_ALL_KILLED
             + PIXEL_30_120_600_3600_ALL_PASS
             + OPPO_30_120_600_3600_ALL_PASS
             + ZERO_ACCEPTED_SAMPLE_LOSS
             + ZERO_DUPLICATE_OR_CROSS_GENERATION_KEYS
             + SEGMENT_SQLITE_ENVELOPE_EXACT_IDENTITY
             + ANDROID_END_TO_END_REIMPORT_PASS
             + SANITIZED_DRAFT_PR

NEXT = AXIOM_INDEPENDENT_R19_ADJUDICATION
```

G6 und Bodytwin B1–B6 bleiben bis zu diesem Terminalkriterium pausiert. Das ist kein künstlicher HOLD, sondern eine direkte Kausalbedingung: Bewegungs- und Kalibrierungsdaten dürfen erst interpretiert werden, wenn der physische Datenpfad bei automatischen Laufzeiten nachweislich verlustfrei ist.

