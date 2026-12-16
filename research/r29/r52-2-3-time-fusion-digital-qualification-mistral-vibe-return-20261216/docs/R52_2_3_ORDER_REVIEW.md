# R52_2_3_ORDER_REVIEW — P00–P08 Gutachterprüfung (MISTRAL/VIBE)

**Rolle:** externer Gutachter (nicht Cursor). Der Auftrag richtet sich an Cursor; ich prüfe die Paketstruktur auf Vollständigkeit, Prüfbarkeit und Widerspruchsfreiheit und liefere je Paket: Ziel, was expertenseitig verifiziert ist, was Cursor liefern muss, Akzeptanzkriterien-Entwurf und offene Risiken. **C1_DESCRIPTIVE_ONLY.** Die eigentliche Implementierung bleibt Cursor vorbehalten; alle meine Aussagen sind ohne Geräteausführung gewonnen.

**Verbindliche Basis:** Der versiegelte Auftrag (`…R52_2_3…R0.zip`, 24.352 B, `04a46cd2…9c0`) ist **NOT_IN_CUSTODY**; Grundlage dieser Prüfung ist die Auftragsanlage (13.503 B, `babb3f45…7a56`, in Kustodie). Detailkriterien der Pakete (insbesondere `06_ORIGINAL_GATE_MATRIX.json`, `07_GATE_DELTA_AND_RETURN_TEMPLATE.json`) können daher nur strukturell, nicht inhaltlich im Detail geprüft werden.

---

## P00 — Exakte Vorgänger-, Source- und Vertragsbindung (P0)

- **Ziel:** Kryptographische Bindung des Implementierungsstands an die Adjudikations- und Auftragshashes.
- **Gutachterprüfung:** Struktur ist konsistent (11/11 Vorgängerbindungen, 8/8 Manifest lt. Anlage). Cursor muss beim Return die **eigene** Source-Bindung ergänzen (Source-Snapshot-Hash → Build-Eingang), die im Auftrag nicht enthalten sein kann, da sie erst bei Implementierung entsteht.
- **Akzeptanzkriterien (Entwurf):** (1) Return enthält Rehash aller 11 Vorgängerbindungen mit MATCH; (2) Source-Snapshot als commit-hash + tree-hash; (3) Abweichungen → BLOCKED, keine stillschweigende Fortsetzung.
- **Risiko:** niedrig. Voraussetzung: Cursor besitzt die hashidentischen MANUS-Originale (Anlage: „müssen nicht erneut übertragen werden, sofern…") — diese Bedingung ist beim Dispatch zu verifizieren.

## P01 — Absolute monotone Deadline, atomare Session-Grenze, STOP/I/O-Entkopplung (P0)

- **Ziel:** `admit(e_i) ⟺ t_start ≤ T0_i < t_deadline` auf monotoner Clock; Verspätete STOP-Ausführung verlängert das Messfenster nicht; Trennung Messfenster / STOP-Anforderung / STOP-Ausführung / Sensorabmeldung / Queue-Drain / Seal.
- **Expertenseitig verifiziert:** R8 — `SystemClock.elapsedRealtimeNanos()` ist garantiert monoton (inkl. Deep Sleep) und damit die korrekte Clock-Basis; Wanduhr ungeeignet.
- **Akzeptanzkriterien (Entwurf):** (1) Alle Zustandsübergänge der Session-Maschine protokolliert mit monotonic-clock-Zeitstempeln; (2) Negativtest: künstlich verzögerte STOP-Ausführung → Events mit `T0 ≥ t_deadline` werden abgewiesen (Admission-Zähler > 0); (3) Keine harte Echtzeitgarantie behauptet (Auftrag: keine) — Doku-Check.
- **Risiko:** Android-Suspend-Verhalten bleibt nichtdeterministisch; akzeptiert, da nur Admission-Grenze gefordert wird.

## P02 — Historischer IMU-Korpus, Serializer, strikte NXF1-Admission (P0)

- **Ziel:** 24.928 Records, 50-Byte-Format `>Bqqq4s4si3fB`, Serializer-Bindung, NXF1-Admission.
- **Gutachterprüfung:** Format und Zeitfeldsemantik durch die Expertenrunde wesentlich gebunden (Anlage II); offene Lücke: vollständige Source-to-Binary-Kette. Cursor muss die Serialisierungs-Bindung als **Test, nicht als Behauptung** liefern.
- **Akzeptanzkriterien (Entwurf):** (1) Roundtrip Decoder→Serializer→Decoder bytidentisch über alle 24.928 Records (Rehash gegen `01_T18_AGGREGATES.json`-Basis); (2) Negativmatrix aus E01 (abgeschnittene Records, Endianness, Float-Fehler, Sequenzüberlauf, unbekannte Version) als automatisierte Suite; (3) keine Korpus-Merge ohne Provenienz (`CORPUS_MERGE = PROHIBITED_WITHOUT_PROVENANCE`).
- **Risiko:** T2-Semantik weiterhin OPEN — muss als dokumentierte Annahme in den Code, nicht als Fakt.

## P03 — Event-Time-Reorder, DIAG, mathematische Filterqualifikation (P0)

- **Ziel:** Bounded Reorder als bevorzugter Kandidat; DIAG; Filterqualifikation.
- **Expertenseitig verifiziert (dieser Return):** Watermark-Grenz-Methode analytisch hergeleitet und am synthetischen Stream verifiziert (ΔW_min = Supremum der Zero-Drop-Schwelle; Präfix = paarweise; 0 Drops bei ΔW_min; 1 Drop bei ΔW_min − min_gap; s. `WATERMARK_BOUNDARY_RESULTS.json`). AXIOMs ΔW_min,OPPO = 1,497686147 ns dokumentarisch konsistent (≤ größter Reversal 1,517665 s; ≤ max delay 1,917796 s — **einheitenkorrigiert**, s. Korrekturregister C1).
- **Ausrichtung an AXIOM-Entscheidung:** Fixed-lag Replay **nicht** implementieren (Korrekturregister C3); Late-Drop-Zählung identitätsbasiert `(stream, seq)` (C2); DIAG NIS-basiert (E03-A5-Refutation).
- **Akzeptanzkriterien (Entwurf):** (1) `ΔW ≥ ΔW_min,OPPO` als konfigurierter Wert mit Herkunftskommentar (datensatzspezifisch, keine universelle Garantie); (2) Identitäts-basierte Late-Drop- und Duplicate-Zähler als DIAG-Ereignisse; (3) NIS-Fenster-χ²-Monitoring (Fenster ≥ 128, Mittelwert [0,85; 1,25], Quote > 10 % bei χ²(1)-5,024) als Start-Schwellen; (4) Same-t0-Ties aus verschiedenen Streams sind KEINE Late-Drops (expliziter Testfall).
- **Risiko:** ΔW_min ist datensatzspezifisch; zukünftige OPPO-Sessions können größere Inversionen haben → ΔW konfigurierbar + Late-Drop-DIAG als Überwachung.

## P04 — Zwei isolierte Clean-APK-Builds derselben Variante (P0)

- **Gutachterprüfung:** Ich führe KEINE APK-Builds aus (APK_BUILD = NO). Gutachterpflicht beschränkt sich auf Kriterienprüfung.
- **Akzeptanzkriterien (Entwurf):** (1) Zwei Builds in getrennten Worktrees/Umgebungen aus **demselben** Source-Snapshot (P00-Bindung); (2) Byte-Identität der APKs (SHA-256) oder dokumentierte Nichtdeterminismus-Ursachenanalyse; (3) vollständige Gradle-Protokolle als Artefakte; (4) Debug- und Release getrennt behandelt (Build-Varianten).
- **Risiko:** Android-Build-Nichtdeterminismus (Ressourcen-Kompilierung, ZIP-Zeitstempel) — deshalb Kriterium (2) explizit als „Identität ODER analysierte Ursache", nicht als blindes PASS.

## P05 — Vollständige Regression, Admission, Datenschutz (P0)

- **Akzeptanzkriterien (Entwurf):** (1) Regression auf frischer JVM ohne Caches; (2) Admission-Suite aus P01/P02/P03 als Teil der Regression; (3) Datenschutz: ANDROID_ID/SSAID-Verwendung nur Android-8-konform dokumentiert (R9 bestätigt: seit Android 8 pro Signing-Key+User skopiert); keine identifier-bezogene Behauptung ohne Versionsqualifikation.
- **Risiko:** niedrig-mittel; Umfang der „vollständigen Regression" ist im Detail NOT_IN_CUSTODY (Gate-Matrix).

## P06 — Transaktionale Persistenz, Export, Recovery (P1)

- **Expertenseitig verifiziert:** R10 — SQLite-WAL-Crash-Recovery Semantik (Recovery beim ersten neuen Connection-Open) quellgestützt; AXIOMs SIGKILL-Mikrotests PASS (Anlage). Offen: Android-End-to-End-Recovery.
- **Akzeptanzkriterien (Entwurf):** (1) WAL-Modus + Checkpointing-Konfiguration dokumentiert; (2) End-to-End-Recovery-Test: Prozesskill während aktiver Transaktion → Datenbank konsistent, Bilanz `N_offered = N_committed + N_rejected + N_pending + N_unresolved` nach Drain mit `N_pending = N_unresolved = 0`; (3) Export als reiner Lese-Pfad über gesiegelten Stand.

## P07 — Schattenkalibrierung und Bestandssicherung (P1)

- **Gutachterprüfung:** Rang-Identifizierbarkeitstabelle (12/12, 13/12 mit 1 Freiheitsgrad, 15/12 mit 3) mathematisch plausibel; **CALIBRATION_ADOPT = FALSE bleibt bindend** — Schattenpfad darf nur berechnen und diagnostisch bewerten, nie anwenden. T18-Korpus als Entwicklungs-/Regressionskorpus, nicht als Holdout — korrekt, da bereits für Entwicklung genutzt.
- **Akzeptanzkriterien (Entwurf):** (1) Schattenpfad ohne Schreibzugriff auf aktive Messkette (Code-Review-Kriterium); (2) 3,4-GB-Legacy-Korpus: nur lesende Suche, Fund → Identitäten/Chunk-Hashes sichern, `LEGACY_3_4_GB_CORPUS = NOT_YET_VERIFIED` bis Gegenprobe; (3) kein physischer Smartphone-Zugriff.

## P08 — Maschinenlesbarer Return, unabhängige F2-Adjudikation (Abschluss)

- **Akzeptanzkriterien (Entwurf):** (1) Cursor-Return nach `07_GATE_DELTA_AND_RETURN_TEMPLATE.json` — Template selbst NOT_IN_CUSTODY; Struktur aus Auftragsanlage übernommen; (2) F2-Adjudikation durch AXIOM, nicht durch Cursor/Selbstzeugnis; (3) alle Grenzen (F2 HOLD bis Adjudikation) maschinenlesbar im Return.

---

## Gesamtbeurteilung

Die P00–P08-Struktur ist in sich widerspruchsfrei, priorisiert (P0/P1/Abschluss) und mit den Korrekturen der Adjudikation vereinbar, **sofern** die drei bindenden Korrekturkonsequenzen aus dem Korrekturregister eingearbeitet werden: keine Mega-Tail-Annahmen, identitätsbasierte Zähler, kein Fixed-lag-Replay. Die Qualifikationsreihenfolge „Bounded Reorder zuerst" ist mit meiner E03-Evidenz kompatibel (A3 ≡ A2 exakt bei ΔW ≥ ΔW_min; A4 bleibt PREPARED).

**Nicht prüfbar durch mich (NOT_IN_CUSTODY):** Detailkriterien der Gate-Matrix (06), Return-Template (07), Adjudikationsdetails (02), Watermark-Skript (03) in Originalform — meine Verifikation ist methodisch unabhängig reproduziert.
