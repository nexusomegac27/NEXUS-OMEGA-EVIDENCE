# Wissenschaftliche Quellen (DIN ISO 690, tatsächlicher Zugriff 2026-12-18)

Alle Quellen wurden im Rahmen dieser Runde tatsächlich geöffnet und inhaltlich an der
geweiligen Stelle verwendet; Primärquellen vor Abstracts/Preprints bevorzugt. Es wurden
keine NEXUS-internen Bytes an Websuche übermittelt.

1. **SQLite Consortium.** Transactions. https://www.sqlite.org/lang_transaction.html —
   BEGIN IMMEDIATE kann SQLITE_BUSY melden, ohne eine Transaktion zu starten; ein
   fehlgeschlagener COMMIT kann die Transaktion aktiv lassen (Grundlage P0.6/D09/D10/E11).
   [Zugriff: 2026-12-18]
2. **SQLite Consortium.** PRAGMA Statements. https://www.sqlite.org/pragma.html —
   data_version-Vergleichbarkeit nur innerhalb derselben Verbindung; in_transaction als
   Engine-Status. [2026-12-18]
3. **SQLite Consortium.** Test for Auto-Commit Mode. https://www.sqlite.org/c3ref/get_autocommit.html —
   verbindungslokale Transaktionszustände; kein Rückschluss aus generischen Fehlern oder
   einem dritten Writer. [2026-12-18]
4. **SQLite Consortium.** Atomic Commit. https://www.sqlite.org/atomiccommit.html —
   Journal-Recovery; Unterscheidung Prozessabbruch vs. Stromausfall. [2026-12-18]
5. **xerial/sqlite-jdbc**, Version 3.49.1.0 (Maven Central,
   https://repo1.maven.org/maven2/org/xerial/sqlite-jdbc/3.49.1.0/ ) — Laufzeitverhalten
   experimentell verifiziert: `PRAGMA in_transaction` liefert über executeQuery kein
   ResultSet (eigene Probe, 2026-12-18); Klassifikation daher ergebnisbasiert.
6. **Herlihy, M. P.; Wing, J. M.** Linearizability: A Correctness Condition for Concurrent
   Objects. ACM TOPLAS 12(3), 1990, 463–492. DOI 10.1145/78969.78972 — Sequential Spec und
   Real-Time-Order als Prüfmassstab; endliche Testmengen liefern keinen universellen
   Korrektheitsbeweis. [2026-12-18]
7. **JetBrains.** Lincheck Guide / Testing Strategies.
   https://kotlinlang.org/docs/lincheck-guide.html — deterministisches Model Checking und
   Stress als Ergänzung; hier nur als optionale Testreferenz (nicht gebunden). [2026-12-18]
8. **Oracle.** java.util.concurrent ThreadPoolExecutor (DiscardPolicy/Rejection).
   https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/ThreadPoolExecutor.html —
   nicht-werfende Handler erzeugen nie abschließende Futures → Submit ≠ Admission
   (R8-D24/R7-C21, JVM-real). [2026-12-18]
9. **Jia, Y.; Harman, M.** An Analysis and Survey of the Development of Mutation Testing.
   IEEE TSE 37(5), 2011 — Kill/Survive als Test-Sensitivitätsmaß, kein Korrektheitsbeweis;
   equivalent/überlebende/nicht-materialisierte Mutanten getrennt zu führen. [2026-12-18]
10. **Anderson, E. et al.** LAPACK Users' Guide, Least Squares Problems.
    https://www.netlib.org/lapack/lug/node27 — direkte SVD als Rang/Konditions-Orakel;
    Gram-Normalgleichungen quadrieren die Kondition. [2026-12-18]
11. **JCGM 100:2008 (GUM)**. Evaluation of measurement data.
    https://www.bipm.org/en/publications/guides/gum — Kovarianzfortpflanzung inklusive
    Korrelationen; keine physische Rückführbarkeit aus synthetischen Known-Sigma-Fixtures.
    [2026-12-18]
12. **JCGM 102:2011**. Multivariate uncertainty analysis. DOI 10.59161/JCGM102-2011 —
    multivariate Unsicherheitsdarstellung (Kontext für die 12×12-Kovarianzprüfung).
    [2026-12-18]
13. **Tedaldi, D.; Pretto, A.; Menegatti, E.** A robust and easy to implement method for
    IMU calibration without external equipments. ICRA 2014.
    https://albertopretto.altervista.org/papers/tpm_icra2014.pdf — mehrere statische
    Posen/Ellipsoidverfahren; Adaptierung nur mit unabhängiger Referenz/Holdout
    (Versuchsplan, keine Adoption). [2026-12-18]
14. **Nadeau, C. et al.** In-situ calibration of accelerometers in body-worn sensors.
    ICASSP 2017. https://hajim.rochester.edu/ece/sites/gsharma/papers/NadeauInSituAccelCalICASSP2017.pdf —
    Ellipsoid-Fit; Absolutorientierung durch Norm allein nicht eindeutig identifizierbar
    (Identifizierbarkeitsgrenze). [2026-12-18]
15. **Gu, J. et al.** Application-Level Crash-Consistency Testing. DOI 10.1145/3720431;
    https://arxiv.org/abs/2503.01390 — repräsentative Crash-Zustände an definierten
    Persistenzgrenzen; keine Übertragung fremder Leistungswerte. [2026-12-18]
16. **Piché, R.** Online tests of Kalman filter consistency. Int J Adapt Control Signal
    Process. DOI 10.1002/acs.2571 — NIS ohne Ground Truth möglich; NEES nur mit Referenz
    (Kontext für die Fusions-Restlücke B/C/D). [2026-12-18]
17. **Android Developers.** SensorManager#flush / SensorEventListener2.
    https://developer.android.com/reference/android/hardware/SensorManager — asynchrone
    Listener-Callbacks ohne native Request-ID → Anwendung bindet Generation/Request/
    Listener-Lebensdauer (Modellgrundlage E04/C08; JVM-real, nicht Android-real).
    [2026-12-18]

Interne Referenzen (Herkunft, keine externen Downloadaufträge): R52_2_9 ORDER ZIP
`fba789d0…b865`; Eltern-R8-Order `1d7df93a…e2f6` an Pin cc6b5497…465e; R8-Adjudikation
`7be816d7…a004` (Operator-Lieferung); Issue #526 / Pin 0f37d24f…8364 (Remote-Readback
11/11).
