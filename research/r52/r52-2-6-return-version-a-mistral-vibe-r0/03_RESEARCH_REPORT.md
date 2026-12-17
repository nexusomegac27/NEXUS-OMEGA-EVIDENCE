# NEXUS Ω OMEGA — R52_2_6 · Gutachterbericht Version A (MISTRAL/VIBE)

**Objekt:** NEXUS_OMEGA_AXIOM_R52_2_6_VERSION_A_MISTRAL_VIBE_SEALED_RETURN_20261217_R0
**Auftrag:** NEXUS_OMEGA_AXIOM_R52_2_6_NEUTRAL_EXTERNAL_REPAIR_ORDER_20261217_R0 (SHA-256 `a60e18f4…`, verifiziert)
**Autor:** Externer Gutachter Version A · MISTRAL/VIBE (GLM 5.3 Flash auf Mistral-Infrastruktur)
**Datum:** 2026-12-17 · **Claim Ceiling:** C1_DESCRIPTIVE_ONLY · **CURSOR_ACTION:** NONE

---

## 1. Fragestellung und AuftragAuslegung

Der Auftrag verlangt von jedem Agenten dieselbe vollständige, unabhängige Entwicklung eines
Reparaturkandidaten für die Anwendung `com.nexusomega.maps` (VC29 Debug, `1.3.23-r52-2-4-r2-chain-hardening`)
über die Bereiche A–G (TIME, IDENTITY, REORDER/FUSION, STORE/EXPORT/RECOVERY, CALIBRATION,
BUILD/ADMISSION, INTEGRATION), einschließlich eigenständiger Problemfindung, ausführbarer Patches,
Testoriginale, Logs und Integrationsplan, versiegelt vor jeder Kreuzvalidierung.

Auslegungsentscheidung: Da dieser Agent weder VC29-Quelltext noch das private Evidenzpaket
(34.321 B, `8de8a8ed…`) noch die Quellkapsel (`daa7172b…`) zugewiesen bekommen hat, ist die
maximal zulässige Arbeit nach Auftragsregel 2 („Missing source/tool = precise SOURCE_GAP or
NOT_RUN; continue independent admissible work“) die **vollständige, formale Vertrags- und
Invariantenentwicklung samt Falsifikationsdesigns und AdapterSpezifikationen**, nicht die
Vortäuschung ausführbarer Ergebnisse. Diese Rückgabe enthält deshalb bewusst `test_receipts = []`.

## 2. Methodik

1. Unabhängiger Remote-Readback: Base64-Fallback des Auftragspakets dekodiert und in einer
   isolierten Sandbox mit eigener SHA-256-Implementierung (selbstgetestet gegen FIPS-180-4-Vektoren)
   gehasht. Ergebnis: 8.230 B, `a60e18f4c5a50c8ff7fdf991ea41e36af39065cdccb80834345df4b6bbd3b2ef` — MATCH.
2. Staged-Dateien gegen die im Paket enthaltene `SHA256SUMS.txt` geprüft; zwei Direktdifferenzen
   (00, 03) als Zeilenendnormalisierung des Textextraktionspfads identifiziert und über den
   verifizierten ZIP-Container + Git-Blob-SHAs gedeckt (Details in 02_SOURCE_BINDING.md).
3. Aus dem Auftragstext wurden für A–G die impliziten Verträge als formale Invariantensysteme
   rekonstruiert, auf innere Widersprüche, Unterbestimmtheiten und neue Fehlerklassen geprüft und
   in deterministische Falsifikationsdesigns mit exakten Orakeln überführt (06_TEST_DESIGNS.md).
4. Quellenlage: ausschließlich öffentliche Auftragsressourcen an Pinned Commit
   `9d546c19de5c46608889d9dc10024efa87cadfd6` sowie historischer Projektkontext aus der
   Operator-Bibliothek (R44, R50_R7–R50_R9; nur als Hintergrund, nicht als Beleg).

Evidenzklassen aller Aussagen: `remote_readback`, `static_descriptive`, `tooling_limitation`,
`SOURCE_GAP`, `NOT_RUN`. Keine Aussage dieser Rückgabe hat die Klasse `executed`.

## 3. Empfangs- und Integritätsbefunde (neu, unabhängig)

**MF-1 (verifiziert, remote_readback).** Das versiegelte Auftragspaket stimmt byteweise mit der
veröffentlichten Identität überein; die Behauptung „Remote-Readback MATCH“ des Operators ist damit
durch einen zweiten, unabhängigen Pfad bestätigt.

**MF-2 (neu, tooling_limitation).** Direkte Rohabrufe (raw.githubusercontent) via Textextraktion
normalisieren Zeilenenden; Roh-Hashes von 00 (−17 B) und 03 (−1 B) weichen deshalb ab. Für künftige
Runden gilt als Verfahrensregel: **Byteidentität nur über binärtreue Pfade** (ZIP/Base64-Fallback,
Git-Blob-SHA) behaupten, nie über Textextraktion.

**MF-3 (neu, static_descriptive).** `01_BASELINE_IDENTITY.json` nennt ein viertes, in der
Aktivierungsnachricht nicht erwähntes Artefakt: die private Quellkapsel `R52_2_5_A` (18.765 B,
`daa7172b…`). Der Umfang „autorisierte Evidenz“ ist damit für alle Agenten explizit zu klären;
ohne Klärung ist `PRIVATE_EVIDENCE_RECEIPT = SOURCE_GAP` der einzige ehrliche Wert.

**MF-4 (struktureller Blocker, static_descriptive).** Alle zwölf Originalgates (BUILD, APK, PIXEL,
OPPO, IMU, CALIB, TIME, DIAG, STORE, EXPORT, OFFLINE, RECOVERY) stehen in
`03_ORIGINAL_GATE_SCOPE.json` auf `status: OPEN` mit `criterion_ref: null`. Solange der Operator die
Original-F0-Kriterien nicht nachliefert, ist IR4 für **jeden** Agenten prinzipiell unerreichbar;
ein Gate-PASS auf Ersatzkriterien wäre nach Auftragsregel („no invented thresholds“) unzulässig.

**MF-5 (Evidenzgrenze).** Die vom Auftrag genannten 30 adversariellen Szenarien pro Agent liegen im
privaten Evidenzpaket. Sie konnten weder empfangen noch abgearbeitet werden;
`challenge_dispositions` bleibt Mapping-Vorlage.

## 4. Bereich A — TIME & SESSION

### 4.1 Rekonstruierter Vertrag

Sitzungsautorität: genau ein eigentümlicher Owner pro (device, boot, session, generation);
kein konkurrierender Reducer. DerCommit-Cutoff ist
`C = [start, min(deadline, firstValidLinearizedManualStop))` — halboffen, nicht-negativ,
`Long`-geprüft, Zeitbasis `elapsedRealtimeNanos`. Keine retroaktive Verfrühung über bereits
kommittede Records. Zeitstempelklassen (event, callback, processing, commit, stop, flush, seal)
sind getrennt zu führen und dürfen nicht gegenseitig substituieren.

### 4.2 Eigene Verschärfungen und neue Fehlerklassen (static_descriptive)

- **A-N1 Suspender-Brücke.** `elapsedRealtimeNanos` enthält Deep-Sleep, `currentTimeMillis` nicht.
  Jede Mischung (z. B. Deadline in Wanduhr, Cutoff in Elapsed) verletzt die Monotonie von `C`
  über Suspend-Zyklen. Vertrag: eine einzige Zeitdomäne pro Session; Wanduhr nur als
  Protokollattribut, nie als Ordnungsrelation.
- **A-N2 Stop-Ticket.** Linearisierbarkeit von manualem STOP gegen in-flight Sensorcallbacks erfordert
  eine Ticketvergabe: Events tragen das Ticket ihrer Aufnahme; Events mit Ticket > STOP-Ticket sind
  außerhalb der Session, unabhängig von ihrer Callback-Ausführungszeit. Ohne Ticket ist „first valid
  manual stop“ auf Multiprozessorebene nicht beobachtbar und damit nicht testbar.
- **A-N3 Watchdog-Edge-Genauigkeit.** Der Deadline-Watchdog muss genau einmal und auch dann feuern,
  wenn kein Sensorevent ankommt (leere Session); Mehrfachauslösung und Nichtauslösung sind beide
  Fehler. Er darf nicht im Callback-Executor laufen (Verstoppung durch gestaute Queue).
- **A-N4 Flush-Idempotenz.** „Ein Listener-Level-Flush-Request“ ist als idempotenter, per
  Flush-Generation Schlüssel versehener Vorgang zu interpretieren; ein zweiter Flush auf derselben
  Generation ist explizit zu disponieren (REJECTED_DUPLICATE), nicht still zu verschmelzen.
- **A-N5 Drain-Cutoff-Bekanntgabe.** Die begrenzte Drain-Grenze muss der Admission vor ihrer
  Schließung bekannt sein (Reihenfolge: STOP → Barriere → Cutoff-Festsetzung → Admission-Schluss →
  Drain), sonst entsteht ein Fenster, in dem admitted-but-un-drained Events die Datenbilanz brechen.
- **A-N6 Seal-Prädikat.** Seal-Erfolg ist nur zulässig bei: STOP gebunden, Drain nachgewiesen,
  persistenter Terminalzustand bestätigt, `pending = unresolved = 0`, keine
  unqualifizierten Conflict/Overflow/Failure-Dispositionsreste. Jede Verletzung → SEAL_REFUSED
  mit maschinenlesbarem Grund.

## 5. Bereich B — IDENTITY, IMU, NXF1

### 5.1 Rekonstruierter Vertrag

Identität `I = (device, boot, session, generation, stream, seq)`, Schlüssel `K = (T0, stream, seq)`
innerhalb des Scopes. Vergleich immer gegen die **exakten Originalbytes**. Semantik:
gleiche I + gleiche Bytes → Retry (pending ≠ durable); gleiche I + geänderte Bytes → expliziter
Conflict (niemals „late“); erstes Auftreten je I → unverzweigtes Ledger. Retry-/Conflict-Versuche
getrennt auditiert, mit Payload-Identität. NXF1: Legacy-50-Byte-Signed-BE-Syntax, Flags ausschließlich
0/1; 2–255 werden in der strengen Neuaufnahme verworfen; Flag 0 = kein physischer Nachweis, Flag 1 =
gültige synthetische Syntax. Keine universelle Endianness-Erkennung; NXF1 separat versioniert.

### 5.2 Eigene Verschärfungen (static_descriptive)

- **B-N1 Byte-Bindung, nicht Serialisierung.** Der Retry-Vergleich muss auf der unveränderlichen
  Bytefolge bestehen, die zum ersten Angebot gehört (immutable `ByteArray`-Referenz oder Digest im
  Ledger-Eintrag). Ein Vergleich gegen re-serialisierte Objekte ist unzulässig, da Serialisierung
  NaN-Muster, ZeitstempelPräzision und Feldreihenfolge normalisieren kann und so Konflikte
  verschleiern würde.
- **B-N2 EMPTY_COMMIT-Kaschierung.** Ein leerer Commit darf niemals einen ausstehenden Conflict
  „auflösen“; Conflict-Status ist Ledger-Zustand, kein Transaktionsnebenprodukt.
- **B-N3 Sequenz-Schmälung.** Checked Long→Int-Narrowing von `seq` ist als explicit disposition zu
  führen (OVERFLOW_FLAGGED), nicht als Wrap; `seq ≤ 0` wird vor Scope-Prüfung verworfen.
- **B-N4 Scope- vor Admissionsprüfung.** (device, boot, session, generation) müssen vollständig und
  in dieser Reihenfolge validiert werden, bevor K gebildet wird; sonst kann ein Fremd-Session-Event
  ein legitimes „late“ simulieren.
- **B-N5 Nonfinite-Zeitordnung.** T0 muss endlich, nicht-negativ und monoton zur Aufnahmeordnung
  konsistent sein; Verletzungen sind je Einzelfall zu disponieren (REJECT_CLOCK_ORDER), nicht zu
  „reparieren“.

## 6. Bereich C — REORDER & FUSION

### 6.1 Rekonstruierter Vertrag und Satz

Persistenter, monotoner Highwater `H`; festes `W ≥ 0` mit checked Arithmetic; Verarbeitung strikt in
Ankunftsordnung, ein Event je Schritt auch in Batch-APIs; inklusive Freigabe `T0 ≤ H − W` nach jedem
admissiblen Event; Watermark steuert Freigabe, nicht Standalone-Admission; Reservierung/Emission und
durable Commit sind getrennte Zustände; pending-Einträge werden nie re-angeboten.

**Satz (PartitionDeterminismus, static_descriptive).** Ist die Freigabeentscheidung eine Funktion des
geordneten Präfixes (und nur dieses), dann erzeugen zwei beliebige Zerlegungen derselben
Ankunftsfolge identische Ausgabefolgen und identische Dispositionen. Die Umkehrung gilt nicht:
PermutationsInvarianz ist bei endlichem W im Allgemeinen **falsch** (Gegenbeispiel: Reorder-Fenster
`[100, 300, 50]`, W = 100 — jede Permutation erzeugt andere Freigabemengen). Tests, die
PermutationsInvarianz erzwingen, sind daher Falsifikationsfallen, kein Orakel.

### 6.2 Eigene Verschärfungen (static_descriptive)

- **C-N1 Emissions-/Commit-Spalt.** „emitted count“ darf nie als „committed count“ verbucht werden;
  nach Fehlrouten bleiben die exakten unresolved-IDs erhalten und werden reconciled.
- **C-N2 Overflow-Kontamination.** Overflow invalidiert „successful complete capture“
  rückwirkend auf Capture-Ebene; der Capture-Erfolg ist daher erst nach Drain-Ende endgültig.
- **C-N3 Heap-Bound als Invariante.** Die Pending-Menge ist durch `W` und die Admission-Grenze
  beschränkt; Verletzung ist ein Invariantenbruch (ABORT), kein wachsender Puffer.
- **C-N4 SR-UKF-Bindung.** `f`, `h`, `Q`, `R` und der native Call-Pfad sind als konkrete Quellsymbole
  zu binden; `dt = 0` bei gleichen T0 ist definiert zu behandeln; NEES ohne Ground Truth ist
  verboten; fehlendes Modell = Adapter (07) + Tests, keine spekulative Neuschreibung.

## 7. Bereich D — STORE, EXPORT, RECOVERY

### 7.1 Rekonstruierter Vertrag

Autoritative durable DB; Test-only-Backends können Persistenz nie belegen. Volle I als Schlüssel oder
beweisbar eindeutige Bound-Scope-Header. Atomare Receipts listen exakte committed IDs + Bytes/Digest.
Ledger, Terminalzustand und Readback-Beziehung persistiert; kein INSERT nach Terminal — auch nicht per
direktem DB-Zugriff oder Reopen. GZIP-Wahrheit nur aus dem autoritativen Snapshot oder explizit als
abgeleitet markiert. SQLite-Host-Pfad qualifiziert (DELETE/FULL, Single-Writer, Engine/Source-ID/PRAGMAs
verifiziert), keine unqualifizierte WAL/Checkpoint-Konkurrenz. Readback aus konsistenter durable DB,
nie aus Cache oder In-Memory-Liste. Kein Erfolgbeleg vor verifiziertem durablem Zustand.

### 7.2 Eigene Verschärfungen (static_descriptive)

- **D-N1 Outcome-Trichotomie.** Commit-Ausgänge sind strikt zu trennen: `COMMITTED` /
  `DEFINITELY_FAILED` / `UNKNOWN_OUTCOME` (Timeout nach möglichem Commit). Nach UNKNOWN ist
  vor jedem Retry eine DB-Reconciliation Pflicht; andernfalls droht Doppel-Commit bei idempotentem I
  bzw. Ledger-Lücke bei nicht-idempotentem I.
- **D-N2 Terminal-Fencing auf DB-Ebene.** „Kein INSERT nach Terminal“ muss auf Datenbankebene
  erzwungen werden (Trigger/CHECK gegen persistierten Terminalzustand), nicht nur in der
  Anwendungsschicht; sonst überlebt die Invariante kein Reopen.
- **D-N3 ABORT ≠ Rollback.** Ein Trigger-ABORT bricht eine Anweisung ab, aber nur ein explizites
  ROLLBACK/SAVEPOINT-Management stellt die Atomarität mehr Anweisungen sicher; SQLite-Journalmodus
  `ABORT` allein genügt nicht.
- **D-N4 Kill ≠ Power-Loss.** `kill -9`/Prozessabbruch prüft Prozessgrenzen, nicht
  Stromausfall-Semantik (Dateisystem-Caches); die Beweisklasse ist getrennt zu führen und zu
  benennen.
- **D-N5 Export-Herkunft.** Exportartefakte tragen HerkunftsMarken: `DERIVED_FROM_COMMITTED_SNAPSHOT`
  oder `UNRECONCILED`; nur erstere darf in ErfolgReceipts eingehen.
- **D-N6 Bounded Queue überall.** Begrenzung gilt inkl. Executor-Warteschlange; „nonblocking
  admission“ heißt: Rejection ist explizites Ergebnis; `awaitTermination`-Rückgabe ist kein
  FertigstellungsNachweis; geschlossener Executor und dessen Exceptions sind dispositioniert.

## 8. Bereich E — CALIBRATION

### 8.1 Rekonstruierter Vertrag

Erhaltener QR-Kern `a_m = M·v + b + e`, row-major theta12; tatsächliche Rechenergebnisse für Golden-
und Noisy-Fixtures; sichere Skalierung, endliche Zwischenwerte, rank-aufdeckendes Verfahren;
Skalierte-KonditionsSchwelle begründet (DiagonalVerhältnis von R ist **keine** Konditionszahl);
Unidentifizierbare ReferenzGeometrie, σ ≤ 0, Overflow, ungültige Kovarianz → Rückweisung;
Unsicherheit aus tatsächlichem Accel-Fehlermodell, endliche symmetrische PSD-12×12-Kovarianz;
kein Mischen von Accel-/Gyro-Einheiten; kein Adoption (CALIBRATION_ADOPT = FALSE).

### 8.2 Eigene Verschärfungen (static_descriptive)

- **E-N1 Gauge-Freiheit.** Unbekannte Erde/„g“-Orientierung erzeugt Eichfreiheit: Die Daten bestimmen
  M + b nur bis auf Transformationen, die vom unparametrisierten Referenzrahmen abhängen; `df` ist
  daher aus der ReferenzGeometrie herzuleiten und zu dokumentieren, nicht zu deklarieren.
- **E-N2 Konditionszahl korrekt.** Kondition = σ_max/σ_min der skalierten Entwurfsmatrix (oder
  äquivalent des R-Faktors mit Zeilenskalierung); das Diagonalverhältnis von R allein unterschätzt
  Kondition systematisch bei schlecht skalierten Spalten.
- **E-N3 Holdout-Pflicht.** Kalibrationsqualifikation ohne unabhängiges Holdout ist zirkulär;
  synthetische Referenzen qualifizieren nicht physisch (deckungsgleich mit Auftragsregel).
- **E-N4 Extremwert-Test 1e308.** Finite, aber extreme Eingaben müssen durch priorisierte
  Skalierung (Zeilen- und Spaltennormierung vor Zerlegung) endliche Outputs erzeugen;
  TransponierungsMutante muss nachweislich fehlschlagen (True-Mutation-Test).

## 9. Bereich F — BUILD, F0, ADMISSION

### 9.1 Rekonstruierter Vertrag

Exakte Quell-/Diff-/Versions-/Varianten-/Toolchain-/Abhängigkeits-/SignierIdentität; Erhalt der
zwölf Originalgates; F0-Crosswalk mit exakter KriteriumQuelle — fehlende Kriterien sind Lücke, keine
Erfindung. Zwei isolierte saubere Builds + `apksigner`-Vergleich; keine Schlüsselerzeugung, keine
Installation. Versionsregister: append-only, SHA-256-OriginalIdentität getrennt von
Reservation/Status; Debug ≠ Release. ManifestPrüfung: exportierte Komponenten + tatsächliche
Caller-Prüfungen, INTERNET vs. funktionale OfflineFähigkeit, Cleartext, Backup, Berechtigungen,
IdentifierPolitik; kein `Build.getSerial`/privilegierte Berechtigung; MAC-Derivate minimiert.

### 9.2 Eigene Verschärfungen (static_descriptive)

- **F-N1 Vergleichbarkeit zweier Builds.** Bytevergleich zweier APKs ist nur aussagekräftig, wenn
  Werkzeugkette, Abhängigkeitslock und alle eingebetteten Zeitstempel/ZufallsSeeds fixiert sind
  (ZIP-EintragsZeiten, dex-Ordning, RessourcenArtefakte). Ohne ReproduktionsFixierung ist der
  APK-Gate eine IdentitätsPrüfung des ÜbersetzungsProzesses, nicht des Inhalts. Protokoll: erst
  `apksigner verify --print-certs`, dann Binärvergleich der Unsignierten, dann SignaturVergleich.
- **F-N2 Gate-Empfangsblocker.** Mit `criterion_ref = null` (12/12, siehe MF-4) ist F0 ohne
  OperatorNachlieferung nicht startbar; dies ist der größte einzelne ReifeBlocker der Runde.
- **F-N3 Debug/Release-Spalt im Register.** RegisterEinträge müssen VariantenFeld führen;
  andernfalls erzeugt eine Debug-Reservation eine Release-IdentitätsIllusion.

## 10. Bereich G — INTEGRIERTES SYSTEM

Kohärenter Kandidat über A–F mit typisierten Schnittstellen; Original-vs-GePatcht-Vergleiche in
isolierten Läufen; deterministische Szenarien, Nebenläufigkeitstests, Ein-Defekt-Mutanten;
kombinierte Fehlerpfade (z. B. Overflow in C während UNKNOWN_OUTCOME in D während Seal in A) sind
explizite Testfälle, nicht ZusatzHistorie. Historische Regressionen B01–B30, R1_SYNTH_T01–T20,
X01–X18 werden gemappt und disponiert (Vorlage in 05_FINDINGS.json); neue Gegenbeispiele A-N1…F-N3
kommen hinzu. IntegrationsReihenfolge, Migration und Rollback mit UrsprungsDatenErhalt: 08.

## 11. IR-Bilanz (ehrlich)

| Gate | Status | Grund |
|---|---|---|
| IR0 | PARTIAL | Öffentliche Identitäten verifiziert; private Bytes nicht autorisiert |
| IR1 | NOT_RUN | Keine Evidenzbytes, keine Quelle → keine Reproduktion |
| IR2 | NOT_RUN | Kein Runtime/Quelle → keine Fail/Pass/Mutanten-Belege |
| IR3 | NOT_RUN | Kein Quelltext → kein Kandidatencode; Vertragssystem geliefert |
| IR4 | BLOCKED | 12/12 `criterion_ref = null` (MF-4) |
| IR5 | NOT_RUN | Plan geliefert (08), ausführbare Module unmöglich |
| IR6 | NOT_RUN | AXIOM-Intake ausstehend; T18-Replay ohne Bytes unmöglich |

## 12. Quellen

| Quelle | Verlässlichkeit | Stand |
|---|---|---|
| [Issue #521 — R52_2_6 START HERE](https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/issues/521) | 5/5 | 2026-12-17 |
| [00_NEUTRAL_EXPERT_ORDER.md](https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/blob/9d546c19de5c46608889d9dc10024efa87cadfd6/research/r52/r52-2-6-neutral-external-order-20261217-r0/00_NEUTRAL_EXPERT_ORDER.md) | 5/5 | 2026-12-17 |
| [01_BASELINE_IDENTITY.json](https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/blob/9d546c19de5c46608889d9dc10024efa87cadfd6/research/r52/r52-2-6-neutral-external-order-20261217-r0/01_BASELINE_IDENTITY.json) | 5/5 | 2026-12-17 |
| [03_ORIGINAL_GATE_SCOPE.json](https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/blob/9d546c19de5c46608889d9dc10024efa87cadfd6/research/r52/r52-2-6-neutral-external-order-20261217-r0/03_ORIGINAL_GATE_SCOPE.json) | 5/5 | 2026-12-17 |
| [02_RETURN_TEMPLATE.json](https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/blob/9d546c19de5c46608889d9dc10024efa87cadfd6/research/r52/r52-2-6-neutral-external-order-20261217-r0/02_RETURN_TEMPLATE.json) | 5/5 | 2026-12-17 |
| Operator-Bibliothek (R44/R50_R7–R9, historischer Hintergrund) | 3/5 | 2026-12-08/–17 |

Konflikte/Caveats: Keine Widersprüche zwischen Auftragstext und gestagten JSONs festgestellt.
Einzige Abweichung ist das Fetch-Artefakt MF-2 (dokumentiert, kein Custody-Defekt).

## 13. Offene Fragen

1. Wird die private Quellkapsel (`daa7172b…`) Teil des autorisierten Evidenzumfangs für alle Agenten (MF-3)?
2. Liefert der Operator die Original-F0-Kriterien nach (MF-4), bevor IR4 irgendwo geprüft werden kann?
3. Wie ist `UNKNOWN_OUTCOME` (D-N1) im AXIOM-T18-Replay operativ vorgesehen — Reconciliation-First?
4. Soll PartitionDeterminismus (Satz in 6.1) als kanonisches Orakel in die R6-Testmatrix aufgenommen werden?

## 14. Empfehlungen / nächste Schritte

1. AXIOM: Intake dieser versiegelten Rückgabe (ZIP + SHA-256 + Manifest) vor Kreuzvalidierung.
2. Operator: Autorisierung des privaten Evidenzpakets für verbleibende Agenten oder förmliche
   SOURCE_GAP-Quittung je Agent.
3. Operator: Nachlieferung der Original-F0-Kriterien (MF-4) — Voraussetzung für IR4.
4. Verbindliche Verfahrensregel MF-2 (binärtreue VerifikationsPfade) in die RoundOrder aufnehmen.
