# 14 RETENTION UND ROLLBACK RESSOURCEN (R48-08, Lane GLM R1)

## Retention-Kette (in-process, quellenexakt)

| Runde | Checks | Runner-SHA-256 | Run-SHA | Einbettung |
|---|---|---|---|---|
| R48-3 | in R48-5 enthalten | n/a (Kette) | 60201096... | via R48-5 |
| R48-4 | in R48-5 enthalten | n/a (Kette) | bce83685... | via R48-5 |
| R48-5 | 65 | b5e4a641... | (in R48-6-Lauf) | im R48-6-Runner |
| R48-6 | 81 | e154a174... | ce8d394f... | im R48-7-Runner |
| R48-7 | 52 (+81 embedded = 133) | 02a3096c... | 1c591c93... | im R48-8-Runner (IIFE) |
| R48-8 | 66 neue + 133 Retention | siehe 08/99 | NEW b3f468d7..., kombiniert 6df6a918... | dieser Stack |

- RET-Phase (in-process): R48-7-Runner quellenexakt ausgefuehrt: 52/52 PASS, Run-SHA 1c591c93... EXAKT reproduziert; R48-6: 81/81, Run-SHA ce8d394f... EXAKT reproduziert. Gesamt 133/133.
- Die Runner-Datei dieser Runde (08) enthaelt den R48-7-Runner als IIFE (var R48_7_RET). Der Quellhash des extrahierten makeGuard (7a8eaee2...) ist gleich dem R48-7-Anker (W13-W15 laufen auf derselben Guard-Klasse).
- R48-1/R48-2 liegen ausserhalb des Handoff-Kreises (kein Runner-Hash im Retention-Pfad), dokumentiert in CL01.

## Rollback-Vertraege (aus den Designs)

- IAP/ADGM/EMB: Rollback als Receipt; Generationszaehler waechst, alte Receipts werden stale (SY03/SY07-Muster, X13/X14-Erbe).
- Migration v1->v2: byteidentischer Rollback; destruktive Fallbacks verboten (SY07).
- BODYTWIN/DREAM: session-scoped Rollback; L0 bleibt unangetastet (BT01, BT08).
- W13-W15: Defekte der Guard-Klasse werden NICHT gefixt (quellenexakte Wiederverwendung), sondern als bestätigte Defektklassen dokumentiert.

## Reproduktionsanleitung (fuer AXIOM)

1. Datei 08 (08_EXECUTABLE_CODE_AND_ENTRYPOINT.js) laden (SHA-256 in 99).
2. Phase RET: main_r48_8('RET') -> erwartet verdict RETENTION_ALL_PASS, Run-SHA 1c591c93...
3. Phase NEW: main_r48_8('NEW') -> erwartet 66/66 PASS, Run-SHA b3f468d7...
4. Kombiniert: sha256(shaRET + shaNEW) = 6df6a918...
5. Determinismus: Zweitlauf muss byteidentisch sein.
