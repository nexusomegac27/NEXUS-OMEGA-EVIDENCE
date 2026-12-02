# R48-07 CLAIM, NEGATIVE AND GAP REGISTER (Lane GLM R1)

Datum: 2026-12-02. Alles Nicht-Gelingende und Nicht-Getestete wird hier offen gefuehrt.

## Claim-Deckelung

- CLAIM_CEILING = C1_DESCRIPTIVE_ONLY: Alle Aussagen sind deskriptive Beobachtungen an synthetischen, seedgebundenen Simulationen.
- TRUTH_AUTHORITY = NONE. AUTOMATIC_ADOPTION = NO. CLAIM_PROMOTION = NO.
- CF01/CF06/NS06 sind Richtungs- bzw. Ordnungsbefunde, keine kausalen Identifikationen und keine uebertragbaren Effektstaerken.

## Negative Befunde (ehrlich)

- NS04: Kollektiv (70) ist NICHT besser als Individuell (74). Gap 4 < 5 erfuellt nur das schwache Orakel. Ein Kollektiv-Vorteil wurde in diesem Setup NICHT gezeigt.
- W13: content-level-Deduplizierung fehlt im R48-6-Guard: identischer Inhalt unter neuem Key wirkt erneut (Generationen [1, 1, 2]).
- W14: CAS-loses Ueberschreiben gelingt (APPLIED, version 2): Versionshistorie schuetzt nicht vor verlorenem Update ohne erwarteten Head.
- W15: Invalid Manifest wird gespeichert: Schema-Validierung und Guard-Validierung sind zwei verschiedene Schichten; nur die Schema-Schicht lehnt ab.
- NS05: Reanchor ohne Gate verschlechtert (12 zu 18.4 Grad): Gate-losige Korrektur lernt den Bias ein.
- CF03: Gruppengewichtung ohne Kalibrierung bringt keinen Vorteil.

## NOT_RUN / NOT_ESTABLISHED

| Punkt | Status | Grund |
|-------|--------|-------|
| Unabhaengiger Custodian (C1) | SOURCE_GAP, kein Link | Keine zweite Partei in dieser Lane verfuegbar |
| Holdout-Raster (C3) | SOURCE_GAP, kein Link | Kein separater Datensatz ausserhalb der Lane |
| Externe Replikation Fusion (E2) | SOURCE_GAP, kein Link | Nur Lane-interne Richtungsreplikation |
| ESNR-Schwelle (B3) | SOURCE_GAP, kein Link | Schwelle nicht etabliert/normiert |
| SMT (4 Screenings) | 0_OF_4_PRESERVED | wie R48-6; keine Besserung |
| LLM-Effektivitaet | NOT_LLM_EFFICACY | Kein LLM-Lauf; alle Zahlen sind deterministische Simulationen |
| Visuelles Raster | NOT_RUN_RESOURCE | Render-Budget; Zahlen vollstaendig in 10 |
| EGASO | DESIGN_ONLY | Design dokumentiert, nicht ausgefuehrt |
| Android-Guidance-Quelle | PENDING_INDEPENDENT_CHECK | Zugriff blockiert; nur Anhang-Zitat |
| Nature- und OpenReview-Quellen | PARTIAL | Volltext nicht verifiziert |

## Offene Diskrepanz

- GLM_R1_PARENT_REPORT_DISCREPANCY = OPEN: Parent-R5-Hash aus R48-6-Return (bae07b23...) vs. AXIOM-Rehash des kanonischen R5-Auftrags (ba6e376a59aa915a4fbe7cd6565fd9bacc2e84a220a813c8fa563999bf7d94b9). Kein Manipulationsnachweis; Reparatur-Punkt fuer AXIOM.

## Restrisiko

- Produzent = Gutachter: Lane GLM R1 hat sowohl die Batterie gebaut als auch auditert. Der Seal (03) mildert Orakel-Peek, schliesst es nicht aus.
- Alle Kosten: 0 EUR, 0 LLM-Calls: die Ergebnisse sind Simulationen, keine Feldmessungen.
