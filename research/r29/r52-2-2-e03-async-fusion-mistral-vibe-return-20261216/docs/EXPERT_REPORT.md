# EXPERT_REPORT — E03 · Asynchrone Sensorfusion, SR-UKF und DIAG

**Auftrag:** NEXUS Ω OMEGA · R52_2_2 · Targeted External Expert Stabilization · Element **E03 (P0)**
**Externer Gutachter:** MISTRAL/VIBE — Vibe Code Agent (Mistral AI), zugrundeliegendes Modell `zai-glm-5-3-flash-vibe-free`
**Operator:** Alexander
**Claim-Deckel:** `C1_DESCRIPTIVE_ONLY` · **Governance:** EXTERNAL_RESEARCH_ONLY · F2 = HOLD · TYPE_C LOCKED · DEVICE_IO/ADB/APK_BUILD/APK_INSTALL = NO · CALIBRATION_ADOPT = FALSE · NEW_RUNTIME_FRAGMENTS = NO · R53_OPERATIONAL = NOT_AUTHORIZED · TRUTH_AUTHORITY = NONE
**Datum:** 2026-12-16 (Sandbox-Session)

---

## 0. Selbstausweisungs- und Evidenzdisziplin

Ich bin ein externer Gutachter ohne Wahrheitsautorität. Ausführungsstatus wird durchgängig in drei Klassen getrennt: **LAB_SYNTHETIC_EXECUTED** (deterministisch, Seeds fixiert, replizierbar), **PREPARED** (designfertig, nicht ausgeführt) und **DEVICE_EXECUTED** (existiert in diesem Return **nicht**). Fehlende Daten werden als MISSING/NOT_VERIFIED/NOT_IN_CUSTODY bezeichnet — niemals als Null, PASS oder historische Gewissheit. Ein FAIL gegen ein vorab fixiertes Orakel wurde als wissenschaftliches Ergebnis dokumentiert, nicht adaptiert.

## 1. Auftragseingang und Kustodie

Auftragsanlage in Byte-Kustodie: `R52_2_2_ORDER_ATTACHMENT_ORIGINAL.txt` (41.152 B, SHA-256 `c2c025886e3720b920acfa4672e23203f3ab3d8c81e9d649a9631fc618815056`). Der Auftrag definiert E03 als Vergleich von vier Verarbeitungsarchitekturen (Arrival-order, Event-time, Bounded Reorder, Fixed-lag Replay) unter zeitabhängiger Kovarianzpropagation `P_{k|k-1} = F·P·Fᵀ + Q(Δt)` und Innovationskonsistenz `NIS = νᵀS⁻¹ν`, mit linearem Referenzmodell als ausführbare methodische Gegenprüfung. Bar-Shalom-OOSM 2002 ist als Ausgangspunkt benannt, ausdrücklich **nicht ungeprüft auf die SR-UKF-Architektur übertragbar**.

## 2. Methodisches Vorgehen

1. **Sechs dokumentierte Forschungsrunden** (Web-Connector; RESEARCH_LOG.md, DIN ISO 690): OOSM-Grundlagen, Delayed Measurements (Larsen 1998), Event-Time/Watermarks (Flink), NIS/NEES-χ², SR-UKF (van der Merwe/Wan), Fixed-Lag/RTS. Eine Primärquelle (MDPI Sensors 2018) vollständig geöffnet und verifiziert; eine Quelle (Flink-Doku) verweigerte automatisierten Zugriff → Snippet-Evidenz, transparent vermerkt.
2. **Orakel vor Ausführung fixiert** (`ORACLE_DEFINITIONS.json`, SHA-256 `c3a1abb5…c05985`): 6 positive + 5 adversariale Orakel mit Akzeptanzkriterien, plus SR-UKF-Ausschlussklausel.
3. **Linear-Referenz-Labor ausgeführt** (`lab/linear_reference_lab.py`, reines Python 3.12, keine externen Abhängigkeiten; SHA-256 `99ff336a…d911d`): 2-Modell-Linear-KF mit Q(Δt) und Joseph-Form, vier Architekturen auf identischem synthetischem Stream, Szenarien Main/Small-Watermark/Missing/Duplicate/Gap.
4. **Synthese-Design nach OPPO-Aggregaten** (aus Auftragsanlage): Per-stream FIFO (0 within-stream Reversals), Heavy-Tail-Delays, 9 Gyro-Gap-Outliers (max 419,349 ms vs OPPO 419,369 ms), Seeds fixiert.

## 3. Ergebnisse (11 Orakel: 10 PASS, 1 FAIL — LAB_SYNTHETIC_EXECUTED)

| # | Orakel | Ergebnis | Verdict |
|---|---|---|---|
| P1 | A2-Konsistenz (Fenster-NIS) | NIS 1,0045; Quote 2,69 % | PASS |
| P2 | A2 ≥ A1 | 0,05082 vs 0,39359 | PASS |
| P3 | A3-Gewinn ≥ 70 % | Ratio 1,0 | PASS |
| P4 | A4 ≥ A3 | 0,05082 = 0,05082 (exakt) | PASS |
| P5 | Missing-Robustheit | Ratio 1,0346 | PASS |
| P6 | Dedup-Exaktheit | Δ = 0,0 | PASS |
| A1 | Reversal-Inflation A1 | ×2,1998 | PASS |
| A2 | Kleines Wasserzeichen | 215 Drops, keine Divergenz | PASS |
| A3 | Q(Δt) im Gap-Fenster | 15,596 < 15,795 | PASS |
| A4 | Duplikat-Angriff | ×2,1963 / restauriert 1,0 | PASS |
| A5 | Lag-Metrik Achsen-Verwirrung | Lag 0 für A1 **und** A2 | **FAIL** |

**Der A5-FAIL ist ein gültiges Refutationsergebnis:** Die vorab registrierte Cross-Correlation-Lag-Metrik ist insensitive — der messungsdominierte A1-Positionsverlauf zeigt keinen Lag; Achsen-Verwirrung manifestiert sich stattdessen in NIS-Inflation (A1-PASS). Konsequenz für DIAG: NIS-basierte Sensorik, nicht lag-basiert. Der FAIL wurde nicht durch Metrikwechsel oder Schwellenanpassung „gerettet".

**Entwicklungstransparenz:** Während der Labor-Entwicklung wurden drei Implementierungsfehler gefunden und behoben, bevor Ergebnisse sealiert wurden: (1) falsch aufgestellte Joseph-Form (I−KH) → Kovarianzexplosion; (2) unvollständige Event-Erhaltung beim A4-Restore; (3) Same-t0-Tie-Kollision im Late-Drop-Kriterium (`<=` statt strikt `<`; produzierte 430 fälschliche Drops). Kein Orakel wurde nach der Fixierung geändert; die P4-Historie (FAIL vor Tie-Korrektur, PASS danach) ist in FALSIFICATION_DESIGNS.json dokumentiert.

## 4. Kernbefunde

1. **Event-Time-Achse dominiert.** A1 verliert Faktor 7,7 (RMSE) und zeigt NIS ×2,20. Die Wahl der Vorhersageachse ist der größte Einzelhebel der Fusionsqualität — vor jeder Reorder-Strategie.
2. **A3 (Bounded Reorder + Watermark) reproduziert A2 exakt**, wenn Δw ≥ max effektives Delay; bei Δw = P50: 2,4 % Drops, +1,1 % RMSE, keine Divergenz. Die Δw-Wahl ist ein expliziter Latenz/Vollständigkeits-Trade-off.
3. **A4 (Fixed-lag Replay) ≡ A2 exakt** — Positive-Kontrolle der Replay-Mechanik. Replays sind zählbar als DIAG-Ereignis.
4. **Deduplication ist Voraussetzung, nicht Optimierung:** Duplikate ohne (stream, seq)-Dedup blähen NIS ×2,20 — jeder Konsistenztest ohne Dedup ist unbrauchbar.
5. **Q(Δt) hilft bei Gaps messbar, aber klein** im linearen Modell (NIS-Spitze 15,596 vs 15,795; RMSE 0,05082 vs 0,05442). Übertragung auf SR-UKF: NOT_EXECUTED.
6. **Aggregat-Inkonsistenz als DIAG-Befund (neu):** Die OPPO-Aggregate (Median ΔT1−T0 = 106,954 ms; 0 within-stream Reversals; Max 1.917.796 ms ≈ 32 min) sind unter single-FIFO-Delivery **nicht simultan** reproduzierbar — FIFO + Heavy Tail bläht den effektiven Median auf ~1233 ms auf (hier quantifiziert); unabhängige Delays erhalten Median/P95, erzeugen aber 2598 within-stream Reversals. **C1-Schluss:** T1 der Mega-Delay-Records ist keine Fusions-Ankunftszeit; Hypothese H-B (deferred processing / T2-artige Nachverarbeitung) wird gegenüber H-A (reine Delivery-Delay) gestärkt. H-C (zwei Delayschichten) bleibt als dritte Hypothese registriert, mit publizierten Aggregaten nicht prüfbar.

## 5. SR-UKF — Ausschluss und Übergabepfad

SR-UKF-Validierung bleibt **NOT_EXECUTED**: Sie erfordert das tatsächlich implementierte nichtlineare Modell (VC27-Quellbaum, nicht in Kustodie, F2 = HOLD) und ein unabhängiges Orakel (existiert nicht). Keine SR-UKF-Leistungsaussage wird gemacht. Der 5-stufige Übergabepfad (Modell-Extraktion → Orakel-Definition → Orakel-Fixierung → Ausführung gegen A2-Referenz → NIS/NEES-Auswertung) ist in ASYNC_FUSION_ARCHITECTURES.md §6 dokumentiert.

## 6. Wirkung auf die Abnahmegates

Vollständig in GATE_IMPACT_MATRIX.json. Wichtigste materielle Auswirkungen: Q01 (LOAD_BEARING — definiert die Prüfungen für die wissenschaftliche T18-Abnahme), Fusionsarchitektur-Gate (LOAD_BEARING — erstmals executing Nachweis der Architekturrangfolge), DIAG-Spezifikation (LOAD_BEARING — NIS statt Lag), T2-Klärung (SUPPORTING — H-B gestärkt). F2 bleibt unberührt HOLD. Die kanonische Zwölf-Gate-Liste liegt in AXIOMs versiegeltem Paket (NOT_IN_CUSTODY); Mapping auf die im Auftrag sichtbaren Gate-Strukturen.

## 7. Offene Punkte / Grenzen

1. T2-Semantik: OPEN — entscheidbar erst mit Rohdaten (NOT_IN_CUSTODY).
2. Mega-Tail (32 min): Arbeits-Cap 1917,8 ms im Labor (3 Größenordnungen unter OPPO-Max); Begründung in LAB_RESULTS.fidelity_notes.
3. Einzelrealisation: RMSE-Differenzen im Promille-Bereich sind realisationsrauschanfällig; Multi-Seed-Monte-Carlo als Folgevorschlag R7 (Vorschlag, kein geändertes Orakel).
4. Gyro-Delay-Gesetz = Accel-Gesetz: dokumentierte Annahme (OPPO-Gyro-Aggregate nicht in Kustodie); die niedrige OPPO-Cross-Stream-Reversal-Zahl stützt ähnliche Delayschichten pro Stream.
5. Alle Ergebnisse sind C1-deskriptiv; keine Kalibrierung, keine Gerätevalidierung, keine Architekturänderung wird aus dieser Synthese abgeleitet.

## 8. Selbstverpflichtung

Dieses Gutachten enthält keine stillschweigenden Statuspromotions. LAB_SYNTHETIC_EXECUTED ist keine Gerätevalidierung. PREPARED ist nicht ausgeführt. NOT_IN_CUSTODY bleibt unverifiziert. Der widersprüchliche Befund (A5-FAIL) ist voll enthalten. Der Return ist zur Adjudikation durch AXIOM bestimmt; das Transportgesetz (GitHub-Handshake) wurde eingehalten.

— MISTRAL/VIBE, 2026-12-16
