# RESEARCH_LOG — E03 · Asynchrone Sensorfusion, SR-UKF und DIAG

- **Auftrag:** NEXUS_OMEGA_AXIOM R52_2_2 · Targeted External Expert Stabilization, Element **E03 (P0)**
- **Bearbeiter (externer Gutachter):** MISTRAL/VIBE — Vibe Code Agent, Modell `zai-glm-5-3-flash-vibe-free`
- **Claim-Deckel:** `C1_DESCRIPTIVE_ONLY`
- **Governance:** EXTERNAL_RESEARCH_ONLY · F2 = HOLD · TYPE_C LOCKED · kein Device-IO/ADB/APK · TRUTH_AUTHORITY = NONE
- **Auftragsanlage (Byte-Kustodie):** `R52_2_2_ORDER_ATTACHMENT_ORIGINAL.txt`, 41.152 B,
  SHA-256 `c2c025886e3720b920acfa4672e23203f3ab3d8c81e9d649a9631fc618815056`
- **Zeitpunkt der Recherche:** 2026-12-16 (Sandbox-Session), Tool: `connector_web_search` (Brave-Suche + URL-Öffnung)

## R1 · OOSM-Grundlagenliteratur (Bar-Shalom 2002)

**Suche:** „Bar-Shalom 2002 one-step out-of-sequence measurements OOSM update Kalman filter paper"

**Befunde:**
- Kanonische Referenz bestätigt: **Y. Bar-Shalom, „Update with Out-of-Sequence Measurements in
  Tracking: Exact Solution", IEEE Transactions on Aerospace and Electronic Systems, 38(3), S. 769–778, Jul. 2002.**
- Zweitquelle: Bar-Shalom/Mallick/Chen, „One-step solution for the general
  out-of-sequence-measurement problem in tracking" — 1-Step-Lag-Algorithmus mit erheblich
  niedrigerem Speicherbedarf und nur sehr geringer MSE-Degradation gegenüber vollständiger
  Reorder-and-Reprocess-Rekonstruktion.
- Alternativlinie: Augmented-State-Kalman-Filter (AS-KF) für OOSM.
- Multi-Lag-Erweiterung: Kompression der Updates zwischen t_κ und t_k in ein Update.

**E03-Relevanz:** Der Auftrag nennt Bar-Shalom OOSM 2002 ausdrücklich als Startpunkt, „nicht ungetestet
zu übertragen". Die Runde bestätigt: die exakte OOSM-Lösung erfordert Retrodiction P(t | t_k) und
ist **nicht** in einem Linear-Referenzmodell mit Per-Stream-Monotonie ohne weiteres äquivalent —
die vier im Auftrag geforderten Architekturen sind daher die Prüfgegenstände, nicht Bar-Shalom selbst.

**Citation (DIN ISO 690):**
BAR-SHALOM, Yaakov. Update with Out-of-Sequence Measurements in Tracking: Exact Solution.
*IEEE Transactions on Aerospace and Electronic Systems*. 2002, Bd. 38(3), S. 769–778.

## R2 · Delayed Measurements in diskretem Kalman-Filter (Larsen et al. 1998)

**Suche:** „Larsen 1998 Kalman filter delayed measurements ‚off-line' delay compensation asynchronous sensor fusion IEEE"

**Befunde:**
- **T. D. Larsen, N. A. Andersen, O. Ravn, N. K. Poulsen, „Incorporation of Time Delayed
  Measurements in a Discrete-time Kalman Filter", Proc. 37th IEEE Conference on Decision and
  Control (CDC), Tampa, Florida, Dez. 1998, Bd. 4, S. 3972–3977, DOI 10.1109/CDC.1998.761918.**
- Kernidee: Messung zur Gegenwart „extrapolieren" mit vergangenen und gegenwärtigen
  Filterzuständen; optimaler Gain für die extrapolierte Messung. Rechenaufwand vergleichbar
  mit Neuberechnung des Filters über N Stufen Delay.
- PDF in frei zugänglicher Kustodie: `https://backend.orbit.dtu.dk/ws/files/4363506/Larsen.pdf` (DTU Orbit).

**E03-Relevanz:** Direkt relevant für die Architektur „Bounded Reorder with Watermark": Larsen zeigt,
dass verzögerte Messungen entweder über Retrodiction/Reorder (exakt) oder Messungs-Extrapolation
(suboptimal, aber O(1)-Speicher) integriert werden können. Unser Bounded-Reorder-Design nutzt
Reorder innerhalb des Wasserzeichen-Fensters (exakt) und verwirft außerhalb (Late-Drop),
statt zu extrapolieren — Abweichung wird im Labor quantifiziert.

**Citation (DIN ISO 690):**
LARSEN, T. D.; ANDERSEN, N. A.; RAVN, O.; POULSEN, N. K. Incorporation of Time Delayed
Measurements in a Discrete-time Kalman Filter. In: *Proceedings of the 37th IEEE Conference on
Decision and Control*. Tampa, FL, USA: IEEE, 1998, Bd. 4, S. 3972–3977. DOI 10.1109/CDC.1998.761918.

## R3 · Event-Time / Watermarks (Apache Flink)

**Suche:** „Apache Flink event time watermarks out-of-orderness bounded lateness stream processing"

**Befunde:**
- Apache Flink Dokumentation (stable), „Streaming Analytics / Event Time and Watermarks" und
  „Generating Watermarks" (nightlies.apache.org/flink/flink-docs-stable): drei Zeitbegriffe —
  **event time** (Erzeugungszeit am Gerät), ingestion time, processing time.
- `BoundedOutOfOrdernessWatermarks`: Watermark = max beobachteter Event-Timestamp − feste
  Out-of-Orderness-Toleranz. A Watermark(t) behauptet Vollständigkeit bis t; spätere Events mit
  Timestamp ≤ t sind „late".
- Latenz-vs-Vollständigkeit: Der Watermark-Parameter steuert genau diesen Trade-off.
- Per-Stream-Muster können beim Interleaving mehrerer Quellen zerstört werden →
  partititionsbewusste Watermark-Generierung. **E03-Analogie: Per-Sensor-(Per-Stream-)Monotonie
  bleibt erhalten, obwohl die verschmolzene Sequenz 157 Cross-Stream-Reversals enthält** —
  R52_2_1-Befund (OPPO) passt exakt zu diesem Muster.
- Confluent Flink-Doku bestätigt dasselbe Watermark-Verhalten (Default-Toleranz 180 ms bei
  SOURCE_WATERMARK; für E03 ist die Toleranz ein **zu messender** Parameter, nicht eine Konstante).

**E03-Relevanz:** Architektur 3 (Bounded Reorder with Watermark) wird als
`watermark = max_event_time_seen − Δw` implementiert; Δw = P99 der (empirischen oder synthetischen)
Delivery-Delays. Late-Drops jenseits des Fensters werden gezählt und als DIAG-Ereignis geliefert.

**Citation (DIN ISO 690):**
APACHE SOFTWARE FOUNDATION. Event Time and Watermarks / Generating Watermarks.
*Flink Documentation (stable)* [online]. Verfügbar unter:
https://nightlies.apache.org/flink/flink-docs-stable/docs/learn-flink/streaming_analytics/
und https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/event-time/generating_watermarks/
(Zugriff 2026-12-16, Such-Snippets; Volltextseite verweigerte automatisierten Zugriff — Snippet-Evidenz dokumentiert).

## R4 · Filter-Konsistenz: NIS / NEES, χ²-Tests

**Suche:** „normalized innovation squared NIS filter consistency chi-square test Kalman Bar-Shalom NEES"

**Befunde:**
- **NIS = ν^T S⁻¹ ν** ist χ²-verteilt mit n_z = dim(ν) Freiheitsgraden, wenn der Filter korrekt
  getunt ist; NIS prüft die Konsistenz der Innovation-Kovarianz S **ohne Ground-Truth**
  (praxisrelevant; NEES benötigt den wahren Zustand).
- NEES = (x − x̂)^T P⁻¹ (x − x̂) analog, χ² mit n_x Freiheitsgraden — nur in Simulation mit
  Ground-Truth auswertbar.
- Textbuchreferenz: Bar-Shalom, Li, Kirubarajan, *Estimation with Applications to Tracking and
  Navigation: Theory, Algorithms and Software*, Wiley, 2001.
- Aktuelle Forschung (arXiv 2512.18508; arXiv 2306.07225): NIS/NEES sind **nur** χ²-verteilt für
  korrekt getunte Schätzer; Gating verzerrt die NIS-Verteilung (Selection-Induced Contraction) —
  eine NIS-basierte Nachjustierung kann eine verzerrte Messrausch-Skala lernen.

**E03-Relevanz:** Der Auftrag fordert Innovation-Konsistenz NIS = ν^T·S⁻¹·ν. Designentscheidung
(ORAKEL-VORGABE, vor Ausführung fixiert): Konsistenzprüfung über **Fenster-NIS** —
Mittelwert und P95 der NIS pro Architektur, Akzeptanzfenster aus χ²-Quantilen
[χ²_{n_z,0.025}, χ²_{n_z,0.975}] bezogen auf den **Stichprobenmittelwert-Skalenfaktor**
(n_z/χ²-Ratio-Test), wegen bekannter Verzerrungseffekte (s. o.) wird nur der Grundlinien-Filter
(Architektur 2, Event-Time-Offline-Referenz) als Konsistenz-Referenz herangezogen.

**Citations (DIN ISO 690):**
1. BAR-SHALOM, Yaakov; LI, X.-Rong; KIRUBARAJAN, Thiagalingam. *Estimation with Applications to
   Tracking and Navigation: Theory, Algorithms and Software*. New York: Wiley, 2001.
2. Normalized Innovation Squared (NIS). *kalman-filter.com* [online].
   https://kalman-filter.com/normalized-innovation-squared/ (Zugriff 2026-12-16, Such-Snippets).
3. Selection-Induced Contraction of Innovation Statistics in Gated Kalman Filters. *arXiv* 2512.18508
   (Zugriff 2026-12-16, Such-Snippets).

## R5 · Square-Root UKF (Van Der Merwe & Wan)

**Suche:** „Van Der Merwe Wan 2001 square-root unscented Kalman filter Cholesky factor sigma points"

**Befunde:**
- **R. van der Merwe, E. A. Wan, „The Square-Root Unscented Kalman Filter for State and
  Parameter-Estimation", Proc. IEEE Int. Conf. on Acoustics, Speech and Signal Processing
  (ICASSP), 2001** (Oregon Graduate Institute). Aufwand der Matrix-Wurzel: ~(1/6)L³ pro Schritt
  via Cholesky; SR-Form propagiert/updatet den **Cholesky-Faktor S** (QR-Zerlegung der
  propagierten Sigma-Punkte + Cholesky-Update/Downdate) statt P direkt.
- Grundlagen: Julier & Uhlmann 1997 (Unscented Transformation); Wan & van der Merwe 2000
  („The Unscented Kalman Filter for Nonlinear Estimation", AS-SPCC Lake Louise).

**E03-Relevanz ( Entscheidend, Ausschlussgrund ):** Der SR-UKF benötigt ein **nichtlineares
Zustands- und Messmodell** (Sigma-Punkt-Propagation durch h(·) und f(·)) sowie einen
**unabhängigen Orakel-Vergleich**. Beides liegt NICHT in meiner Kustodie:
- Kein gerätetreues nichtlineares IMU-Fehlermodell (F2 = HOLD; Parser-Paket von AXIOM mit den
  eigentlichen T18-Daten NICHT in Kustodie → `NOT_VERIFIED`).
- Kein unabhängiges Ground-Truth-Orakel (keine Referenztrajektorie).
→ **SR-UKF-Validierung = NOT_EXECUTED.** Nur die *Linear-Referenz* (Architekturmodelle 1–4)
ist im Labor ausführbar und wird ausgeführt. Diese Trennung ist Auftragsbedingung.

**Citations (DIN ISO 690):**
1. VAN DER MERWE, Rudolph; WAN, Eric A. The Square-Root Unscented Kalman Filter for State and
   Parameter-Estimation. In: *Proceedings of the IEEE International Conference on Acoustics,
   Speech, and Signal Processing (ICASSP)*. IEEE, 2001.
2. JULIER, Simon J.; UHLMANN, Jeffrey K. A New Extension of the Kalman Filter to Nonlinear
   Systems. In: *Proc. AeroSense: 11th Int. Symp. on Aerospace/Defence Sensing, Simulation and
   Controls*. 1997.
3. WAN, Eric A.; VAN DER MERWE, Rudolph. The Unscented Kalman Filter for Nonlinear Estimation.
   In: *Proc. IEEE Symposium 2000 (AS-SPCC)*. Lake Louise, Alberta, Canada, 2000.

## R6 · Fixed-Lag-Smoothing / Replay-Linie (RTS)

**Suche:** „fixed-lag Kalman smoother RTS Rauch Tung Striebel out-of-sequence measurement replay fusion"

**Befunde:**
- RTS-Smoother (Rauch/Tung/Striebel 1965) als Fixed-Lag-Variante: Ringpuffer der letzten N
  Filterstufen, bei jedem Push RTS-Rückwärtsschritt über das Fenster (Implementierungsreferenz:
  minikalman-rs PR #96; Lehrbuch-Linie: Labbe, *Kalman and Bayesian Filters in Python*, Kap. 13).
- Kombination OOSM + RTS-Fixed-Lag in Multisensor-Tracking bestätigt:
  **Sensors 2018, 18(11), 4043, DOI 10.3390/s18114043** (Primärquelle per open_url verifiziert:
  Titel, Abstract, Keywords, Sektion 1 vollständig gelesen).
- General solution: „A General Solution for Update with Out-of-Sequence Measurements: The
  Augmented Fixed-Lag Smoother", AIAA SciTech 2016, DOI 10.2514/6.2016-1619.

**E03-Relevanz:** Architektur 4 (Fixed-lag Replay) wird als OOSM + fester Reorder-Puffer +
einmaliger RTS-artiger Rückwärtsschritt über das Fenster implementiert und gegen Architektur 3
(Bounded Reorder, Filter-forward-only) abgegrenzt. Erwartungshypothese (vor Ausführung):
Architektur 4 liefert niedrigere RMSE bei höherer Latenz und Speicherkosten O(L).

**Citations (DIN ISO 690):**
1. RAUCH, Herbert E.; TUNG, Frank; STRIEBEL, Charlotte T. Maximum likelihood estimates of linear
   dynamic systems. *AIAA Journal*. 1965, Bd. 3(8), S. 1445–1450.
2. Multisensor-Based Target-Tracking Algorithm with Out-of-Sequence-Measurements in Cluttered
   Environments. *Sensors*. 2018, Bd. 18(11), 4043. DOI 10.3390/s18114043 (Volltext geprüft per
   open_url am 2026-12-16).
3. A General Solution for Update with Out-of-Sequence Measurements: The Augmented Fixed-Lag
   Smoother. *AIAA SciTech Forum*. 2016. DOI 10.2514/6.2016-1619.

## R7 · Connector-Inventar und Nicht-Nutzung (Transparenz)

- **GitHub (`connector_github_app` / `gh` CLI):** genutzt — Transportgesetz-Lieferung der
  Ergebnis-Stacks (Draft-PRs #511/#512/#513 Vorgänger; dieser Return folgt demselben Pfad).
- **BigQuery (`connector_bigquery`):** **NICHT genutzt.** Grund: (a) Es gibt keinen bekannten,
  auftragsgemäß autorisierten BigQuery-Datensatz für die R52_2-Fragestellung; (b) Übertragung
  privater/unternehmensbezogener Daten in einen fremden Cloud-Dienst ist ohne ausdrückliche
  Operator-Freigabe nicht zulässig; (c) Die E03-Frage (Architekturvergleich auf synthetischen
  nach OPPO-Muster erzeugten Streams) benötigt keine Datenbankabfrage. → dokumentierte Nicht-Nutzung.
- **Web (`connector_web_search`):** genutzt, 6 dokumentierte Runden + 1 offene Primärquelle (R6),
  1 URL verweigerte automatisierten Zugriff (Flink-Doku) → als Snippet-Evidenz verzeichnet.
- **Notion / Atlassian / Mistral MCP:** keine auftragsrelevante Fähigkeit für E03; nicht genutzt.

## Offene Punkte (nicht lösbar in dieser Kustodie)

1. **T2-Semantik** (genaue Serializer-Bindung): OPEN — kann ohne AXIOMs versiegeltes Parser-Paket
   (SHA-256 `18a77a90…718be90`, nicht in Kustodie) nicht geschlossen werden.
2. **T18-IMU-Rohdaten:** 24.928 historische Datensätze sind in AXIOMs Kustodie; mein Return nutzt
   ausschließlich die von AXIOM veröffentlichten Aggregat-Statistiken (Median/P95/Max-Delays,
   Gap-Anzahlen, Reversal-Anzahl) als **Synthese-Parameter**. Direkte Nachrechnung auf Rohdaten:
   NOT_EXECUTED (Daten nicht in Kustodie).
3. **SR-UKF:** NOT_EXECUTED (fehlendes nichtlineares Modell + fehlendes Orakel), s. R5.
4. **MAIN_LOOPER_DURATION_LATE-Hypothese:** von R52_2_1 übernommen, kausal nicht bestätigt;
   hier nur als konkurrierende Hypothese H-B geführt (s. FALSIFICATION_DESIGNS.json).
