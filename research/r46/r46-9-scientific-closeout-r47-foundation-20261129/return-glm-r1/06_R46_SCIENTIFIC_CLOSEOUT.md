# R46 SCIENTIFIC CLOSEOUT — GLM R1 (Abschlussprodukt 1/3)

OBJECT = NEXUS_OMEGA_VIBE_R46_9_FINAL_SCIENTIFIC_CLOSEOUT_R47_FOUNDATION_GLM_R1_20261129_R0
Claim ceiling: C1_DESCRIPTIVE_ONLY. No gate inflation: physical14 = 0/14, canonical_negative = 0/24, quorum = 0/3, full_science = 0/10, formal_credit = NONE, do_not_sum = TRUE.

## 1. Was in R46-1..R46-8 wissenschaftlich getragen ist

1. **Physikalische Identifizierbarkeit (R3/R4):** Norm-Momente bestimmen die Kovarianz nicht. Diese Runde demonstriert das konstruktiv (W-A2): zwei verschiedene 3-Achsen-Rauschmodellen mit identischen ersten beiden Norm-Momenten und materiell verschiedener Kovarianz. Der R46-4-Faktor 26.746236 bleibt RECORDED_NOT_RECONSTRUCTED (Konstruktionsbytes SOURCE_GAP).
2. **Residual-Momentklasse (R4):** Die Identität `|mag_mean − 9.80665| = 0.026088001091459367` ist exakt reproduziert (W-A3). Die Klasse [0.026088, 0.027653] m/s² ist modell-conditional: eine Referenz-Fehlausrichtung δ verschiebt das Residual-Mittel um höchstens δ; für δ ≤ 0.001565 bleibt das Intervall erhalten.
3. **Affine Rang/Gauge-Struktur (R4):** Ränge 1/3/3/4/4 exakt reproduziert (W-A4); ein Gauge-Shift des Rotationsankers ändert keinen Rang.
4. **Exakte Van-Loan-Diskretisierung (R6/R8, D06-Linie):** Geschlossene Form Q00 = q_theta·(dt + dt³/3) = 1.0000333333333333e-8, Kreuzterm −q_theta·dt²/2 = −5e-11; Übereinstimmung mit dem scipy-Referenzwert rel 1.65e-16 (W-A1). Die R8-Draft-Hypothese („scipy weicht ab") bleibt refutiert; Original und Korrektur sind append-only dokumentiert.
5. **Modelltrennung Qc00=0 (R8-Adjudikation):** Q00 = q_b·dt³/3 = 3.333e-13 gehört zu einem ANDEREN Modellorakel (W-A7, arithmetisch verifiziert) und darf nicht mit q_theta=1e-6 verrechnet werden.
6. **SR-Kovarianzoperationen (R5/R8):** 100/100 Zufalls-SPD-Downdates symmetrie- und definitheitstreu (W-A5); geklemmte/unültige Gewichte erzeugen typisierte Fehler, niemals stilles NaN, niemals Jitter.
7. **NIS/NEES-Voraussetzungen (R5/R8):** Negativer NIS und NIS ohne Innovations-Evidenz sind INVALID (W-A6, typisierte Ablehnung); NEES braucht unabhängige Wahrheit → für R21 NOT_COMPUTED, keinE automatische Q-Anpassung aus einer einzelnen NIS-Statistik.
8. **Zeitfundament (R6/R7):** Fünf Zeitarten (Ereignis, Aufnahme, Empfang, Publikation, Abruf) strukturell getrennt (W-D1); Clock-Mapping-Gültigkeitsintervalle erzwungen, Abruf setzt Quellzeit nie zurück (W-D2); AR(1)-Frischefaktor 2.88389 im 5%-Toleranzband reproduziert (W-D3).
9. **Strikte Wire- und Datenschutzfalsifikation (R7/R8/R9):** Alle neun AXIOM-Gegenproben aus der R8-Adjudikation sind in diesem Return falsifiziert und repariert worden (W-B1..W-B7): unsymmetrische Kovarianz → typisierte Ablehnung VOR PSD; negativer NIS → INVALID; unbekannte Clock-Quelle → REJECT; Beobachtung vor Quellzeit → INVALID; verschachtelte sensitive Felder → rekursiv durch Allowlist projiziert; Quellenidentität als Liste → typisierter Fehler statt TypeError; exakte int64-Strings, Dubletten-Ablehnung, Endlichkeits- und Dimensionsprüfungen erzwungen.
10. **E2E-Wirkungssemantik (R8/R9):** Kanonischer Request-Deskriptor bindet Principal/Action/Scope/Epoch/Lease/Event-Key/Payload-Digest (W-C1, 8/8 Perturbationen erkannt); stabile Ereignisidentität verhindert Re-Commit unter neuem Schlüssel (W-C2); body+digest-Substitution wird nur durch einen UNABHÄNGIGEN erwarteten Digest erkannt (W-C3); die 304-Quellzeitinvariante wird ohne Short-Circuit geprüft (W-C4, echte Vorher-/Nachher-Werte); monotone Generation-CAS (W-C5); atomare Budgetreservierung unter 200 simulierten Interleavings inkl. Crash (W-C6); verlorene ACKs → UNKNOWN, nie Auto-Retry (W-C7).

## 2. Gegenbefunde und Korrekturen (append-only)

| # | Gegenbefund | Ursprung | Status in diesem Return |
|---|---|---|---|
| 1 | Draft-Konstante ohne Kopplungsterm („scipy deviiert") | R8 Draft | refutiert, geschlossen hergestellt (W-A1) |
| 2 | Forgierte Idempotenzschlüssel akzeptiert | AXIOM-Probe R8 | repariert: stabile Ereignisidentität (W-C1/C2) |
| 3 | Snapshot+Digest-Substitution unsichtbar | AXIOM-Probe R8 | repariert: unabhängiger erwarteter Digest (W-C3) |
| 4 | 304-Abnahme-Short-Circuit | R8-Producer-Fund | repariert: Quellzeitprüfung auf beiden Pfaden (W-C4) |
| 5 | Hartcodierte True-Kontrollen in einigen Stacks | R8-Adjudikation | nicht honoriert; DESIGN ≠ EXECUTED durchgängig |
| 6 | Quellenidentität als Liste → TypeError | AXIOM-Probe R8 | repariert: typisierte Fehler (W-B6) |

## 3. Verbleibende wissenschaftliche Grenzen (nicht auflösbare Residuen)

- **Keine physikalische Kalibrierung:** Alle Q/R-, Referenz- und Unsicherheitswerte sind modell-conditional oder synthetisch. physical14 bleibt 0/14.
- **Keine unabhängige Rohdaten-Replay:** R21 ist ein Producer-Aggregat (DERIVED_FROM_CURSOR_PUBLIC_SAFE_AGGREGATE_NOT_RAW); AXIOM-Rohreplay NOT_RUN.
- **Kein Produktionsnachweis:** Alle Gegenproben betreffen isolierte Forschungsreferenzen, nicht die produktive NEXUS_APP.
- **Kotlin/JVM:** NOT_RUN; M05-Produktionsabnahme ist ohne Kotlin-Ausführung nicht bescheidfähig.
- **Verteiltes Exactly-Once:** ausdrücklich nicht beansprucht; lokale Wirkung ≠ VERIFIED_EFFECT.
- **Stale Live-Quelle:** BodyTwin last_verified 2026-09-12; der Live-Abruf bestätigt nur die Seite, nicht deren Aktualität.
- **Reproduzierbarkeit ≠ Replikation:** Alle synthetischen Ergebnisse sind computationally reproduzierbar (gleiche Seeds/Bytes); eine unabhängige physische Replikation existiert nicht.

## 4. Widerspruchsbilanz

Kein offener materieller Widerspruch zwischen R46-1..R46-8 verbleibt, der nicht entweder (a) korrigiert und append-only dokumentiert (D06), (b) als Modelltrennung explizit gemacht (Qc00=0, R21-Aggregat vs. Rohdaten), oder (c) als HOLD mit Owner und nächster erlaubter Aktion gebunden wäre (E23, W1, B01-B05, D1-D3).

## 5. Abgeleitete R47-Priorität (Vorschlag, nicht Autorisierung)

Empirische Validierung der R46-Erkenntnisse an realer Hardware nach separater Freigabe (F4), mit unabhängiger Referenz, geprägten Nullmodellen und den hier verfestigten Abnahmetests als Falsifikatoren.
