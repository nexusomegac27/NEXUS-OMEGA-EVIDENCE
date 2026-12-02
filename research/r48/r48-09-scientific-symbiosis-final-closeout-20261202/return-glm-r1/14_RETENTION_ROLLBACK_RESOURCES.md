# R48-09 Retention- und Rollback-Ressourcen, Lane GLM R1

## Retention-Kette (in-process reproduziert)

| Runde | Anker | Wert | Status |
| --- | --- | --- | --- |
| R48-6 | Run-SHA ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7 | 81/81 | Reproduziert |
| R48-7 | Runner 02a3096cf037d6aaf1f2cd9adb3eef57a39312de37f2231488357f0b8f5f19e8; Run-SHA 1c591c93a61f7f27ed5c38b77ddf7da7eb3aae0a9c0d331a7409de9261c9efab | 52/52 | Reproduziert |
| R48-8 | Stack 08: 976cd84b66423e844cdb2730e761f6f5d4255fd9f7417e05ab9ed0b70315587b; NEW-Run-SHA b3f468d74a14cc0b081ca8ac19f0c071a53c76e85ff1d2f923fcd9da94510b1a | 66/66 | Reproduziert |
| R48-8 kombiniert | 6df6a918a2ed6f50bb2e32054c9fc38e564cc8cff3aa8a47fb8527056d13ac0e | sha256(shaRET+shaNEW) | Reproduziert |
| R48-9 RET | 010475a0a84ef336dc4713cece9ef42357feb60a84a7bd18e777eacb13dae428 | Kette gesamt PASS | Neu |
| R48-9 NEW | 03b89338e2f09a2ffa6bc5183bf34d2662f96bdf481cb6ac55fccc206495284b | 52/52 | Neu, Zweitlauf identisch |

Der bytegenaue Vorgaenger (R48-08-Order-ZIP, 64574f8b...) wurde in dieser Runde erneut als Byte-Stream dekodiert und gegen den Hash verglichen: MATCH. R9 besitzt damit einen bytegenauen, nicht rekonstruierten Vorgaenger.

## Rollback-Ressourcen

- Rueckkehrpunkt fuer die eigene Lane: R48-8-Stack (PR #506, OPEN DRAFT NOT MERGED, Head f68f7bda) ist unveraendert; R9 veraendert nichts an frueheren Runden.
- Runner-Rollback: Assemblierung ist reproduzierbar aus parts/ (part0_head_r9, part_firstjudg_r9, part_ij_sy_r9, part_ae_mp_r9, part_pb_cl_r9, part_main_r9) plus bytegenauem R48-8-Runner.
- Fortsetzung nach Abbruch: Letzter gueltiger Punkt ist der R48-9-First-Seal (f042b748...); danach der RET-Run (010475a0...), dann NEW (03b89338...). Jede Stufe ist unabhaengig reproduzierbar.
- Keine Schreibvorgaenge im Private-Science-Custody ausser dem autorisierten privaten Return-Kanal; physischer Root b97a3edf bleibt NOT_ACCESSED.
