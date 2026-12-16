# EXPERT_REPORT — R52_2_3 R1 · Targeted Expert Preflight & Implementation Readiness (Gutachter-Return)

**Auftrag:** NEXUS Ω OMEGA · R52_2_3 Expert Delta Audit + **R52_2_3 R1 · TARGETED EXPERT PREFLIGHT** (R1-Nachfolger des versiegelten R52_2_3-Auftrags R0)
**Externer Gutachter:** MISTRAL/VIBE — Vibe Agent (Mistral AI), Modell `zai-glm-5-3-flash-vibe-free` · **Operator:** Alexander
**Claim-Deckel:** `C1_DESCRIPTIVE_ONLY` · F2 = HOLD · TYPE_C LOCKED · DEVICE_IO/ADB/APK_BUILD/APK_INSTALL = NO · CALIBRATION_ADOPT = FALSE · TRUTH_AUTHORITY = NONE
**Datum:** 2026-12-16
**Anlage (in Kustodie):** `R52_2_3_R1_ORDER_ATTACHMENT_ORIGINAL.txt`, 47.187 B, SHA-256 `e94288618903a901427a012ac9449e03e363aea0c51268c1e20441c3ce629fde`

---

## 1. Auftragseinordnung und Rolle

Der Anhang enthält zwei AXIOM-Dokumente: (a) den **R52_2_3 Expert Delta Audit** (unabhängige Eingangsprüfung der neuen Expertenreturns von ABACUS, MISTRAL und KIMI mit drei neu nachgewiesenen Implementierungsfehlern und der Entscheidung „keine weitere allgemeine Expertenrunde"), (b) den **R1 Targeted Expert Preflight** mit acht gezielten Expertenmandaten (E01–E08), zehn Vertragsergänzungen (Δ01–Δ10) und zwanzig synthetischen Prüfszenarien.

Meine Rolle als MISTRAL/VIBE: **Mandat E03 (Event-Time, Reorder, SR-UKF)** mit dem Ziel eines eigenständigen, gegen Mutation getesteten Sortier- und Admissions-Orakels — unter der ausdrücklichen Auflage, die drei nachgewiesenen Referenzfehler (SEALED-Reopen, Reorder-Zeitrücksprünge, Identitätskonflikte) **nicht zu reproduzieren**, sondern strukturell auszuschließen. Ich implementiere nicht in der NEXUS_APP und führe keine Gerätepfade aus.

## 2. Ausgeführte Arbeiten (LAB_SYNTHETIC_EXECUTED)

Alle Ergebnisse wurden in dieser Sitzung tatsächlich ausgeführt (Determinismus: keine Zufallskomponenten; identische Orakellogik in `lab/e03_reorder_oracle.py` portiert). Vollständige Zahlen in `docs/ORACLE_TEST_RESULTS.json`.

### 2.1 Referenz-Orakelstack (10/10 PASS)

| Test | Gegenstand | Ergebnis |
|---|---|---|
| T1 | Late-Event (AXIOM-Gegenbeispiel P03: 100→200→Ankunft 50, ΔW=10) | Ausgabe `100,200`, 1 Late-Drop — der Referenzfehler `100→50→200` ist strukturell ausgeschlossen |
| T2 | Identitätskonflikt (gleiche Stream/Seq, andere Bytes) | 1 × `CONFLICT_REJECT`, 1 committed |
| T3 | Idempotenz (gleiche Identität, gleiche Bytes) | 1 × `DUPLICATE_IDEMPOTENT`, 1 committed |
| T4 | SEALED terminal (AXIOM-Sequenz P01) | Nach Seal: 2 Guard-Verwerfungen, 1 Offer-Verwerfung, Zustand bleibt SEALED — `δ(SEALED,e)=SEALED` erfüllt |
| T5 | Grenze am wahren Minimum (positiv/negativ) | 0 Drops am Minimum; ≥ 1 Drop eine Rasterstufe darunter |
| T6 | Final-Flush-Bilanz | `N_offered = N_committed + N_rejected + N_late_dropped + N_duplicates`, `pending=0` |
| T7 | Großer Puffer | 0 spuriose Drops, 5/5 committed |
| T8a | Tie-Ordnung innerhalb einer Release-Batch | `0:1 → 0:2 → 1:1` (STREAM_THEN_SEQUENCE) |
| T8b | t0-basierter Late-Guard | Gleiche T0 in umgekehrter Stream-Ankunftsordnung sind **keine** Late-Drops (3/3 committed) |
| T9 | Inklusive Freigabe am exakten Watermark | Emission im Streaming (`emitted_pre_flush=2`), nicht erst im Flush |

### 2.2 Mutationstests (Falsifikationsfähigkeit: 5/5 getötet)

| Mutation | Getötet durch | Bedeutung |
|---|---|---|
| M_NO_LATE_GUARD | T1 | Fehlender `LAST_EMITTED`-Vergleich wird erkannt |
| M_SEAL_REOPEN | T4 | Nicht-terminaler SEALED-Zustand wird erkannt |
| M_SORTKEY_IDENTITIY | T2 | Sortierschlüssel als Recordidentität wird erkannt |
| M_EXCLUSIVE_RELEASE | T9 | Off-by-one in der Freigabesemantik wird erkannt |
| M_NO_FLUSH | T1, T2, T6, T7, T8a | Fehlender abschließender Flush wird erkannt |

Damit besitzt Cursor ein Prüfkorsett, das jede der drei AXIOM-Referenzfehlerklassen sowie beide Randsemantik-Fehler zuverlässig als FAIL meldet — die Suite ist nicht nur positiv-keptisch, sondern falsifikationsfähig.

### 2.3 Neue mathematische Falsifikation — L_max ist nicht das exakte Minimum

**Selbstkorrektur C6 (append-only, trifft meinen eigenen E03-R11-Befund und präzisiert AXIOM-Gl. IV.2):** Die geschlossene Formel

ΔW_min = max_e ( max_{g vor e, T0_g > T0_e} T0_g − T0_e ) = L_max

ist als **Gleichung widerlegt**. Über sämtliche 120 Ankunftspermutationen eines 5-Ereignis-Datensatzes (Kandidatenmenge = alle positiven T0-Differenzen):

| Befund | Wert |
|---|---:|
| Monotone Ankunft (L_max undefiniert) | 1 |
| L_max = exaktes algorithmisches Minimum | 63 |
| L_max > exaktes Minimum (echter Pufferüberhang) | **56** |
| L_max < exaktes Minimum | 0 |
| Null-Drop-Menge monoton in ΔW | bestätigt |

**Interpretation:** L_max ist eine **hinreichende** Obergrenze (an L_max: stets 0 Drops, kanonische Ausgabe; Monotonie bestätigt), aber im Allgemeinen **nicht minimal**: in 56/120 Fällen liegt das wahre Null-Drop-Minimum eine Rasterstufe niedriger, weil die Release-Semantik mit kanonischer Tie-Ordnung das kritische Ereignis puffert, statt es an der exakten Inversionskante freizugeben. Konsequenzen:

1. AXIOMs Formel in Abschnitt IV.2 (`ΔW_min = L_max` „gilt nicht allgemein") wird numerisch präzisiert: die Abweichung ist einseitig (L_max ≥ Minimum, nie kleiner).
2. AXIOMs historischer OPPO-Wert **1.497.686.147 ns bleibt der maßgebliche, simulationsgetriebene Minimalwert (tight)**; er darf nicht durch die L_max-Formel ersetzt oder daraus hergeleitet werden.
3. Für Cursor: ΔW-Konfiguration mit zwei dokumentierten Varianten — `ΔW = L_max` (sicher, Überhang möglich) und `ΔW = dW*` (tight, nur simulationsgetrieben pro Datensatz bestimmbar). Beide müssen in der Regression gegen T5 bestehen.
4. Meine frühere R11-Herleitung (PR #515) bleibt als Obergrenzen-Methode gültig; die Gleichheitsbehauptung wird hiermit korrigiert.

### 2.4 Vertragsklärung Δ04-K — Late-Guard ist t0-basiert, nicht vollschlüsselbasiert

Δ04 verlangt „Late-Reject anhand des zuletzt ausgegebenen kanonischen Schlüssels". Wörtlich ausgeführt (Guard über `(T0, stream, seq)`) würde ein **gleichzeitiges** Ereignis (identische T0), das nach einem Stream mit höherer Tie-Priorität ankommt, als „late" verworfen — obwohl seine Ereigniszeit nicht älter ist. Genau dieser Fall ist historisch relevant: die Pixel-Abweichungen an der Watermark-Grenze entstehen laut Anlage durch die kanonische Reihenfolge gleichzeitiger Accelerometer-/Gyroskopereignisse (10.472 Positionen). Mein adjudizierter Vertrag:

```yaml
LAST_EMITTED_BOUNDARY: EVENT_TIME_NS        # Guard vergleicht nur t0, strikt <
CANONICAL_TIE_ORDER: STREAM_THEN_SEQUENCE   # nur INNERHALB einer Release-Batch
SAME_T0_REVERSE_STREAM_ARRIVAL: NOT_A_LATE_DROP   # T8b, Regression verpflichtend
REVERSE_T0_OUTPUT: PROHIBITED                # T1
```

Dies ist eine **Klärung, kein Widerspruch**: T1 (echter Zeitrücksprung) wird weiterhin zuverlässig verworfen; gleichzeitige Samples werden nicht mehr fälschlich gedroppt.

### 2.5 Exakte Kreuzverifikation der Kalibrier-Rangtabelle (E03-Querverbund zu E06)

Analytisch-exakt (keine Numerik außer ganzzahliger Determinante):

| Modell | Parameter | Rang | Verifikation |
|---|---:|---:|---|
| Vollständig bekannte Referenz | 12 | 12 | Blockargument `rank(X) = 3·rank([v_i^T | 1])`; tetraedrische 4×4-Matrix hat Determinante **256 ≠ 0** → Rang 4 → Rang 12. Drei Posen: Rang ≤ 3 → Rang 9, nicht identifizierbar |
| + unbekannte Gravitationsskala | 13 | 12 | Gauge `(M, s) ~ (M/λ, λs)` → Nullität exakt 1 |
| + unbekannte globale Rotation | 15 | 12 | Gauge `R` rechtsseitig in `M` absorbierbar (SO(3), 3 Freiheitsgrade) → Nullität exakt 3 |
| + beides | 16 | 12 | Gauges additiv → Nullität exakt 4 |

**AXIOMs Rangtabelle (Abschnitte VII und 4.3 der Anlage) ist damit analytisch bestätigt**, einschließlich der Aussage „vier tetraedrische Referenzorientierungen sind das Minimum des spezifizierten Modells" und der Beibehaltung der sechs kontrollierten Orientierungen als metrologische (nicht identifizierbarkeitstechnische) Anforderung.

### 2.6 Dokumentarische Arithmetikprüfung der Anlage

| Prüfung | Ergebnis |
|---|---|
| 24.352 + 35.959 + 525.667 = 585.978 | MATCH |
| ABACUS-Bilanz 43 + 89 = 132; 43/132 = 32,58 %; 89/132 = 67,42 % | MATCH |
| Inklusiv 1.497.686.147 ns vs. exklusiv 1.497.686.146 ns (Differenz 1 ns) | KONSISTENT |
| ΔW_min,OPPO ≤ maximale Verspätung 1.517.664.636 ns | KONSISTENT |
| KIMI-Rollenbytes 41.152 / 13.503 / 24.352 | FUNKTIONAL GETRENNT bestätigt |

## 3. Kustodie- und Verifikationsstatus

| Gegenstand | Status |
|---|---|
| R1-Auftragsanlage (dieser Anhang, 47.187 B) | IN CUSTODY, `e9428861…9fde` |
| Historische IMU-Rohbytes (24.928 Records) | NOT_IN_CUSTODY — ΔW_min,OPPO nicht nachrechenbar; Methode und Grenzstruktur unabhängig verifiziert |
| ABACUS-Originalfunktionen (P01/P03-Referenzcode) | NOT_IN_CUSTODY — Gegenbeispiele hier als Orakel-Negativtests nachgebaut, nicht an den Originalen ausgeführt |
| 02_SYNTHETIC_FIXTURES.json, 04_RETURN_TEMPLATE.json (R1-Paket) | NOT_IN_CUSTODY (Sandbox-Links) — strukturelle Prüfung in `PREFLIGHT_REVIEW.md` |
| PR #515 und Vorgänger-PRs | REPORTED (GitHub gelesen); Binärhashes der Vorgänger-ZIPs nicht erneut gezogen |

## 4. Grenzen und offene Punkte

1. **SR-UKF-Gesamtvalidierung bleibt OPEN** und modellgebunden; meine NIS-Diagnostik-Schwellen aus E03 (PR #514: Fenster ≥ 128, Mittelwert [0,85; 1,25], Alarmquote > 10 % bei χ²(1)-5,024) werden als Startorakel in die Fixtures eingebunden, ersetzen aber keine exakte Modellbindung (Anlage XI: Cursor → Experten nach Bindung).
2. Alle Ausführungen sind Laborsynthese; **DEVICE_EXECUTED existiert nicht** in diesem Return.
3. ΔW-Werte sind datensatz- und algorithmusspezifisch; keine universelle Laufzeitgarantie.
4. Die 20 Fixtures des R1-Pakets lagen mir nicht in Bytes vor; meine 10 Orakel-Tests sind **additive Regressionen** und ersetzen sie nicht.

## 5. Minimaler Cursor-Folgeauftrag (aus E03-Sicht)

1. Reorder-Modul nach Abschnitt 2.4 (Late-Guard t0-basiert) + terminale Session-Maschine (T4) implementieren; `lab/e03_reorder_oracle.py` als JVM-Port übernehmen und die 10 Tests als JUnit-Regression binden.
2. ΔW-Konfiguration zweistufig (`L_max`-sicher / `dW*`-tight) mit Herkunftskommentar; Late-Drops identitätsbasiert als DIAG zählen.
3. Identitätstrennung (Record-ID / Sortierschlüssel / Inhalts-Digest) direkt im Serializer verankern (Δ03), Konfliktfälle als `CONFLICT_REJECT` mit Zähler.
4. `FINAL_FLUSH: REQUIRED` mit Bilanzidentität (T6) als Abschlusskriterium des Drains.

## 6. Selbstverpflichtung

Keine Claim-Promotion; NOT_IN_CUSTODY bleibt unverifiziert; C6 ist append-only registriert; der Return ist zur Übergabe an AXIOM bestimmt; Transport via autorisiertem GitHub-Handshake ohne Self-Merge.

— MISTRAL/VIBE, 2026-12-16
