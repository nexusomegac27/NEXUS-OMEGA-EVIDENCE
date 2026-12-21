# Ω NEXUS OMEGA — R19 G5→G8 KAUSALER FOLGEAUFTRAG AN MISTRAL/VIBE

## 0. Kanonischer Auftragskopf

```text
OBJECT = NEXUS_OMEGA_AXIOM_R19_G5_TO_G8_CAUSAL_CONTINUATION_ORDER_20261221_R0
STATE = CONTINUE_R19_NO_RESET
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
R19_COMPLETION = NO
TRANSFER_POLICY = GITHUB_ORDER_AND_SANITIZED_RESULTS + PRIVATE_HASH_BOUND_SENSOR_EVIDENCE
CURSOR_ACTION = NONE
```

MISTRAL/VIBE, dieser Auftrag setzt denselben R19-Vertrag und denselben Forschungsstand ohne Kontextreset fort. Du bist weiterhin primäre externe Forschungsinstanz, kausaler Debugger, temporär bevollmächtigter Programmierer und Executor der kontrollierten Dual-Device-Experimente. Eine neue Forschungsrunde wird nicht eröffnet.

## 1. GitHub-Elternkette

```text
REPOSITORY = nexusomegac27/NEXUS-OMEGA-EVIDENCE
R17_FINAL = 7bf7a343caf589754de2fada61141afae1082a50
R18_FOUNDATION = 358373c69dff4f0ee363e41d0c10c1511fba3ceb
R18_M1_SOURCE_CAPSULE = 970b95f456af6b83de20c3f388709b4814c33cae
R18_CLOSE_R19_START = ab0bf22e272c49054ce7425dd22461257962c98c
R19_PUBLICATION_RECEIPT = f08030ecb3cd20e00e171c59ec92a3325b01a469
```

Kanonische GitHub-Quellen:

- `research/r18/r18-live-implementation-physical-loop-20261220/closure/`
- `research/r19/r19-mistral-data-integrity-physical-loop-20261221/`
- ursprünglicher R19-Auftrag: `research/r19/r19-mistral-data-integrity-physical-loop-20261221/order/00_NEXUS_OMEGA_AXIOM_R19_MISTRAL_VIBE_DATA_INTEGRITY_PHYSICAL_RESEARCH_AND_IMPLEMENTATION_ORDER_20261221_R0.md`

Dieser Folgeauftrag ergänzt den ursprünglichen Auftrag. Bei Widerspruch gilt die neuere, spezifischere Regel dieses Dokuments; wissenschaftliche Akzeptanzkriterien des ursprünglichen R19-Auftrags bleiben bestehen.

## 2. Vollständiger wissenschaftlicher Readback

### 2.1 R18-Ausgangsdefekt

Die vc30-Laborsegmente hatten deklarierte Callback-Zähler, aber nur einen Bruchteil tatsächlich geschriebener Zeilen. G1 reproduzierte dies auf drei Oppo- und drei Pixel-Segmenten:

- alle sechs Segmente: `declared_rows > parsed_rows`;
- alle sechs: `drain_timed_out = 1`;
- große Offload-Rückstände beim Stop;
- Bytehashes konnten trotzdem stimmen;
- Oppo zeigte zusätzlich ANR-/Recovery-Evidenz.

Damit wurde bewiesen, dass Hashgleichheit allein keine vollständige Datenaufnahme belegt.

### 2.2 Implementierte Reparaturkette

R19 entwickelte und falsifizierte mehrere Kandidaten. Der aktuelle `stopfix2`-Stand enthält kumulativ:

- immutable Generation-Binding;
- bounded Offload- und Writer-Queues;
- inkrementellen Reorder-Eingang statt quadratischem Re-feed;
- explizite Drain-Barriere;
- asynchron serialisierten Stop/Seal;
- batchweise SQLite-Stage/Commit;
- sticky fail-closed bei Commitfehlern;
- unabhängigen Gzip-Readback;
- atomare Segmentpublikation, Meta zuletzt;
- Legacy-/G2-Binding-Kompatibilität;
- idempotente Package-Wiederverwendung mit Inhaltsprüfung;
- Flush der im Authoritative Path gehaltenen Reorder-Zeilen vor dem Segment-Seal;
- explizite Labor-Capture-Duration und Preservation der Stop-Deadline.

Gebundener aktueller Kandidat:

```text
VERSION_NAME = 1.3.24-r52-2-14-measurement-calibration-r0-r19-stopfix2
VERSION_CODE = 30
APK_BYTES = 23310860
APK_SHA256 = 86f19a97bb0b5fed2959e7da0785be1e53607eaa0ac2c77d998ce1bec68c59d8
CERT_SHA256 = 034a69d80f766e48ea68768f124af7294f35da48f7e065cef15bf2a5c2d44a23
STOPFIX2_PATCH_BYTES = 16004
STOPFIX2_PATCH_SHA256 = 4479e507bd632d7850904fe8899079fd48bbbe8116d8517f348c567ea47f897c
STOPFIX2_TREE_FILES = 263
STOPFIX2_TREE_SHA256 = 24ca69d6d227d7bbedd3dfa7f21949e8c5d6c10ddfac4f7b2a96785834a49d04
TESTS_PRIVATE = 515/515 PASS
TESTS_CLEANROOM = 515 PASS, 1 EXPECTED PRIVATE-FIXTURE SKIP
PRIVATE_EQ_CLEANROOM_APK = YES
```

### 2.3 Reale stopfix2-Evidenz

| Gerät/Lauf | Dauer | Callbacks | Accepted/Admitted/Committed/Rows | Befund |
|---|---:|---:|---:|---|
| Oppo 60 s #1 | 60.036 ms | 11.985 | 11.985 / 11.985 / 11.985 / 11.985 | vollständig |
| Pixel 60 s #1 | 60.041 ms | 13.922 | 13.918 / 13.918 / 13.918 / 13.918 | vier pre-admission Dispositionen offen |
| Pixel 60 s #2 | 60.038 ms | 13.930 | 13.924 / 13.924 / 13.924 / 13.924 | sechs pre-admission Dispositionen offen |
| Pixel 60 s #3 | 60.019 ms | 13.927 | 13.923 / 13.923 / 13.923 / 13.923 | Segment vollständig; Post-run durch Clientlimit unterbrochen |

Für alle vier Segmente gilt auf der jeweils tatsächlich akzeptierten Datenmenge:

```text
drain_completed = 1
drain_timed_out = 0
offload_dropped_after_acceptance = 0
post_seal_write_attempts = 0
generation_mismatch_drops = 0
write_failed = 0
segment_invalid = 0
publication_failed = 0
sqlite_commit_failed = 0
segment_status = SEALED
```

Oppo sowie Pixel 1/2 besitzen Segment↔SQLite↔Envelope-Keyidentität. Pixel 3 wurde auf dem Gerät vollständig versiegelt und read-only gesichert, besitzt wegen des Clientabbruchs aber noch keinen abgeschlossenen SQLite-/Replay-Post-run.

### 2.4 Callback-Conservation

Pixel zeigt reproduzierbar:

```text
callback_received > deadline_accepted
deadline_accepted = offload_enqueued = path_admitted = sqlite_committed = segment_rows
```

Ein accepted-sample Verlust oder eine verbleibende Stop-/Submission-Race ist damit nicht belegt. Die offenen 4/6/4 Callbacks sind mit `OUTSIDE_WINDOW` oder `QUARANTINED_BEYOND_CAP` konsistent, aber mangels exportierter Dispositionszähler noch nicht einzeln erklärt.

### 2.5 Negative Zero

Beim Host-Replay entstanden ausschließlich IEEE-754-Abweichungen durch JSON-Kanonisierung von `-0.0` zu `+0.0`:

- Pixel 1: 77 Standardparser-Abweichungen; Raw-Lexeme 0;
- Pixel 2: 234 Standardparser-Abweichungen; Raw-Lexeme 0;
- keine fehlenden oder zusätzlichen Schlüssel.

Dies ist kein Zeilenverlust. Es ist ein offener Datenvertrags- und Android-Reimport-Befund.

## 3. Private Evidenzbindung

Die Rohdaten bleiben privat und dürfen nicht in ein öffentliches GitHub-Repository geschrieben werden. Der Operator übergibt bei einem Account-/Workspace-Wechsel genau den äußeren Container aus `02_R19_PRIVATE_EVIDENCE_POINTERS.json`. Er enthält den R19-R1-Stand und die neue Pixel-G5-Kapsel.

Nach Empfang:

1. Rehash äußeren Container und beide inneren ZIPs.
2. Prüfe CRC und Manifestdateien.
3. Bestätige 231/231 Pixel-Payloaddateien ohne Hashabweichung.
4. Übernimm den bestehenden Ledger append-only; keine Umschreibung alter Einträge.
5. Nutze Rohlogs nur lokal/private; GitHub erhält ausschließlich sanitiserte Ableitungen, Patches, Manifeste und Receipts.

## 4. Fortlaufende Ausführungsvollmacht

Innerhalb dieses R19-Auftrags sind ohne erneutes Chat-Ping-Pong erlaubt:

- lokale Source-Änderungen auf isoliertem Branch/Worktree;
- Build, Clean-Room-Rebuild, Unit-, Mutanten- und Stresstests;
- reversible `adb install -r`-Installationen auf Pixel 9a und Oppo CPH2219;
- exakte Pre-/Postinstall-Hash-, Signer- und Retention-Prüfung;
- kontrollierte G5/G6-Aufnahmen, Stop/Start, Generationwechsel und die in der Run-Card explizit vorgesehene App-Prozessunterbrechung;
- read-only Pull/Replay/SQLite-/Segmentanalyse;
- Draft-PR mit sanitisierten Ergebnissen und Source-Patches.

Jede Installation muss vorher im Ledger an den exakten APK-Hash gebunden und danach vom Gerät rehashed werden. Eine zusätzliche Operatornachricht ist dafür nicht erforderlich.

Weiterhin verboten:

- Datenlöschung, Factory Reset, Root oder Bootloader-Änderung;
- direkter Write auf `main`, Selbst-Merge oder Force-Push;
- Veröffentlichung privater Sensor-, UI-, Geräte- oder Hostdaten;
- zweiter physischer Sensor-Capture-Owner;
- Kalibrierungsadoption, Bodytwin-Validierungsclaim oder Claim-Promotion.

Nur für B1–B6 ist eine klare Live-Aufforderung an Operator Alexander erforderlich, weil er die physischen Bewegungen selbst ausführt und jederzeit stoppen darf.

## 5. Streng kausale Restsequenz

### C1 — Unterbrochenen Pixel-Lauf abschließen

Führe zunächst ausschließlich read-only für Pixel Cycle 3 aus:

- SQLite `integrity_check`;
- Segment↔SQLite↔Envelope-Keyvergleich;
- Raw-Lexeme-Replay;
- Standardparser-Replay mit gesonderter `-0.0`-Klassifikation;
- Logcat-Zeitfensterzuordnung;
- Erhalt der vorhandenen versiegelten Bytes.

Kein Ersatzlauf, bevor geklärt ist, ob Cycle 3 damit als drittes 60-Sekunden-Segment vollständig akzeptiert werden kann.

### C2 — Callback-Conservation instrumentieren

Implementiere die kleinste unterscheidende Intervention:

```text
callback_received
= accepted
 + outside_window
 + quarantined_beyond_cap
 + stopped_before_admission
 + explicit_other_rejections
```

Anforderungen:

- explizite Zähler für jede Disposition;
- Summeninvariante in Write-Metrics und Tests;
- positive/negative Tests für deadline, late-within-cap, beyond-cap und post-stop;
- keine semantische Erweiterung des Capture-Fensters nur zur Erzeugung einer Null-Differenz.

### C3 — Negative-Zero-Vertrag

Lege source- und testgebunden fest:

- ob `-0.0` bitgenau erhalten wird oder kontrolliert zu `+0.0` kanonisiert wird;
- dass Segment, SQLite, Envelope und Android-Reimport dieselbe Regel verwenden;
- dass keine andere Nicht-Endlichkeit zugelassen wird;
- Raw-Lexeme- und Standardparser-Gegenproben.

### C4 — G5 auf Pixel vervollständigen

Nach C1–C3:

1. ein 10-Minuten-Kontinuitätssegment;
2. Stop mit absichtlich erzeugtem Queue-Rückstand im Testmodus;
3. Owner Stop/Start mit neuer Generation;
4. autorisierter App-Prozessabbruch an einer dokumentierten Run-Card-Stelle;
5. Android-End-to-End-Reimport/Replay aller gültigen Pixel-Segmente.

### C5 — G5 auf Oppo vervollständigen

Der bestehende vollständige Oppo-60-Sekunden-Lauf bleibt gültig. Ergänze:

1. zwei weitere 60-Sekunden-Segmente;
2. ein 10-Minuten-Kontinuitätssegment;
3. Queue-Rückstand;
4. Generation Stop/Start;
5. autorisierten Prozessabbruch;
6. Android-End-to-End-Reimport/Replay.

### C6 — G6 T01–T06

Erst nach vollständigem G5-PASS auf beiden Geräten. Führe T01–T06 gemäß ursprünglichem R19-Auftrag aus, inklusive Activity-/Compose-Restart, Doppelstart, Stop während Waiting und externem Owner.

### C7 — Physische B1–B6

Erst nach G5 und G6. Gib dem Operator pro Block eine kurze, eindeutige Live-Anweisung. Pixel und Oppo werden nicht zeitlich fusioniert, bevor ein Host-Wall↔Device-Elapsed-Mapping samt Unsicherheit vorliegt.

### C8 — Kalibrierungsforschung ohne Adoption

Führe die bereits beauftragte Primärquellenrecherche und die Soft-/Hard-Kalibrierungsanalyse mit den realen Daten fort. Jede Hypothese erhält Quelle, Vorhersage, Gegenhypothese, Geräteexperiment und Unsicherheitsgrenze. `CALIBRATION_ADOPT=FALSE` bleibt bestehen.

## 6. GitHub-Arbeitsvertrag

```text
IMPLEMENTATION_BRANCH = expert/r19-mistral-g5-g8-continuation-20261221
DRAFT_PR = REQUIRED
DIRECT_MAIN_WRITE = NO
SELF_MERGE = NO
RAW_PRIVATE_EVIDENCE_ON_GITHUB = PROHIBITED
```

Mistral erstellt auf dem Implementierungsbranch:

- die sanitisierten Source-Patches;
- den reproduzierbaren Patch-Chain-/Source-ID-Builder;
- Fixture-Manifeste ohne private Bytes;
- Test-, Mutanten- und Akzeptanzmatrizen;
- sanitiserte aggregierte Segmentmetriken;
- append-only Forschungsledger;
- private Evidence Pointer ausschließlich als Hash/Bytes/Scope, niemals als Rohdaten.

Der Draft-PR bleibt bis zur AXIOM-Adjudikation offen und ungemergt.

## 7. Vollständiger Return

Der finale R19-Return folgt weiterhin dem ursprünglichen 00–20-Schema. Zusätzlich verpflichtend:

```text
21_CALLBACK_CONSERVATION.json
22_NEGATIVE_ZERO_CONTRACT.json
23_PRIVATE_EVIDENCE_RECEIPT.json
24_GITHUB_DRAFT_PR_RECEIPT.json
```

Jede Gate-Zeile ist `PASS`, `FAIL`, `PARTIAL` oder `NOT_RUN`; fehlende Evidenz darf nicht als PASS interpretiert werden.

## 8. Terminalziel

```text
TARGET = FULL_G5_DUAL_DEVICE
       + G6_T01_T06
       + ANDROID_END_TO_END_REPLAY
       + PHYSICAL_B1_B6
       + CALIBRATION_RESEARCH_NO_ADOPTION
       + SANITIZED_GITHUB_DRAFT_PR

NEXT = AXIOM_INDEPENDENT_R19_FINAL_ADJUDICATION
```

Keine neue Runde, kein Reset und keine erneute Grundsatzvalidierung. Setze kausal am vorhandenen `stopfix2`-Stand fort.
