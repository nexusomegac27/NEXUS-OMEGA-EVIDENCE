# 15 DO NOT IMPLEMENT AND NEXT HANDOFF (R48-03)

## DO NOT IMPLEMENT

- Keine automatische Uebernahme: AUTOMATIC_ADOPTION ist NO. Der B2-Kandidat r2 ist ein Empfehlungsgegenstand fuer AXIOM, kein Freigabestand.
- Keine Aenderung am frozen Evaluator (r0) und an der quellenexakten B0-Baseline.
- Keine Uebernahme von Artefakten der parallelen Lane (Issue #60); deren Meldung 33 PASS + 3 DESIGN_ON wurde nur auf Metadatenebene registriert (SEPARATE_LANE).
- Keine Modellaufrufe, keine bezahlten Calls, kein physischer oder Geraete-Zugriff, kein Cursor-Dispatch, keine Custody-Writes (0).
- Keine Verwechslung von deskriptiver Synthetik mit Bestaetigung: UNC-06 bleibt UNKNOWN_PHYSICAL_FOR_REAL_DATA bis ein unabhaengiger Verwahrer ein frisches Holdout-Design bedient.
- Kein Tuning auf die 95-%-Marke, kein Entfernen der dokumentierten Ueberablehnung von B3 (sie ist der Kontrollwert, nicht ein Defekt des Gates).

## NEXT_ALLOWED_DELTA

R48_03_INDIVIDUAL_EXPERT_RETURNS ist eingereicht. Naechstes Delta ausschliesslich nach Adjudikation durch AXIOM: R48-04 ist PLANNED_NOT_ISSUED. Empfohlenes kleinstes Delta fuer R48-04 (Vorschlag, nicht Auftrag):

1. Unabhaengige Reproduktion des gepaarten Experiments durch AXIOM mit dem frozen Evaluator (108 Aufrufe plus erweiterte Batterie).
2. Entscheidung ueber B2 r2 (Empfehlung: ADOPT als Kandidat, nicht als Stand) und ueber die mkCheck-Reparatur als verbindliche Harness-Regel: Resultat nur aus Praedikat, niemals aus Detail-Vorgabe.
3. Echtes Raster-Audit (CairoSVG oder Browser) als externer Verwahrer-Lauf, um die GAP aus 14 zu schliessen.

## Governance (unveraenderlich)

CLAIM_CEILING C1_DESCRIPTIVE_ONLY, CLAIM_PROMOTION NO, TRUTH_AUTHORITY NONE, CUSTODY_WRITES 0, CURSOR NONE, PHYSICAL NOT_AUTHORIZED, NEW_PAID_CALLS 0, MODEL_WEIGHT_CHANGE NO, EVALUATOR_CHANGE NO, AUTOMATIC_ADOPTION NO, R48-04 PLANNED_NOT_ISSUED.
