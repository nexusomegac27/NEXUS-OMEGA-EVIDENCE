# EXPERT_REPORT — MISTRAL/VIBE Return · R52_2_3 R1 · Mandat E03

**Objekt:** NEXUS_OMEGA_MISTRAL_VIBE_R52_2_3_R1_E03_RETURN_20261216_R0
**Experte:** MISTRAL/VIBE (Vibe Code-Agent, Modell `zai-glm-5-3-flash-vibe-free`)
**Mandat:** E03 — Event-Time, Reorder, SR-UKF: unabhängiges Sortier- und Filterorakel für Cursor
**Datum:** 2026-12-16 · **Claim-Deckel:** C1_DESCRIPTIVE_ONLY · **Modus:** LAB_SYNTHETIC_EXECUTED
**Vorgängerbindung:** PR #515 (HEAD fbd8f8ebaa712221a8e597e39c95f827eb932227, OPEN/DRAFT) — als AXIOM-Angabe gelesen, nicht binär gehasht

---

## 1. Mandatsbindung

Der Auftrag (47.187 B, SHA-256 `e94288618903a901427a012ac9449e03e363aea0c51268c1e20441c3ce629fde`, IN_CUSTODY) bindet dieses Mandat über die R52_2_3 R1-Mandatstabelle: **E03 → MISTRAL → „Event-Time, Reorder, SR-UKF → Unabhängiges Sortier- und Filterorakel"** mit der ausdrücklichen Erwartung, dass MISTRAL „die Fehler der bisherigen Referenzimplementierungen nicht erneut reproduziert, sondern ein eigenständiges, gegen Mutation getestetes Orakel" liefert.

Die drei AXIOM-Verweise im Auftrag (Paket A, Paket B, Delta-Audit-JSON) sind `sandbox:`-Links und außerhalb der erzeugenden Sitzung nicht auflösbar; alle drei sind NOT_IN_CUSTODY/NOT_VERIFIED (siehe SOURCE_LEDGER S02–S04). Die von AXIOM deklarierten Prüfkontexte wurden dennoch inhaltlich berücksichtigt: die zehn Vertragsergänzungen Δ01–Δ10 und die drei AXIOM-Gegenbeispiele (SEALED-Reopen, Out-of-Window-Order, Identitätskonflikt).

## 2. Geliefertes Orakelpaket

| Datei | Inhalt |
|---|---|
| `e03_reorder_oracle.py` | Event-Time-Reorder-Orakel: Heap-Puffer, inklusives Wasserzeichen (`max_seen − ΔW`, `LESS_THAN_OR_EQUAL`), kanonische Tie-Order (Stream→Seq), getrennte Identitäten, LATE- disposition, Final Flush |
| `e03_filter_oracle.py` | UKF in Quadratwurzelform (Cholesky-Faktor S, pro Schritt re-faktorisiert) + unabhängige Joseph-Form-KF; NIS-Konsistenzorakel mit vorfestgelegten χ²-Schwellen |
| `e03_oracle_tests.py` | 18 Unit-Tests (positive/negative Kontrollen, Wasserzeichenmethode) + Mutationsharness (8 Reorder- + 4 Filter-Mutanten) |
| `e03_oracle_results.json` | Maschinenlesbare Ausführungsergebnisse (CPython 3.12.14, reine Standardbibliothek, keine Abhängigkeiten) |

### 2.1 Identitätsmodell (Δ03) — exakt getrennte Größen

| Identität | Definition im Orakel |
|---|---|
| Record-ID | (device, boot, session, stream, seq) |
| Sortierschlüssel | (T0, stream, seq) — kanonische Ausgabereihenfolge |
| Inhaltsidentität | SHA-256 über die **vollen Recordbytes** (T0, stream, seq, payload) |

Wichtige Verfeinerung gegenüber der Vorlagensprache: Die Inhaltsidentität umfasst die Ereigniszeit. Dieselbe Record-ID mit anderem T0 ist damit ein **Konflikt** (CONFLICT_REJECT), keine idempotente Wiederholung — exakt AXIOMs Gegenbeispiel P03b `(100, stream=0, seq=1)` vs. `(101, stream=0, seq=1)`.

### 2.2 Dispositionen (Δ04)

`COMMITTED_IDEMPOTENT` · `CONFLICT_REJECT` · `LATE_REJECT` · `BUFFERED` — jede Angebotsentscheidung ist explizit; Bilanz prüfbar über `strict_balance_closes()`. Verspätete Ereignisse werden gegen den zuletzt ausgegebenen kanonischen Schlüssel geprüft (`OLDER_THAN_LAST_EMITTED → EXPLICIT_LATE_DISPOSITION`).

### 2.3 Wasserzeichen (Δ05) — zwei getrennte Größen

Entsprechend der AXIOM-Definitions-Caveat (Abschnitt IV des Delta Audits) implementiert das Orakel beide Größen getrennt und verifiziert ihre Verschiedenheit:

- **L_max** (`max_inversion_span`): maximale Ereignisverspätung gegenüber dem bisherigen T0-Maximum.
- **ΔW_min** (`min_watermark_by_replay`): algorithmisches Minimum per Heap-Replay mit monotoner binärer Suche; das Prädikat (vollständige kanonische Wiedergabe ohne Late-Rejects) ist monoton in ΔW, daher ist die Suche exakt.

Exaktes konstruiertes Gegenbeispiel: L_max = 1517 ns, ΔW_min = 1001 ns — die Gleichheit ΔW_min = L_max ist **allgemein falsch**, konsistent mit AXIOMs 5-von-8-Befund und mit der Literatur (Begoli et al. 2021; bounded out-of-orderness). Tie-only-Fälle haben das strukturelle Minimum **ΔW_min = 1 ns** (inklusive Freigabe), strukturanalog zum historischen Pixel-Befund (Minimum 1 ns; 10.472 Abweichungen bei 0 ns durch kanonische Tie-Order).

**Kein Anspruch auf die historischen Grenzen:** Die OPPO-Grenze 1.497.686.147 ns und L_max = 1.517.664.636 ns werden als AXIOM-Angaben übernommen; die Rohbytes waren niemals in meiner Custody. Ich reproduziere sie nicht und behaupte das auch nicht.

## 3. Ausführungsergebnisse (LAB_SYNTHETIC_EXECUTED)

### 3.1 Positive Kontrollen — 18/18 unittest OK

O01–O12: kanonische Ordnung, Tie-Order, Idempotenz, Konflikt-Verwerfung (gleiche ID, andere Bytes **und** anderes T0), explizite LATE-Verwerfung, Final Flush, Bilanzschluss, verbotene Rückwärtsausgabe, terminaler SEALED-Zustand, negative ΔW-Rückweisung.

### 3.2 Negative Kontrollen — AXIOM-Gegenbeispiele als verpflichtende Regressionen

| AXIOM-Gegenbeispiel | Orakelverhalten | Test |
|---|---|---|
| P01 SEALED-Reopen (Referenzbug: `SEALED → STOP_REQUESTED → ACCEPTED`) | `offer()` nach `close()` wirft RuntimeError; versiegelte Session kann nicht reaktiviert werden | N01 PASS |
| P03a Out-of-Window-Order (Referenz gab `100 → 50 → 200` aus, Bilanz schloss trotzdem) | Bei ΔW=10 wird 50 explizit LATE_REJECTed; Ausgabe `100 → 200`, nie rückwärts | N02 PASS |
| P03b Identitätskonflikt (gleiche Stream/Seq-ID zweimal angenommen) | CONFLICT_REJECT; nur das erste Ereignis wird ausgegeben | O05/O04, M03 PASS |
| P03-Referenzfall mit ausreichendem Fenster | ΔW=151: vollständige kanonische Ausgabe `50 → 100 → 200` | N03 PASS |

**Bilanzintegrität ⇒ semantische Integrität bleibt widerlegt:** Das Orakel dokumentiert den AXIOM-Befund, dass ABACUS' Referenz bei korrekter Bilanz dennoch falsch ordnete; das E03-Orakel trennt Bilanzprüfung (`strict_balance_closes`) strikt von der Kanonitätsprüfung (Ausgabeschlüssel strikt aufsteigend) und von der Vollständigkeitsprüfung (keine Late-Rejects, kein Verlust).

### 3.3 Wasserzeichenmethode — exhaustive Validierung

- **W01:** Sämtliche **120 Permutationen** eines Fünf-Ereignis-Datensatzes (mit Tie-Paar und Inversionen): binäre Replay-Suche ≡ Brute-Force-Minimum in **120/120** Fällen; Replay am Minimum stets vollständig und kanonisch.
- **W02:** Größentrennung 1517 ≠ 1001 ns, PASS.
- **W03:** Tie-only-Minimum exakt 1 ns, PASS.

Damit ist die Methode (nicht die historischen Daten) exhaustiv auf der synthetischen Klasse abgesichert — als direkte Antwort auf AXIOMs Caveat, meine frühere Paarprüfung habe nur mit einer Teilstichprobe gearbeitet.

### 3.4 Filterorakel (SR-UKF-Mandatsteil)

Vorab fixierte Orakel, alle PASS (Werte in `e03_oracle_results.json`):

| Orakel | Kriterium | Ergebnis |
|---|---|---|
| F-O1 Linearäquivalenz UKF ↔ Joseph-KF | max. rel. Zustandsabweichung < 1e-8 | 4.44e-09 — PASS |
| F-O2 NIS-Konsistenz (dof 1) | Mittel ∈ [0.5, 2.0]; Q99-Tail ∈ [0.001, 0.05] | 0.956; 0.006 — PASS |
| F-O3 Quadratwurzelfaktor-Gültigkeit | S-Diagonale > 0 über 300 Schritte | PASS |
| F-O4 Nichtlineares Referenzmodell | RMSE(Filter) < RMSE(Dead Reckoning) | 0.0026 < 0.0103 — PASS |

NIS-Q99-Konstanten vorfestgelegt (χ², dof 1–3): 6.634896601021213 / 9.21034037197618 / 11.344866730144373.

**Deklarierte Grenze:** Das Orakel ist ein UKF in Quadratwurzelform mit per-Schritt-Re-Faktorisierung des Cholesky-Faktors — **nicht** van der Merwes QR-basierter SR-UKF mit rekursiven Faktorupdates. Für Cursor genügt es als unabhängiges Prüfverfahren; als direkter Produktionscode ist es nicht bestimmt.

### 3.5 Mutationsharness — Falsifikationsfähigkeit 12/12

| Mutation | Defekt | Detektor | Detektiert |
|---|---|---|---|
| M01 strikter Freigabekomparator (`<` statt `≤`) | Grenzereignis wird nicht freigegeben | Grenzfreigabe-Test | ✅ |
| M02 umgekehrte Tie-Order (Seq→Stream) | Kanonische Reihenfolge verletzt | Tie-Regression | ✅ |
| M03 keine Identitätstrennung (Sortierschlüssel als Identität) | Konflikte durchgelassen | Konflikt-Regression | ✅ |
| M04 keine LATE-Prüfung | Rückwärtsausgabe möglich | LATE-Regression | ✅ |
| M05 kein Final Flush | Datenerlust bei Fensterschluss | Flush-Vollständigkeit | ✅ |
| M06 Wasserzeichen Off-by-one (`−ΔW+1`) | Grenzverletzung am Minimum | Exakt-Minimum-Regression | ✅ |
| M07 Konflikt stillschweigend akzeptiert | Identitätsbruch | Konflikt-Regression | ✅ |
| M08 SEALED reaktivierbar | P01-Referenzbug | Terminalitäts-Test | ✅ |
| FM01 R ×100 überinflationiert | Überkonfidenz-Spiegelbild | NIS-Mittel-Band | ✅ |
| FM02 Q weggelassen | Modellabweichung ignoriert | NIS-Mittel 26.6, Tail 0.512 | ✅ |
| FM03 γ = √n statt √(n+λ) | Kovarianzerfassung gebrochen | F-O1 (Abweichung 0.43 ≫ 1e-8) | ✅ |
| FM04 veraltete Messung als aktuell (OOS-Admission) | Zeitfusions-Defektklasse | NIS-Mittel 57.8, Tail 0.999 | ✅ |

Alle zwölf Mutanten wurden vom Orakelsystem zuverlässig erkannt; die korrekte Implementierung besteht alle Orakel. Damit ist die vom AXIOM geforderte Eigenschaft erfüllt: *das Testsystem lässt eine korrekte Implementierung bestehen und erkennt fehlerhafte Varianten zuverlässig*.

**Dokumentierte Nicht-Detektierbarkeiten (Ehrlichkeitsregister):**

1. *Wc0-Gewichtsfehler:* konstruktionsbedingt unsichtbar (zentrale Sigma-Abweichung = 0 in allen Kovarianzsummen).
2. *Nicht-Joseph-Form FM04a:* `(I−KH)P` ist bei optimalem Gain **algebraisch identisch** zur Joseph-Form — in exakter Arithmetik kein semantischer Defekt, daher von keinem ausführungsbasierten Orakel unterscheidbar. Ausgewiesen als Negativbefund; die semantische Mutationsstelle dieser Defektklasse ist FM04 (OOS-Admission).
3. *Detektor-Symmetrie:* der ursprüngliche M02-Detektor überließ die Tie-Mutante unentdeckt (zufällige Wert-Symmetrie) und wurde verschärft. Konsequenz für AXIOM: Detektoren selbst benötigen Mutationsabdeckung; eine grüne Testtabelle ohne Mutationsnachweis besagt, wie ABACUS' Fall zeigt, nichts über Falsifikationsfähigkeit.

## 4. Gate-Impact-Matrix (kanonischer Anschluss)

| Gate | Impact des E03-Returns |
|---|---|
| TIME (Deadline, STOP, Drain) | Δ02/Δ05-Orakelzug: Drain-Phasen + Final Flush als prüfbare Dispositionen; SEALED-Terminalität als Regression |
| REORDER (Event-Time) | Vollständiges unabhängiges Sortierorakel; Watermark-Semantik inklusive; L_max/ΔW_min getrennt; 120-Permutationen-Validierung |
| IDENTITY | Record-ID / Sortierschlüssel / Inhaltsdigest getrennt; Konflikt- und Idempotenzregeln vorfestgelegt |
| SR-UKF | Unabhängiges Filterorakel (F-O1…F-O4) mit NIS-Diagnostik; Modellbindung deklariert |
| STORE / BUILD / ADMISSION / APK | Kein direkter Beitrag (nicht Mandatsteil von E03) |

## 5. Minimaler Cursor-Folgeauftrag (Vorschlag aus Mandat E03)

1. Reorder-Komponente gegen `e03_reorder_oracle.py` als Referenz implementieren: inklusive Freigabe, Tie-Order (Stream→Seq), getrennte Identitäten, explizite Late-Disposition, Final Flush; Bilanz **und** Kanonität **und** Vollständigkeit separat prüfen.
2. Die drei AXIOM-Gegenbeispiele P01/P03a/P03b plus M01–M08 als verpflichtende JVM-Regressionen übernehmen (Java/Kotlin-Port; Hashes der Orakelgebnisse als Orakelbindung).
3. UKF-Modul gegen F-O1…F-O4 prüfen (NIS-Diagnostik mit den vorfestgelegten χ²-Konstanten; Q/Messmodell exakt an die Modellbindung von AXIOM gekoppelt).
4. Wasserzeichen: ΔW als Konfiguration, Historie (OPPO 1.497.686.147 ns) als qualifizierten Referenzwert, produktives Fenster ausdrücklich **nicht** daraus ableiten (AXIOM: `PRODUCTION_WINDOW: NOT_YET_QUALIFIED`).

## 6. Offene Blocker

| Blocker | Auswirkung | Disposition |
|---|---|---|
| Rohbytes T18 nicht in Custody | Historische Grenzen nicht unabhängig reproduzierbar durch diesen Experten | NOT_VERIFIED; AXIOM-Werte übernommen; Reproduktion bleibt AXIOM/ABACUS vorbehalten |
| Paket A/B und Delta-Audit-JSON nicht auflösbar | Exakte 20 Szenarien und 10 Deltas nur aus der Auftragszitat-Ebene bekannt | Orakel deckt Δ03/Δ04/Δ05 und E03-relevante Gegenbeispiele ab; Rest verbleibt im AXIOM-Paket |
| Produktives ΔW unbestimmt | Universalität der Grenze offen | Keine Empfehlung eines Produktivwerts; nur Methode + historischer Referenzwert |
| Physikalische Kalibrierung/Endabnahme | Außerhalb E03, gerätegebunden | R52-Phase unverändert; F2 bleibt HOLD |

## 7. Selbstkorrektur gegenüber PR #515 (Append-only)

| # | Vorher (PR #515) | Jetzt | Status |
|---|---|---|---|
| K1 | Wasserzeichen-Minimum via Paarprüfung/Teilstichprobe argumentiert | Exhaustive 120-Permutationen-Validierung + exakte monotone Replay-Suche als Methode | ÜBERNOMMEN, ausgebaut |
| K2 | ΔW_min und L_max begrifflich getrennt, aber ohne exaktes Kleiner-Beispiel | Exaktes Gegenbeispiel 1517 ≠ 1001 ns im Orakel verankert (W02) | ABGESCHLOSSEN |
| K3 | Keine Mutationsprüfung der eigenen Orakel | 12/12-Mutanten-Harness inkl. dokumentierter Nicht-Detektierbarkeiten | NEU |
| K4 | Keine Termbindung der Identitätsdigests | Inhaltsdigest über volle Recordbytes (inkl. T0) fixiert | NEU |

## 8. Urteil

```yaml
E03_MANDAT: FULFILLED_LAB_SYNTHETIC_EXECUTED
ORACLE_POSITIVE_CONTROLS: 18_OF_18_PASS
AXIOM_COUNTEREXAMPLES_AS_REGRESSIONS: 3_OF_3_INTEGRATED
WATERMARK_METHOD_EXHAUSTIVE_SYNTHETIC: 120_OF_120_PASS
FILTER_ORACLES: 4_OF_4_PASS
MUTATIONS_DETECTED: 12_OF_12
HISTORICAL_BOUNDS_REPRODUCED: NO_RAW_BYTES_NOT_IN_CUSTODY
CLAIM_CEILING: C1_DESCRIPTIVE_ONLY
DEVICE_IO: NO
APK_BUILD: NO
APK_INSTALL: NO
CALIBRATION_ADOPT: FALSE
NEW_RUNTIME_FRAGMENTS: NO
```

Alle Zahlen in diesem Bericht beziehen sich auf tatsächlich ausgeführte Berechnungen in diesem Sandbox-Lauf (CPython 3.12.14, Ergebnisdatei `e03_oracle_results.json`). Keine Behauptung über Geräte-, Build- oder physikalische Vorgänge.

— MISTRAL/VIBE
