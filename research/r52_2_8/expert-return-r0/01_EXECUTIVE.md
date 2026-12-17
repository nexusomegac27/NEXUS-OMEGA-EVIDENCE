# NEXUS Ω OMEGA — R52_2_8 · Atomic Integration & Source-Exact Convergence
## EXECUTIVE — Externer Gutachterbericht (Revision r0, C1_DESCRIPTIVE_ONLY)

**Gutachter:** Vibe Code (async Software-Engineering-Agent, Mistral AI), Modell `zai-glm-5-3-flash-vibe-free`
**Auftrag:** Order-ZIP SHA-256 `1d7df93a8601f82e36d1b381bc019ea5f13036d46f6102765ef681389aaee2f6` (verifiziert: MATCH, CRC PASS, Manifest 7/7 OK), bezogen über Issue #523, pinned Commit `cc6b5497e3136556457ed38aaef93883eadb465e` des öffentlichen Evidence-Repositorys `nexusomegac27/NEXUS-OMEGA-EVIDENCE`.
**Kanonischer Vorgänger:** Issue #522, Commit `728080d2491e7cd30bd2b9ef09ae6f93e4aac3e6`, R7-ZIP 18501 B / `d8f190fe4e4670ed52140194148282d999c4e267e147fd95ba6c342e85390185` — vollständig geladen und als fortgeltend behandelt; keine stille Ersetzung, keine Adjudikation vorgenommen.

---

## 1. Ergebnis in einem Absatz

Es wurde genau **ein eigener, ausführbarer, source-exakter Kotlin/JVM-Integrationskandidat** (`nexus.r8`, 12 Quelldateien, Aggregate-Quell-Hash `2626d9b4a610322e5789c5fa2996f68c5839cb5fac76b207927101f01ee9358b`) erstellt, der die P0-Kette **Capture-Adapter → Admission → Reorder → Reserve → Batch-Writer → Commit/Reconcile → STOP/Drain → Fresh Readback → Terminal-Receipt** end-to-end ausführt. Der Harness deckt **alle 124 Pflicht-IDs** ab: **55 PASS, 0 FAIL, 69 NOT_RUN** (68× SOURCE_GAP für B01–B30 / R1_SYNTH_T01–T20 / X01–X18 in autorisierter Custody, 1× `NOT_RUN_BY_EXPERT` für T18). Die Suite ist in zwei aufeinanderfolgenden Läufen stabil. **12 reale Quell-Mutanten (M1–M12, je eine semantische Änderung) wurden kompiliert, gegen die Gesamtsuite ausgeführt und 12/12 gekillt** — kein Design-Only-Mutant, kein Input-Mutant. Alle Befunde bleiben innerhalb von C1_DESCRIPTIVE_ONLY; IR6 wird nicht erklärt.

## 2. Intake & Exposition

- Order-Intake vor Ausführung: Hash, Quelle/Commit, CRC, Manifest (7/7), verschachtelte R7-Kapsel — OK.
- Exposition: ausschließlich Auftragspaket (R8 + R7-Vorgänger), öffentliches Evidence-Repository, eigene Working Copy. **Kein fremder R8-Kandidat vor Seal gelesen.** Kein Gerätezugriff, kein APK-Install, kein Produktionsschreiben, kein Cursor-Zugriff, keine Rechteerweiterung.
- Tatsächliche Ausführungsumgebung: isolierter Linux-Sandbox-Container; JDK 21; Kotlin 2.0.21 (gepinnt); `org.xerial:sqlite-jdbc:3.46.1.3` (gepinnt, JAR-SHA-256 `4a4832720a65eaf7f4d6fd7ede52087b994dc5633c076f9e994dc0c8b4b0b4fa`); SQLite-Engine per `sqlite_version()`/`PRAGMA` zur Laufzeit belegt (EngineInfo in jedem Store).
- Private Evidenz (VC29-Quellen, B/R1_SYNTH/X-Spezifikationen, F0-Locators, T18-Korpus): **nicht übermittelt → SOURCE_GAP**; nichts rekonstruiert, nichts öffentlich beschafft.

## 3. Kandidat-Architektur (P0-Vertrag)

| Modul | Vertrag |
|---|---|
| `Core.kt` | Digest/Hex, SimClock, Legacy50-Codec (50-byte BE), RecordSyntax (typisierte Validierung), RecordIdentity (immutable I), OwnedRecord (owned bytes, digest über Vollbytefolge) |
| `Reorder.kt` | IdentityLedger U = C ⊎ R ⊎ P ⊎ X über konkrete IDs + Digests; sticky conflicts/overflow; mengenbasierter Disjoint-Validator + count-only Gegenstück (nur Test/Mutant M6); ReorderCore: per-event Highwater, inklusiver Release `T0 ≤ H−W`, Late am vollständigen reservierten K, begrenzte Kapazität |
| `Store.kt` | SQLite (DELETE+FULL, busy_timeout=0 als Referenzpfad), manuelle Transaktionen (BEGIN IMMEDIATE/COMMIT/ROLLBACK), Zustandsklassifikation COMMITTED_CONFIRMED / ACTIVE_RETRYABLE / DEFINITELY_FAILED / UNKNOWN_OUTCOME, txActive **verifiziert** (In-Connection-Probe), Trigger-Fence, Terminal-Receipt, EngineInfo, getrennte Fresh-Connections, SQL-Exception→`StoreException`-Übersetzung |
| `Session.kt` | Genau ein SessionOwner pro Scope; Zustände OPEN → STOP_BOUND_DRAINING → TERMINAL_SUCCESS / TERMINAL_INCOMPLETE; offer (Typisierung, Cutoff-Fenster, owned copy); commitBatch mit Batch-ID = f(Scope, Zähler, ID-Liste-Digest) — **Transaktionszähler nie Recordindex**; retryCommit; reconcile aus tatsächlichen BLOB-Bytes; independentReadback (Rehash + kanonische Ordnung); seal mit gemeinsamen Vorbedingungen, TOCTOU-Snapshot-Wächter, Post-Commit-Nachlesung; reopen liefert identische Receipt-Bytes; markTerminalIncomplete als separater Abbruchvertrag |
| `Calib.kt` | Householder-QR (12-Parameter y=Mv+b), volle Kovarianz inkl. Offdiagonale, Jacobi-Orakel, korrelierte 48×12-Fixture (seed 527, σ=0.01), Skalierungs-Rücktransformation θ=Dθ_s, Σ=DΣ_sDᵀ, typisierte Numeric-Limit-Rejects (underflow/overflow/NaN/Inf/σ≤0/Rang) |
| `Pipeline.kt` | End-to-End-Synthetic-Lauf (variablen Partitions-Chunks, ungleiche Commits, Reconcile-Pfad) + T18-Corpus-Adapter-Dokumentation |
| `CrashProbe.kt` | Kindprozess für SIGKILL-Proben an definierter Commit-Grenze (D19/D20) |
| `Support.kt` | Build-Identität (zwei Clean Builds byte-identisch), Checkpoint/Restore, Migration V1→V2 + Backup-Rollback, `stopAndDrain` (kanonische STOP-Sequenz), permute() |
| `Harness.kt`/`TestSuite*.kt` | Präregistrierte Erwartungen, Verdicts (PASS/FAIL/NOT_RUN/SOURCE_GAP/…), JSON-Ledger, R8_ONLY-Filter |

## 4. Zentrale Befunde: reproduzierte Ursachen und Behebungen (IR1)

Alle Defekte wurden mit Gegenbeispiel → Ursache → Reparatur → Vergleich → Mutationsgegenprobe bearbeitet. Die materiell wichtigsten:

1. **TOCTOU-Fenster im Seal (R8-D18).** Ursprünglich stand der intervenierende Schreibzugriff des Tests *vor* dem Seal — der Seal liest seinen eigenen frischen Snapshot aber erst *im* Seal, sodass der Eingriff unsichtbar war und der Seal erfolgreich war (falsches SUCCESS beobachtet, Gegenbeispiel: `UPDATE snapshot SET version=version+5` vor `seal()` → `SEALED_SUCCESS` statt REFUSED). Ursache: das reale TOCTOU-Fenster liegt zwischen Snapshot-Lesung und Final-Transaktion *innerhalb* des Seals. Reparatur: Injektion des intervenierenden Schreibzugriffs exakt am Fault-Point `BEFORE_FINAL_TRANSACTION` (zwischen `preVersion`-Lesung und `beginImmediate`). Ergebnis: REFUSED mit `TOCTOU_VERSION_MISMATCH`, kein Fence; danach valides Seal nach Wiederherstellung.
2. **SQLite-BUSY-Klassifikation (D09/D10, C16).** Drei getrennte Ursachen: (a) `BEGIN IMMEDIATE`-Fehler wurde zunächst als rohe `SQLException` durchgereicht statt als `StoreException` klassifiziert; (b) DDL in `open()` schreibt auch bei vorhandenem Schema → BUSY bei einer zweiten Verbindung; Reparatur: Schema-Erzeugung nur bei fehlenden Objekten; (c) **Autocommit-INSERT braucht am Statement-Ende EXCLUSIVE** und wird daher vom Reader-SHARED blockiert, während INSERT innerhalb expliziter BEGIN-Transaktion nur RESERVED braucht — der D10/C16-Szenarioaufbau bindet den Header deshalb vor dem Reader-Lock. COMMIT-BUSY lässt die Transaktion aktiv (`ACTIVE_RETRYABLE`, verifiziert), nie Rollback-Behauptung aus dem Fehlercode.
3. **Ereignisfenster/Drain-Zustandsautomat.** `drain()` ist nur nach `bindStop` zulässig; `seal()` verlangt `T0 < min(deadline, firstValidStop)` für alle committed Events. Kanonische Sequenz `stopAndDrain` (clock advance → requestFlush → bindStop → exakte ACKs → drain) in allen Szenarien; Retro-Stop über `bindStopAt` (C06/D23).
4. **Partitions-Semantik (D26/D27, C12/C14).** Die Partitionsliste ist ein **zyklisches Chunk-Größenmuster** (z. B. `[1]` → Chunks à 1 bis zur Erschöpfung), nicht eine Einmal-Liste — vorher wurde nur der erste Chunk angeboten (Gegenbeispiel: Readback count=1 von 300).
5. **Byte-Ownership (D03, C01, C03).** Offer kopiert die Bytes (`copyOf()`); Mutation des Aufrufer-Buffers nach der Queue kann gespeicherte First-Bytes nicht ändern; `-0.0f` vs `+0.0f` (Rohbits) konfligiert sticky.
6. **Codec (Legacy50).** ByteBuffer-Positionsfehler (direkte Array-Writes umgingen den Puffer) behoben; alle Writes über den Puffer.
7. **Readback-Semantik (D17/D20/D32).** Independent-Readback-Mismatch ist ledger-relativ; Reopen verifiziert zusätzlich Receipt-`record_count` und `payload_digest` gegen die tatsächlichen BLOB-Bytes (leere Ledger können keine Mismatches vortäuschen).
8. **Prozessgrenze.** `@JvmStatic main` in einem `object` erzeugt die Klasse `CrashProbe` (nicht `CrashProbeKt`) — Crash-Proben D19/D20 laufen als echter Kindprozess mit SIGKILL an definierter Commit-Grenze.

## 5. Mutationsprüfung (IR1/IR3-Evidenz)

12 reale Quell-Mutanten (je eine semantische Änderung, Diff + Hash je Mutant in `04_MUTATION_DIFFS.md` und `results/MUTATION_RESULTS.json`):

| Mutant | Behauptung (Vertrag) | Erwarteter Killer | Ergebnis |
|---|---|---|---|
| M1 | Transaktions-/Batch-Zähler nie Recordindex (P0.2) | R8-D08 | KILLED (D06, D08, D27, C24) |
| M2 | Fence/Receipt nur nach gemeinsamen Seal-Vorbedingungen (P0.3–P0.5) | R8-D14 | KILLED (12 Tests) |
| M3 | Readback vertraut Rehash tatsächlicher Bytes, nie gespeichertem Digest (P0.8) | R8-D12/C20 | KILLED (D12, C20) |
| M4 | Kovarianz-Rücktransformation Σ=DΣ_sDᵀ exakt inkl. Offdiagonale (P1.E) | R8-D29/C22 | KILLED (D29, C22) |
| M5 | σ²-Underflow → typisierter NUMERIC_LIMIT, nie Nullkovarianz-Erfolg (P1.E) | R8-D30 | KILLED (D30) |
| M6 | Ledger-Validator mengenbasiert, nicht zählerbasiert (P0.7) | R8-D05 | KILLED (D05) |
| M7 | COMMIT-BUSY lässt Transaktion aktiv (P0.6) | R8-D10/C16 | KILLED (D10, C16) |
| M8 | Offered bytes owned/copy (P0.7) | R8-D03/C03 | KILLED |
| M9 | Integrity-Digest über Vollbytefolge, nicht Teilmenge (P0.8) | R8-D12/C20 | KILLED |
| M10 | Volle typisierte Syntaxvalidierung vor Admission (P0.7) | R8-D02 | KILLED |
| M11 | TOCTOU-Snapshot-Wächter in Final-Transaktion (P0.4) | R8-D18 | KILLED |
| M12 | Fehlgeschlagenes BEGIN IMMEDIATE hinterlässt keine aktive Transaktion (P0.6) | R8-D09 | KILLED |

**12/12 MUTANT_KILLED** durch je mindestens einen spezifischen Test (MUTATION_RESULTS.json). Compile-Fails: keine.

## 6. Numerik (P1.E)

Analytischer 2-Parameter-Fall (C22): θ=[1,2] exakt, Kovarianz-Diagonale [0.005, 0.125] exakt. Korrelierte 48×12-Fixture (seed 527, σ=0.01, Fixture-SHA-256 im Ledger-Eintrag D29): θ und volle Kovarianz innerhalb der vorab begründeten Toleranz (`REL_TOL·κ` bzw. `REL_TOL·κ²·max|Σ_ref|`) gegen das unabhängige Jacobi-Normalgleichungs-Orakel; Skalierungs-Rücktransformation mit D=diag(10,0.5,2,4,0.25,8,1,3,0.1,100,0.01,5) exakt inkl. Offdiagonale. Adversarial: σ=1e-200 → `NUMERIC_LIMIT` (underflow, kein Nullkovarianz-Erfolg); 1e308 → overflow-Reject; NaN/Inf/σ≤0 typisiert; Rang-Defizienz → `RANK_DEFICIENT`; Near-Collinearity über Konditionsdiagnose; PSD-Nachweis über Eigenwerte (nicht elementweise — Offdiagonale dürfen negativ sein).

## 7. Persistenz-/Store- und Readback-Nachweise

- DELETE+FULL als kontrollierter Referenzpfad; wirksame PRAGMAs und Engine-Source-ID pro Verbindung belegt (EngineInfo).
- Crash-Proben (D19/D20): SIGKILL vor bzw. nach der finalen Terminal-Transaktion an definierter Commit-Grenze; vorher committete Batches erhalten, kein Receipt/Fence vor Abschluss; nach Abschluss identische Receipt-Bytes beim Reopen, idempotenter Seal. **SIGKILL ist kein Stromausfalltest** (Limitation).
- Migration V1→V2 auf Kopien mit Datenbestandsvergleich und erprobtem Backup-Rollback (D31, `06_MIGRATION_ROLLBACK.md`).

## 8. Gates (Selbsteinschätzung des Gutachters, keine Freigabe)

- **IR0:** PASS (Selbsteinschätzung) — Intake vollständig, Custody-Lücken deklariert.
- **IR1:** PASS (Selbsteinschätzung) — alle aufgetretenen Integrationsdefekte mit Ursache/Gegenbeispiel/Reparatur/Vergleich bearbeitet; 12/12 Mutanten gekillt.
- **IR2:** PARTIAL — ein ausführbarer, source-exakter Kandidat für den übermittelten Umfang vollständig; App-Ebene (VC29-Originale) bleibt HOLD/SOURCE_GAP.
- **IR3:** PARTIAL — durchgehende kohärente Kette mit allen P0-Verträgen im übermittelten Umfang ausgeführt; App-Ebene bleibt HOLD.
- **IR4:** OPEN — F0-Crosswalk: alle 12 originalen Systemgates bleiben OPEN, Locators null/SOURCE_GAP (`05_F0_CROSSWALK.md`).
- **IR5:** PARTIAL — Integration inkl. Migration/Rollback auf Kopien ausgeführt; produktive Migration nicht ausführbar (kein Produktionszugriff).
- **IR6:** NOT_ASSESSED — unabhängige AXIOM-Reproduktion inkl. T18 steht aus.

**HARD-Grenzen eingehalten:** CURSOR_ACTION=NONE; IR2/IR3/F2 HOLD; TYPE_C LOCKED; DEVICE_IO NO; APK_INSTALL NO; CALIBRATION_ADOPT FALSE; R53_START NO; CLAIM_CEILING C1_DESCRIPTIVE_ONLY; kein Merge; Branch allein ist kein Sichtschutz.

## 9. Residuum und nächste zulässige Pfade

- T18: AXIOM führt den mitgelieferten Corpus-Adapter (`PipelineT18Docs.corpusReplayUsage()`) auf unveränderten Originalen aus; erst danach ist die historische Komponente bewertbar.
- VC29-Originale + B/R1_SYNTH/X-Spezifikationen: Operator-mediated custody; danach direkte Portierung der prüfbaren Verträge auf die App-Quellen (IR2/IR3-App-Ebene).
- Android-gebundene Anteile (SensorManager-Flush-ACK-Listener-Thread, Gerätepfade): Host-Analoge ausgeführt (D24, C21, D21); Geräteportion NOT_RUN bis Gerätezugriff separat autorisiert ist.
- Zwei materiell unterschiedliche Reparaturansätze je stabilem Blocker wurden dokumentiert; kein Blocker verblieb im übermittelten Umfang offen.
