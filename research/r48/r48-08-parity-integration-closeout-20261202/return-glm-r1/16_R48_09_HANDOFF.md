# 16 R48-09 HANDOFF (Kandidatenledger-Vorentwurf, Lane GLM R1)

R48-09 = Final Closeout, danach Cursor-Handoff. Dies ist ein Vorentwurf; finale Zuordnung nur durch AXIOM-Adjudikation in R9 (CL06: final=PENDING_R9).

## Kandidatenledger (Vorentwurf)

| # | Kandidat | Vorschlag | Begruendung |
|---|---|---|---|
| 1 | X16-Vertrag: NIS als Filter, nicht als Referenz-Authentifizierung | ACCEPT_WITH_CAVEATS | Exakt reproduziert; Blindzone (16 Grad akzeptiert, 0 Grad verworfen) ist belastbar; Caveat: Reanchor braucht separat abgesicherte Referenz-Erkennung (BT04) |
| 2 | X17-Empfaengervertrag (APPLIED/REPLAY/CONFLICT, Effects-Invariante) | ACCEPT | Exakt reproduziert, erweitert um Outbox/Gaps/Migration (SY01-SY08); in-memory Limitierung respektiert |
| 3 | W13-W15-Guard-Defektklassen | ACCEPT_WITH_CAVEATS | 3/3 erneut bestätigt auf quellenexakter Klasse; Caveat: Klasse wird bewusst nicht gefixt (Wiederverwendung), Fix ist R9-Entscheid |
| 4 | CF01-Richtungsanker (aus R48-7) | DEFER | Richtungsreplikation haengt an Kollektivkalibrierung; unabhaengige Bestaetigung fehlt |
| 5 | EGASO (historisch) | SUPERSEDED | design-only heritage, kein aktiver Pfad |
| 6 | Automatische Uebernahme von Kollektiv-Resultaten | REJECT | AUTOMATIC_ADOPTION=NO; Adjudikation bleibt manuell (CIC) |

Nicht zur Abstimmung vorgelegt (typisierte Luecken, siehe 15): Holdout-Custody, ESNR-Schwelle, physische Geraeteevidenz.

## Cursor-Plan (CL07, gestuft)

1. R9-Adjudikation durch AXIOM (Operator).
2. Operator-Autorisierung Geraetzeeinsatz (physisches Android, autorisierte Kandidaten OPPO-CPH2219 / PIXEL-9A).
3. Staged Implementierung mit Parity-Receipts (18 Felder) je Komponente, ein Release-Kohort.
4. Geraeteevidenz: zunaechst EMULATOR_PASS, dann PHYSICAL_DEVICE_PASS; Scope-Upgrade-Versuche bleiben verboten (MP07).

CURSOR_ACTION=NONE in dieser Runde; keine Implementierung vorgezogen (CL08: 0 Deploy-Skripte, 0 APK, 0 CUSTODY-Writes; finale Uebergabe erst nach R9).

## Offene Punkte fuer R9

1. R5-Parent-Discrepanz (OPEN) klären.
2. Holdout-Custodian etablieren oder Luecke endgueltig typisieren.
3. ESNR-Schwelle: universelle Schwelle weiter verweigern oder formal begruenden.
4. Guard-Fix-Entscheid (W13-W15): Fix vs. bewusste Erhaltung.
5. R7-Quellen-Quarantaene aufloesen (unabhaengige Re-Verifikation HLR/FRR-W, SMT).
6. Parity-Receipts fuer Builds/Geraete befuellen (Build-SHA, installed_identity, replay_fixture_sha256).
