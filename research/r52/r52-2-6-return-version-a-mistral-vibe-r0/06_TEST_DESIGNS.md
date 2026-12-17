# 06 · FALSIFIKATIONSDESIGNS — Version A · MISTRAL/VIBE · R52_2_6

Status: **DESIGNED, NOT_RUN** (keine Runtime/Quelle im Agentenscope). Jedes Design ist so
spezifiziert, dass es nach Quellzugriff ohne Deutungsspielraum ausführbar ist. Orakel sind
exakt; Eingaben deterministisch. Zielplattform: JVM-Unit (ausführbar ohne Gerät) plus
markierte, später physische Varianten.

Gemeinsame Konventionen: Jeder Lauf protokolliert (Befehl, Hash der Eingaben, Git-Revision,
Umwelt, Zeitstempelklassen). Erfolg nur als „original-FAIL → patched-PASS“-Paar plus
Ein-Defekt-Mutantenkontrolle (Mutante muss FAIL erzeugen).

## A — TIME & SESSION

- **T-A1 Watchdog ohne Sensorverkehr.** Eingabe: Session mit Pflichtstream, der nie liefert;
  Deadline D. Orakel: genau eine WATCHDOG_FIRED-Disposition bei D (±1 Scheduler-Tick, als
  Konstante deklariert), Terminalzustand TIMEOUT, leere Session sauber versiegelt
  (SEAL_EMPTY_ALLOWED) ohne Erfolgsbeleg über Daten.
- **T-A2 Stop-Rennen.** K Ensemble von 10^5 interleavings: Sensorcallback C1 (T0 < T_stop)
  vs. STOP; Event trägt AufnahmeTicket. Orakel: Events mit Ticket ≤ StopTicket im Cutoff,
  alle anderen REJECTED_AFTER_STOP; kein Event in beiden Mengen; Cutoff-Menge stabil über
  alle Interleavings (LinearisierbarkeitsOrakel).
- **T-A3 Doppel-/Nest-Flush.** Zwei Flush-Requests gleicher Generation; zweiter →
  REJECTED_DUPLICATE_FLUSH; per-Sensor-Completions der ersten Anforderung vollständig.
- **T-A4 Suspend-Brücke.** Simuliertes Deep-Sleep-Intervall S zwischen zwei Events; Deadline
  in Wanduhr, Cutoff in Elapsed. Orakel: Test schlägt am Original fehl, wenn dessen Ordnung
  um S kippt; Patch-Pass erfordert Einzeitdomänenvertrag.
- **T-A5 Leere Session.** START ohne irgendein Event, STOP. Orakel: Terminal EMPTY_SESSION,
  keine ErfolgReceipts, keine Datenzeilen, Ledger leer, SEAL-Grundcode gesetzt.
- **T-A6 Cutoff-Bekanntgabe.** Event e mit Ankunft nach Admission-Schluss, T0 vor Cutoff.
  Orakel: e ist REJECTED_AFTER_ADMISSION_CLOSE (nicht „late“ im Reorder-Sinn).
- **T-A7 Seal-Prädikat.** Injektion je genau einer Verletzung (kein STOP / Drain ohne Nachweis /
  pending=1 / unresolved=1). Orakel: SEAL_REFUSED mit korrektem Grundcode, 4/4 Kombinationen.
- **T-A8 Generation-Fencing am Seal.** Seal-Versuch der alten Generation nach Neustart.
  Orakel: REJECTED_STALE_GENERATION; alte Ledger unverändert (Hashvergleich).

## B — IDENTITY / IMU / NXF1

- **T-B1 Byte-identischer Retry.** Identisches I, byteweise identische Payload (FIFO-Wiederholung
  im Geräte-Buffer). Orakel: genau ein Ledger-Eintrag; Retry-Audit ≥ 1 mit gleicher
  Payload-Identität; Resultat PENDING_MERGED, kein zweiter Commit.
- **T-B2 Geänderte Bytes, gleiches I.** Bit 37 der Payload invertiert. Orakel:
  IDENTITY_CONFLICT_Disposition; niemals LATE; Audit-Eintrag mit beiden Digests.
- **T-B3 seq-Narrowing.** seq = 2^31 (Long) am Input. Orakel: OVERFLOW_FLAGGED vor Scope-Prüfung
  der Admission; kein Wrap auf negativ; keine Ledgerzeile.
- **T-B4 Flag-Syntax.** NXF1-Datensätze mit Flag 0, 1, 2, 255. Orakel (strenge Neuaufnahme):
  Flag 2..255 → REJECT_SYNTAX; Flag 0 → Syntax gültig, Disposition SYNTHETIC_NO_PHYSICAL_PROOF;
  Flag 1 → gültig; historische Bytes unangetastet (Hashvergleich).
- **T-B5 Legacy-50-Byte-Rahmen.** Exakt 50 Byte Signed-BE; 49/51 Byte → REJECT_LENGTH;
  Felddekodierung deterministisch dokumentiert.
- **T-B6 Nonfinite/Zeitordnung.** T0 = NaN-Proxy (0x7FF…-Muster), T0-RückwärtsSprung innerhalb
  Scope. Orakel: REJECT_NONFINITE bzw. REJECT_CLOCK_ORDER, je Einzelfall disponiert.
- **T-B7 Scope-Maskerade.** Gültiges Event mit session = fremd, sonst identisch. Orakel:
  REJECTED_SCOPE (nie „late“), kein Eintrag im first-unique-Ledger.

## C — REORDER / FUSION

- **T-C1 Kanonisches Fenster.** Ankunft [100, 300, 50], W = 100. Orakel: Freigaben exakt
  {100} nach E1 (H=100), {} nach E2 (H=300, 300−100=200>100 aber 50 noch nicht gesehen →
  50 bleibt pending), {50,300} endgültig in Ankunftsbzw. T0-Ordnung laut Vertrag; Dispositionen
  identisch für Chunk-Zerlegungen {all}, {1|2}, {1|1|1}.
- **T-C2 Gleichstände W = 0.** Zwei Events mit identischem T0. Orakel: beide bei H−0
  freigegeben, Reihenfolge = Ankunftsordnung; kein Verlust, keine Duplikate.
- **T-C3 Wiederholte identische I.** Gleiches I zweimal im Fenster. Orakel: Admission
  einmalig (ONE_TIME_ADMISSION), zweites → DUPLICATE_DISPOSITION (Verbindung zu T-B1).
- **T-C4 Partition-Äquivalenz (Satz 6.1).** Zufällige Zerlegungen einer 10^4-Ereignisfolge
  (seedfest), W ∈ {0, 7, 10^6}. Orakel: Ausgabe- und Dispositionsgleichheit über alle
  Zerlegungen; zusätzlich Nachweis, dass PermutationsOrakel bei W>0 **nicht** gilt
  (erwartetes Fehlschlagen als positiv definierter Befund).
- **T-C5 Overflow-Kontamination.** Heap-Grenze k künstlich klein; Overflow bei Event j.
  Orakel: CAPTURE_INVALIDATED_OVERFLOW; emitted-Zähler ≠ committed-Zähler; exakte
  unresolved-ID-Liste erhalten; Reconciliation möglich.
- **T-C6 Historische Wmin/W−1.** W = Wmin und W = Wmin−1 (historische Werte laut Auftragstext).
  Orakel: W−1 → KonfigurationsREJECT; Verhalten identisch zu historischer Referenzdisposition
  (sobald Referenzbytes zugänglich; sonst SOURCE_GAP-Vermerk im Laufprotokoll).

## D — STORE / EXPORT / RECOVERY

- **T-D1 UNKNOWN_OUTCOME.** Commit-Timeout nach möglichem COMMIT (Fault-Injection am ACK).
  Orakel: Status UNKNOWN_OUTCOME; vor Retry DB-Reconciliation; zweiter Commit desselben I
  erzeugt keine zweite Zeile (idempotent) und keinen Ledger-Verlust.
- **T-D2 Post-Terminal-INSERT via Reopen.** DB schließen, Terminal persistieren, neu öffnen,
  direktes INSERT. Orakel: DB-Ebenen-Ablehnung (Trigger/CHECK), App-Status unverändert,
  Ledger-Hash unverändert.
- **T-D3 Multi-Statement-Rollback.** Anweisungsfolge mit Trigger-ABORT an Position 3 von 5.
  Orakel: keine der Anweisungen 1–5 persistiert (SAVEPOINT/ROLLBACK), Receipt = FAILURE_ATOMIC.
- **T-D4 ENOSPC während Export.** Speichererschöpfung nach p % der GZIP-Erzeugung. Orakel:
  kein Teilexport mit Erfolgsmarke; Artefakt trägt UNRECONCILED oder wird verworfen;
  Wiederholung deterministisch.
- **T-D5 Beweisklassen-Trennung.** (a) kill -9 nach COMMIT, (b) replizierter
  Stromausfall-Pfad (nur wenn Hardwarezugang; sonst NOT_RUN). Orakel: (a) Persistenz bleibt
  korrekt; (b) getrennt dokumentiert, niemals mit (a) verschmolzen.
- **T-D6 Receipt-Vollständigkeit.** Commit von n IDs. Orakel: Receipt listet exakt n (ID, Digest)-Paare;
  Abgleich gegen DB-Leserücklauf byteidentisch; Cache-Lesung als negative Kontrolle ausgeschlossen.
- **T-D7 Executor-Sättigung.** Queue-Grenze k < Angebotsrate. Orakel: explizite REJECT_QUEUE_FULL-
  Dispositionen; kein blockierender Admission-Thread; `awaitTermination`-True bei gestorbenen
  Tasks wird als Fehler klassifiziert (Test schlägt bei falscher Semantik fehl).
- **T-D8 Geschlossener Executor.** Task-Einreichung nach shutdown(). Orakel:
  REJECTED_EXECUTOR_CLOSED dispositioniert; keine verschluckte RejectedExecutionException.

## E — CALIBRATION

- **T-E1 Golden-Fixture.** Festgelegte Referenzmatrix (im Quellpaket nachzuliefern). Orakel:
  berechnete theta12 exakt gleich historisch dokumentierten Ergebnissen (Bitmuster oder
  deklarierte Toleranz, keine neue Toleranz erfunden).
- **T-E2 Noisy-Fixture.** Deterministisches Rauschen (seedfest). Orakel: finite Outputs,
  PSD-12×12-Kovarianz (Eigenwerte ≥ −ε·||·||, ε deklariert), Korrelationen der Referenz
  ausgewiesen.
- **T-E3 Transponierungs-Mutante.** theta12 als theta21 interpretiert. Orakel: Mutante muss
  FAIL erzeugen (True-Mutation); wenn sie besteht, ist das Orakel zu schwach — Nachbesserung.
- **T-E4 Extreme.** Eingaben bis 1e308 (finite). Orakel: endliche Zwischen- und Ausgabewerte
  durch vorangehende Normierung; Konditionszahl aus σmax/σmin der skalierten Matrix.
- **T-E5 Degenerate Geometrie.** Referenz läßt M in Richtung d unidentifizierbar; σ ≤ 0;
  negative Varianz. Orakel: jeweils REJECT_IDENTIFIABILITY / REJECT_SIGMA / REJECT_COVARIANCE.
- **T-E6 Holdout-Trennung.** Kalibrations- und Holdout-Split disjunkt (seedfest). Orakel:
  Qualifikationsmetriken nur auf Holdout; Mischung = FAIL.

## F — BUILD / F0 / ADMISSION

- **T-F1 Zwei-Isolierte-Builds.** Zwei saubere Umgebungen, fixierte Toolchain/Locks. Orakel:
  `apksigner verify --print-certs` identisch; unsignierte Artefakte byteidentisch (nach
  Reproduktionsfixierung); Signaturblobs vergleichbar. Ohne Fixierung: Gate als
  NOT_COMPARABLE dokumentieren, niemals PASS erfinden.
- **T-F2 Manifest-Admission.** Exportierte Komponenten × Caller-Prüfungen; INTERNET-Rechte
  vs. funktionaler Offlinebetrieb; cleartext, backup, Permissions, IdentifierPolitik;
  `Build.getSerial`-Verbot. Orakel: Checkliste maschinenlesbar, jede Zeile PASS/FAIL/GAP.
- **T-F3 Register-Variantenspalt.** Zwei Reservationen gleicher Version, debug und release.
  Orakel: Register führt Variantenfeld; kein Feldüberlapp; append-only nachweisbar (Historie).

## G — INTEGRIERTE SYSTEME

- **T-G1 C-Overflow × D-UNKNOWN × A-Seal.** Overflow im Reorder während UNKNOWN_OUTCOME im
  Commit, Seal-Versuch im Anschluss. Orakel: SEAL_REFUSED (pending/unresolved > 0), Reconciliation-
  Pflicht sichtbar, keine Erfolgskette über den Fehler.
- **T-G2 B-Conflict × C-Watermark.** IDENTITY_CONFLICT-Event im Fenster. Orakel: Konflikt wird
  nicht als late freigegeben; Dispositionen konsistent zwischen B- und C-Ledger.
- **T-G3 D-ENOSPC × Recovery-Neustart.** Exportabbruch, Prozessneustart, Readback. Orakel:
  autoritativer Zustand aus DB rekonstruiert; Export als UNRECONCILED markiert; kein
  Datenverlust, keine PhantomReceipts.

## Mutantenkontrolle (alle Bereiche)

Je Bereich mindestens eine Ein-Defekt-Mutante (z. B. A: Stop-Ticket-Vergleich „<“ statt „≤“;
B: Conflict → LATE; C: W-Offset inkrementiert; D: Receipt zählt statt listet; E: Transponierung;
F: Register overwrite statt append). Jede Mutante muss mindestens ein Design FAILen; sonst
Design schärfen.
