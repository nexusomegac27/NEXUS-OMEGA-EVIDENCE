# NEXUS Ω OMEGA — R52.2.9 · Wissenschaftlicher Expert-Return (EXECUTIVE)
**18.12.2026 · R0 · EXTERNAL_RESEARCH_ONLY · C1_DESCRIPTIVE_ONLY · SELF_ID: ZAI-GLM-EXT-01**

STATE = RESEARCH_EXECUTED_TYPED_ADAPTER_CANDIDATE_R0_SEALED
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY · IR6 bleibt AXIOM vorbehalten

---

## 0. Zusammenfassung

Dieser Return ist die vollständige Bearbeitung des Auftrags
`NEXUS_OMEGA_AXIOM_R52_2_9_EXTERNAL_INTEGRATION_ORDER_20261218_R0`
(SHA-256 `fba789d0…b865`, Remote-Readback 11/11 MATCH am Pin `0f37d24f…8364`) durch
einen externen Gutachter. Kernresultate:

1. **Ein kompilierbarer Kotlin/JVM-Kandidat wurde tatsächlich kompiliert und ausgeführt** —
   im Unterschied zur Vorgängerrunde, in der keiner der JVM-Pfade unabhängig lief. Die
   Toolchain (kotlinc 2.1.20, OpenJDK 21 JRE, xerial sqlite-jdbc 3.49.1.0 mit nativer
   SQLite-Engine) wurde in der Sandbox beschaffen, gepinnt und dokumentiert; zwei Clean
   Builds ergeben **byteidentische JARs** (deterministische Kompilierung).
2. **71 Prüfungen ausgeführt, 70 PASS, 0 FAIL, 1 NOT_RUN (R8-D28/T18)** — gegen den eigenen
   Kandidaten, mit echten SQLite-Transaktionen, echtem Prozessabbruch (SIGKILL an definierten
   Commit-Grenzen) und echten JVM-Executor-Semantiken.
3. **10 echte Quellmutationen**: jede einzeln kompiliert (Diff, Build, Rohlog); **10 KILLED,
   0 SURVIVED**. Keine Erfolgsquote über fehlende Fälle.
4. **Unabhängige Orakel bestätigen die Kandidatenevidenz**: native SQLite-Messung
   (`conn.in_transaction`, Engine 3.54.1) und LAPACK-SVD-Kreuzprüfung (SciPy 1.14.1) mit
   Fehlern < 1e-9 für Singulärwerte/Theta und < 1e-13 (relativ zum Maximum) für alle 144
   Kovarianzeinträge; PSD, Off-Diagonalen, Skalierungskontrakt, Longdouble-Referenzen.
5. **68 Designs (B01–B30, R1_SYNTH_T01–T20, X01–X18) sind SOURCE_GAP/NOT_RUN** — die
   Originalspezifikationen liegen in autorisierter Custody und sind nicht im Auftragspaket
   enthalten; keine Erfolgsquote über fehlende Fälle. T18 bleibt NOT_RUN_BY_EXPERT.

Der wichtigste methodische Befund dieser Runde aus Sicht des Gutachters: **Die Forderung
„JVM-Tests müssen die tatsächlich vorgeschlagene Logik ausführen" ist mit_user-space-Mitteln
erfüllbar** — die in früheren Runden als Blocker dokumentierte fehlende JVM-Toolchain war
kein hartes Hindernis. IR2/IR3 bleiben dennoch HOLD: der Kandidat ist ausdrücklich ein
**Typed-Adapter** (P0.1-Pfad bei fehlenden VC29-Originalen), kein VC29-Quellpatch.

---

## 1. Intake und Verifikation (ORDER §1)

| Prüfung | Ergebnis |
|---|---|
| Auftrags-ZIP gegen externen SHA-256 (`fba789d0…`) | MATCH (3 physische Kopien: Operator-Upload, Remote-Download, Detached Hash) |
| Base64-Fallback dekodiert | byteidentisch zum ZIP (`fba789d0…`) |
| `python verify.py` im entpackten Layout | `PACKAGE OK \| 124 inherited + 16 additional` |
| Remote-Readback des Pins `0f37d24f…8364` | **11/11 MATCH** (ORDER.md, lineage.json, E_CASES.json, ACK.json, RETURN.json, verify.py, Eltern-ZIP via Manifest, ZIP selbst, .sha256-Inhalt, .b64-dekodiert, SHA256SUMS.txt selbst) |
| Elternpaket (R8-Order) separat entpackt | 55.278 B, `1d7df93a…e2f6`, Manifest 7/7, `00_NEUTRAL_ORDER.md` + `inherited_R7` gelesen |
| Widersprüche zur R8-Adjudikation | keine materiellen gefunden; R8-Adjudikation dient als Herkunftsnachweis (lineage.json), keine stillen Ersetzungen |

ACK wurde nach tatsächlichem Eingang auf Issue #526 gesetzt (Metadaten-only, GitHub-Law §5).

## 2. Toolchain-Pinning (ORDER §1, P0.1)

| Komponente | Version / Hash | Notiz |
|---|---|---|
| kotlinc | 2.1.20 (JetBrains Release-Download, user-space) | kompiliert auf JRE-only-Umgebung (verifiziert) |
| Java | OpenJDK 21.0.13.1 (Debian JRE) | kein javac nötig |
| sqlite-jdbc | xerial 3.49.1.0 | native Engine 3.49.1, Laufprobe OK |
| native SQLite (Python) | 3.54.1 | für die unabhängige Engine-Messung |
| NumPy / SciPy | 2.1.3 / 1.14.1 (LAPACK gesvd) | unabhängiges SVD-Orakel |
| Build-Befehle | `candidate/build.sh` | Compilerfehler lassen den Build fehlschlagen (verifiziert: defekte Kopie → rc≠0, kein Artefakt) |
| Quellhash / JAR-Hash | `d763d4c4…12` / `67e2a26a…45b` | zwei Clean Builds byteidentisch |

Die sechs weiterhin fehlenden VC29-Abhängigkeiten können ohne autorisierten Zugang nicht
aufgelöst werden → SOURCE_GAP mit Locator (Baseline-Identity `02_BASELINE_IDENTITY.json`),
nicht erfunden.

## 3. Kandidat (P0.2–P0.8, Typed Adapter)

Selbstverfasst, **nicht VC29** (SOURCE_GAP deklariert); Vertragstreue zu:

- **P0.2 MULTIBATCH**: Batch-Receipt bindet Session, Batch-ID, exakte geordnete ID-Liste,
  Digests, Outcome; Records + Receipt + Frontier in **einer** Transaktion (Mutant M3, der
  die Transaktionen spaltet, wird von E07 getötet); kein `INSERT OR IGNORE` als Erfolg;
  reservierter Frontier getrennt vom dauerhaften Recordfrontier (E07: 2/3/7 nach drei
  echten Batches).
- **P0.3–P0.5 TERMINAL**: explizite Zustände OPEN → STOP_BOUND_DRAINING → SEAL_ELIGIBLE →
  TERMINAL_SUCCESS; refused seal schreibt weder Fence noch Receipt und lässt den Owner in
  seinem vorherigen Zustand (E09: Owner vor/nach der Verweigerung beobachtet, gültiger
  Retry nach behebbarer Ursache); finaler Commit bindet Header, exakte ID-Partition, das
  eine kanonische Receipt+Fence-Paar atomar; danach **unabhängige Neulesung über eine neue
  Verbindung vor jeder Erfolgsmeldung** (E03/E16-Codeweg); ACK-Verlust/unklare Commits →
  UNKNOWN/NOT_VERIFIED, kein blindes Re-Seal.
- **P0.6 TRANSACTION**: BEGIN-BUSY ≠ COMMIT-BUSY. Wichtiger Befund: **xerial sqlite-jdbc
  liefert `PRAGMA in_transaction` über executeQuery nicht** („query does not return
  ResultSet" — verifiziert). Die JDBC-Ebene klassifiziert daher **ergebnisbasiert**
  (BEGIN-BUSY → nicht gestartet, nachgewiesen durch `COMMIT → "no transaction is active"`;
  COMMIT-BUSY → aktiv pro Engine-Kontrakt, Aktivität verhaltensbewiesen durch Retry-COMMIT
  ohne Re-Insert). Die **nativc Messung** (`conn.in_transaction`, Python/Engine 3.54.1)
  bestätigt beide Zustände unabhängig: BEGIN-BUSY → in_transaction=False,
  COMMIT-BUSY → in_transaction=True. Damit ist die in der R8-Adjudikation geforderte
  Trennung „JDBC und native Messung separat" materialisiert. `data_version` nur
  verbindungsintern verglichen (gleiche Verbindung 1→2 nach Fremdwrite; neue Verbindung
  startet bei 1).
- **P0.7 IDENTITY/LEDGER**: U = C ⊎ R ⊎ P ⊎ X über konkrete (ID → Digest)-Paare; Sticky
  Conflicts überleben Retry und STOP (Mutant M10 — Konflikt durch Original-Retry gelöscht —
  wird von E06 getötet); IEEE754-Bitbindungsprobe +0/−0 (C01); set-basierte
  Disjunktheitsinvariante nach jedem Übergang (D05); Late nur am vollständigen reservierten
  Frontier K (C12–C14: 360 Permutionsvergleiche, Dispositionsabhängigkeit von der
  Ankunftsfolge ist per Design, keine willkürliche Permutationsinvarianz).
- **P0.8 END-TO-END**: ein ausführbarer Pfad Adapter → Admission → Reorder → Reserve →
  Batch-Writer → Commit/Reconcile → STOP/Drain → fresh readback → Terminal-Receipt;
  derselbe Kandidat für positive, negative, Mutations- und Replayszenarien; offline.

**E01-spezifisch**: Mein erster Kandidatenentwurf hätte bei null akzeptierten Records einen
vakuum-true Seal gemeldet (0==0). Der Defekt wurde **im eigenen Entwurf gefunden und
behoben** (explizite `NO_ACCEPTED_RECORDS`-Verweigerung), bevor die E-Fälle liefen; Mutant
M1 (vakuum-true) wird von E01 getötet. Das bestätigt die AXIOM-Einschätzung aus der
Vorgängerrunde („Gleichheit zweier Nullzähler genügt nie") am eigenen Objekt.

## 4. E-Fälle (R9-E01–E16) — alle ausgeführt

| ID | Kernresultat |
|---|---|
| E01 | Seal bei 0 akzeptierten Records verweigert; Positivkontrolle 6/6 byteexakt; M1 KILLED |
| E02 | Gültige Legacy-50-Bytes bitgleich als Streams 0/1 durchgereicht; falsches Layout/abgeschnittenes Ende/±Inf/Flags 2..255/Zeitreihenfolge typisiert abgelehnt; keine implizite CRC |
| E03 | Echte Batch- und Terminalbelege aus neuer Verbindung gelesen; Receipt-Bindings aus gespeicherten Feldern rekonstruiert; M2 KILLED |
| E04 | 6 Verweigerungsvarianten (fehlender Flush, ACK vor STOP, falsche Generation, alter Listener, nur ein Pflichtsensor, doppeltes ACK statt zweitem Sensor) → kein Erfolg; exakte Menge → Erfolg; M4 KILLED |
| E05 | Vor-STOP-Event im Drain genau einmal gezählt; Grenzzeit **exklusiv** (520 ns abgelehnt); Overflow sticky explizit; M9 KILLED |
| E06 | Retry idempotent; Bytekonflikt sticky vor und nach STOP; Original-Retry löscht Konflikt nicht; M10 KILLED |
| E07 | Drei echte Batches 2+1+4, dauerhafte Receipts, Frontier 2/3/7, keine Duplikate; Abbruch zwischen Writes → alles alt oder alles neu; ACK-Verlust via Reconcile aufgelöst; M3 KILLED |
| E08 | Gleichzahliges BLOB-Swap über zweite Verbindung **vor dem Einfrieren des externen Soll-Ledgers** → FINGERPRINT_BYTES-Verweigerung, kein Terminal-Row; Positivkontrolle siegelt; M7 KILLED |
| E09 | Owner vor/nach Verweigerung SEAL_ELIGIBLE, kein Receipt/Fence; nach Reparatur gültiger Retry → TERMINAL_SUCCESS |
| E10 | Payload/Fence/Receipt-Korruption auf Kopien → REOPEN_REFUSED mit typisierten Vorfällen; Header-Korruption → HEADER_MISMATCH am Open; unveränderte Kopie → identische Receipt-Bytes; M6 KILLED |
| E11 | BEGIN-BUSY inaktiv vs COMMIT-BUSY aktiv (verhaltensbasiert JDBC + nativ in_transaction=True/False); dritter Writer kein Identitätsbeweis; data_version nur verbindungsintern; M5 KILLED |
| E12 | **Echte SIGKILL-Tests**: Phase A (vor terminalem Commit) → Batches 2+1 dauerhaft, kein Terminal; Phase B (nach Commit) → identische Receipt-Bytes, REOPEN_VERIFIED; echte vs simulierte Fehler getrennt protokolliert (ENOSPC/Rollback-Fail als SIMULATED in D31) |
| E13 | Algebra-Teiltest exakt: theta=(1,1), cov diag(0.0025, 0.000625), Eigenwerte von XᵀX genau einmal invertiert, keine Residualschätzung bei df=0; M8 KILLED |
| E14 | 48×12-Fixture (seed 527), Jacobi-SVD ↔ LAPACK: s/θ < 1e-9, alle 144 Einträge < 1e-13 (rel.), PSD, Off-Diagonalen ≠ 0, Skalierungskontrakt < 1e-9, Fixture-Hash gebunden |
| E15 | (a) 1e160/1e150 → SOLVED mit darstellbaren Varianzen (longdouble-Referenz < 1e-9 Abweichung); (b) σ=1e-200 → typisiertes NUMERIC_LIMIT (keine falsche Null mit SOLVED); ±Inf/NaN/rangdefizient typisiert |
| E16 | Zwei Clean Builds byteidentisch; defekte Kopie schlägt mit rc≠0 fehl ohne Altartefakt; Checkpoint-Wiederanlauf OK |

## 5. Mutationsprüfung (echte Quellmutationen)

10 Mutanten, jede eine echte Codeänderung (Diff + Build + Rohlog je Mutant in
`candidate/mutants/`); Compile-Fehler separat gezählt (0):

| Mutant | Getötet durch |
|---|---|
| M1 vacuous-zero-seal | R9-E01 |
| M2 no-terminal-write | R9-E03 |
| M3 split-batch-tx | R9-E07 |
| M4 ack-count-only | R9-E04, R7-C08 |
| M5 commit-busy-as-rollback | R9-E11, R8-D10 |
| M6 trust-stored-digest | R9-E10 |
| M7 own-digest-as-reference | R9-E08, R8-D18 |
| M8 cov-lambda-squared | R9-E13, R7-C22 |
| M9 drain-cutoff-inclusive | R9-E05, R7-C09 |
| M10 clear-sticky-conflict | R9-E06 |

**10 KILLED / 0 SURVIVED / 0 COMPILE_FAIL / 0 NOT_MATERIALISED.** Die Kills belegen, dass
die Tests den realen Pfad erreichen (ORDER §3); sie sind Test-Sensitivitätsmaße, kein
Korrektheitsbeweis (Jia/Harman 2011).

## 6. Unabhängige Orakel

- **SQLite-Engine (nativ, 3.54.1)**: BEGIN-BUSY → in_transaction=False;
  COMMIT-BUSY (DELETE-Journal, Reader-Lock) → in_transaction=True; Retry committet genau
  einmal; dritter Writer kein Identitätsbeweis; data_version nur verbindungsintern;
  integrity_check ok auf Kopie. → bestätigt die JDBC-Klassifikation und die
  R8-Adjudikationsbefunde auf einer neuen Umgebung.
- **LAPACK-SVD (SciPy 1.14.1)**: unabhängige Rekonstruktion der Fixture aus der
  Generator-Spezifikation; Singulärwerte/Theta < 1e-9; vollständige 144-Einträge-Kovarianz
  < 1e-13 (relativ zum Maximalwert); PSD (kleinster Eigenwert ≥ −1e-18); Gold-Fixture
  (σ=0) innerhalb 1e-9 gegen die wahren Parameter; Skalierungskontrakt θ_s = D⁻¹θ und
  Σ_s = D⁻¹ΣD⁻¹ beidseitig < 1e-9; E15-Referenzen in Longdouble.
- **Physikalische Grenze (nur Versuchsplan, keine Adoption)**: Nur-Gravitationsnorm
  identifiziert das Ellipsoid mit Metrik M⁻ᵀM⁻¹, aber keine orthogonale Rechtsrotation von
  M — vollautomatische Kalibrierung benötigt bekannte Referenzorientierungen oder eine
  restringierte Parametrisierung; Holdout/Temperatur/Referenzunsicherheit bleiben
  gesonderte physische Verfahren (C1: keine physische Kalibrierungsaussage).

## 7. Replay-Kommando (ORDER §5, für die interne AXIOM-T18-Prüfung)

```
java -cp nexus9_candidate.jar:sqlite-jdbc-3.49.1.0.jar:kotlin-stdlib.jar \
  nexus.r9.ReplayMainKt \
  --records /path/records.bin --device 7 --boot 42 --session 3 --generation 1 \
  --streams 0,1 --w-ns 1 --partition 7 --commit-plan 2+1+4 \
  --db /tmp/replay.db --out /tmp/replay-result
```

Nachgewiesen an 260 synthetischen Records × Partitionen {1, 7, 128, full} × Commitplänen
{2+1+4, all}: **4/4 exit=0, byteidentischer geordneter Export** über alle Partitionen
(`cb06523f…d890`), `fresh_readback=FRESH_VERIFIED`, `reopen=REOPEN_VERIFIED`; Ergebnisordner
mit geordneten IDs, BLOB-Export, Receipt/Fence-Bytes, Trace (JSONL), Dispositionen (JSONL),
Exitcode. Kein Rohdatenversand; T18 = NOT_RUN_BY_EXPERT.

## 8. Restlücken und Grenzen (offen, nicht kaschiert)

1. **VC29-Quellpfad**: Der Kandidat ist ein Typed Adapter, kein VC29-Patch. IR2/IR3 bleiben
   HOLD; kein IR2-PASS auf App-Ebene behauptet. Die sechs fehlenden VC29-Abhängigkeiten sind
   SOURCE_GAP mit Locator.
2. **B01–B30, R1_SYNTH_T01–T20, X01–X18** (68 Designs): Originalspezifikationen in
   autorisierter Custody → NOT_RUN/SOURCE_GAP. Keine Erfolgsquote über fehlende Fälle.
3. **T18**: NOT_RUN_BY_EXPERT; Replay-Kommando geliefert; IR6 bleibt AXIOM vorbehalten.
4. **Android-Spezifika**: SensorManager-Flush/Listener-Vertrag ist als
   Generation+RequestID+Listener-Lebensdauer modelliert (JVM-real, nicht Android-real);
   C21 auf JVM-Executor-Semantik begrenzt. DEVICE_IO/APK = NO.
5. **SIGKILL ≠ Stromausfall** (P0.6): WAL-Reset-Verhalten, echte Power-Loss-Szenarien und
   EXTRA-Journal-Variante nicht geprüft.
6. **Races**: deterministische Interleavings + begrenzter Stress (120/60 Iterationen mit
   gemischten Fault-/Clean-Sessions) — kein universeller Linearisierbarkeitsbeweis
   (Herlihy/Wing-Scope); Lincheck optional nicht gebunden.
7. **xerial-JDBC-Grenze**: `PRAGMA in_transaction` nicht über executeQuery verfügbar →
   JDBC-Klassifikation ergebnisbasiert + nativ kreuzgeprüft; natives C-API-Verhalten des
   gepinnten JDBC-Drivers (3.49.1) selbst nicht dekompiliert geprüft.

## 9. Kanonischer Status

```text
OBJECT = NEXUS_OMEGA_AXIOM_R52_2_9_EXPERT_RETURN_ZAI-GLM-EXT-01_R0
STATE = RESEARCH_EXECUTED_SEALED_R0
SCOPE = FULL_A_G
TESTS = 140 (70 PASS / 0 FAIL / 1 PARTIAL / 1 NOT_RUN / 68 SOURCE_GAP)
MUTATIONS = 10/10 KILLED (0 SURVIVED, 0 COMPILE_FAIL)
CANDIDATE = typed adapter, source d763d4c4…ee12, jar 67e2a26a…645b (2 clean builds byteidentical)
VC29 = SOURCE_GAP (P0.1-Pfad)
T18 = NOT_RUN_BY_EXPERT (Replay-Kommando geliefert)
IR2 = HOLD · IR3 = HOLD · F2 = HOLD · IR6 = PARTIAL (AXIOM)
R52 = OPEN · F0 = 12 OPEN · TYPE_C = LOCKED
CURSOR_ACTION = NONE · DEVICE_IO = NO · APK_INSTALL = NO
CALIBRATION_ADOPT = FALSE · MERGE = NO · WWW_WRITE = NO · R53_START = NO
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
NEXT = AXIOM_INDEPENDENT_FULL_VERSION_INTAKE (unabhängige AXIOM-Prüfung dieses Returns)
```

Ein reproduzierter materieller P0-Gegenbeweis verhindert digitale Freigabe; dieser Return
meldet keinen P0-Gegenbeweis gegen den **eigenen Kandidaten** (70/70 PASS inkl. aller 16
Gegenprobendesigns), erhebt aber keine Aussage über VC29, T18 oder die physische
Kalibrierung.
