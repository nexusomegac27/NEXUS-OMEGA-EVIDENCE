# R47-01 GLM R1 — Empirische Modell- und Unsicherheitsgrenzen

OBJECT=R47_01_GLM_R1_RETURN_FULL_STACK_20261129_R0 · DATE=2026-11-29 · LANE=GLM_R1 · CEILING=C1_DESCRIPTIVE_ONLY

## 1. Was die Aggregate identifizierbar machen (und was nicht)

**Identifizierbar aus 03_EMPIRICAL_AGGREGATES.json:**
- Stichproben-Kovarianz (ddof=1) je Stream und daraus abgeleitete Korrelationsmatrizen (max |r| 0.0198–0.0986, alle klein).
- SPD-Struktur: alle sechs Kovarianzmatrizen positiv definit (Cholesky ok), Konditionszahlen 1.85–10.44 — numerisch gutartig.
- Interne Konsistenz: Identität sd² = trace + n/(n−1)·(|μ|²−mean²) mit max. Relativresiduum 4.08e-10 (W-C1; Toleranz 1e-3 gemäß D-04 deckt Producer-Round-Trip).
- Lag-1-Nachbarpaar-Korrelation je Achse; Session-Heterogenität.

**NICHT identifizierbar aus diesen Daten allein:**
- Messfehler-Kovarianz **R** (Sample-Kovarianz gelieferter Ereignisse ≠ R; R enthält Sensorrauschen, Aliasing, Quantisierung — nicht separierbar ohne Referenz).
- Prozesse-Spektrendichte **Qc**; konditionale Qd-Formeln von R46 bleiben modellgebunden, nicht empirisch verifiziert.
- Physische Einheiten/Frame (Android-Konvention nur bedingt; keine expliziten Angaben je Event).
- Absolute Genauigkeit, Langzeitdrift, vollständige Kalibration.
- **NIS = NOT_COMPUTED, NEES = NOT_COMPUTED, physical_Q_R = NOT_ESTABLISHED** (W-C7). Keine Promotion.

## 2. Abhängigkeitsstruktur und ihre Konsequenzen

- **ACC-Z lag-1 Pearson 0.89216459 / 0.86404270 / 0.14575183** (S01/S02/S03): starke Autokorrelation in S01/S02, schwache in S03. Konsekutive Samples sind nicht unabhängig; die drei Sessions stammen vomselben Gerät und sind nicht unabhängige Beobachtungen.
- ESS unter AR(1)-Annahme: 497.0/240.0/5680.6 → SE-Inflation 4.19×/3.70×/1.16× gegenüber naive i.i.d.-SE (W-C4).
- Session-Heterogenität ist materiell: Fisher-z Differenz S01 vs. S03 Δz = 1.2856; naive SE 0.015686 (z=81.96) vs. ESS-korrigierte SE 0.046908 (z=27.41) (W-C5). Beide Deskriptivwerte — aber naive z-Werte sind nicht interpretierbar.
- **Monte-Carlo-Fixture W-E3** (ρ=0.9, n=1000, 2000 Reps, Seed 47011): naive SE 0.07255 vs. empirische SE 0.30759 → Faktor **4.24**. Bestätigt: naive SE unter Autokorrelation ungültig; korrelationsbewusste Inferenz erforderlich (JCGM/GUM Typ-A-Vorbehalt).
- Ähnliche Mittelwerte (ACC-Z-Mittel 9.8251–9.8278 m/s² über Sessions) implizieren KEINE stochastische Stationarität.

## 3. Estimator-Definitionen (Wichtig für R47-03)

- lag-1 hier = Pearson Nachbarpaar-Korrelation; Cursor verwendete einen anderen Lag-one-Estimator (fixe Zeitdifferenz). Definitionen matchen und den kleinen Unterschied offengegen — das ist eine offengelegte Diskrepanz, KEIN Widerspruch.
- ESS-Formel exakt nur unter AR(1); **keine universelle AR(1)-Korrektur aus einer Statistik ableiten**. Block-Bootstrap für R47-03 preregisteriert, hier NICHT ausgeführt.
- Ungleich lange Fenster (87.04/32.83/76.04 s), unregelmäßige Abtastung, Lücken-Policies, Within-Run-Fenster, PSD/ACF/Allan-Voraussetzungen: als DESIGN-Elemente gebunden (W-C6), nicht ausführbar ohne Rohdaten.

## 4. Modellvergleiche / Falsifikations-Bindungen für R47-02..06

- Gebundene Semantik: negatives NIS → typisiert INVALID; fehlende InnovationEvidence → INVALID; NEES ohne unabhängige Wahrheit → NOT_COMPUTED (W-E1, Regression aus R46-9 W-A6, gebunden für R47-06).
- Q00-Theta-Modell (1.0000333e-8) vs. Q00-q_c00-Zero-Modell (3.3333e-13), Ratio 30001: **verschiedene Modell-Orakel — dürfen nicht zu einem "reconciled" Wert verschmolzen werden** (W-E2, Regression aus R46-9 W-A7).
- Keine posthoc-statistische Zertifizierung; kein Pseudo-Replication (n=3 Sessions als n=3 Geräte zählen); Unsicherheitsmethode für Folgetests ist vorab zu preregistrieren.

## 5. Negative Ergebnisse (gültige Ergebnisse)

1. Keine physische Q/R-Identifizierung aus Deskriptiv-Aggregaten möglich.
2. Keine Stationaritäts-Behauptung über Sessions möglich (Heterogenität belegt).
3. Keine exakten GYRO-Verlustzahlen ohne Sequenznummern möglich (nur Schranken).

NEXUS Ω OMEGA
