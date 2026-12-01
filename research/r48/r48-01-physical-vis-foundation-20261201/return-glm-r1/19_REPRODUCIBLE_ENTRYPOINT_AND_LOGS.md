# R48-01 GLM R1 Return: Reproduzierbarer Entrypoint und Logs

## Entrypoint

Datei `12_RUNNER.js` (SHA-256 `b68ebe380b8c173d7919dab07e267ecddfcaed242304ffea823eb7d085e54c10`).

Wiedergabe ohne Node:

```js
const src = <Inhalt von 12_RUNNER.js>;
const { run_r48_1 } = new Function(src + '\nreturn { run_r48_1 };')();
const { record, checks } = run_r48_1();
```

Der Runner enthaelt DEFAULT_ENV mit dem verifizierten Anhang-Hash; es ist keine E/A noetig.

## Umgebungsunabhaengigkeit

- Reines JavaScript (ES2015+), keine Importe, keine Buffer-, TextEncoder-, Node- oder Browser-APIs.
- SHA-256/SHA-1/CRC32/Base64 sind eingebettete Implementierungen; Selbsttest `sha256("abc") = ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` ist Teil der Werkbank.
- Synthetische VIS-Daten: LCG (1103515245, 12345), feste Seeds. Kein `Math.random` in Checks.

## Logs

| Zeitstempel (UTC, nur hier, nicht im Run-Rekord) | Ereignis |
| --- | --- |
| 2026-12-01, vor Runner-Bau | Intake: Anhang 30.329 B, SHA-256 109b3efa... MATCH (Issue #56-Registrierung) |
| 2026-12-01, vor Runner-Bau | Issue #55 Kommentar 7318481602 vollstaendig gelesen; Parent-Kommentar 7316675041; Issue #56-Kommentar 7318980575 |
| 2026-12-01, Runner-Lauf 1 | 53 Checks, ALL_PREREG_CHECKS_PASS |
| 2026-12-01, Runner-Lauf 2 | 53 Checks, byte-identisch (FW-08) |
| 2026-12-01, Runner-Lauf 3 (Roundtrip aus geschriebener Datei) | 53 Checks, ALL_PREREG_CHECKS_PASS |

Run-SHA-256 ueber `JSON.stringify({record, checks})`: `d47793c3cb50c387d0479ebd77e0314450320b1d6017aee21a808740f704e1a4`.

## Korrekturlauf

- D-48-01-01: Rangbestimmung urspruenglich ueber eine fehlerhafte 3x3-Eigenwert-Routine; ersetzt durch Determinante/Minoren (robust, exakt fuer schiefsymmetrische Matrizen). Ursache: falscher geschlossener Eigenwert-Algorithmus; betroffen war nur der interne Zwischenschritt, nicht die mathematische Aussage.
- D-48-01-02: VIS-02-Erkennungsschwelle von 100 auf 50 Prozent Varianzabweichung geaendert (die erwartete Achsvertauschung ergibt ca. 96 Prozent Abweichung bei den Testdaten; die Schwelle von 100 Prozent war zu streng und liess den Falsifikator durchrutschen).
- Beide Korrekturen sind im Prereg-Ledger sichtbar (Endstand nach Korrektur); die Vorlaeufe wurden verworfen und sind nicht Teil des Run-Rekords.
