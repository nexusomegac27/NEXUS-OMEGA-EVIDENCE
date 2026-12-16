# IMPLEMENTATION_RECOMMENDATIONS_CURSOR — E03

Konkrete, minimal-invasive Implementierungsempfehlungen für Cursor. Alle Empfehlungen sind **C1-deskriptiv** und ändern nichts am VC27-Fundament ohne AXIOM-Adjudikation. Keine dieser Empfehlungen beruht auf Geräteausführung (DEVICE_EXECUTED existiert in diesem Return nicht).

---

## R1 — Event-Time-Achse als alleinige Vorhersageachse (höchste Priorität)

**Befund:** A1 (Ankunftsachse) verliert Faktor 7,7 im RMSE und zeigt NIS-Inflation ×2,20 gegen die Event-Time-Referenz. Die Event-Time-Achse ist der dominante Faktor der Fusionsqualität.

**Empfehlung:**
- Fusionsfilter exclusiv mit `Δt = T0_k − T0_{k-1}` speisen (`P_{k|k-1} = F(Δt)·P·F(Δt)ᵀ + Q(Δt)`).
- `T1` und `T2` NIEMALS in die Prädiktion mischen; sie sind Diagnosefelder.
- Im DIAG-Sensor: Schwellwertüberwachung auf `T2 − T1` (Semantik offen) und `T1 − T0` getrennt je Stream.

## R2 — NIS-basierte DIAG-Sensorik statt Lag-basiert (Orakel A5 FAIL)

**Befund:** Die vorab registrierte Cross-Correlation-Lag-Metrik ist insensitive (A1 wie A2: Lag 0); NIS-Inflation detektiert Achsen-Verwirrung zuverlässig (×2,20).

**Empfehlung:**
- Per-Stream rollierendes NIS-Fenster (Fenster ≥ 128 Updates): `NIS = νᵀS⁻¹ν`, Alarm bei Mittelwert außerhalb [0,85; 1,25] oder Überschreitungsquote (χ²(1)-97.5 % = 5,024) > 10 %.
- Alarmereignis mit Kontext: Stream, Sequenznummer, T0, T1, T2, `Δt`-Wert — kein Rohzustandsdump (kein neues Runtime-Fragment).

## R3 — Bounded Reorder mit Watermark als Online-Strategie (A3)

**Befund:** A3 = A2 exakt, sobald `Δw ≥` max effektives Delay; bei `Δw = P50` 2,4 % Drops bei +1,1 % RMSE, keine Divergenz.

**Empfehlung:**
- Pro Stream ein Reorder-Puffer, gemischter Watermark: `wm = max(T0 gesehen über alle Streams) − Δw`.
- `Δw` konfigurierbar, Default = P99 der *empirischen* Delay-Verteilung des jeweiligen Geräts (adaptive Schätzung, nicht Festwert; Flink-Bounded-Out-of-Orderness-Semantik).
- Late-Event (`T0 < zuletzt verarbeitetes wm` strikt): Drop + DIAG-Zähler + NIS-neutrales Protokollereignis (kein Update).
- **Same-t0-Ties**: Events verschiedener Streams mit identischem T0 sind NICHT late (Gemessene Lektion: `<=`-Vergleich droppte 430 fälschliche Ties — strikter Vergleich `<` verwenden).

## R4 — Deduplication über (stream, seq) VOR jedem Konsistenztest

**Befund:** 5 % Duplikate ohne Dedup: NIS-Inflation ×2,20 — jeder NIS-Test ist ohne Dedup unbrauchbar. Mit Dedup: exakte Restaurierung (Δ = 0).

**Empfehlung:**
- Dedup-Key `(sensor_type, session_id, seq)` vor Pufferung; zweite Kopie = DIAG-Zählerereignis `DUPLICATE_SUPPRESSED`.
- Sequenzüberlauf (signed 32-bit wrap) explizit behandeln: Key auf `(session, seq)` mit Sessionwechsel-Erkennung.

## R5 — Gap-Handling über Q(Δt), nicht über künstliche Messungen

**Befund:** Q(Δt) begrenzt NIS-Spitzen in den 9 Gap-Outliern (15,596 vs 15,795; RMSE 0,05082 vs 0,05442). Effekt klein aber konsistent Richtung richtig.

**Empfehlung:**
- Kein Interpolieren/Faken von Messungen in Gaps; reine Q(Δt)-Propagaton über die Lücke.
- Gap > Schwellwert (z. B. 20× Regular-Intervall): DIAG-Ereignis `T0_GAP_OUTLIER` mit `gap_ms`, danach Filter einfach weiterpropagieren.

## R6 — Fixed-lag Replay nur mit exakter Fensterrekonstruktion

**Befund:** A4 ≡ A2 exakt — Replay-Mechanik rekonstruiert die Offline-Referenz bitgenau, WENN (a) Events im Fenster gehalten werden und (b) beim Restore **alle** gehaltenen Events nach dem Restore-Punkt reprozessiert werden (Fehlerklasse: verlorene Events beim Restore — im Labor gefunden und behoben, siehe FALSIFICATION_DESIGNS P4-History).

**Empfehlung:**
- Falls A4 implementiert wird: Ringpuffer `(t0, x, P)` + Eventliste des Horizonts; Restore = Zustand vor OOSM-t0, Reprozess = **komplette** Eventliste danach. Unit-Test: A4(Einzelstrom) ≡ A2(Einzelstrom) exakt (differenzielles Testorakel, Δ = 0).
- Ohne diesen Test kein A4-Release.

## R7 — Multi-Seed-Monte-Carlo vor Schwellen-Finalisierung

**Befund:** RMSE-Differenzen im Promille-Bereich (A3/A4 vs A2) sind Einzelrealisationsrauschen (Tie-Ordnung allein verschob RMSE um 7 %).

**Empfehlung:** Vor Fixierung von `Δw`-Defaults und Alarm thresholds: ≥ 100 Seeds, Perzentilbänder für RMSE/NIS je Architektur. Orakel-Thresholds aus Bandmitte+Rands ableiten, NICHT aus Einzelrealisation. (Nachtrag zu ORACLE_DEFINITIONS: Vorschlag, keine geänderte Orakel.)

## R8 — Was Cursor NICHT tun soll

- Keine SR-UKF-Änderung ohne nichtlineares Modell + Orakel (NOT_EXECUTED-Status bleibt).
- Keine Kalibrierwerte aus Laborsynthese ableiten (`CALIBRATION_ADOPT = FALSE`).
- Kein neues Runtime-Fragment; alle Änderungen als DIAG-Sensorik + Puffer-Logik im bestehenden Pfad.
- Kein Bauen/Installieren (DEVICE_IO/ADB/APK = NO).
