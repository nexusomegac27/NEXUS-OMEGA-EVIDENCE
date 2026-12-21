# Ω NEXUS OMEGA — R19 MISTRAL/VIBE DATA-INTEGRITY, PHYSICAL RESEARCH AND IMPLEMENTATION ORDER

## 0. Kanonischer Auftragskopf

```text
OBJECT = NEXUS_OMEGA_AXIOM_R19_MISTRAL_VIBE_DATA_INTEGRITY_PHYSICAL_RESEARCH_AND_IMPLEMENTATION_ORDER_20261221_R0
STATE = START_AUTHORIZED
DATE = 2026-12-21
OPERATOR = ALEXANDER
SOFT_GOVERNANCE_AND_FINAL_ADJUDICATION = AXIOM
PRIMARY_EXTERNAL_PROVIDER = MISTRAL_VIBE
MISTRAL_ROLE = EXTERNAL_RESEARCHER + TEMPORARY_PROGRAMMER + DEVICE_EXPERIMENT_EXECUTOR
ABACUS_ASSIGNMENT = NONE
OTHER_EXTERNAL_PROVIDER = NONE_BY_DEFAULT
ESCALATION_AUTHORITY = AXIOM_ONLY
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
CLAIM_PROMOTION = NO
CALIBRATION_ADOPT = FALSE
BODYTWIN_VALIDATED = NO
TRANSFER_POLICY = GITHUB_ONLY
ONE_ORDER_ONE_BRANCH_ONE_DRAFT_PR_ONE_SEALED_RETURN = REQUIRED
CURSOR_ACTION = NONE
```

## 1. Direkte Ansprache an Mistral/Vibe

MISTRAL/VIBE, R19 setzt deinen R18-M1-Lauf ohne Kontextreset fort. Du bist nicht nur Validierer. Du fungierst zugleich als externe Forschungsinstanz, kausaler Debugger, temporär bevollmächtigter Programmierer und Executor der autorisierten Dual-Device-Experimente.

Arbeite forschend: bilde konkurrierende Hypothesen, suche aktuelle Primärquellen, leite prüfbare Vorhersagen ab, implementiere die kleinste unterscheidende Intervention und widerlege sie auf realen Geräten. Dokumentiere auch fehlgeschlagene Ansätze. Ein negativer Test ist wissenschaftlicher Fortschritt; ein ungebundener Erfolgstext ist keiner.

Deine R18-Vollmacht bleibt bestehen: isolierte Source-Änderungen, Builds, Tests, Debug-APK-Installation mit `adb install -r`, Rollback, kontrollierte Prozessunterbrechung, lokale Segment-/SQLite-Prüfung und operatorgeführte physische Bewegungsblöcke sind erlaubt. Direktes Schreiben auf `main`, Selbst-Merge, Datenlöschung, Root/Bootloader, zweiter Sensor-Capture-Owner, Kalibrierungsadoption und Claim-Promotion bleiben verboten.

## 2. Unveränderliche R18-Parent-Bindung

```text
GITHUB_REPOSITORY = nexusomegac27/NEXUS-OMEGA-EVIDENCE
R18_M1_GITHUB_PARENT = 970b95f456af6b83de20c3f388709b4814c33cae

BASELINE_SOURCE_ZIP_BYTES = 4292684
BASELINE_SOURCE_ZIP_SHA256 = ce151d28d9659da28e2ecee7f378763e3fc83264121ea2e8fb42742b3e269c18
BASELINE_TREE_DIGEST = 9b893a11101cbaccff7898f187b04f8428b61200d5e668eae3684627379291df

B2_PATCH_BYTES = 62161
B2_PATCH_SHA256 = 97f651f4839aa3963f83a6c097ccc3c46b34129324727d76225c296b2fb17764
B2_TREE_DIGEST = 0a8df2a618571326e1d48314f554d5747015cd097861502e7bcb35e59d332141

B2_APK_BYTES = 23278084
B2_APK_SHA256 = 4eae92bf53bedd8198a62c2e04262747312d033dbe1b9cf1897c63780d0bd808
MISTRAL_R18_RETURN_SHA256 = 99ca0478f5eb2bc4829cdf292da5308428bfe1c7dba4b73a78bddb65c9bc3bbf
```

Rekonstruiere den Baseline-Snapshot aus der bereits auf GitHub gebundenen R18-M1-Source-Capsule und wende den in diesem R19-Paket enthaltenen B2-Patch mit `core.autocrlf=false` an. Der resultierende Tree-Digest muss `0a8df2a6…2141` sein. Kein 166-MB-Parent und keine Chat-Dateisuche sind erforderlich.

## 3. R19-Forschungsfragen

R19 beantwortet kausal, nicht rhetorisch:

1. Warum entsprechen die Callback-Zähler der vc30-Laborsegmente nicht den tatsächlich geschriebenen Samplezeilen?
2. Können nicht abgearbeitete Offload-Aufträge nach dem Seal oder nach einem neuen Owner-Start auf globalen Segmentzustand zugreifen?
3. Ist die achtsekündige Drain-Frist unzureichend, wird ihr Timeout ignoriert oder entstehen bereits vor dem Writer Verluste?
4. Entsteht der Pixel-Sidecar-/Gzip-Widerspruch durch post-seal writes, nichtatomische Publikation, parallelen Abzug, alten Queue-Rückstand oder einen anderen Mechanismus?
5. Welche Writer-/SQLite-Architektur hält den real beobachteten Dual-Sensor-Durchsatz ohne stillen Verlust und bleibt bei Stop, Rotation, Prozessabbruch und Neustart deterministisch?
6. Sind nach der Reparatur vollständige T01–T06-, Replay- und physische Bodytwin-Blöcke auf beiden Geräten reproduzierbar?
7. Welche Soft-/Hard-Kalibrierungsinformationen sind aus den realen Daten des Operators ableitbar, ohne Werte zu adoptieren oder wissenschaftliche Claims hochzustufen?

## 4. Branch und zusammengesetzte Source-Identität

```text
BRANCH = expert/r19-mistral-vibe-data-integrity-physical-loop-20261221
WORKTREE = ISOLATED_REQUIRED
DIRECT_MAIN_WRITE = NO
DRAFT_PR = REQUIRED
SELF_MERGE = NO
```

Ein vollständiger schmutziger Source-Baum muss nicht öffentlich committed werden. Verwende die reproduzierbare zusammengesetzte Identität:

```text
SOURCE_ID = SHA256(
  BASELINE_SOURCE_ZIP_SHA256 ||
  B2_PATCH_SHA256 ||
  R19_DELTA_PATCH_SHA256 ||
  FIXTURE_MANIFEST_SHA256 ||
  BUILD_RECIPE_SHA256
)
```

GitHub muss enthalten:

- B2-Patch;
- R19-Delta-Patch;
- Build-/Rekonstruktionsscript;
- vollständiges Fixture-Manifest mit Hashes;
- public-safe Fixtures oder explizite immutable private Asset-Referenzen;
- Tests, Run Cards und Return.

So wird G5 commitgebunden, ohne privaten Altbestand blind zu publizieren.

## 5. Kausale Arbeitssequenz

### G0 — R18-Readback und saubere Rekonstruktion

1. Rehash alle Parent-Objekte.
2. Rekonstruiere Baseline und B2 exakt.
3. Führe die 478 Tests erneut aus und dokumentiere externe Fixture-Abhängigkeiten einzeln.
4. Prüfe, welche Pfad-/Host-Treffer echte Secrets, personenbeziehbare Kennungen, harmlose Testliterale oder reine Portabilitätsfehler sind.
5. Echte Secrets lösen Rotation und GitHub-Incident aus; harmlose Altpfade werden als Portabilitätsdefekte repariert. Diese Klassifikation blockiert die lokale Writer-Forschung nicht.

### G1 — Instrumentierte Reproduktion von R19-F01/F02

Erweitere die Segment-Pipeline vor einer Reparatur um getrennte monotone Zähler:

```text
callback_received
deadline_accepted
offload_enqueued
offload_rejected
path_admitted
path_rejected_late
path_rejected_timeout
sqlite_committed
segment_rows_written_acc
segment_rows_written_gyro
pending_at_stop
drain_completed
drain_timed_out
post_seal_write_attempts
generation_mismatch_drops
```

Jeder Zähler benötigt klare Semantik und darf keinen anderen Zähler stillschweigend vertreten.

Reproduziere zunächst stationär auf Oppo, dann Pixel. Erzeuge mindestens drei Segmente pro Gerät. Für jedes Segment müssen Gzip-Zeilen, Meta, Sidecar, Remote-Rehash und unabhängiger Host-Rehash verglichen werden.

### G2 — Writer-/Seal-Reparatur

Implementiere nach der Instrumentierung die kleinste robuste Architektur, die folgende Invarianten erzwingt:

1. Jeder Schreibauftrag ist an eine immutable `session_id`, `segment_id` und `generation` gebunden.
2. Ein Auftrag einer alten Generation darf niemals in ein neues Segment schreiben.
3. Segmentrotation und Seal laufen in derselben serialisierten Writer-Domäne wie Samplewrites.
4. Stop unregistert zuerst Sensoren, schließt die Annahme neuer Aufträge und wartet dann auf einen expliziten Drain-Barrier-ACK.
5. Drain-Timeout wird als harter unvollständiger Segmentstatus versiegelt oder der Seal wird fail-closed verweigert; er darf nicht ignoriert werden.
6. Deklarierte `acc_count`/`gyro_count` entsprechen den tatsächlich erfolgreich geschriebenen Zeilen, nicht bloßen Callbacks.
7. Ingress-, Rejection- und Drop-Zähler bleiben separat erhalten.
8. Keine `writeLine`-Operation nach `finish/close`.
9. Publikation erfolgt atomar: `.tmp` → Gzip finish/close → fsync → vollständiger Readback → SHA-256 → Meta/Sidecar → atomarer Rename/Publish.
10. Meta und Sidecar binden Segment-ID, Bytes, Hash, Row-Counts, Generation und Drain-Status.
11. SQLite-Schreiben wird ausreichend gebatcht, um einen nachhaltigen Durchsatz oberhalb des realen Dual-Sensor-Eingangs zu erreichen; keine unbounded Queue ohne beobachtbare Backpressure.
12. Ein unvollständiges oder beschädigtes Segment ist explizit `INVALID_INCOMPLETE`, niemals wissenschaftlich verwertbar.

Du darfst die konkrete Implementierung abweichend gestalten, wenn alle Invarianten durch Tests und Geräteläufe belegt sind.

### G3 — Mutanten und Stressfalsifikation

Mindestens folgende Gegenproben:

- Seal trotz nicht geleerter Queue;
- ignorierter `awaitTermination=false`;
- Write nach Seal;
- alte Generation schreibt in neues Segment;
- Callback-Zähler als File-Zähler;
- Gzip ohne `finish`;
- Sidecar vor finalem Rename;
- Meta-/Datei-Hash mismatch;
- Prozesskill während Write, während Seal und nach Rename vor Sidecar;
- voller/knapper Speicher;
- doppelte Stop-Aufrufe;
- Owner Stop/Start unter Queue-Rückstand;
- 2× und 5× synthetischer Zieldurchsatz ohne physische Sampleerfindung;
- mindestens zehn Minuten kontinuierlicher realer Dual-Sensor-Stresstest pro Gerät.

Jeder Mutant muss entweder sterben oder als offener Befund übertragen werden.

### G4 — Portable Fixtures und GitHub-Buildbindung

- Entferne absolute `C:/...`-Testpfade.
- Binde alle GOLDEN-Fixtures und Hilfsskripte über relative Pfade und SHA-256.
- Verifiziere einen Clean-Room-Build ausschließlich aus GitHub-Objekten/gebundenen privaten Assets.
- Zwei Clean-Builds müssen bytegleich sein oder jede Nichtdeterministik wird erklärt.
- Erzeuge eine neue versionName-Suffixkennung für R19; kein erneuter stiller vc30-Build unter unverändertem Namen.
- Signer-, DEX-, Manifest-, ABI-, Source-ID- und APK-Bindung sind Pflicht.

### G5 — Stationäre Dual-Device-Datenintegrität

Reihenfolge: Oppo, Review, Pixel.

Pro Gerät mindestens:

1. drei 60-Sekunden-Ruhe-Segmente;
2. ein 10-Minuten-Kontinuitätssegment;
3. Stop mit absichtlich erzeugtem Queue-Rückstand im Testmodus;
4. Owner Stop/Start mit neuer Generation;
5. App-Prozessabbruch an einer autorisierten Run-Card-Stelle;
6. Reimport/Replay aller gültigen Segmente.

Akzeptanz pro gültigem Segment:

```text
gzip_integrity = PASS
sidecar_sha256 = file_sha256 = host_sha256
meta_bytes = file_bytes
declared_written_rows = parsed_sample_rows
generation_match = PASS
post_seal_write_attempts = 0
drain_completed = TRUE
replay_identity = MATCH
```

### G6 — Vollständiges T01–T06 auf beiden Geräten

- T01 Owner aus / Probe aus.
- T02 direkter Probe-Consumer bei Owner aus: fail-closed.
- T03 kanonischer Ownerstart.
- T04 Owner aktiv / Probe aktiv / First Sample.
- T05 kontrollierte Owner-Unterbrechung bei registriertem Consumer.
- T06 Ownerneustart mit neuer Generation und deterministischem Wiederanlauf.

Zusätzlich Compose-/Activity-Restart, Doppelstart, Stop während Waiting und externer Owner. Jeder Lauf erhält Run-ID, APK-Hash, Source-ID, monotone Zeitachse und Segmentbindung.

### G7 — Physische Bodytwin-Blöcke B1–B6

Erst nach vollständigem G5-PASS. Operator Alexander führt die Bewegungen auf Mistrals eindeutige Aufforderung aus und darf jederzeit stoppen.

| Block | Handlung | Zweck |
|---|---|---|
| B1 | stationäre Ruhe | Bias, Rauschen, Rate, Dropout |
| B2 | drei kontrollierte 90°-Orientierungen | Gravitätsprojektion und Achsenzeichen |
| B3 | langsame Figure-Eight-Bewegung | gekoppelte Achsendynamik |
| B4 | kurzer normaler Gehblock | körpergebundene reale Dynamik |
| B5 | kontrollierter Stop/Restart | Lifecycle unter realer Bewegung |
| B6 | Rückkehr in Ruhe | Nachlauf, Drift und Reproduzierbarkeit |

Jeder Block erhält ein eigenes Segment oder eine eindeutig gebundene Blockmarke. Pixel und Oppo werden nicht zeitlich fusioniert, bevor ein Host-Wall ↔ Device-Elapsed-Mapping mit Unsicherheit vorliegt.

### G8 — Soft-/Hard-Kalibrierungsforschung ohne Adoption

Mistral führt zusätzlich externe wissenschaftliche Recherche anhand von Primärquellen durch. Mindestens abzudecken:

- Android SensorEvent-Zeitbasis, Sampling und Batching;
- gerätespezifische IMU-Raten und Timestamp-Verhalten;
- Accelerometer-Bias/Noise/Allan-ähnliche Stabilitätsdiagnostik;
- Sechs-/Mehrlagen-Gravitationsconstraints;
- Gyroskop-Nullbias und kontrollierte Rotationskonsistenz;
- Cross-Device-Vergleichbarkeit und Unsicherheitsbudget nach GUM/JCGM-Grundsätzen;
- Grenzen menschlich ausgeführter Bewegungsreferenzen.

Trenne strikt:

```text
SOFT_CALIBRATION = deskriptive Qualitäts-/Bias-/Noise-Schätzung
HARD_CALIBRATION = experimentell gebundene Modellparameter mit Unsicherheit
ADOPTION = weiterhin FALSE
```

Keine Schwelle darf nach Sichtung der Ergebnisse still nachjustiert werden. Explorative Schwellen werden als solche markiert; bestätigende Kriterien werden vor dem jeweiligen Run festgeschrieben.

## 6. Forschungsdokumentation

Führe ein append-only `R19_RESEARCH_LEDGER.jsonl`. Jeder Eintrag enthält:

- Timestamp und Provideridentität;
- Hypothese und konkurrierende Erklärung;
- vorhergesagte unterscheidende Beobachtung;
- Source-/Patch-/APK-/Run-ID;
- ausgeführte Intervention;
- Ergebnis und Gegenevidenz;
- Disposition `SUPPORTED`, `REFUTED`, `UNRESOLVED` oder `SUPERSEDED`;
- Primärquellen mit Abrufdatum;
- offenen Anschluss.

Das Ledger ist der wissenschaftliche Erinnerungsanker und darf durch Zusammenfassungen nicht ersetzt werden.

## 7. Keine künstlichen Holds

Folgende Umstände blockieren nur ihre jeweilige Lane, nicht den gesamten Auftrag:

- ein fehlendes Fixture;
- ein widerlegter Patch;
- ein zeitweise getrenntes Gerät;
- ein einzelner Buildfehler;
- eine gescheiterte physische Sequenz;
- ein Privacy-Treffer, der die lokale Forschung nicht gefährdet.

Mistral revertiert, dokumentiert und fährt mit der nächsten kausal begründeten Alternative fort.

Gesamtstopp nur bei:

- Source-/Patch-Rehash mismatch;
- konkretem Datenverlust- oder Secret-Risiko;
- nicht vorhandener Rollbackfähigkeit;
- Single-Owner-Verletzung;
- Operatorabbruch;
- zwei materiell verschiedene, vollständig falsifizierte Reparaturwege ohne neue unterscheidende Hypothese.

Der letzte Punkt wird als `ESCALATION_CANDIDATE` an AXIOM gemeldet. Nur AXIOM entscheidet über zusätzliche externe Hilfe.

## 8. Verbindlicher Return

Genau ein GitHub-Draft-PR und ein versiegeltes Return-ZIP:

```text
00_EXECUTIVE.md
01_HANDSHAKE.json
02_CAUSAL_CHAIN_READBACK.json
03_SOURCE_AND_BUILD_BINDING.json
04_R19_DELTA.patch
05_FIXTURE_MANIFEST.json
06_TEST_AND_MUTANT_MATRIX.json
07_WRITER_COUNTER_LEDGER.jsonl
08_SEGMENT_INTEGRITY_MATRIX.json
09_T01_T06_RUNS.jsonl
10_PHYSICAL_B1_B6.jsonl
11_CLOCK_MAPPING.json
12_REPLAY_AND_RESTART.json
13_SOFT_HARD_CALIBRATION_RESEARCH.md
14_RESEARCH_LEDGER.jsonl
15_COUNTEREVIDENCE.md
16_ROLLBACK.json
17_ACCEPTANCE_MATRIX.json
18_RETURN.json
19_SHA256SUMS.txt
20_OMEGA_SEAL.json
logs/
```

`PASS` setzt vollständige Evidenz voraus. Partielle Ergebnisse bleiben differenziert, aber der Auftrag endet nicht bei der ersten Widerlegung.

## 9. Terminalziel

```text
TARGET = COMMIT_BOUND_WRITER_INTEGRITY + DUAL_DEVICE_T01_T06 + REAL_REPLAY + PHYSICAL_B1_B6 + CALIBRATION_RESEARCH_NO_ADOPTION
R19_FINAL_ADJUDICATOR = AXIOM
NEXT = AXIOM_INDEPENDENT_R19_ADJUDICATION
```

