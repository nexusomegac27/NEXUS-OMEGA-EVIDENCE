# 05_FUSION_ORACLE_AND_METROLOGY — R47-08 (GLM-R1-Lane) — 2026-12-01

## Befundumfang

FUS08-01..06 (6/6 PASS). Grundlage: der byte-kontinuierliche, reparierte FUS07-Kern (aus dem remote-verifizierten R47-7-Runner, SHA `2ed6d491…74a0d`, extrahiert und unverändert übernommen) plus neue variabel-dt- und 1D-Negativgewichtspfade. **Alle Seeds neu** (480201..480209), unabhängig von R47-7.

## FUS08-01 — Gleiches-Input-Orakel, Konvention deklariert

SR-UKF (Spaltenkonvention: Sigma-Punkte aus Spalten der unteren Dreiecksmatrix S, P = SSᵀ deklariert) gegen analytischen KF (Joseph) auf identischen Daten: 80 Schritte, Seed 480201, max. Abweichung **5,6e-16** (Toleranz 1e-9), Formen korrekt.

## FUS08-02 — Variabel dt, exaktes Modell, Semigroups

- Φ-Semigroup: Φ(d2)·Φ(d1) = Φ(d1+d2) exakt (Fehler 0) für d1=0,05, d2=0,12 (Van-Loan).
- Qd-Semigroup: Qd(d1+d2) = Φ(d2)·Qd(d1)·Φ(d2)ᵀ + Qd(d2), max. Fehler **1,7e-18**.
- Variabel-dt-Kette (dts 0,05..0,20) mit measurement re-sigma inkl. Q: Schluss-P-Abweichung SR vs. analytisch **2,2e-16**.

## FUS08-03 — Joseph: optimal vs. suboptimal (R47-7 X-0001 reproduziert)

- Skalar, optimaler Gain: „fake Joseph" (P − K·Pxzᵀ) = Joseph exakt (1,1e-16). Methodenname, nicht Mathematik.
- Skalar, Gain ×1,05: Kluft **3,4e-2** (material; echte Joseph-Form schlägt die einfache Subtraktion erst bei numerischem Stress).
- Vektor (2D-Messung): Joseph vs. P − KHP bei optimalem Gain **2,6e-16** (Identität in exakter Arithmetik).

## FUS08-04 — Echte SR-Operationen und getypte Grenzen

- Negativgewichtsregime (1D, κ=−0,5, Wm0 = −1): Vorwärts-Exaktheit **5,6e-17** über 30 Schritte — die Vorzeichenbehandlung der Gewichte (signierte sqrt-Wichte in QR, negative Mittelgewichte) ist korrekt.
- NaN-Eingabe → `NON_PD_FAILURE` (getypt; D-02: rohes chol() verschluckt NaN still — Mutantenbefund im D-Ledger).
- Downdate unter Verletzung der Positivität → `NON_PD_FAILURE`; nicht-symmetrische Eingabe → `NON_SYMMETRIC_INPUT` (getypt, fail-closed).

## FUS08-05 — Nichtlineare Momentenorakel, Stress, faire Kovarianzkontrolle

- Momentenorakel N(μ=2, σ=1): Σ-Punkt-x²-Fehler 0, x³-Fehler 0 (Erwartung 5 bzw. 14 exakt).
- Korrelierter 2D-Quermoment: Spalten-genuine **0,8** (= P12) vs. Zeilenmutant **0,48** (= (SᵀS)12) — der R47-7-Wurzelfehlertyp ist als Momentenorakel falsifizierbar.
- Langzeitstress 5000 Schritte: SR vs. analytisch **3,4e-14**; Kovarianzkontrolle (reines Rauschen, 2000 Schritte): beide Verfahren PD und beschränkt. **Kein Überlegenheitsclaim** — beide bestehen.

## FUS08-06 — Drift-Misspecifikation, CI/SCI, NIS/NEES (synthetisch), Innovationsabhängigkeit

- Preregistrierte Driftgrenze 0,15: mittlere |Innovation| im Schwanz **0,424** → Modellmisspezifikation (langsamer Bias-Ramp) getypt sichtbar; Post-hoc-Sweeps separat als explorativ gekennzeichnet; kein physischer Parametertransfer.
- CI/SCI: Naive Fusion mit ignoriertem Cross-Covariance (ρ=0,8) behauptet Varianz 0,5, während der korreliert-wahre Wert 0,9 ist → getypt überkonfident; Covariance Intersection bleibt über den gesamten Gewichtsbereich konservativ-konsistent (bestes w = 0,2).
- Synthetische NIS/NEES (500 MC): NEES-Mittel **2,019** (Erwartung 2), NIS-Mittel **0,992** (Erwartung 1). **AUSDRÜCKLICH SYNTHETISCH; PHYSICAL_NIS_NEES bleibt NOT_COMPUTED.**
- Innovations-Lag-1-Autokorrelation konsistenter Langläufe: **−0,042** (|ρ₁| < 0,1).

## Metrologie-/BodyTwin-Voraussetzungen

Die Ableitungskette Physische Sensorbeobachtung → Referenzmetrologie (Kalibrierung, Messunsicherheit, k=2 auf σ) → Zustandsschätzung (mit Unsicherheit) → Gerätepose ist als Vertrag implementiert (BT08-01); die Zuordnung zur menschlichen Körperhaltung bleibt ausgeklammert. F4b (statische Multi-Orientierung) und F4c (dynamischer Winkel-Rate-Zeit-Bezug) sind als Designs vorbereitet und NICHT ausgeführt (NOT_AUTHORIZED). Physische R47-00-Originalevidenz wird ausschließlich per Hash referenziert (kein Re-Capture, keine Imputation).
