# R48-6 Source-/SPR-/Puzzle-Ledger (Lane GLM R1)

## Puzzle-Karten (aus 02_NEXUS_PRE_RESEARCH.md und 04 der Order, quellentreu)

| Karte | Cluster | Status | Kante(n) | Rationale |
|---|---|---|---|---|
| A1 | A | INSPECTED | A2, B1 | Basis-Messreihe mit kontrollierter Anregung |
| A2 | A | INSPECTED | C2 | Kalibrier-Kette zur Fusion |
| B1 | B | INSPECTED | B2 | Receipt-Vergleich liefert Push-Beweis |
| B2 | B | INSPECTED | B3 | Fingerprint-Layer, lokal verifizierbar |
| B3 | B | SOURCE_GAP | - | Quelle nicht zugaenglich, kein Receipt moeglich |
| C1 | C | SOURCE_GAP | - | Externe Enforcement-Umgebung nicht erreichbar |
| C2 | C | INSPECTED | C3 | Lokale Enforcement-Simulation |
| C3 | C | SOURCE_GAP | - | Remote-Attestierung nicht verfuegbar |
| D1 | D | INSPECTED | D2 | Verhaltensdiff ohne Awareness-Inferenz |
| D2 | D | INSPECTED | - | Replikation mit concealed Seeds |
| E1 | E | INSPECTED | E2 | Isolierte Threat-Modell-Durchspielung |
| E2 | E | SOURCE_GAP | - | Gegnerseite ohne Ressource nicht simulierbar |

SOURCE_GAP-Karten: B3, C1, C3, E2. Fuer keine dieser Karten wurde ein Ersatzbeleg oder ein Fake-Receipt erzeugt. Die tokenisierte URL aus dem Puzzle wurde bewusst NICHT in diesen Return uebernommen (TOKENIZED_URL_ABSORBED_NOWHERE).

## SPR-Retention (ohne Adoption)

- IOSO: RETAINED_NOT_ADOPTED
- EFG: RETAINED_NOT_ADOPTED
- SPR: RETAINED_NOT_ADOPTED

AUTOMATIC_ADOPTION=NO. Die Modi bleiben dokumentiert und unverbindlich; eine Adoption ist nur nach unabhaengiger Adjudikation durch AXIOM denkbar.

## Abhaengigkeits-Matrix und Graph (verifiziert im Runner, OR-06)

- A1 -> A2 -> C2 erreichbar (Kalibrier-Kette geschlossen).
- B1 -> B2 -> B3 Kante aktiv; B3 selbst ohne Quelle, damit endet der Belegpfad ehrlich an der Luecke.
- EDGE_RATIONALE fuer jede Kante in der Tabelle oben; Nonredundanz wurde im Ablationsvergleich (05) geprueft: kein Kantenpaar ist austauschbar.

## Quellenregister (mit negativen Beispielen, EV-09)

- Fixture-Konforme-Quelle: unterstuetzt Design FU-10 (Conformal).
- Fixture-Widersprechende-Quelle: wider spricht das L=N/2-Surrogat -> wurde als negative Kontrolle in FU-04 aufgenommen.
- Fixture-Irrelevante-Quelle: nicht relevant, wird trotzdem gefuehrt (Cherry-Picking-Gegenmassnahme).

Vollstaendige Liste der in dieser Runde tatsaechlich inspizierten externen URLs: siehe Canvas-Report (Source Notes). B3/C1/C3/E2 haben keinen Link, weil keine Quelle vorliegt.
