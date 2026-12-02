# 15 CLAIM-, NEGATIVE- UND GAP-REGISTER (R48-08, Lane GLM R1)

## Claims (nur C1_DESCRIPTIVE_ONLY)

- C1 (diese Runde): 64 neue Designs mit echten Orakeln ausgefuehrt (66/66 PASS inkl. W16/W17); X16 und X17 exakt reproduziert und die ueberspannten Lesarten falsifiziert (NIS-Gate ist keine Referenzauthentifizierung; Empfaengervertrag ist in-memory, keine Durability); W13-W15-Defektklassen erneut bestätigt; Retention 133/133 in-process mit exakten Run-SHAs.
- Kein Claim ueber LLM-Effizienz, physische Sensorik, klinische Relevanz oder Produktionsreife.

## Negative Resultate (gueltig, kein FAIL)

- Konservative Fusion ist breiter als naive Unabhaengigkeits-Annahme (FCR-Proxy 0.18 vs. 0.31): Unabhaengigkeit wird NICHT behauptet.
- Selektionsverzerrung im Harvest sichtbar (0.818 vs. 0.333): naive Quoten sind verzerrt; FRR-W weicht ab (0.2951 vs. 0.1889).
- B4-Kosten (2.3) liegen ueber Cap (2.0): unabhaengige Adjudikation ist unter dem praktischen Budget nicht machbar, dokumentiert statt stillschweigend weggelassen.

## Typisierte Luecken (kein Fake-PASS)

| Luecke | Typ | Status |
|---|---|---|
| Unabhaengiger Holdout-Custodian | C1/C3 | NOT_ESTABLISHED (bleibt) |
| ESNR-Schwelle | B3-herkunft | NOT_ESTABLISHED (nur Inversion demonstriert) |
| Physische Geraeteevidenz | NOT_RUN_RESOURCE | DESIGN_ONLY (Geraete nicht autorisiert) |
| Externer EMB-Scorer / TTL-Custody | E2 | NOT_ESTABLISHED |
| D4/D5-Driftklassifikation ohne Metareferenz | Typisierung | TYPED_GAP_AMBIGUOUS |
| SMT-Gate | SMT | 0_OF_4_PRESERVED |
| R5-Parent-Discrepanz | Integritaet | OPEN (kanonisch ba6e376a... vs. gemeldet bae07b23...) |

## Restrisiken

- Produzent=Gutachter: Dieselbe Lane produziert und begutachtet; Expositionsregister in 01; First-Judgment-Seal mildert, beseitigt nicht.
- R48-7-Carryover: 52/52 nach 10 Reparaturen ist Entwicklungsbefund (AXIOM-Adjudikation CLOSED_WITH_MATERIAL_CAVEATS_C1); diese Runde ersetzt keine unabhaengige Finalvalidierung.
- Reparaturhistorie: 7 Konstruktionsdefekte in Lauf 1 (dokumentiert in 03/11); inhaltliche Erwartungen wurden nie an Resultate angepasst.
- R7-Quellen als Quarantaene-Kandidaten: HLR/FRR-W und SMT-Annahmen muessen in R9 unabhaengig re-verifiziert werden.

## Governance-Anker

CLAIM_CEILING=C1_DESCRIPTIVE_ONLY, TRUTH_AUTHORITY=NONE, AUTOMATIC_ADOPTION=NO, CLAIM_PROMOTION=NO, CUSTODY_WRITES=0, CURSOR=NONE, physischer Root b97a3edf... NOT_ACCESSED, PR505 OPEN_DRAFT_NOT_MERGED, R48-09 = Final Closeout dann Cursor-Handoff.
