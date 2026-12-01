# 08 EXECUTABLE CODE FIXTURES, ENTRYPOINT (R48-03)

## Entrypoint

- Datei: `12_RUNNER.js` (wird als eigenes Mitglied neben diesem Stack im Rueckgabe-Zweig abgelegt und im Draft-PR verlinkt).
- SHA-256 des Runners: 1ab47b3108e77a1c6d2fe7187a70e5b0e729e78fc27780ab82227984bdb18c08 (90.403 Bytes).
- Ausfuehrung: reines JavaScript, ES2015+, kein Datei-I/O, keine Netzwerkaufrufe, keine Abhaengigkeiten. Aufruf: `main_r48_3({env: {...}})`; env traegt die zur Laufzeit verifizierten Intake-Anker (Anhang-SHA, Order-ZIP-SHA, CRC-Zaehler, Baseline- und Reparatur-Flags).

## Aufbau (Konkatenation in dieser Reihenfolge)

1. part1_core.js: Konstanten, SELF_DISCLOSURE, INTAKE, mkCheck (korrekt: Resultat aus Praedikat), fwIntChecks, contractChecks.
2. part2_b0.js: B0 FROZEN verbatim (R48-02-Code, Szene, Renderer, 3-Schichten-Auditor, Mutationen).
3. part3_candidate.js: B2-Kandidat r2 (Sichtbarkeits-Gate, typisierte Refusals, G_SEMANTIC-Pflicht, Halbachsen-Envelope), B1-Kontrolle, B3-Dialekt-Overlay.
4. part4_eval.js: Evaluator frozen r0, Fixture-Generator r1, 84 gepaarte Mutanten plus Kontrollen.
5. part5_retained.js: erhaltene R48-02-Batterie (30 + 12 + 6) mit den registrierten Revisionen T-03 v2, T-09 v2, T-12 v2; inklusive Inertness-Check.
6. part6_new.js: 36 neue Checks (SO01-12, VIS01-12, UNC01-06, EFG01-06) plus Occlusion-Orakel.
7. part7_runner.js: STACK_MAP, DEFAULT_ENV, main_r48_3, zirkularitaetsfreier Run-Seal.

## Determinismus

- Doppelprojekt: zwei Laeufe mit identischem env liefern byte-identische Records und Checks (verifiziert, siehe 01 und 13).
- Run-Seal: SHA-256 ueber `{record ohne runSha, checks}`; Verifikation: Feld runSha aus dem Record entfernen, erneut hashen, vergleichen.
- Run-SHA (dieser Stack): 6020109611008650a022d01367e2e950f552150754aef86d4a69a3b3cab7088a.

## Reproduktion der Intake-Anker

- Anhang: 38.916 Bytes, SHA-256 9d57e69200ea84f634e83023b4216690b3426ec1a9082c3e2cd59fc7ef6df932 (ueber Originalbytes, nicht ueber normalisierten Text).
- Order-ZIP: 201.594 Bytes, SHA-256 8c315351fd2437d24aec5f810208dc7f4a53f9650f9bfde8d38da662e57cf87e, 10/10 Mitglieder-CRC live verifiziert.
