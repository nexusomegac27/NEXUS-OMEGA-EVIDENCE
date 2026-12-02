# R48-09 Task- und Oracle-Register, Lane GLM R1

## EMB-orientierte lokale Aufgaben (ortsunabhaengig ausfuehrbar)

| Task | Oracler | Evidenzklasse |
| --- | --- | --- |
| T-IJ03/W21: X21-Analytik | eigenes erf (Maclaurin) vs AXIOM-Zahl, 1e-9 | ANALYTIC |
| T-IJ04: S0/S3/S5-Batterie | 3000 Trials, LCG-Seed 20261202 | LOCAL_SYNTHETIC |
| T-SY03: gepaarte Margin | margin 0.03, unteres 95%-CI | LOCAL_SYNTHETIC |
| T-SY04: Nullkalibrierung | 200 p-Werte, mean~0.5, low-share<0.12 | LOCAL_SYNTHETIC |
| T-SY05: Evaluator-Mutation | Mutations-Genauigkeit 0.00 vs 1.00 | LOCAL_SYNTHETIC |
| T-AE02: TOCTOU-Achsen | deklariertes 6-Achsen-Modell, 63/64 und 1/64 | LOCAL_SYNTHETIC (Rekonstruktion) |
| T-AE04: Deadline/Stutter | 5 Schritte x 10, Stutter +15: t=95 | LOCAL_SYNTHETIC |
| T-AE05/06: Epoch/CAS/Revocation | STALE_EPOCH_REJECTED, CAS_REJECTED, DEDUP | LOCAL_SYNTHETIC |
| T-MP02/W18: X18 | rekonstruierte ContentDedupReceiver | LOCAL_SYNTHETIC_RECONSTRUCTED |
| T-MP04/W19: X19 | rekonstruierter SyncNode + Readback-Fix | LOCAL_SYNTHETIC_RECONSTRUCTED |
| T-MP05/W20: X20 | DurableStoreR-Emulation (Commit/Reopen/Rollback) | LOCAL_PERSISTENT_EMULATION |
| T-MP06: Nebenlaeufigkeit/Migration | Idempotenz, Reordering, Teil-Batch, v1->v2 | LOCAL_SYNTHETIC |
| T-MP07: Golden Replay | eingefrorene Toleranz 1e-9, Versionsguard | LOCAL_SYNTHETIC |
| T-PB03: NIS-Verteilungsdistortion | Varianz post-Selektion < 0.45 vs ~1 pre | LOCAL_SYNTHETIC |
| T-PB04: ULP/Frame | Float-Assoziativitaet, Doppelabdeckung | LOCAL_SYNTHETIC |
| T-PB06: Konforme Abdeckung | 400 Kalibrierpunkte, [0.90, 1.00], Rang-Abstention | LOCAL_SYNTHETIC |

## Bewusst NICHT ausgefuehrte Pruefungen (kein PASS moeglich)

X20-Original (SQLite 3.46.1, WAL, synchronous=FULL): keine SQLite-Runtime im Pruefumfeld -> NOT_RUN_RESOURCE, Emulation nur als Emulation etikettiert. X18/X19 quellenexakt: GLM-R0-Quelle nicht verfuegbar -> rekonstruiert. AE02-Originalmodell: TOCTOU-Stack nicht verfuegbar -> deklarierte Rekonstruktion. Alle Geraete-/Emulator-Pruefungen: NOT_RUN_RESOURCE. Evaluatoren wurden selbst geprueft (SY05: Mutationsaufdeckung; CL03: Seal-Integritaet).
