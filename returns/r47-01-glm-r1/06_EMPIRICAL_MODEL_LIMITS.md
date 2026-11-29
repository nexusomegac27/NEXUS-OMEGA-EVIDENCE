# R47-01 GLM R1 â Empirische Modell- und Unsicherheitsgrenzen

OBJECT=R47_01_GLM_R1_RETURN_FULL_STACK_20261129_R0 Â· DATE=2026-11-29 Â· LANE=GLM_R1 Â· CEILING=C1_DESCRIPTIVE_ONLY

## 1. Was die Aggregate identifizierbar machen (und was nicht)

**Identifizierbar aus 03_EMPIRICAL_AGGREGATES.json:**
- Stichproben-Kovarianz (ddof=1) je Stream und daraus abgeleitete Korrelationsmatrizen (max |r| 0.0198â0.0986, alle klein).
- SPD-Struktur: alle sechs Kovarianzmatrizen positiv definit (Cholesky ok), Konditionszahlen 1.85â10.44 â numerisch gutartig.
- Interne Konsistenz: IdentitÃ¤t sdÂ² = trace + n/(nâ1)Â·(|Î¼|Â²âmeanÂ²) mit max. Relativresiduum 4.08e-10 (W-C1; Toleranz 1e-3 gemÃ¤Ã D-04 deckt Producer-Round-Trip).
- Lag-1-Nachbarpaar-Korrelation je Achse; Session-HeterogenitÃ¤t.

**NICHT identifizierbar aus diesen Daten allein:**
- Messfehler-Kovarianz **R** (Sample-Kovarianz gelieferter Ereignisse â  R; R enthÃ¤lt Sensorrauschen, Aliasing, Quantisierung â nicht separierbar ohne Referenz).
- Prozesse-Spektrendichte **Qc**; konditionale Qd-Formeln von R46 bleiben modellgebunden, nicht empirisch verifiziert.
- Physische Einheiten/Frame (Android-Konvention nur bedingt; keine expliziten Angaben je Event).
- Absolute Genauigkeit, Langzeitdrift, vollstÃ¤ndige Kalibration.
- **NIS = NOT_COMPUTED, NEES = NOT_COMPUTED, physical_Q_R = NOT_ESTABLISHED** (W-C7). Keine Promotion.

## 2. AbhÃ¤ngigkeitsstruktur und ihre Konsequenzen

- **ACC-Z lag-1 Pearson 0.89216459 / 0.86404270 / 0.14575183** (S01/S02/S03): starke Autokorrelation in S01/S02, schwache in S03. Konsekutive Samples sind nicht unabhÃ¤ngig; die drei Sessions stammen vomselben GerÃ¤t und sind nicht unabhÃ¤ngige Beobachtungen.
- ESS unter AR(1)-Annahme: 497.0/240.0/5680.6 â SE-Inflation 4.19Ã/3.70Ã/1.16Ã gegenÃ¼ber naive i.i.d.-SE (W-C4).
- Session-HeterogenitÃ¤t ist materiell: Fisher-z Differenz S01 vs. S03 Îz = 1.2856; naive SE 0.015686 (z=81.96) vs. ESS-korrigierte SE 0.046908 (z=27.41) (W-C5). Beide Deskriptivwerte â aber naive z-Werte sind nicht interpretierbar.
- **Monte-Carlo-Fixture W-E3** (Ï=0.9, n=1000, 2000 Reps, Seed 47011): naive SE 0.07255 vs. empirische SE 0.30759 â Faktor **4.24**. BestÃ¤tigt: naive SE unter Autokorrelation ungÃ¼ltig; korrelationsbewusste Inferenz erforderlich (JCGM/GUM Typ-A-Vorbehalt).
- Ãhnliche Mittelwerte (ACC-Z-Mittel 9.8251â9.8278 m/sÂ² Ã¼ber Sessions) implizieren KEINE stochastische StationaritÃ¤t.

## 3. Estimator-Definitionen (Wichtig fÃ¼r R47-03)

- lag-1 hier = Pearson Nachbarpaar-Korrelation; Cursor verwendete einen anderen Lag-one-Estimator (fixe Zeitdifferenz). Definitionen matchen und den kleinen Unterschied offengegen â das ist eine offengelegte Diskrepanz, KEIN Widerspruch.
- ESS-Formel exakt nur unter AR(1); **keine universelle AR(1)-Korrektur aus einer Statistik ableiten**. Block-Bootstrap fÃ¼r R47-03 preregisteriert, hier NICHT ausgefÃ¼hrt.
- Ungleich lange Fenster (87.04/32.83/76.04 s), unregelmÃ¤Ãige Abtastung, LÃ¼cken-Policies, Within-Run-Fenster, PSD/ACF/Allan-Voraussetzungen: als DESIGN-Elemente gebunden (W-C6), nicht ausfÃ¼hrbar ohne Rohdaten.

## 4. Modellvergleiche / Falsifikations-Bindungen fÃ¼r R47-02..06

- Gebundene Semantik: negatives NIS â typisiert INVALID; fehlende InnovationEvidence â INVALID; NEES ohne unabhÃ¤ngige Wahrheit â NOT_COMPUTED (W-E1, Regression aus R46-9 W-A6, gebunden fÃ¼r R47-06).
- Q00-Theta-Modell (1.0000333e-8) vs. Q00-q_c00-Zero-Modell (3.3333e-13), Ratio 30001: **verschiedene Modell-Orakel â dÃ¼rfen nicht zu einem "reconciled" Wert verschmolzen werden** (W-E2, Regression aus R46-9 W-A7).
- Keine posthoc-statistische Zertifizierung; kein Pseudo-Replication (n=3 Sessions als n=3 GerÃ¤te zÃ¤hlen); Unsicherheitsmethode fÃ¼r Folgetests ist vorab zu preregistrieren.

## 5. Negative Ergebnisse (gÃ¼ltige Ergebnisse)

1. Keine physische Q/R-Identifizierung aus Deskriptiv-Aggregaten mÃ¶glich.
2. Keine StationaritÃ¤ts-Behauptung Ã¼ber Sessions mÃ¶glich (HeterogenitÃ¤t belegt).
3. Keine exakten GYRO-Verlustzahlen ohne Sequenznummern mÃ¶glich (nur Schranken).

NEXUS Î© OMEGA
