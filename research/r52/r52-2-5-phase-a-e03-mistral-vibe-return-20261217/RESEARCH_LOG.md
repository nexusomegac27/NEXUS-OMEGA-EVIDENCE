# RESEARCH_LOG — R52_2_5 · Phase A · E03 (MISTRAL/VIBE)

**Objekt:** NEXUS_OMEGA_MISTRAL_VIBE_R52_2_5_E03_RETURN_20261217_R0
**Gutachter:** MISTRAL/VIBE (Vibe Code, Modell `zai-glm-5-3-flash-vibe-free`)
**Mandat:** E03 — Event-Time-Reorder, Watermarks, Fusionsschnittstellen (tatsächlicher Kotlin-Reorder-Pfad + historisches Replay-Contract)
**Phase:** A (blind Erstbegutachtung; Phase B bis A-Siegel embargoed)
**Claim-Deckel:** C1_DESCRIPTIVE_ONLY · TRUTH_AUTHORITY: NONE

---

## R0 — Custody & Eingangsverifikation (2026-12-17)

| Gegenstand | Nachweis | Ergebnis |
|---|---|---|
| Auftrags-Anhang (50.360 B) | SHA-256 `2b00a89ff16ac3349ec7c3a91398c5750204762e78f9fa5bc584000eba310f9b` | IN CUSTODY (`/workspace/nexus-r52-25-return/R52_2_5_ORDER_ATTACHMENT_ORIGINAL.txt`) |
| Auftrags-ZIP remote (Branch `axiom/r52-2-5-phase-a-expert-order-20261217-r0`) | Rehash `35360ec3141f4d77aabb1c34c16e783d58106bbf867d8f239a8f7b773b7270cf` | MATCH |
| Private Kapsel (18.765 B) | SHA-256 `daa7172b15c681a24cf64131766d5a9de610971b8672460a9144d8bf829d069a`, Manifest 11/11 OK | MATCH; geklont nach `capsule/`, entpackt nach `capsule_extracted/` |
| ACK | Issue #519, Kommentar https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE/issues/519#issuecomment-7804312725 | GEPOSTET (Identität, Mandat, Tool-Umgebung, Quellenlücken) |

**Quellenidentitäten (exakt, aus der Kapsel verifiziert):**

| Originaldatei | SHA-256 |
|---|---|
| `R52ReorderGate.kt` | `f00db27b3ba5093e72ee7dbb715edc969a501ac746ca28aaa2bc3367cea70f7c` |
| `R52AuthoritativeSamplePath.kt` | `33cbe0c3ea9865237a8e4e6981789ccc1d89d87a5767142010beedf12af0f0e7` |
| `R52SessionOwner.kt` | `e82205b17c7c082e60e0baf5f09c66c7501c1a0b445174a51bc1d57d3459f593` |
| `R52TransactionalWriter.kt` | `cdd0fd9adc9f6ab2ef0781fcdc5ea10babc8cb8ec4ed662ffc9b6a54550a0084` |

## R1 — Umgebungsprägung (SOURCE_GAP, offen dokumentiert)

- Gutachterumgebung: Python 3.12.14, Linux x86_64, **kein JVM, kein kotlinc, kein java**.
- Konsequenz: Original-Kotlin kann hier **nicht kompiliert und nicht auf JVM ausgeführt** werden. Alle Ausführungsergebnisse sind therefore `EXECUTED_SYNTHETIC_MODEL` (exakter, testgetriebener Python-Semantikport der vier Originaldateien), niemals `EXECUTED_ORIGINAL_JVM`.
- AXIOMs eigene JVM-Ergebnisse (kotlinc-jvm 1.9.0, OpenJDK 21.0.12.1; 5 Dateien kompiliert; 24.928 Records replayed; Pixel 10.472/10.472 PASS, OPPO 14.455/14.456 FAIL) werden als **deklariert übernommen**, nicht nachgefahren: Rohbytes des OPPO-Replays sind NICHT_IN_CUSTODY. Das historisch reproduzierte OPPO-Verwerfungsereignis (T0_NS 308814947463386, STREAM 1, SEQ 6292, Wasserzeichen 1.497.686.147 ns) bleibt AXIOM-executed.
- Konsequenz für Beweiskraft: Das F1-Ergebnis (Klausel (b) verweist einsetzbare Schlüssel) wurde im **Synthetikmodell bei historischer Skala** (Wasserzeichenfenster im Bereich von 1,5·10⁹ ns) mechanisch nachgestellt — dies ist ein Mechanismusnachweis, kein Rohdaten-Nachvollzug.

## R2 — Literaturanker (Round 1, 2026-12-17, tools.connector_web_search)

1. **Akidau, R./Begoli, E. et al.:** *Watermarks in Stream Processing Systems: Semantics and Comparative Analysis of Apache Flink and Google Cloud Dataflow.* PVLDB 14(12), 2021, S. 3135 ff. DOI: 10.14778/3476311.3476389 — verifiziert über vldb.org/pvldb/vol14/p3135-begoli.pdf und dl.acm.org/doi/10.14778/3476311.3476389.
   - **Relevanz für E03:** Wasserzeichen sind dort semantisch als **Fortschrittsmaß für Ausgabefenster** definiert, nicht als Aufnahmeschranke für noch einfügbar geordnete Schlüssel. Das stützt die Vertragsordnung dieses Returns: das Wasserzeichen regiert ausschließlich die RELEASE-Entscheidung, niemals die Admission. Klausel (b) in `isLate` (Symbol: Watermark-Admissionsverwerfung `key.t0 <= highwater - windowNs`) widerspricht dieser Semantiktrennung.
   - **Limit:** Allgemeine Stream-Processing-Semantik; keine Android-Sensor-Pipeline; keine pauschale Übertragung experimenteller Grenzwerte.
2. **Exactly-once / Idempotenz-Fachliteratur** (Round 1, sekundär): Konsumseiten-Idempotenz als Voraussetzung von Exactly-once-Lieferung (div. Sekundärquellen, z. B. Martin Uke-Beitrag 2026, SaaS-Pipeline-Design-Dokumente). **Einstufung: ORIENTATION_ONLY** — nicht als Primärquelle zitiert; die Contract-Orakel-Anforderungen (One-Time Admission, Idempotent-Retry-Disposition) folgen aus der Bilanzgleichung selbst, nicht aus diesen Quellen.

## R3 — Coverage-Erklärung

- Begutachtet: tatsächlicher Reorder-Pfad (Gate, Sample Path, Owner, Writer) der VC29-Originaldateien obiger SHA-256; historisches Replay-Contract als Ordnungs-/Bilanzspezifikation.
- **Nicht in Custody:** OPPO-Rohbytes des historischen Replays; Pixel-Corpus-Rohbytes; APK-Binärartefakte (nur deklarierte SHA-256 `4a1cdfbb…a63159`, versionCode 29).
- Kreuz-Mandate referenziert: E02 (Identität), E01 (Stop-Barriere), E05 (Commit-Handoff); der Semantikport deckt die Owner-/Writer-Teilmengen ab.

## R4 — Ergebnisse (Zusammenfassung; Details in EXPERT_REPORT.md und RETURN_R52_2_5_E03.json)

- Contract-Orakel 18/18 unittest OK; Mutations-Harness 6/6 DETECTED; die Original-VC29-Semantik **fällt** durch die Contract-Suite (positives Refutationsergebnis).
- F1 (material, STATIC+EXECUTED_SYNTHETIC_MODEL), F2/H1 (critical, EXECUTED_SYNTHETIC_MODEL), N1–N5 (material/minor, STATIC bzw. EXECUTED_SYNTHETIC_MODEL). Details, Repro-Kommandos und Restunsicherheit: siehe Return-JSON.
- FAIL-Orakel werden unverändert als Refutationsergebnis gemeldet, nicht angepasst (Gutachterdisziplin).
