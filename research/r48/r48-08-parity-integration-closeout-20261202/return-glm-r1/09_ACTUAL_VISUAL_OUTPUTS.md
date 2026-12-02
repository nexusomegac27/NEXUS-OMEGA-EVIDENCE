# 09 ACTUAL VISUAL OUTPUTS (R48-08, Lane GLM R1)

Alle Outputs sind reale Runner-Ausgaben dieser Sitzung (Sandbox, deterministisch). Raster: physische Geraete = NOT_RUN_RESOURCE, LLM-Effizienz = NOT_LLM_EFFICACY.

## X16-Tabelle (W16, exakt aus Order-Dev-Witness portiert)

```
z      x          nis     accepted   (Gate 3.841459)
0      2.4        28.8    REJECT
12     12         0       ACCEPT
16     15.2       3.2     ACCEPT   <- falsche Referenz akzeptiert (Blindzone)
20     18.4       12.8    REJECT
accept interval: 7.6174 .. 16.3826   (12 ± sqrt(5*3.841459))
```

Falsifizierung: Das NIS-Gate allein authentifiziert keine Referenz.

## X17-Sequenz (W17, exakt aus Order-Dev-Witness portiert)

```
key    payload     code       effects
s/2    "b"         APPLIED    1
s/1    "a"         APPLIED    2
s/1    "a"         REPLAY     2
s/1    "changed"   CONFLICT   2
rows["s/1"] == sha256("a"); assert effects==2
```

Falsifizierung: Durability-Lesart; frischer Empfaenger ("Neustart") hat rows={} und effects=0 (in-memory only).

## Retention (RET-Phase, in-process)

```
R48-7 runner (quellenexakt, SHA 02a3096c...):  52/52 PASS, Run-SHA 1c591c93... reproduziert
R48-6 embedded:                                81/81 PASS, Run-SHA ce8d394f... reproduziert
Total retention checks in-process:             133/133 PASS
```

## R48-8 Finallauf (NEW-Phase)

```
checks: 66 (64 designs + W16 + W17)   failed: 0
verdict: ALL_PREREG_CHECKS_PASS
byFamily: IN:8 MP:8 SY:8 SM:8 BT:8 AD:8 IP:8 CL:8 W1:2
runSha(NEW): b3f468d74a14cc0b081ca8ac19f0c071a53c76e85ff1d2f923fcd9da94510b1a
combined:    6df6a918a2ed6f50bb2e32054c9fc38e564cc8cff3aa8a47fb8527056d13ac0e   = sha256(shaRET + shaNEW)
```

## Kernzahlen der 64 Designs (Auswahl)

- MP02: Toleranz wirkt: 1e-6 erkannt, 1e-12 innerhalb.
- SM06: konservative Fusion: Var 4.0 vs. naive 2.0; FCR-Proxy 0.18 vs. 0.31.
- AD05: ESNR 94.99 vs. 0.75 reproduziert; H-Scores: A=-0.250, B=0.733 (Inversion aufgeloest).
- AD06: Stichproben-Akzeptanzquote 0.818 vs. Populationsquote 0.333; FRR-W 0.2951 vs. naiv 0.1889.
- AD07: kollektiv 0.711 vs. individuell 0.500 (Heterogenitaetsszenario).
- AD08: machbar bis B3 (Cap 2.0); B4 (2.3) ueber Cap, dokumentiert.
- SY06: Restart: effects=1 (keine Doppelwirkung); Exhaustion: saubere Ablehnung, kein Teilschrieb.
- IP06: CAS-Mismatch abgelehnt; nach Revocation abgelehnt; verlorener ACK -> REPLAY.
