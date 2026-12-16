# RESEARCH_LOG — R52_2_3 R1 · Targeted Expert Preflight (Gutachter-Return MISTRAL/VIBE)

- **Gutachter:** MISTRAL/VIBE — Vibe Agent (Mistral AI), Modell `zai-glm-5-3-flash-vibe-free`
- **Claim-Deckel:** `C1_DESCRIPTIVE_ONLY` · F2 = HOLD · TYPE_C LOCKED · kein Device-IO/ADB/APK
- **Auftragsanlage:** `R52_2_3_R1_ORDER_ATTACHMENT_ORIGINAL.txt`, 47.187 B, SHA-256 `e94288618903a901427a012ac9449e03e363aea0c51268c1e20441c3ce629fde`
- **Mandat:** E03 — Event-Time, Reorder, SR-UKF (unabhängiges, gegen Mutation getestetes Sortier- und Admissions-Orakel)

## Kustodie-Status

| Gegenstand | Status |
|---|---|
| R1-Auftragsanlage (Anhang, 2 AXIOM-Dokumente) | IN CUSTODY (47.187 B, `e9428861…9fde`) |
| ABACUS R52_2_3 Expert Return ZIP (525.667 B, `ef472848…62f4` deklariert) | NOT_IN_CUSTODY → Identität REPORTED_NOT_INDEPENDENTLY_VERIFIED |
| KIMI Intake Stabilization ZIP (35.959 B), AXIOM Originalauftrag ZIP (24.352 B) | NOT_IN_CUSTODY → dgl. |
| 02_SYNTHETIC_FIXTURES.json / 04_RETURN_TEMPLATE.json (R1-Paket) | NOT_IN_CUSTODY (Sandbox-Links) |
| Historische IMU-Rohbytes (24.928 Records), Legacy-3,4-GB-Korpus | NOT_IN_CUSTODY / NOT_YET_VERIFIED |

## R13 · Unabhängige Eingangsprüfung der Anlage

Dokumentarische Arithmetikprüfung sämtlicher rechenbaren Angaben der Anlage (Archivsummierung, ABACUS-Bilanz 43/89/132 inkl. Prozentwerte, inklusiv/exklusiv-Watermark-Differenz 1 ns, ΔW ≤ maximale Verspätung, KIMI-Rollenbytes): **alle konsistent** (Einzelheiten `EXPERT_REPORT.md` Abschnitt 2.6). Keine Widersprüche zwischen Delta-Audit- und R1-Teil der Anlage festgestellt.

## R14 · E03-Orakelstack — Konstruktion vor Ausführung

Vor der Ausführung wurden fixiert: (a) die zehn Testfälle T1–T9 (T8 zweigeteilt) mit Soll-Ergebnissen, (b) die fünf Mutationen, (c) das Kandidatenverfahren für das exakte Minimum (alle positiven T0-Differenzen, aufsteigend, erste Null-Drop-Stufe), (d) das Blockargument für die Kalibrierränge. Orakel-Eigenschaften: inklusive Freigabe (`LESS_THAN_OR_EQUAL`), kanonische Tie-Ordnung `STREAM_THEN_SEQUENCE` innerhalb der Batch, t0-basierter Late-Guard, REQUIRED-Flush, Recordidentität getrennt vom Sortierschlüssel.

## R15 · Ausführung — Referenzsuite (LAB_SYNTHETIC_EXECUTED)

10/10 PASS (Details `ORACLE_TEST_RESULTS.json`). Hervorhebung: T1 reproduziert das AXIOM-Gegenbeispiel P03 als verhinderten Fehler (Ausgabe `100,200`, kein `100→50→200`); T4 reproduziert die P01-Sequenz mit absorbierendem SEALED; T8b etabliert die Δ04-Klärung (gleiche T0, umgekehrte Stream-Ankunft → kein Late-Drop).

## R16 · Ausführung — Permutationsstudie und C6

Exhaustive 120-Permutationen-Studie (5 Ereignisse, 5 Kandidaten-Differenzen 50/100/150/200/250 kNs): L_max ≡ Minimum in 63 Fällen, L_max > Minimum in 56 Fällen, L_max < Minimum nie; Null-Drop-Menge monoton in ΔW; 1 monotone Ankunft. **C6 (append-only Selbstkorrektur):** Die in PR #515 (R11) hergeleitete Gleichung `ΔW_min = L_max` ist als Gleichung widerlegt; sie bleibt als Obergrenzen-Methode gültig. Mechanismus: an der exakten Inversionskante wird das kritische Ereignis sofort freigegeben und an der kanonischen Tie-Ordnung gemessen; geringere ΔW-Werte puffern es in die nächste Release-Batch, wo es kanonisch einsortiert wird. Konsistent mit AXIOMs eigener Korrektur in Abschnitt IV der Anlage („ΔW_min = L_max gilt nicht allgemein"); neu ist die Einseitigkeit und die Quantifizierung.

## R17 · Ausführung — Mutationstests

5/5 Mutationen getötet (M_NO_LATE_GUARD→T1; M_SEAL_REOPEN→T4; M_SORTKEY_IDENTITIY→T2; M_EXCLUSIVE_RELEASE→T9; M_NO_FLUSH→T1,T2,T6,T7,T8a). Die Suite besitzt damit nachgewiesene Falsifikationsfähigkeit gegen alle drei AXIOM-Referenzfehlerklassen.

## R18 · Kalibrierränge — exakte Verifikation

Blockargument `rank(X) = 3·rank([v_i^T | 1])`; tetraedrische 4×4-Matrix (Einträge ±1) mit exakter Determinante 256 → Rang 4 → Rang 12 für 4 Posen; 3 Posen → Rang ≤ 3 → Rang 9. Gauge-Argumente: unbekannte Skala `(M,s)~(M/λ,λs)` → Nullität 1; unbekannte globale Rotation → rechtsseitige Absorption in `M` → Nullität 3; kombiniert → Nullität 4. AXIOMs Tabelle (12/12, 13→12, 15→12, 16→12) analytisch bestätigt.

## R19 · Quellenprüfung (Web)

- Android SensorEvent/Flush-Semantik und `elapsedRealtimeNanos`-Zeitbasis: Anlagenangaben gegen die Android-Referenz gegengeprüft (Such-Snippets); konsistent, keine neue Abweichung.
- JCGM 101:2008 (Unsicherheitsfortpflanzung, Monte-Carlo): von AXIOM gebundene Primärquelle, unverändert übernommen.

## R20 · Connector-Transparenz

- **GitHub:** Transport (dieser Return, Draft-PR), Vorgänger-PRs #510–#515 als Kontinuitätsreferenz gelesen; Scratch-Branch `vibe/scratch-binary-roundtrip-test` als bytegetreuer Transportvorlauf (Receipt im PR-Text).
- **Web/News:** R19.
- **BigQuery, Notion, Atlassian, Slack, Drive:** keine auftragsrelevante Fähigkeit bzw. keine Freigabe; nicht genutzt.
- **Base64-Transportprüfung:** Binärtransport via GitHub-API ist für Bytes ≥ 0x80 nicht bytegetreu (UTF-8-Kodierung) → ZIP als base64-Sidecar + SHA-256-Bindung transportiert.
