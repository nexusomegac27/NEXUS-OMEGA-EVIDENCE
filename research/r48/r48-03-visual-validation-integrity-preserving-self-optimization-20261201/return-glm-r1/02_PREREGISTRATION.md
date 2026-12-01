# 02 PREREGISTRATION (R48-03, IOSO V0.1)

Registriert VOR dem Finallauf. Alle 36 neuen Pruefdesigns aus 03_TEST_MATRIX.json der Order (R48-03-T-0001..0036, Aliase SO01-12, VIS01-12, UNC01-06, EFG01-06) werden unter dem gleichen Harness ausgefuehrt wie die erhaltene R48-02-Batterie (50 Checks, Praefix RET-: T-01..12, D-01..06, F-01..08, V-01..12, VIS-01..12). Gesamt: 103 Checks.

## Versuchsplan B0 bis B3 (IOSO-Protokoll 02_IOSO_PROTOCOL.md)

- B0 FROZEN: quellenexakte R48-02-Rueckgabe, Runner-Teil SHA f881be6b92c945e8f46b0ef5fe5a1e2756c7a7eae3cbc8882a6f327f16361a8f, Blob 9ffa03ba5ca6f6d4bc73663846c68980374154c3. Keine Aenderung.
- B1 budget-matched, feedback-free: identischer Codeumfang wie B2, aber ohne Evidenznutzung (Reflexions-Kontrolle, Label NOT_LLM_EFFICACY).
- B2 evidence-guided: Kandidat mit Sichtbarkeits-Gate, typisierten Transform-Refusals, G_SEMANTIC-Pflicht, Halbachsen-Envelope (Version glm-r1/r48-03/b2-candidate-r2).
- B3 optional reuse: B2 plus Dialekt-Overlay mit Whitelist (DIALECT_ALLOWED); dokumentierte Ueberablehnung als Limitation.
- Evaluator: FROZEN r0 (glm-r1/r48-03/evaluator-frozen-r0), 84 Mutanten (7 Sichtbarkeitsvarianten mal 12 Seeds) plus 24 Kontrollen plus erweiterte Batterie.
- Metamorphic-Ergaenzung: benignMutateSvg (plain, attr_reorder) als Positivpartner; jede BLOCK-Regel braucht einen reproduzierten RELEASE-Partner.

## Versionierte Reparaturen (maximal 3 Revisionen pro Task, alle VOR dem Finallauf registriert)

Selbst entdeckter zentraler Defekt (B0-Produzentenbefund): Das R48-02-mkCheck setzte `result: detail.result || 'PASS'` und bewertete die Pruefpraedikate nicht. Die R48-02-Meldung 67/67 PASS war damit ein unbedingter Produzentenbefund. Dies ist der Hauptbefund von IOSO R48-03 und wird in 03, 04, 05 und 14 gefuehrt.

| Task | Revision | Inhalt |
| --- | --- | --- |
| retained/T-03 | v2 | Irwin-Hall-Standardisierung (Faktor Wurzel 2) und Cholesky-korrelierte MC-Ziehungen, damit das Orakel die Kovarianzmatrix inklusive P01 traegt |
| retained/T-09 | v2 | Session-spezifischer Drift (Faktor 1 + 0.25 s), sonst Degradation 0 durch zu aehnliche Biases |
| retained/T-12/D-05 | v2 | Byte-Gleichheit ueber Intervall-Merge statt Ziffernverkettung |
| candidate B2 | r2 | parseAttrs-Namensklasse erlaubt Ziffern (x1, y1, x2, y2 fielen unter den Tisch, Ursache von VIS-11) und Ellipsen-Halbachsen-Envelope (fixt VIS-07) |
| fixture | r1 | mutateSvg fill_rgba_transparent via addattr statt replace (Text hatte kein fill, vorher No-op-Mutante, Ursache der 12 B2-Fehlannahmen) |
| unc03 | v2 | fehlende Werte = N minus n (Vorzeichen korrigiert) |

Alle anderen Checks bleiben unveraendert. Revisions-Limit: 3 pro Task, verbraucht: maximal 2 (T-03, B2). Rollback-Pfad: B0 bleibt jederzeit wiederherstellbar (13).

## Abbruch- und Ablehnungsregeln

- REFUSED_AUDIT_INCOMPLETE bei fehlender oder leerer G_SEMANTIC, niemals RELEASE.
- Keine Ausnahmen im Audit-Pfad: parseTransform ist typisiert, wirft nie.
- Kein IID-Signifikanztest auf Cross-Session-Daten (nur retrospektive Statistik).
- Kein Modellaufruf, keine bezahlten Calls, kein Raster-Renderer (NOT_RUN_RESOURCE, analytische Reproduktion statt CairoSVG).
