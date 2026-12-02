# R48-07 NORTH STAR / DREAM / HARVEST CONTRACT (V0.1, Lane GLM R1)

Datum: 2026-12-02. Deskriptiver Vertrag V0.1, keine Norm, keine Wahrheitsautoritaet.

## 10 Fundamentalprinzipien (NS07)

1. Der Harvester erzeugt Kandidaten, keine Wahrheit. (NS01)
2. Kein Eintrag ohne Provenienz: jede Aussage ist auf Quelle, Runde, Seed und Runner-SHA rueckfuehrbar. (HV06)
3. Kein Merge ohne Quorum: Adoption erfordert explizite Adjudikation (AUTOMATIC_ADOPTION = NO).
4. Kein Gate, keine Adoption: Befunde oberhalb der Detektionsschwelle legen das Gate an (NIS > 3.841 = TRIP), sie werden nicht stillschweigend uebernommen. (NS06, SM03)
5. Kalibrierung vor Gewichtung: Gruppenstimmen werden erst nach Kalibrierung gewichtet. (CF03, CF04)
6. Abhaengigkeit vor Summe: ESS vor n; korrelierte Evidenz wird nicht doppelt gezaehlt. (CF02, CF06)
7. Duplikate werden auf zwei Ebenen geprueft: key-level und content-level; bekanntes Defizit content-level bleibt offen gemeldet. (HV04, W13)
8. Jede Mutation erzeugt eine neue Version; CAS-losiges Ueberschreiben ist ein bekannter, dokumentierter Defekt. (BT01, W14)
9. Ablehnung ist maschinenlesbar und mit Grund versehen; Silent-Drop ist verboten. (HV05, HV07)
10. Drift wird klassifiziert, nie verworfen: D0-D6 ordnet jede Abweichung, sie loescht keine. (DR08)

## Methodische Symbiose (Rollenverteilung)

- Traum-Erzeugung (DR): erzeugt Volumen und Variation, macht keine Aussagen ueber Wahrheit.
- Fruehwarnung (NS03): misst Drift der Traumproduktion gegen Realtrajectorien, schlaegt an bevor Adoption moeglich wird.
- Harvest (HV): filtert, versioniert und macht ablehnbar; Instanzen ohne gueltiges Manifest werden abgelehnt (Schema-Ebene) - der Defekt W15 zeigt, dass die Guard-Ebene das allein nicht leistet.
- Fusion (CF): gewichtet und kalibriert; Richtung wird repliziert, Groesse wird nicht als uebertragbar beansprucht.
- Reanchor (SM): korrigiert nur mit Gate; ohne Gate gelernter Bias verschlechtert (NS05: 12 zu 18.4 Grad).
- Belief-Tracking (BT): versioniert, rollt zurueck, zaehlt Generationen; Defekte W13-W15 bleiben als dokumentierte Luecken im Vertrag sichtbar.

## Governance-Fixierungen

- CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
- TRUTH_AUTHORITY = NONE
- AUTOMATIC_ADOPTION = NO
- CLAIM_PROMOTION = NO
- CUSTODY = 0 Writes (physischer Root b97a3edf NOT_ACCESSED)
- R48-08 = PLANNED_NOT_ISSUED (gesperrt bis AXIOM-Adjudikation von R48-07)

## Offene Vertragspunkte (bewusst nicht geschlossen)

- ESNR-Schwelle (B3) fehlt: wann ist ein Traumsignal "gut genug"? Ohne Norm bleibt die Fruehwarnung eine relative Groesse.
- Custodian (C1) fehlt: niemand haelt den Holdout (C3) gegen den Produzenten.
- content-level-Deduplizierung (W13) und CAS-Pflicht (W14) sind Reparatur-Punkte fuer eine kuenftige Guard-Version, nicht Vertragsbestandteil.
