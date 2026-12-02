# R48-07 RETENTION AND ROLLBACK RESOURCES (Lane GLM R1)

Datum: 2026-12-02.

## Retentions-Kette R3 bis R6

| Runde | Checks | Run-SHA | Status in R48-7 |
|-------|--------|---------|-----------------|
| R48-3 | 103 | 6020109611008650a022d01367e2e950f552150754aef86d4a69a3b3cab7088a | vererbt ueber R48-6-Runner |
| R48-4 | 59 | bce83685b9e8ddb3d47b790f3e05657d9b81d4dc563cda8f4bac71dd28eb0316 | vererbt ueber R48-6-Runner |
| R48-5 | 65 | b5e4a641b5104d04330c77bb95d3aba49d3ba19d20d1a492e651b970dca7ae8f | vererbt ueber R48-6-Runner |
| R48-6 | 81 | ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7 | in-process EXAKT reproduziert (R01) |

R48-7 selbst: 52/52 PASS, Run-SHA 1c591c93a61f7f27ed5c38b77ddf7da7eb3aae0a9c0d331a7409de9261c9efab (Zweitlauf identisch).

## Quellenexeakt-Einbettung

- R48-6-Runner aus GitHub PR #504 (Branch r48-06-return-glm-r1) bytegenau rekonstruiert: 358.129 B, SHA-256 e154a17406a15cf9d130dfbd32a626e6a34f5cc8327b58335d8a846c09182437, Blob-SHA-1 16c9be09be867a703b37e6d6dffb46a14d125f1e.
- Einbettung als IIFE: var R48_6_RET=(function(){ <original source> ; return { run: main_r48_6 }; })();  keine Symbolkollisionen, keine Quellmodifikation.
- Guard-Klasse (makeGuard) zeilengetreu aus dem R48-6-Quelltext extrahiert und fuer W13-W15 verwendet; Witness-Quellhash 7a8eaee23dbe5e4cb5fd2818ad77cb255850b8d5db3315034146902d5f63ef59.

## Rollback-Vertrag

1. R48-7 baut vollstaendig auf R48-6 auf (Runner + Guard). Rollback = Verwerfen von R48-7-Designs; R48-6-Runner bleibt unveraendert und lauffaehig (in-process nachgewiesen).
2. Keine Datei ausserhalb der Lane-Arbeitsumgebung wurde geschrieben (CUSTODY 0 Writes).
3. GitHub-Zustellung erfolgt ausschliesslich als neuer Branch + Draft-PR; main bleibt unberuehrt (PR504 OPEN_DRAFT_NOT_MERGED; R48-7-Draft-PR ebenso offen und unvermengt).
4. Im Fehlerfall ist der komplette Stack als ZIP rekonstruierbar: kleine Dateien 00-17+99 sortiert, 08_EXECUTABLE_CODE_AND_ENTRYPOINT.js (431.255 B) als letzter lokaler Eintrag.
5. Parent-Discrepancy (bae07b23... vs ba6e376a59aa915a4fbe7cd6565fd9bacc2e84a220a813c8fa563999bf7d94b9) bleibt als offener Repair-Punkt erhalten und wurde in R48-7 nicht veraendert: Rollback-Integritaet hat Vorrang vor Kosmetik.

## Ressourcen-Inventar

| Ressource | Groesse | Ort im Stack |
|-----------|---------|--------------|
| R48-7-Runner (quellenexakt = 08) | 431.255 B | 08_EXECUTABLE_CODE_AND_ENTRYPOINT.js |
| Lauf-2-Details (52 Checks) | JSON | run2/run2a (Lane-Arbeitsumgebung, in 10 und 13 zusammengefasst) |
| Lauf-1-Fails (10) | JSON | 11_INDEPENDENT_AUDIT_AND_MUTATION.md (Tabelle) |
| R48-6-Runner | 358.129 B | via GitHub PR #504 rekonstruierbar |
