# R48-09 Tatsaechliche Ausgaben (korrigierte Kernzahlen), Lane GLM R1

## Lauf-Receipts

| Phase | Ergebnis | Run-SHA-256 |
| --- | --- | --- |
| R48-09 RET (in-process R48-8-Kette) | RETENTION_ALL_PASS (52/52 R48-7 + 81/81 R48-6, R48-8 NEW 66/66) | 010475a0a84ef336dc4713cece9ef42357feb60a84a7bd18e777eacb13dae428 |
| R48-09 NEW (48 Designs + W18-W21) | 52/52 PASS, ALL_PREREG_CHECKS_PASS | 03b89338e2f09a2ffa6bc5183bf34d2662f96bdf481cb6ac55fccc206495284b |
| Zweitlauf NEW | identisch (Determinismus) | 03b89338e2f09a2ffa6bc5183bf34d2662f96bdf481cb6ac55fccc206495284b |
| Kombiniert R48-9 | sha256(shaRET + shaNEW) | b7b844555d319853b05515f92910234cb7997840b928e2fa1834efad05fe1b74 |

## Reproduzierte Kernzahlen

- X21/W21: Deckung bei rho=0.9 = 0.8449468426293338 (eigene erf-Reihe, Abweichung < 1e-9 zur AXIOM-Analytik); Var(mean) 0.95 vs naive 0.5.
- IJ04: S3 (Auswahl) >= S5 (Deliberation) ueber 3000 ressourcenbereinigte Trials; Simpler-Winner erhalten.
- AE02: 63/64 zusammengesetzt abgewehrt, 1/64 (v63) volle Familie (deklariertes Rekonstruktionsmodell).
- AE04: Stutter-Fall t=95 gegen Deadline 50 (verletzt), Budget 100 erreicht; Terminierung garantiert.
- MP02/W18: X18 reproduziert (APPLIED, CONTENT_DUPLICATE_NO_EFFECT, 1 statt 2 Ereignisse) an rekonstruierter Klasse.
- MP04/W19: X19 reproduziert (REPLAY, outbox 0, readback 'changed'); Fix haelt Konflikt in Quarantaene.
- MP05/W20: Commit+Reopen erhaelt Event+Outbox; Rollback verwirft s/2 vollstaendig (Emulation, kein SQLite).
- MP07: Golden Replay NIS 3.2 bei Toleranz 1e-9; Versionsabweisung aktiv.
- PB03: NIS-Gate-Selektion entstellt die Verteilung (post-Selektionsvarianz < 0.45 gegen ~1 vorher); obere Quantile leer.
- PB06: konforme Abdeckung im Zielband [0.90, 1.00]; rangdefiziente Ellipse -> Abstention.

## Ehrliche Grenzen der Zahlen

Alle LOCAL_SYNTHETIC-Ergebnisse gelten nur im deklarierten Modell. Keine der Zahlen stuetzt einen physischen, Geraete- oder LLM-Wirksamkeitsanspruch. X18/X19 sind nicht quellenexakt; die Originalklassen (SHA b86ad71c...) lagen nicht vor.
