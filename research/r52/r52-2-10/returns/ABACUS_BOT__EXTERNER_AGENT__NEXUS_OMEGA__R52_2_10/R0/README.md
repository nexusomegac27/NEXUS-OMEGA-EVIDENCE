# R52_2_10 — ABACUS Expert Return (R0)

**Self-ID:** `ABACUS_BOT__EXTERNER_AGENT__NEXUS_OMEGA__R52_2_10`
**Order:** `NEXUS_OMEGA_AXIOM_R52_2_10_INTEGRATION_ORDER_20261218_R0`
**Order-SHA256:** `fc5f4fc85fbb24aa0f907c5330eb96d4fdf6644417862d4e407f59bd1815421a`
**Parent:** `NEXUS_OMEGA_AXIOM_R52_2_9_EXTERNAL_INTEGRATION_ORDER_20261218_R0` (`fba789d0…b865`)
**Verdikt:** `HOLD` · **Claim-Decke:** `C1_DESCRIPTIVE_ONLY` · **TRUTH_AUTHORITY:** `NONE`
**Gate geschlossen:** keines.

## Messstand

| Prüfbestand | Ergebnis |
|---|---|
| Orakel | `CHECKS_TOTAL=77 CHECKS_PASS=77 CHECKS_FAIL=0` |
| E-Fälle (22) | `PASS=17 FAIL=0 NOT_RUN=6` |
| G-Fälle (16) | `PASS=16 FAIL=0 NOT_RUN=0` |
| Mutanten (20) | `KILLED=17 SURVIVED=3 COMPILE_FAIL=0 MATERIALISE_FAILED=0` |
| Replay (G13) | 16 Traces, 1100/1300 Records, 0 Byte-Abweichungen |

Die drei Survivor sind **ausnahmslos Kontrollmutanten** (N07, N08, N15) — sie dürfen nichts ändern.
Kill-Rate ohne Kontrollen: 17/17.

## P0-Fixes am Kandidaten (jeder mit Messung)

| ID | Inhalt | Wirkung |
|---|---|---|
| P0-1 | verbindlicher 50-Byte-Codec (`requireLayout`) | E02 FAIL → PASS |
| P0-2 | Konflikt als dauerhafte Erfolgssperre | Konflikt kann keinen Erfolg mehr liefern |
| P0-3 | Fence + Receipt + Record-Root in **einer** Transaktion, Reread innerhalb der Tx | E10 FAIL → PASS |
| P0-4 | echtes TOCTOU über `sealAgainst(snapshot)` | E09 FAIL → PASS |
| P0-5 | deklarierte Sollmenge gegen kanonischen Digest | G05 in allen vier Lagen grün |
| P0-6 | ACK nur für **angeforderte** Generation | G07 belegt die Bindung |

## In dieser Runde geschlossene Orakellücke

**N18** überlebte zunächst: „Schreiben nach dem Fence wird nicht mehr verweigert". Ursache war
die Prüfung, nicht der Kandidat — E21 lief auf `RepairTestDurable` (LinkedHashMap), der Mutant
traf `RepairSqliteDurable`. Das ist die von AXIOM benannte R8-Schwäche, und sie steckte noch in E21.

E21 misst jetzt auf der echten Engine zwei Dinge: (a) TOCTOU-Verweigerung, (b) Verweigerung eines
Schreibversuchs nach dem Fence. Nachmessung des Mutanten:

```
CASE R9-E21 VERDICT=FAIL :: staleRefused=true fenceRefused=false sealed=true
```

N18 ist damit **KILLED**.

## Build-Belege

| Beleg | Ergebnis |
|---|---|
| Build 1 (Arbeitsordner) | `exit 0` |
| Build 2 (`out_r8probe` gelöscht, Neuaufbau) | `exit 0` |
| Absichtlich defekter Build | `exit 1`, 4 Compilerfehler |

## Grenzen

- **T18** `NOT_RUN_BY_EXPERT` — Rohbytes nicht in Verwahrung, keine Verteilung.
- **APK VC29** nicht vorhanden → Signatur/DEX/Android-Runtime `NOT_RUN`.
- **Sechs Originalquellen** fehlen → `SOURCE_GAP` mit typisiertem Substitut, keine Rekonstruktion.
- **E01/E03/E04/E05/E08/E16** `NOT_RUN` mit konkretem Grund.
- **Eigene Fehler F110–F121** sind offengelegt, nicht als Kandidatendefekte verbucht.

## Dateien

| Datei | Inhalt |
|---|---|
| `NEXUS_OMEGA_ABACUS_R52_2_10_EXPERT_RETURN_20261218_R0.zip` | vollständiger Stack (71 Mitglieder) |
| `…zip.sha256` | `3747c93cd6c91b1dce53c3723a2d8e1546a83c77fbb7ca885db3f3291ddc8b83` |
| `MACHINE_VERDICT.json` | maschinenlesbares Verdikt |
| `RETURN.json` | Ledger über 156 IDs mit Soll/Ist, Kommando, Loghash, Evidenzklasse |

**Kein Gate geschlossen.** Ein PASS auf einer eigenen Prüfung ist kein Gate-Abschluss.
