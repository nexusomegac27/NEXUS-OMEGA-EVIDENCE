# Evidence Limitations — R52_2_8 · Revision r0

## 1. Custody-/Zugriffs-Lücken (SOURCE_GAP, 68 IDs)

- **VC29-Originalquellen, APK-Buildumgebung, B01–B30, R1_SYNTH_T01–T20, X01–X18, F0-Locators:** nicht übermittelt; in autorisierter privater AXIOM-Custody. Die 68 IDs sind einzeln als NOT_RUN/SOURCE_GAP disponiert (`03_COVERAGE_LEDGER.md`); keine öffentliche Beschaffung, keine Rekonstruktion, keine erfundenen Callpaths. Kein IR2/IR3-PASS auf App-Ebene wird beansprucht.
- **T18 historischer Raw-Korpus:** verbleibt intern bei AXIOM. `NOT_RUN_BY_EXPERT`; Corpus-Adapter + reproduzierbares Replay-Kommando sind mitgeliefert (`results/logs/R8-D28.log`, `PipelineT18Docs.corpusReplayUsage()`). Keine neue Verteilung von Rohdaten.

## 2. Plattform-Limitationen des Hosts

- **SIGKILL ≠ Stromausfall (P0):** D19/D20 prüfen Prozessabbruch an definierter Commit-Grenzen; sie sind kein Power-Loss-/FS-Crash-Test. Prozessabbruch, Exception und Power-Loss werden begrifflich getrennt.
- **Host ≠ Android:** DELETE-Journal + synchronous=FULL ist kontrollierter Referenzpfad; SQLite-Version/Journal-Verhalten zur Laufzeit belegt, aber gerätespezifisches Verhalten (Dateisystem, I/O-Scheduler, Android-SQLite-Bindings) ist nicht belegt. Gate STORE bleibt OPEN.
- **SensorManager-Flush-ACK-Listener-Thread (C21, Android-Portion):** auf dem Host nicht ausführbar; Host-Analoge (deterministischer AdmissionExecutor, FlushTracker mit Generation/Request-ID, D21/D24) sind ausgeführt; die Geräteportion ist NOT_RUN.
- **Exekutor-Modell:** `AdmissionExecutor` modelliert den Produktionsvertrag (bounded queue, rejected submit ≠ admission, Barrier, Worker-Exception-Oberfläche) auf Host-Ebene; Android-Dispatch-Integration SOURCE_GAP.
- **Kalibrierung:** reine Host-Numerik gegen unabhängiges Orakel; Referenzunsicherheit, Korrelation, Pose-Geometrie und physischer Holdout sind gesondert und bleiben außerhalb. `CALIBRATION_ADOPT FALSE`.
- **Migration:** ausschließlich auf Kopien; produktiver Wiederherstellungspfad nicht ausführbar.

## 3. Methodische Grenzen

- Kein universeller Korrektheitsbeweis: endliche Testmenge + 12 Mutanten; Stressläufe (D25: 25 Interleavings; C14: 360 Partitionsläufe) vergrößern die Abdeckung, ersetzen sie aber nicht.
- Historisches W und historische Stichprobe (falls in Custody) sind **kein** Produktionsparameter und kein Vollständigkeits-/Feldvalidierungsbeweis.
- Toleranzen (REL_TOL·κ, REL_TOL·κ²·max|Σ_ref|, Backtransform-Toleranzen) wurden vor der Ausführung aus Modell/Float-Arithmetik begründet (D29); sie sind Maschinenpräzisionsgrenzen, keine physischen Unsicherheitsaussagen (JCGM 102: multivariate Unsicherheit bleibt separater Fachkontext).
- Gemeinsame Inputs (Order, R7-Paket) sind keine unabhängigen Datensätze; ein einzelner materieller P0-Gegenbeweis würde readiness verhindern.
- Zeitstempel im Terminal-Receipt stammen aus der simulierten Monotone-Clock (SimClock) im Testkontext; Produktionszeitquelle ist App-seitig zu binden.

## 4. Keine IR6-Behauptung

Alle Verdicts dieses Returns sind Gutachter-Selbsteinschätzung innerhalb C1_DESCRIPTIVE_ONLY. Unabhängige AXIOM-Reproduktion (inkl. T18, native candidate und Gegenproben) steht aus; IR6 wird ausdrücklich nicht erklärt.
