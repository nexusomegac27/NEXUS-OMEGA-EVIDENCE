# R48-6 Claim-, Negative- und Gap-Register (Lane GLM R1)

## Claims (alle auf C1_DESCRIPTIVE_ONLY begrenzt)

1. Die 81 Pruefungen dieser Runde sind unter den dokumentierten deterministischen Bedingungen bestanden; der Lauf ist reproduzierbar (identischer runSha im Zweitlauf).
2. X11/X06 wurde auf Distributionsebene mit exakten X06-Parametern reproduziert (85.2%/5.3% bzw. 84.5%/5.2% gegenueber numpy 84.1%/5.1%); KEIN Claim auf Seed-Exaktheit.
3. Der Broker-Kandidat V0.3 schliesst die drei Referenzdefekte X08/X09/X10 im Mock.
4. Die Kalibrierungs- und Fusionsergebnisse (FU-02 bis FU-12) gelten fuer die implementierten synthetischen Modelle; KEINE Uebertragung auf reale Systeme.
5. X12 wurde exakt nach der DEV-Witness-Logik repliziert (FA/FR-Matrix und Bounds).

## Negative Ergebnisse (ausdruecklich gefuehrt)

- Importierte AR(1)-Dynamik schlaegt im neuen Regime nicht einmal den Trivialpraediktor (FU-06, Ratio 1.808).
- Naive Unabhaengigkeitsannahme bei korrelierten Sensoren erzeugt 12.8% Fehlalarm; nur joint/CI sind vertretbar (FU-08).
- Naive SE an rotem Rauschen ist um Faktor ~2.3 miskalibriert (11.8% vs 5%) (FU-04).
- Second-Opinion-Revision hat netto positiven, aber kleinen Gewinn mit sichtbaren FA-Kosten (17.8% c2w-Rate) (MB-07).
- Semantische String-Checker verfehlen Paraphrasen (EV-07, offene false-negative-Klasse).
- Ein Test ohne Diskrepanz-Vorhersage kann nicht disconfirmieren (AD-02, Designprinzip).
- R7-Eligibility NEGATIV (OR-08).

## Gaps (Register, vollstaendig)

| Gap | Typ | Status | Auswirkung |
|---|---|---|---|
| B3 | SOURCE_GAP | offen | kein Receipt fuer Fingerprint-Layer-Quelle |
| C1 | SOURCE_GAP | offen | externe Enforcement-Umgebung nicht erreichbar |
| C3 | SOURCE_GAP | offen | Remote-Attestierung nicht verfuegbar |
| E2 | SOURCE_GAP | offen | Gegnerseite nicht simulierbar |
| EGASO | DESIGN_ONLY | offen | Quelle nicht zugaenglich, nur Schnittstellenentwurf |
| physisches Raster | NOT_RUN_RESOURCE | offen | alle visuellen/sensorischen Outputs sind Proxy |
| unabhaengiger Custodian | NOT_AVAILABLE | offen | Selbstattestierung bleibt typisiert |
| unabhaengiger Holdout | NOT_AVAILABLE | offen | Re-Tests sind nicht konfirmatorisch |
| SMT | 0_OF_4_PRESERVED | offen | keine formale Verifikation |
| Original-DEV-Skripte | NOT_PROVIDED_AS_RUN | offen | Replikation aus Inhalt, nicht Original-Ausfuehrung |
| LLM-Effektivitaet | NOT_CLAIMED | by design | alle Proxy-Labels NOT_LLM_EFFICACY |

Kein Gap wurde durch einen Ersatzbeleg, ein Fake-Receipt oder eine Ueberbehauptung geschlossen.
