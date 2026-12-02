# R48-09 Cursor-Handoff und Abschlussregister, Lane GLM R1

## Status der R48-Serie (Abschluss dieser Lane)

R48-01 bis R48-05 CLOSED, R48-06 bis R48-08 SCOPED CLOSEOUT (mit Material-Caveats), R48-09 finale wissenschaftliche Runde. AUTOMATIC_R48_10_START = NO. CURSOR_ACTION = NONE bis AXIOM-Final-Adjudikation und Operator-Autorisierung.

## Gestufte Cursor-Blaupause (CL05)

| Stufe | Inhalt | Zustaendig |
| --- | --- | --- |
| 1 | Quelleninventar und Snapshot (alle R48-Stacks, Order-ZIPs, Hashes) | R9 (liegt vor) |
| 2 | Gemeinsame Spezifikationen, Event-/Intent-/Content-/Receipt-Identitaeten | R9 (liegt vor) |
| 3 | Golden Replay Fixtures und Toleranzvertraege | R9 (liegt vor) |
| 4 | Android-Build der NEXUS_SMARTPHONE-SENSORIK APP | Cursor |
| 5 | APK-Installation und installierte Identitaet | Cursor nach Autorisierung |
| 6 | Physische Geraete-, Offline- und Wiederanlaufpruefung (CPH2219, Pixel 9a) | Cursor nach Autorisierung |
| 7 | Release inkl. Migration und Rollback | nach tatsaechlicher Abnahme |

## DO_NOT_IMPLEMENT-Register (aus eigener R9-Sicht)

- Content-only Event-Dedup ohne Event-Identitaet (X18): nie.
- Outbox-Raeumung ohne aktuellen Readback (X19): nie.
- NIS als Referenzauthentifikator (X16-Linie): nie; nur als konditionales Konsistenzmass.
- ESNR als alleinige Entscheidungsmetrik (IJ07): nie.
- Pauschale Mehrheit / pauschale Abwertung korrelierter Gruppen: nie als Universalfall.
- v63 in Produktion: gesperrt (DEFER); Forschungsartefakt darf bleiben.
- Emulator-Evidenz als Geraete-Evidenz ausgeben: nie (NO_FALSE_PARITY).

## Offene Lanes nach R9 (keine kuenstlich geschlossenen Fragen)

1. Quellenbeschaffung der fuenf R8-Experten-Runner fuer quellenexacte X18/X19- und TOCTOU-Replays.
2. SQLite-/Room-Persistenz auf echten Geraeten inkl. Prozessabbruch und Stromausfall (X20-Originalscope).
3. Physische Sensorikkampagne fuer Q/R und SMT 1/4 bis 4/4 (neue Captures nur mit Operator-Autorisierung, NEW_PHYSICAL_CAPTURE = NO fuer diese Lane).
4. LLM-Effektivitaetslane bleibt separat und unbelegt (NOT_LLM_EFFICACY).
5. Produktionsentscheidungen je Kandidat nach AXIOM-Final-Adjudikation.
