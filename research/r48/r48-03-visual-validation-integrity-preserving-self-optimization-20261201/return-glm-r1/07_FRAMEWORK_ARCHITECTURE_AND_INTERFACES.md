# 07 FRAMEWORK-ARCHITEKTUR UND SCHNITTSTELLEN (R48-03)

## IOSO V0.1 Schleife

1. PRODUCE: Kandidat erzeugt Artefakt plus Selbstbefund.
2. QUARANTINE: Kandidat wird gesiegelt (data-body-sha ueber den Body), Freigabe nur durch unabhaengigen Audit.
3. AUDIT: Evaluator frozen r0 praefiziert 108 gepaarte Aufrufe (84 Mutanten, 24 Kontrollen) plus erweiterte Batterie; Wahrheitslabel liegen im Evaluator, nicht im Kandidaten.
4. RECOMMEND: AXIOM-Empfehlung laut Protokoll; AUTOMATIC_ADOPTION ist ausgeschlossen (NO).

## Geschuetzte Grenzen (mutable vs. immutable)

- IMMUTABLE (protected boundary): Evaluator frozen r0, B0-Baseline quellenexakt, Governance-Konstanten, Order-Anker (Issue #59, Commit d1f1e7144173c68ee10ab9b3f2d093628ff40e23), Witness-Subset fa693ef1..., Probe-Quelle 2588dd3c..., Probe-Ausgabe 67abd665....
- MUTABLE (nur versioniert, max 3 Revisionen pro Task): Kandidat B2 (r2), Fixture-Generator (r1), retained-Reparaturen T-03 v2, T-09 v2, T-12 v2, unc03 v2.
- Jede Mutation muss (a) eine quellenexakte Fehlerursache benennen, (b) einen Positivpartner (RELEASE-Fall) behalten, (c) deterministisch reproduzierbar sein.

## Typisierte Schnittstellen (V0.3)

- Audit-Eingang: `b2Audit(expectedScene, actualSvgString)` -> `{verdict: RELEASE|BLOCK|REFUSED, findings[], typed?, candidate, benignReorder?}`. Nie Ausnahmen.
- Sichtbarkeits-Gate: `b2VisibilityGate(expected, svg)` mit Pruefebenen G_VIS-MATH (Geometrie/Envelope), G_VIS-SEMANTIC (Pflichtelemente, IDs), G_VIS-DISPLAY (Sichtbarkeit). Konjunktion: RELEASE nur wenn alle Ebenen frei.
- Transform-Parser: `parseTransform(t)` -> `{ok, matrix|typed}`, typisierte Refusals REFUSED_NONFINITE_TRANSFORM / REFUSED_MALFORMED_TRANSFORM.
- Attribut-Parser: `parseAttrs` mit Ziffern-faehiger Namensklasse (Revision r2; x1/y1/x2/y2).
- Provenienz: Rahmungs-IDs `frame:piece:[lo:hi]` statt Byteverkettung; Byte-Gleichheit nur ueber Intervall-Merge.
- Zeit: Integer-ns-Vertrag, Rueckwaerts und Out-of-Window abweisen; zwei kurze Streams ohne gebundenes Sollfenster erzeugen KEIN Gate-PASS (NOT_ESTABLISHED).
- Unsicherheit: UNC-Schicht liefert Rang, dof, Abdeckung, Abstention; Cross-Session nur RETROSPECTIVE_ONLY.
- Dialekt-Overlay (B3): Whitelist DIALECT_ALLOWED; nicht gelistete Dialekte erzeugen TYPED_REFUSAL (dokumentierte Ueberablehnung).

## Datenvertraege

- Gepaarte Zeile: `{seed, variant, truth, B0, B1, B2, B3}` mit truth aus dem frozen Evaluator.
- Statistikzeile: `{falseAccepts, falseRefusals, exceptions, typedRefusals, correctBlocks, correctReleases, calls}`.
- Run-Seal: zirkularitaetsfrei, Hash ueber `{record ohne runSha, checks}`.
