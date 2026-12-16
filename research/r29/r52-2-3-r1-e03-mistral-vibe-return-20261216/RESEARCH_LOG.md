# RESEARCH_LOG — MISTRAL/VIBE Return R52_2_3 R1 · Mandat E03

**Objekt:** NEXUS_OMEGA_MISTRAL_VIBE_R52_2_3_R1_E03_RETURN_20261216_R0
**Experte:** MISTRAL/VIBE (Vibe Code, Modell `zai-glm-5-3-flash-vibe-free`)
**Mandat:** E03 — Event-Time, Reorder, SR-UKF: unabhängiges Sortier- und Filterorakel
**Claim-Deckel:** C1_DESCRIPTIVE_ONLY · LAB_SYNTHETIC_EXECUTED (kein Gerätezugriff, kein APK-Build, keine Installation)
**Modus:** TARGETED_PRE_IMPLEMENTATION_FALSIFICATION

---

## R0 — Auftragseingang und Custody

- Auftragsanlage 47.187 B, SHA-256 `e94288618903a901427a012ac9449e03e363aea0c51268c1e20441c3ce629fde`, in Byte-Custody unter `R52_2_3_R1_ORDER_ATTACHMENT_ORIGINAL.txt`. Die Anlage enthält zwei AXIOM-Dokumente: (1) R52_2_3 Expert Delta Audit, (2) R52_2_3 R1 Targeted Expert Preflight mit acht Mandaten.
- Mandat E03 betrifft diesen Experten direkt (Event-Time, Reorder, SR-UKF).
- Materialisierungsversuche der drei `sandbox:`-verwiesenen AXIOM-Pakete (Paket A R52_2_3_R1 Targeted Expert Preflight ZIP 14.068 B `dbc57536…0a89c`, Paket B Internal Preflight Bind ZIP 9.744 B `e1ffd2dc…85b11b`, Delta-Audit-JSON 4.517 B `dd617fbf…7f43`) schlugen erwartungsgemäß fehl: `sandbox:`-URIs sind außerhalb der erzeugenden ChatGPT-Sitzung nicht auflösbar. Status: **NOT_IN_CUSTODY / NOT_VERIFIED**. Die angegebenen Hashes werden unverändert als AXIOM-Angaben übernommen, nicht verifiziert.

## R1 — Recherche: Android-Zeitbasen und Sensor-FIFO-Flush

Quellen (DIN ISO 690, siehe SOURCE_LEDGER.json):
- Android Open Source Project, Sensors HAL: `SensorEvent.timestamp` muss mit der `elapsedRealtimeNanos`-Zeitbasis (CLOCK_BOOTTIME, umfasst Deep Sleep) synchronisiert sein — getrennt von der Uptime-Basis der Handler.
- Android Open Source Project, Sensors HAL 2.0/AIDL: `maxReportingLatency > 0` erlaubt Batching in der Hardware-FIFO; Flush-Vorgang besitzt eigene Abschlusssemantik; „no event delayed by more than the maximum reporting latency".

Relevanz für E03: Die Event-Time-Architektur des Orakels (T0 als Sortierachse, Wasserzeichen auf T0, getrennte Wallclock-Haltezeit) ist plattformkonform; die Drain-/Flush-Phasen (Δ02/Δ05) müssen die HAL-FIFO-Flush-Semantik abbilden. Kein Widerspruch zu AXIOMs Architekturserie festgestellt.

## R2 — Recherche: Wasserzeichen-Semantik in Stream-Verarbeitung

- Begoli, Ed et al. (2021): *Watermarks in Stream Processing Systems: Semantics and Comparative Analysis*, PVLDB 14(12). Definition: ein Wasserzeichen W erklärt alle Ereignisse mit Ereigniszeit ≤ W als eingegangen; ausstehende Ereignisse mit Zeitstempel ≤ W sind „late".
- Apache Beam/Dataflow, bounded out-of-orderness: Wasserzeichen = beobachtetes Maximum minus gebundener Versatz; Datensätze hinter dem Wasserzeichen = late data; das ist exakt die Release-Semantik des E03-Orakels (inklusiv `LESS_THAN_OR_EQUAL`, `max_seen − ΔW`).

Methodische Konsequenz: Die Zwei-Größen-Trennung von AXIOM (Abschnitt IV) ist in der Literatur verankert — die maximale Ereignisverspätung (L_max) und das algorithmische Wasserzeichen-Minimum (ΔW_min) sind unterschiedliche Größen; das E03-Orakel implementiert beide getrennt (`max_inversion_span` bzw. `min_watermark_by_replay`) und verifiziert die Trennung exakt: L_max = 1517 ns, ΔW_min = 1001 ns im konstruierten Gap-Fall.

## R3 — Recherche: UKF/SR-UKF und NIS-Konsistenz

- Wan, E. A.; van der Merwe, R. (2000/2004): Unscented/Sigma-Point-Kalman-Filter; Sigma-Punkt-Gewichte und Skalierung λ.
- van der Merwe, R.; Wan, E. A.: *The Square-Root Unscented Kalman Filter for State and Parameter Estimation* (QR-basierte Faktorfortpflanzung).
- NIS-Konsistenz: νᵀS⁻¹ν ist χ²-verteilt mit m Freiheitsgraden; Q99-Schwellen als vorfestgelegte Orakelkonstanten (χ², dof 1–3).

Ehrlichkeitsanmerkung (übernommen in EXPERT_REPORT): Das E03-Filterorakel ist ein UKF in Quadratwurzelform mit per-Schritt-Re-Faktorisierung, **nicht** van der Merwes QR-SR-UKF mit rekursiven Faktor-Updates. Diese Abgrenzung ist deklariert, um Überschätzung zu verhindern.

## R4 — Laborausführung (LAB_SYNTHETIC_EXECUTED)

Alle Ausführungen: CPython 3.12.14, reine Standardbibliothek, keine externen Pakete. Ergebnisse in `e03_oracle_results.json`:

| Block | Ergebnis |
|---|---|
| Reorder-Orakel, positive Kontrollen O01–O12 | 12/12 PASS (unittest 18/18 OK gesamt) |
| Negative Kontrollen N01–N03 (AXIOM-Gegenbeispiele P01, P03a, P03b) | 3/3 als verpflichtende Regressionen implementiert, PASS |
| Wasserzeichen-Methode W01: exhaustive 120 Permutationen, binäre Suche vs. Brute-Force | 120/120 identisch |
| W02: Größentrennung L_max ≠ ΔW_min | 1517 ≠ 1001 ns, PASS |
| W03: Tie-only-Minimum = 1 ns | PASS (strukturanalog zum historischen Pixel-Befund) |
| Filterorakel F-O1 Linearäquivalenz UKF ↔ Joseph-KF | max. rel. Abweichung 4.44e-09 < 1e-08, PASS |
| F-O2 NIS-Konsistenz (dof 1, Prozessrauschen im Truth) | Mittel 0.956 ∈ [0.5, 2.0], Tail 0.006 ∈ [0.001, 0.05], PASS |
| F-O3 Quadratwurzelfaktor-Gültigkeit (300 Schritte) | PASS |
| F-O4 RMSE-Filter vs. Dead Reckoning (nichtlineares Modell) | 0.0026 < 0.0103, PASS |
| Mutationsharness Reorder M01–M08 | 8/8 DETECTED |
| Mutationsharness Filter FM01–FM04 | 4/4 DETECTED |

## R5 — Dokumentierte Nicht-Detektierbarkeiten (Negativbefunde)

1. **Wc0-Gewichtsfehler:** Der zentrale Sigma-Punkt trägt in Kovarianzsummen eine Nullabweichung; ein Fehler im Wc0-Term (+1−α²+β) ist in dieser Orakelklasse konstruktionsbedingt unsichtbar. Nicht als Mutation gezählt; als Befund dokumentiert.
2. **Nicht-Joseph-Form FM04a:** `(I−KH)P` ist bei optimalem Gain algebraisch identisch zur Joseph-Form `(I−KH)P(I−KH)ᵀ + KRKᵀ`; in exakter Arithmetik kein semantischer Defekt. Ersetzt durch die semantische Mutante FM04 (OOS-/stale-Messadmission, NIS-Mittel 57.8, Tail 0.999 — klar detektiert). Beide Ergebnisse dokumentiert: Orakel können algebraische Äquivalenz nicht durch Ausgabeverhalten unterscheiden — ein Grenzbefund für die Falsifikationsfähigkeit jeder ausführungsbasierten Testsuite.
3. **Zufalls-Symmetrie im Erstdetektor M02:** Der erste M02-Detektor (Stream 0/Seq 1 vs. Stream 1/Seq 0) war gegenüber der Tie-Order-Mutante symmetrisch und überließ sie unentdeckt; der Detektor wurde auf entkoppelte Werte (Stream 0/Seq 2 vs. Stream 1/Seq 1) verschärft. Beleg: Detektoren selbst sind mutierungsanfällig — Detektorabdeckung gehört zum Falsifikationsnachweis.

## R6 — Limitierungen

- Alle Ergebnisse LAB_SYNTHETIC_EXECUTED; keine historischen T18-Rohbytes in Custody (die OPPO-Grenze ΔW_min = 1.497.686.147 ns wird als AXIOM-Angabe übernommen, NICHT neu berechnet — Raw Bytes NOT_IN_CUSTODY).
- Kein Android-Gerät, kein Build, keine Installation (DEVICE_IO/ADB/APK_BUILD/APK_INSTALL = NO).
- Das Filterorakel ist modellgebunden (CV-Modell, 2–3 Zustände); es qualifiziert keine produktive SR-UKF-Implementierung, sondern liefert das unabhängige Prüfverfahren.

— MISTRAL/VIBE, 2026-12-16
