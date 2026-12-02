# R48-07 FUSION BASELINE AND ABLATION (Lane GLM R1)

Datum: 2026-12-02. Alle Zahlen aus Lauf 2 (praeregistrierter Finallauf), Seed fix, deterministisch reproduziert.

## Baseline-Vergleich: naive Mehrheit vs Gruppengewichtung (CF03)

| Methode | Genauigkeit (pp) | Bemerkung |
|---------|------------------|-----------|
| Naive Mehrheit | Basis | unkorrelierte Stimmen: ok; korrelierte Stimmen: Doppelzaehlung |
| Gruppengewichtung (unkalibriert) | kein Vorteil | Bestaetigung der Erwartung: Gewichtungen ohne Kalibrierung helfen nicht |
| Gruppengewichtung + Kalibrierung (CF04) | Kennzahl 0.855 | Zielkorridor 0.80-0.90 getroffen |

## CF01: Synthetische Fusion-Replikation (AXIOM-Richtungsvergleich)

| Kondition | Lane GLM R1 (Lauf 2) | AXIOM-Witness (Anhang) | Interpretation |
|-----------|----------------------|------------------------|----------------|
| Schwach-Signal-Delta | +21.82 pp | +26.21 pp | Richtung repliziert, Groesse niedriger |
| Stark-Signal-Delta | -3.11 pp | -9.70 pp | Richtung repliziert, Groesse niedriger |

Bewertung: Richtungsanker erfuellt (Vorzeichen und qualitative Ordnung stimmen), kein Zahlenzwilling. Der Lane-Lauf benutzt einen anderen Generator-Stack als der AXIOM-Witness, eine exakte Uebereinstimmung ist nicht erwartet und wird nicht beansprucht. E2 (externe Replikation) bleibt SOURCE_GAP: dies ist eine Lane-interne Replikation.

## CF02: ESS-Ratio bei korrelierter Evidenz

- ESS-Ratio 1.633: die naive Stichprobengroesse ueberschaetzt die effektive Stichprobe um Faktor ~1.6 bei der verwendeten Korrelationsstruktur (rho = 0.8-Konfiguration aus der R48-6-Familie).
- Konsequenz nur deskriptiv: Konfidenzintervalle, die mit n statt ESS rechnen, sind zu schmal (vgl. CF06 FCR).

## CF06: False-Coverage-Rate je Kondition

| Kondition | FCR |
|-----------|-----|
| naiv (Korrelation ignoriert) | 0.388 |
| joint (Abhaengigkeitsmodell) | 0.267 |
| CI (Intervallkorrektur) | 0.033 |

Ableitung: Die Intervallkorrektur senkt die Fehldeckung nahezu um eine Zehnerpotenz, bleibt aber ueber dem Nominalniveau; keine Kalibrierungsbehauptung.

## Evidenz-first-Ablation

| Variante | Verhalten | Befund |
|----------|-----------|--------|
| Voll (Fusion + Gate + Guard) | NS06: 12 Grad zu 2.4 Grad, NIS 28.8 | Gate ist der dominante Hebel |
| Ohne Gate (NS05) | 12 Grad zu 18.4 Grad | Reanchor ohne Gate verschlechtert: Bias wird gelernt |
| Fusion ohne Kalibrierung | CF03: kein Vorteil | Kalibrierung ist noetige Bedingung |
| Traum ohne Filter (DR04) | Falschakzeptanz steigt ueber 5%-Marke im Vorlauf von Lauf 1 | Filter ist noetige Bedingung |
| Guard fehlt (W13-W15 als Negativ-Zeugen) | content-level Duplikate und CAS-loses Ueberschreiben wirken erneut | Guard ist noetige, nicht hinreichende Bedingung (key-level ja, content-level nein) |

## Ablations-Schluss (deskriptiv, C1)

Der Groessteil des Nutzens von R48-7 laesst sich auf drei Hebel zurueckfuehren: (1) Gate vor Adoption (NS06/SM03), (2) Kalibrierung vor Gewichtung (CF04), (3) content-level Deduplizierung als offener Defekt (W13). Keine dieser Aussagen ist kausal identifiziert; alle Vergleiche sind within-run Ablationen an synthetischen Daten.
