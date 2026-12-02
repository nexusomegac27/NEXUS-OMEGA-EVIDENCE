# 11 INDEPENDENT AUDIT UND MUTATION (R48-08, Lane GLM R1)

## Lauf 1: Konstruktionsbefunde (Erstgutachten, versiegelt in 03)

Lauf 1a (vor Reparaturen): 66 Checks, 9 Fails.

1. MP06: compareRequiresProfile(null) gab null statt false zurueck; die Fehlender-Abweisung war defekt. Reparatur: explizite Boolesche Auswertung. Inhaltliche Erwartung unveraendert.
2. SY03: Erwartung bezog sich auf den vollen X17-Fluss (effects=2), das isolierte Szenario hat effects=1 vor dem Konflikt. Neuformulierung: Effects-Zaehler bleibt unveraendert (Invariante), keine Anpassung der Semantik.
3. SY05: Gap-Erkennung meldete missingUpTo:0 beim ersten Event (Off-by-one: hi=-1). Reparatur: Gap nur bei hi>=0 und seq>hi+1.
4. SM07: NEES-Verstellbeispiel 15.5 gab 3.063 (unter Gate 3.841459) und bewies damit nichts. Beispiel auf 16.5 geaendert (5.063 > 3.841459).
5. CL01: Doppelzaehlungsregel falsch (65+81+52 statt 52+81=133). Regel korrigiert: R48-5 (65) ist in R48-6 (81) enthalten.
6. W16: exakte FP-Gleichheit scheiterte (2.4 liegt als 2.3999999999999986 vor). Reparatur: numerische Toleranz 1e-9 (dokumentiert, konsistent mit Order-Dev-Print).
7. IN02/AD08/IP04: Platzhalter (FIRST_SEAL=null, RET_RECEIPT=null) - erwartete Fails vor Einbettung.

Lauf 1b (nach Reparaturen): 66 Checks, 3 Fails (IN02, AD08, IP04) - ausschliesslich Seal-/Receipt-Platzhalter. 63/66 inhaltlich PASS.

## Finalaudit (Lauf 2) und Determinismus

- Finalaudit: 66/66 PASS, verdict ALL_PREREG_CHECKS_PASS, Run-SHA NEW b3f468d74a14cc0b081ca8ac19f0c071a53c76e85ff1d2f923fcd9da94510b1a.
- Zweitlauf: identisches Ergebnis, identischer Run-SHA (Determinismus bestaetigt).
- Kombinierter Run-SHA: 6df6a918a2ed6f50bb2e32054c9fc38e564cc8cff3aa8a47fb8527056d13ac0e = sha256(shaRET + shaNEW).

## Mutationstests (Orakel-Empfindlichkeit)

- IN08: Evaluatior verwirft vacuity (GAP) und hartkodierte Praedikate (INVALID); nur beobachtungsbasierte Praedikate erhalten PASS.
- IN04: Mutationsversuch auf versiegelte Originalposition abgelehnt (hash-stabil).
- MP02: Wertaenderung +1e-6 verletzt Toleranzvertrag (erkannt); +1e-12 innerhalb (Vertrag dokumentiert).
- MP07: Scope-Upgrade EMULATOR -> PHYSICAL abgelehnt.
- CL05: ungueltiger Status (MAGICAL_PASS) im Receipt abgelehnt.
- IP06: zweiter paralleler Writer mit veraltetem expected_head abgelehnt (REJECTED_CAS_MISMATCH); nach Revocation DENIED_REVOKED.
- SY07: destruktiver Fallback waere als Byteverlust sichtbar (hash-Differenz), als verboten dokumentiert.
- CL02-Ablationen: Gate-off wuerde z=20 durchlassen (NIS 12.8 > Gate, mit Gate rejected); Dedup-off erzeugt Doppelwirkung (2 Effekte statt 1).

## Unabhaengigkeit und Grenzen

- Produzent=Gutachter (Restrisiko dokumentiert, nicht eliminierbar).
- R48-7-Adjudikation CLOSED_WITH_MATERIAL_CAVEATS_C1 wird als Carryover anerkannt: 52/52 nach 10 Reparaturen ist Entwicklungsbefund, keine unabhaengige Finalvalidierung.
- Parent-Discrepanz (R5-Hash) bleibt OPEN.
- Physische Geraete, externe Scorer und Holdout-Custody: nicht ausgefuehrt (DESIGN_ONLY/NOT_RUN/BLOCKED, kein PASS).
