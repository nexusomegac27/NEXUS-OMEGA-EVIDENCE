# ASYNC_FUSION_ARCHITECTURES — E03 · Vergleich vier Verarbeitungsarchitekturen

- **Auftrag:** R52_2_2 / E03 (P0) — Asynchrone Sensorfusion, SR-UKF und DIAG
- **Gutachter:** MISTRAL/VIBE · Claim-Deckel `C1_DESCRIPTIVE_ONLY`
- **Ausführungsstatus:** Linear-Referenz = **LAB_SYNTHETIC_EXECUTED**; SR-UKF = **NOT_EXECUTED** (kein nichtlineares Modell, kein unabhängiges Orakel in Kustodie)
- **Orakel:** `ORACLE_DEFINITIONS.json` (vor erster Ausführung fixiert) · **Ergebnisse:** `LAB_RESULTS_E03.json` · Lab-Code: `lab/linear_reference_lab.py` (SHA-256 `99ff336a5ca4da6743f60e0e1b5ac7da8211e14a4f60cf549303cfdf11ed911d`)

---

## 1. Gemeinsames lineares Referenzmodell (ausführbar, ausgeführt)

Zustand x = [p, v]ᵀ (Position, Geschwindigkeit, 1 Achse), n_x = 2.

**Prädiktion mit zeitabhängiger Kovarianzpropagation (Auftragsforderung):**

```
x_k|k-1 = F(Δt) · x_k-1|k-1,        F(Δt) = [[1, Δt],[0, 1]]
P_k|k-1 = F(Δt) · P · F(Δt)ᵀ + Q(Δt)
Q(Δt)   = q · [[Δt³/3, Δt²/2],[Δt²/2, Δt]]     (kontinuierliches weißes Rauschen der Beschleunigung, Spektraldichte q)
```

**Update / Innovation:**

```
ν_k = z_k − H·x_k|k-1,   H = [1, 0]
S_k = H·P_k|k-1·Hᵀ + R,  R = σ_z²
NIS_k = ν_kᵀ · S_k⁻¹ · ν_k          (n_z = 1 → NIS ~ χ²(1) bei korrektem Tuning; 97.5 %-Quantil = 5,024)
K_k = P_k|k-1·Hᵀ·S_k⁻¹,  Joseph-Form für P-Update (numerische Stabilität)
```

Die Δt-Werte sind **Differenzen der Event-Times (T0)** — nicht der Ankunftszeiten (T1). Das ist die zentrale methodische Weichenstellung; A1 verletzt sie absichtlich als Diagnose-Baseline.

## 2. Die vier Architekturen

### A1 — Arrival-order (Baseline, „wie nicht")

Verarbeitung in **Empfangsreihenfolge (T1)**; Prädiktions-Δt aus Ankunftsabständen. Event-Time wird ignoriert.

- Komplexität O(1) Speicher, O(1) pro Event.
- **Diagnosewert:** quantifiziert die Verzerrung, wenn die T1-Achse die T0-Achse ersetzt.

### A2 — Event-time Offline-Referenz

Vollständige Sortierung **aller** Events nach T0, dann Filter mit exakten Δt = T0-Differenzen.

- O(N log N), kein Echtzeitpfad. **Referenz-Orakel für Konsistenz (P1)**: repräsentiert die bestmögliche Verarbeitung der *selben* Datenmenge.

### A3 — Bounded Reorder with Watermark

Online-Puffer; **Watermark = max(T0 gesehen) − Δw** (Apache-Flink-Semantik, bounded-out-of-orderness). Freigabe aller gepufferten Events mit T0 ≤ Watermark in T0-Reihenfolge. Ein Event mit T0 **strikt unter** dem bereits verarbeiteten Wasserzeichen ist *late* → Drop + DIAG-Zählereignis.

- Δw-Wahl: Hauptszenerio Δw = P99 der synthetischen Delays; adversarial Δw = P50.
- Speicher O(Δw / E[Δt]); Latenz ≥ Δw.

### A4 — Fixed-lag Replay

Wie A3, zusätzlich ein Replay-Horizont L: Filterhistorie (t0, x, P) pro Schritt wird gehalten. Ein verspätetes OOSM mit t0 > Watermark − L löst **exakte Wiederholung im Fenster** aus: Wiederherstellung des Zustands vor t0, Neuprozessierung aller gehaltenen Events danach (in T0-Reihenfolge). Events älter als der Horizont: Drop + DIAG-Zähler.

- Speicher O(L / E[Δt] · Zustand + Eventpuffer); Replays zählbar als DIAG-Ereignis.

## 3. Synthetischer Stream (Muster-Treue zu den OPPO-Aggregaten von R52_2_1)

Erzeugt von `gen_stream`/`gen_ground_truth`, Seeds fixiert (424242-Domäne), **vor** Ausführung registriert:

| Eigenschaft | OPPO-Referenz (AXIOM, R52_2_1) | Synthese (sealiert) | Bewertung |
|---|---|---|---|
| Within-stream T0-Reversals | 0 | **0** (per-stream FIFO erzwungen) | Muster-treu |
| Cross-stream T0-Reversals | 157 | **159** | Muster-treu (deskriptiv) |
| Gyro T0-Gap-Outliers | 9 (max 419,369 ms) | **9** (max 419,349 ms) | Muster-treu |
| Accel-Delay Median | 106,954 ms | 105,4 ms (Rohzug), **1233,5 ms effektiv** (FIFO-geprüft) | **Abweichung — siehe § 5** |
| Accel-Delay P95 | 913,510 ms | 919,5 ms (Rohzug), 1857,9 ms effektiv | Abweichung (dgl.) |
| Accel-Delay Max | **1.917.796 ms (~32 min)** | 1917,8 ms (Cap) | **3 Größenordnungen — H-B** |

## 4. Ergebnisse (LAB_SYNTHETIC_EXECUTED, Hauptszenerio)

| Metrik | A1 Arrival | A2 Referenz | A3 Bounded Reorder (Δw=P99) | A4 Fixed-lag Replay (L=300 ms) |
|---|---|---|---|---|
| RMSE Position | 0,39359 | **0,05082** | 0,05082 | 0,05082 |
| NIS-Mittel | 2,2097 | **1,0045** | 1,0045 | 1,0045 |
| NIS > 5,024 (Anteil) | 13,17 % | 2,69 % | 2,69 % | 2,69 % |
| Late-Drops | — | — | 97 | 0 |
| Replays | — | — | — | 0 |
| Effective time-axis error (Median) | 1266,4 ms | 0 | 0 | 0 |

**Adversarial (Δw = P50 = 1233,5 ms):** A3 droppt 215 Events, RMSE 0,05140 (+1,1 %), **keine Divergenz** (Orakel A2 PASS). Late-Drops werden als DIAG-Zähler geliefert — der Gewinn von Δw-Verkleinerung (Latenz) ist hier gering, der Verlust an Vollständigkeit messbar.

**Weitere Szenarien:** Fehlend 10 %: RMSE 0,05258 (+3,5 %, P5 PASS). Duplikate 5 % ohne Dedup: NIS-Mittel 1,5696→2,1963 (Inflation ×2,20); mit Sequenz-Dedup exakt Referenzrestaurierung (Δ=0, P6/A4 PASS). Gaps: Q(Δt) begrenzt die NIS-Spitzen im Gap-Fenster (15,596 vs 15,795 konstantes Q) und RMSE 0,05082 vs 0,05442 — zeitabhängige Q-Propagation ist im linearen Modell **messbar, aber klein**.

## 5. Kernbefunde (C1, deskriptiv)

1. **Architekturrangfolge im linearen Referenzmodell:** A2 = A3 = A4 (identisch, wenn Δw ≥ max effektives Delay bzw. Replay den Horizont abdeckt) ≫ A1. A1 verliert Faktor **7,7 im RMSE** (0,39359 vs 0,05082) und zeigt NIS-Inflation ×2,20 (Orakel A1 PASS). Die Event-Time-Achse ist der dominante Faktor — nicht die Reorder-Strategie.
2. **Wasserzeichen-Ökonomie:** Δw = P99 der OPPO-artigen Heavy-Tail-Delays bedeutet ≥ ~1,9 s End-to-End-Latenz für 100 % Vollständigkeit; Δw = P50 kostet 215/9000 Events (2,4 %) bei +1,1 % RMSE. Die Δw-Wahl ist ein expliziter Latenz/Vollständigkeits-Trade-off (Flink-Semantik bestätigt), kein freier Parameter.
3. **A4 ≡ A2 exakt** (RMSE identisch bis 5 Dezimalen): In-Fenster-Replay rekonstruiert die Offline-Referenz fehlerfrei — das ist die **Positive-Kontrolle** der Replay-Mechanik. Die vorab registrierte Hypothese „A4 ≤ A3·1,05" (P4) war im ersten Durchlauf gegen eine ältere A3-Version FAIL und ist nach Tie-Korrektur als Gleichheit PASS; die Aussagekraft von RMSE-Differenzen im Promille-Bereich ist bei Einzelrealisation begrenzt → Multi-Seed-Monte-Carlo als Folgevorschlag.
4. **Aggregat-Inkonsistenz als DIAG-Befund:** Die von AXIOM publizierten OPPO-Aggregate (Median ΔT1−T0 ≈ 107 ms **und** 0 within-stream Reversals **und** Max 1,92 Mio. ms) sind unter einem single-FIFO-Delivery-Modell **nicht gleichzeitig** reproduzierbar: FIFO + Heavy Tail bläht den effektiven Median auf ~1233 ms auf (hier gemessen); unabhängige Delays reproduzieren Median/P95, erzeugen aber 2598 within-stream Reversals (OPPO: 0). **Schlussfolgerung (C1):** T1 der Mega-Delay-Records kann nicht die Ankunftszeit in die Fusionspipeline sein — das stützt die Hypothese **H-B (deferred processing / T2-artige Nachverarbeitung, Session-Teardown)** gegenüber H-A (reine Übertragungsverzögerung). Adjudikation erfordert Rohdaten (NOT_IN_CUSTODY).
5. **NIS ist der sensitive Detektor für Achsen-Verwirrung**, Positions-RMSE-Lag ist es nicht (Orakel A5 FAIL: Cross-Correlation-Lag 0 für A1 wie A2 — A1 ist messungsdominiert). DIAG-Sensorik soll NIS-basiert sein, nicht lag-basiert.
6. **Duplikate ohne Sequenzprüfung** sind ein realer Konsistenzangriff (NIS ×2,20); Deduplication über (stream, seq) stellt Bit-identische Restaurierung her (Δ = 0). Die T18-Sequenznummern (4 B signed) müssen dedupliziert werden, bevor irgendein NIS-Test Aussagekraft hat.

## 6. SR-UKF — Status und Übergabepfad

**NOT_EXECUTED, mit Begründung (keine Leistungsaussage):** Die SR-UKF-Form (van der Merwe & Wan 2001: QR-Zerlegung der propagierten Sigma-Punkte + Cholesky-Update/Downdate des Faktors S, s. RESEARCH_LOG R5) setzt ein **nichtlineares Zustands-/Messmodell** voraus. Das tatsächlich implementierte nichtlineare Modell liegt im VC27-Quellbaum (nicht in meiner Kustodie, F2 = HOLD), und ein **unabhängiges Orakel** (Referenztrajektorie) existiert nicht. Bar-Shalom-OOSM-Ergebnisse werden daher **nicht** auf die SR-UKF-Architektur übertragen (Auftragsbedingung).

**Übergabepfad (PREPARED, nicht ausgeführt):** (1) nichtlineares Modell h(·)/f(·) aus dem Quellbaum als reine Funktion extrahieren; (2) Orakel definieren (Wahrheitssimulation UND hardware-unabhängige Inversion); (3) Orakel vor Ausführung fixieren (wie hier geschehen); (4) SR-UKF gegen A2-Referenz auf denselben Streams; (5) NIS-Fenster-χ² plus NEES (nur Simulation). Erst nach (1)–(5) ist eine SR-UKF-Leistungsaussage zulässig — dann immer noch C1.

## 7. Quellen (Kurzfassung; Vollzitate mit DIN ISO 690 in SOURCE_LEDGER.json / RESEARCH_LOG.md)

- Bar-Shalom 2002, IEEE TAES 38(3):769–778 — OOSM exakte Lösung (Startpunkt, nicht übertragen).
- Larsen/Andersen/Ravn/Poulsen 1998, IEEE CDC 4:3972–3977, DOI 10.1109/CDC.1998.761918 — Delayed Measurements (Messungs-Extrapolation als Alternative zum Drop).
- Apache Flink Doku — Event Time / Bounded-Out-of-Orderness-Watermarks (A3-Semantik).
- Bar-Shalom/Li/Kirubarajan 2001 — NIS/NEES-χ²-Konsistenz.
- van der Merwe & Wan 2001 (ICASSP) — Square-Root UKF (nur Literatur-Evidenz, NOT_EXECUTED).
- Rauch/Tung/Striebel 1965; Sensors 2018 18(11):4043, DOI 10.3390/s18114043 (Volltext geprüft) — Fixed-Lag-Smoothing + OOSM.
