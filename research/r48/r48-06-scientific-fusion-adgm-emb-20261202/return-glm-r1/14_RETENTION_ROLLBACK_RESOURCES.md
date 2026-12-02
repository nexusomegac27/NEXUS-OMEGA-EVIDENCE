# R48-6 Retention, Rollback und Ressourcen (Lane GLM R1)

## Retention (frozen, quellenexakt)

| Stufe | Checks | Run-SHA-256 | Status |
|---|---|---|---|
| R48-3 | 103 | 6020109611008650a022d01367e2e950f552150754aef86d4a69a3b3cab7088a | reproduziert (in R48-5-Lauf) |
| R48-4 | 59 | bce83685b9e8ddb3d47b790f3e05657d9b81d4dc563cda8f4bac71dd28eb0316 | reproduziert (in R48-5-Lauf) |
| R48-5 | 65 | b5e4a641b5104d04330c77bb95d3aba49d3ba19d20d1a492e651b970dca7ae8f | reproduziert, identisch |
| R48-6 | 81 | ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7 | neu, deterministisch (Zweitlauf identisch) |

R48-5-Runner: Datei-SHA c9acc03a79b1f12f123bcbf39c54aed3c987f2c4e8172ee0c20b8f4ded6183a1, GitHub Blob 5b01e33dc81258ec455a8d3658b122375681b623, 251.729 Bytes, Quelle Branch r48-05-return-glm-r1 (Repo NEXUS-OMEGA-EVIDENCE, PR #503 OPEN_DRAFT_NOT_MERGED).

## Rollback

- Alle R48-6-Artefakte sind im Sandbox-Arbeitsbereich isoliert; Custody-Writes = 0; physischer Root b97a3edf NOT_ACCESSED.
- Der Draft-PR dieser Runde ist ein eigenes Commit auf eigenem Branch; Rollback = Branch/PR schliessen ohne Merge. Der Bestand (main, PR #503) bleibt unveraendert.
- Der R48-5-Runner wurde nur gelesen, nie veraendert (EVALUATOR_CHANGE=NO).
- Es gibt keinen Zustand, der ueber die Sandbox hinaus persistiert; kein Credential, kein Webhook, kein Production-Write.

## Ressourcen

- Runner: 08_EXECUTABLE_CODE_AND_ENTRYPOINT.js (358.129 Bytes, pur, kein I/O, keine Credentials, deterministisch; Einschraenkung: Datei- und Netzwerkzugriffe sind im Sandbox-Kontext der Lane nicht vorhanden und werden nicht benoetigt).
- Abhaengigkeiten: keine externen Pakete; sha256/sha1/crc32/base64/lcg/gauss sind in primitives.js implementiert.
- Zeit-/Speicherbedarf: vollstaendiger Lauf inkl. R48-5/R48-4/R48-3-Retention innerhalb der Sandbox-Grenzen; Ergebnisse sind in Dateien gesichert.

## Wiederholungsrezept (fuer AXIOM)

1. Order-ZIP dekodieren, CRC/Manifest gegen 99_SHA256SUMS pruefen.
2. 08_EXECUTABLE_CODE_AND_ENTRYPOINT.js in einer ES2020-faehigen Umgebung laden; main_r48_6({ env: {} }) aufrufen.
3. Erwartung: checks_total = 81, checks_failed = 0, verdict ALL_PREREG_CHECKS_PASS, runSha ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7.
4. Abweichender runSha = Nichtübereinstimmung melden; alle check-details sind im Runner eingebettet.
