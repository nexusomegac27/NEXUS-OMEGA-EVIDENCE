# R49-02 Return: Parent- und R1-Retention (01)

## Eingabekette, bytegenau verifiziert

| Artefakt | Bytes | SHA-256 |
| --- | --- | --- |
| R2-Order-ZIP (Issue #76) | 46.041 | 22474fbd19f03da7715d7494d4137a8fc67c6737386bb58f5154975d267693e5 |
| Parent R49-01 Order-ZIP | 29.294 | 7e925e1850b2fae5fb3f8b5ee9cc6abd4096b223a51201833c85bb4b51a08420 |
| Eigener R1-Return | 46.731 | 58ef684b442a3e992016d10206042cb4a161074dddf7d1f7ed43be60c7af39e7 |

Alle drei ZIPs wurden zur Laufzeit dekodiert, CRC-geprueft (Order 7/7, Parent 6/6, R1 15/15 Eintraege PASS) und gegen die erwarteten Anker verglichen (Receipt FR01). CRC-Fehler: keine.

## Anchors A-D

Die Anchors A-D sind in der R2-Adjudication als reine Hashes deklariert; die Quellbytes waren zu keiner Zeit verfuegbar (NOT_AVAILABLE).

- A: 54f33626187246dcf2b73769ae327445e84a8e4e2ee34c6b05e4f5898a282bd3
- B: 5ae500f2bee1177b203487b086b0ed7e0b9afcb8ec11e304cdaf84c45229f1a5
- C: 2584490877ebb02e30846170811b8ed4b74a87339a317b6b77fb5f3451878440
- D: 24f4f21a02fbefb710f659de2ad276d1874f76bad6cafd7bb7daf5c872896007

Die Hash-Deklaration in der Adjudication wurde per String-Check bestaetigt (Receipt FR01). Inhaltliche Pruefung der Anchor-Quellen ist NICHT moeglich und bleibt offen.

## R1-Retention (48 Designs des Parent)

Die 48 R1-Designs wurden vollstaendig auf R2 abgebildet (Receipt FR02):

- FB01, FB08: RE_EXECUTED_HERE (in R2-Checks erneut ausgefuehrt)
- MP06, RC03, RC05, MP05: RE_EXECUTED_LOCAL_EMULATION
- FB03, FB04: PARTIAL_DESK_ONLY_CARRIED
- uebrige 40: RETAINED_REFERENCED

Die R2-Matrix enthaelt 64 Designs (R49-02-T-0001 bis T-0064, Familien FR, DY, MC, UK, CO, BR, MP, VA zu je 8). Alle 64 wurden ausgefuehrt und registriert.

## R1-Anker, die in R2 erneut gefordert sind

- X22 (Actor/Generation/Scope-CAS): reproduziert, Receipt MP02, inklusive revocation-FORBID-Verschuerfung
- X24 (Unterbrechung in jedem Migrationsschritt): reproduziert, Receipt MP05
- X20 (Event+Outbox-Atomizitaet): als LOCAL_PERSISTENT_EMULATION typisiert, Receipt MP04, kein echtes SQLite
- FA=0/FR=0-Floor auf eigener Batterie: gehalten, Receipt VA02
