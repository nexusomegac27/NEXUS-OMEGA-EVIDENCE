# 08 · R8-F — Sprachübergreifende End-to-End-Verifikation

Status: PASS_CANDIDATE (C1) · Ausgeführt: ja · Skripte: `scripts/r8f_replay69.py`, `scripts/r8f_vector_runner.js` · Ergebnisse: `results/R8F_replay_results.json`, `results/R8F_vectors_summary.json`

## 1. Unabhängige Wiederaufführung des eingefrorenen 69-Fälle-Korpus

Korpus und drei Originalrunner wurden in meiner Kustodie gegen die R46-7-Adjudikation hashverifiziert (Korpus `843423f7…`, Python-Runner `b75d8690…`, JS `cdd01bfb…`, Java `64ea711a…` — alle MATCH, Quelle: R1-Return-Archiv `09/11/12/13_artifact_*`). Methode nach Adjudikationsvorgabe: isoliertes Temp-Verzeichnis, **nur** der hartcodierte Eingabepfad ersetzt, TSV deterministisch aus den exakten Korpusbytes abgeleitet (SHA jedes Eintrags geprüft).

| Laufzeit (meine Umgebung) | Ergebnis | AXIOMs Umgebung (Vergleich) |
|---|---|---|
| Python 3.12.16 | **69/69 PASS** (rc 0) | Python 3.13.5, 69/69 |
| Node v24.22.3 | **69/69 PASS** (rc 0) | Node 22.16.0, 69/69 |
| Java OpenJDK 21.0.13 | **69/69 PASS** (rc 0) | Java 21.0.12.1, 69/69 |
| Kotlin | **NOT_RUN** (kotlinc abwesend, deklariert) | Kotlin NOT_RUN |

**Urteilsparität:** alle 69 gemeinsamen Prüffälle liefern in allen drei Laufzeiten **identische** Actual-Urteile (0 Abweichungen). Zählung wie in der Adjudikation: das sind 3×69 = 207 erfolgreiche Laufzeitprüfungen — **keine 207 unabhängigen wissenschaftlichen Hypothesen**. Die Wiederaufführung erfolgte auf **anderen Runtime-Versionen** als AXIOMs Bericht (3.12.16 vs 3.13.5 usw.), gleiche eingefrorene Bytes — damit ist die Versionsrobustheit des Korpusurteils ein zusätzliches, eigenständiges Ergebnis.

## 2. Eigene eingefrorene Vektoren — vollständiger Eingangspunkt, zwei Sprachen

16 Vektoren (Raw-Bytes hex-frozen, `R8F_vectors.json`) aus der R8-B-Suite wurden durch (a) den Python-Eingangspunkt `wire_validate_v2` und (b) einen **zweiten, unabhängig geschriebenen JavaScript-Strict-Scanner** (eigener rekursiver Scanner, keine `JSON.parse`-Dublettenlüge, eigene symmetrische Jacobi-Eigenwert-Lösung für die skalierte PSD/SPD-Klassifikation) geführt:

**16/16 pass in beiden Sprachen; Python↔Node-Urteilsparität 16/16 identisch** (inkl. `OK+SPD`, `OK+EXPIRED`, `OK+FRESH`-Klassen). Das sind 32 Laufzeitprüfungen auf 16 gemeinsamen Vektoren — dieselbe Zählungsdisciplin wie oben.

## 3. Abdeckung der Auftragspunkte

- „Identische Eingabebytes, unabhängig nachvollziehbare Abnahmekriterien": erfüllt (hex-frozen Bytes + erwartete Urteilsklasse im Vektorset).
- „Vollständiger Eingangspunkt, nicht nur Parser": erfüllt — die Vektoren laufen durch den kompletten Schema-Diskriminator samt Kovarianz-/Mapping-/Freshness-Zweigen, nicht durch eine Hilfsfunktion.
- „JVM Java ist nicht Kotlin": Java-Ergebnisse werden ausdrücklich als JVM-Java geführt; Kotlin NOT_RUN.
- „Keine Abhängigkeitsinstallation": es wurden keine Pakete installiert; nur vorhandene Umgebungsruntimes.
- R8-N30 (fehlende Runtime nicht als PASS deklariert): erfüllt — Kotlin steht als NOT_RUN im Ergebnis und im Manifest, kein Ersatzpostulat.

## Restgrenzen

Nur Python/Node/Java verfügbar; kein Kotlin, kein Browser-/WASM-Ziel (Auftrag: NOT_RUN deklarieren — erledigt). Die 69-Fälle-Suite stammt aus dem R1-Return (vorherige Einsicht offen gelegt); ihre Wiederaufführung ist eine Reproduktion, kein neues Design. Meine 16 Vektoren decken die B-Gegenproben; ein gemeinsames Korpus für tatsächliche APP-/WWW-Laufzeitumgebungen (Android-Runtime, Browser) bleibt R46-9-Designarbeit.
