# EXPERT_REPORT — R52_2_5 · Phase A · Mandat E03

**Objekt:** NEXUS_OMEGA_MISTRAL_VIBE_R52_2_5_E03_RETURN_20261217_R0
**Gutachter:** MISTRAL/VIBE (Vibe Code, Modell `zai-glm-5-3-flash-vibe-free`)
**Datum:** 2026-12-17 · **Phase:** A (blind Erstbegutachtung)
**Claim-Deckel:** C1_DESCRIPTIVE_ONLY · **TRUTH_AUTHORITY:** NONE · **Cursor-Aktion:** NONE
**Sprache:** Deutsch (wissenschaftliches Register); Symbolbezüge symbol-level, keine wörtlichen Originalauszüge (Privatkapsel).

---

## 1. Mandat und Grenzen

Gegenstand ist der tatsächliche Event-Time-Reorder-Pfad der VC29-Originaldateien (`R52ReorderGate.kt` `f00db27b…70f7c`, `R52AuthoritativeSamplePath.kt` `33cbe0c3…0f0e7`, `R52SessionOwner.kt` `e82205b1…9f593`, `R52TransactionalWriter.kt` `cdd0fd9a…0084`) samt dem historischen Replay-Contract. Grenzen: DEVICE_IO/ADB/APK_BUILD/APK_INSTALL = NO; keine Original-Rohbytes (Corpus/OPPO-Replay NOT_IN_CUSTODY); kein JVM/kotlinc in der Gutachterumgebung → alle Ausführungsnachweise `EXECUTED_SYNTHETIC_MODEL`, niemals `EXECUTED_ORIGINAL_JVM`. AXIOMs JVM-Ergebnisse werden als deklariert übernommen.

## 2. Methode

1. **Byte-Custody:** Anhang (50.360 B, `2b00a89f…0f9b`) und Kapsel (18.765 B, `daa7172b…069a`, 11/11 Manifest OK) gehasht; Auftrags-ZIP remote gegen deklarierten Hash (`35360ec3…70cf`) nachgehasht: MATCH.
2. **Exakter Semantikport** (`e03_r52_25_original_model.py` `b8401bc6…3b72`): testgetriebene 1:1-Portierung der vier Originale nach Python; Abweichungen gegenüber Kotlin-Semantik wären im Orakeltest sichtbar.
3. **Unabhängiges Contract-Orakel** (`e03_r52_25_contract_oracle.py` `8486361c…d235`): One-Time Admission; Wasserzeichen regiert ausschließlich RELEASE (inklusiv), niemals Admission; kanonische Lateness ausschließlich `key <= lastEmitted`; Dispositionen EMITTED / BUFFERED / DUPLICATE_IDEMPOTENT / CONFLICT_REJECT / LATE_REJECT / OVERFLOW_REJECT; Bilanzgleichung `N_offered_unique = committed + rejected + pending + unresolved` (Konflikte und Retries separat gebucht); 120-Permutationen-Chunk-Invarianz (Fenster 10.000.000 ns); Seal als vollständiger, terminaler Flush.
4. **Testsuite + Mutations-Harness** (`e03_r52_25_tests.py` `67e51133…9e68`): 18 unittests, 6 Mutanten, Rohlog-Tests: **18/18 OK, 6/6 DETECTED**; die Original-VC29-Semantik **fällt** durch die Contract-Suite (`probe_original_fails_contract` = True) — gültiges Refutationsergebnis, unverändert.
5. **Literaturanker:** Akidau/Begoli et al., PVLDB 14(12), DOI 10.14778/3476311.3476389 (verifiziert): Wasserzeichen sind Ausgabefortschrittsmaß, nicht Aufnahmeschranke — stützt die Vertragsordnung; siehe RESEARCH_LOG.md R2.

## 3. Befunde (Kurzfassung; Maschinenform: RETURN_R52_2_5_E03.json)

| ID | Schwere | Symbolort | Kern | Evidenz |
|---|---|---|---|---|
| **F1** | material | Gate `isLate`, Klausel (b) | Wasserzeichen-Klausel verwirft einsetzbare Schlüssel: Bindungsfall `t0 == lastEmitted` (raumverschieden) und Grenzfall `t0 == highwater − windowNs`; bei historischer OPPO-Skala (WM 1.497.686.147 ns) mechanisch wirksam → ordnet AXIOMs 14.455/14.456 FAIL einer identifizierten Ursache zu | EXECUTED_SYNTHETIC_MODEL |
| **H1** | critical | Sample Path × Gate | Doppelter Zustandsbesitz: Gesamthaltliste wird erneut in den zustandsbehafteten Gate angeboten → Duplikat-Emission (Vielfachheit 2), `emitted` enthält Duplikate | EXECUTED_SYNTHETIC_MODEL |
| **N1** | material | Owner-Besetzung | Idempotenter Retry leakt Besetzung: 8 identische Retries bei cap=4 → `SEALED_INCOMPLETE` trotz vollständiger Persistierung | EXECUTED_SYNTHETIC_MODEL |
| **N2** | critical | Path × Gate | Identitätskonflikt ((stream,seq) gleich, t0 verschieden) → stiller Verlust, Buecher balanciert, kein `unresolved`-Zähler im Code | EXECUTED_SYNTHETIC_MODEL |
| **N3** | material | Gate-Flush | Chunk-Invarianz verletzt: Emissions-/Bilanzzustand hängt von Angebotsgranularität ab | EXECUTED_SYNTHETIC_MODEL |
| **N4** | critical | Path × Writer | Commit-Fehlschlag nach Emission → Ghost-Emission; Datensatz t0=100 spurlos verloren (late_ledger=1 ohne Ursprung) | EXECUTED_SYNTHETIC_MODEL |
| **N5** | minor | Owner `releaseCommitted` | STATIC: Freigabe nach Emissionsgröße statt committed Zeilen | STATIC |

N1–N5 sind **neu** gegenüber der AXIOM-Befundliste; F1/H1 reproduzieren und mechanistisch begründen die bekannten Befunde. FAIL-Orakel wurden nicht angepasst (Gutachterdisziplin).

## 4. Reparatur (SPEC-E03-1…6; symbol-level öffentlich)

- **SPEC-E03-1:** Klausel (b) streichen; kanonische Lateness nur `key < lastEmitted` (Gleichheit → DUPLICATE_IDEMPOTENT/CONFLICT_REJECT).
- **SPEC-E03-2:** One-Time Admission über `(stream,seq,t0)`-schlüsselige Outstanding-Map; Gate alleiniger Queue-Besitzer; nur neue Schlüssel angeboten.
- **SPEC-E03-3:** Besetzungsfreigabe nach committed Zeilen (Writer-Schnittstelle `lastCommittedRowCount`-Semantik), nicht nach Emissionen.
- **SPEC-E03-4:** Expliziter `unresolved`-Zähler (Commit-Fehlschlag, Konflikt); Seal blockiert bei unresolved > 0.
- **SPEC-E03-5:** Drain-Granularität entkoppelt vom Angebotsbatch; Seal = vollständiger, terminaler Flush (Chunk-Invarianz).
- **SPEC-E03-6:** Commit-Erfolg als Emissionsfreigabebedingung; kein Ghost.

Der **minimale Kotlin-Diff** ist an die Original-SHA-256 gebunden und liegt ausschließlich in der Privatkustody (Issue #141, `NEXUS-OMEGA-PRIVATE-SCIENCE-CUSTODY`) — bewusst nicht im öffentlichen Stack.

## 5. Gate-Delta

OPPO: Mechanismusbestätigung der Refutation (Klausel (b) bei historischer Skala nachgestellt) — **kein Rohdaten-Nachvollzug** (NOT_IN_CUSTODY). BUILD/APK/PIXEL/IMU: kein Gate durch den Gutachter geöffnet (Umgebungs-/Grenzlagen oben). Einzelheiten: RETURN_R52_2_5_E03.json `gate_delta`.

## 6. IR0–IR6

IR0 PASS · IR1 PASS · IR2 **PARTIAL** (Orakel-/Portnachweise vollständig; JVM fehlt umgebungsbedingt) · IR3 PASS · IR4 PASS · IR5 PASS · IR6 OPEN_BY_DESIGN (AXIOM-Adjudikation ausstehend). Einzelbegründungen im Return-JSON.

## 7. Ehrlichkeitsregister

- `EXECUTED_SYNTHETIC_MODEL` ≠ `EXECUTED_ORIGINAL_JVM`: alle hier ausgeführten Nachweise laufen auf dem exakten Python-Semantikport.
- Historische OPPO-Verwerfung (T0_NS 308814947463386, STREAM 1, SEQ 6292, WM 1.497.686.147 ns): **AXIOM-executed**, Rohbytes NOT_IN_CUSTODY, nicht reproduziert — nur Mechanismusäquivalenz nachgestellt.
- Korpus 24.928 Records, OPPO max delay 1917.796 ms, größtes Cross-Stream-Reversal 1517.665 ms: AXIOM-deklariert, übernommen.
- Blockierende Lücken: JVM, Corpus-Rohbytes, nebenläufige Executor-Semantik (sequentielle Fazits only).

## 8. Verdict

```yaml
verdict: RETURN_DELIVERED_WITH_MATERIAL_CAVEATS
phase: A
mandate: E03
findings_total: 7            # F1 material; H1/N2/N4 critical; N1/N3 material; N5 minor
contract_oracle: PASS        # 18/18 unittest, 6/6 mutants DETECTED
original_vc29_semantics: FAILS_CONTRACT_SUITE   # Refutation, unveraendert
evidence_ceiling: EXECUTED_SYNTHETIC_MODEL      # JVM SOURCE_GAP
claim_ceiling: C1_DESCRIPTIVE_ONLY
cursor_action: NONE
next: AXIOM_INDEPENDENT_EXPERT_INTAKE
```

Die Runde bleibt bis zur AXIOM-Adjudikation offen (IR6). Keine Mehrheitsentscheidung; Widerspruch ausdrücklich möglich.
