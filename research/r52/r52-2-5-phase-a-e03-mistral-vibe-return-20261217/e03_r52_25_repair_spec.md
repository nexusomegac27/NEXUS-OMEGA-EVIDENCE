# E03 Repair Specification — Event-Time Reorder & Fusion Interfaces
**Objekt:** NEXUS_OMEGA_MISTRAL_VIBE_R52_2_5_E03_RETURN_20261217_R0 · Phase A
**Quellbindung:** `R52ReorderGate.kt` `f00db27b…70f7c` · `R52AuthoritativeSamplePath.kt` `33cbe0c3…0f0e7`
**Konfidenzstufe:** Public-safe (Symbolspezifikation; der zeilengetreue minimale Diff ist als konfidentielle Supplement-Datei separat in der privaten Custody hinterlegt)

---

## SPEC-E03-1 · Neufassung der Late-Prüfung (R52ReorderGate)

**Verletzung (F1, reproduziert):** Die VC29-Admission-Prüfung enthält neben der kanonischen Spätklausel eine Wasserzeichen-Admissionsklausel: *ein Schlüssel wird verworfen, wenn `key.t0 <= highwater - windowNs`*. Diese Klausel verwirft Schlüssel, die sich noch regelkonform einordnen lassen — Mechanismus hinter dem historischen OPPO-Verlust (1 Record) und dem synthetischen Tie-Fall.

**Satz (Kontrakt):** Nach jedem Drain gilt die Invariante: alle pending-Schlüssel haben `t0 > releaseAt` mit `releaseAt = highwater - windowNs`. Ein neuer Schlüssel mit `t0 <= releaseAt` sortiert damit **strikt vor allen pending** Schlüsseln; er ist genau dann regelkonform einfügbar, wenn er kanonisch größer als der zuletzt ausgegebene Schlüssel ist. Kanonische Verspätung ist **ausschließlich**: `key <= lastEmitted` (Vergleich `(t0, stream, seq)`).

**Reparatur (Admissionsprädikat):**
```text
isLate(key):
    prior = lastEmitted
    if prior == null: return NOT_LATE
    return canonicalCompare(key, prior) <= 0     // <= 0: echte Verspätung
```
Die Wasserzeichen-Admissionsklausel entfällt vollständig. Das Wasserzeichen steuert **nur die Freigabe** (inklusiv, `t0 <= releaseAt`), niemals die Admission.

**Grenzscheichen-Verhalten (getestet):** Schlüssel mit `t0 == highwater - windowNs` werden angenommen und unmittelbar inklusiv freigegeben (Disposition `EMITTED`), sofern sie kanonisch nach `lastEmitted` sortieren. Referenz: Test `p03_boundary_key_released_inclusively`, Rohlog `F01C_BOUNDARY_ORACLE`.

**Gleichheits-Tie (Idempotenz, getrennte Disposition):** `canonicalCompare(key, prior) == 0` ist **kein** Late-Fall, sondern eine eigene Disposition `DUPLICATE_IDEMPOTENT` (gleiche Record-ID, gleiche Inhaltsidentität) bzw. `CONFLICT_REJECT` (gleiche Record-ID, andere Inhaltsidentität). Late-Ledger und Duplicate-Ledger werden getrennt geführt; die Bilanzequation zählt sie getrennt.

## SPEC-E03-2 · One-Time Admission / Single State Ownership (R52AuthoritativeSamplePath)

**Verletzung (H1, AXIOM-Hypothese erstmals ausgeführt):** Der Sample-Pfad übergibt bei **jedem** `admit()` die **komplette** `held`-Liste erneut in den **zustandsbehafteten** Gate. Der Gate behält eigene pending-Einträge über Aufrufe hinweg. Derselbe Schlüssel gelangt doppelt in `pending` und wird doppelt emittiert (Rohlog `H01_REOFFER: emitted_multiplicity=2`). Die Write-Seite kaschiert die Multiplizität über den Primärschlüssel-Schutz (`DUPLICATE_KEY`), wodurch die Bilanz scheinbar geschlossen bleibt — die Emissionsliste selbst ist vertragswidrig.

**Reparatur (Zustandsbesitz):**
1. Der Gate ist **einziger** Besitzer der Reorder-Wartemenge. Der Pfad hält ausschließlich eine `outstanding: Map<Record-ID, Sample>` für die Payload-Stufung (kein zweites Reorder-Buffering).
2. Ein Record-ID wird **genau einmal** der Reorder übergeben (One-Time Admission). Wiederholungen desselben `admit()`-Aufrufs (Retries) führen zu `DUPLICATE_IDEMPOTENT`/`CONFLICT_REJECT` auf Identitätsebene, nie zu erneuter Queueierung.
3. `drain()` übergibt ausschließlich **neu** admittierte Schlüssel.

## SPEC-E03-3 · Bilanz nach Commit-Zeilen, nicht nach Emissionen

**Verletzung (N1, neu):** Nach Commit gibt der Pfad `owner.releaseCommitted(<Anzahl der emittierten Schlüssel als Set>)` frei — nicht die Anzahl der tatsächlich committeten Zeilen. Bei Stufungsablehnung (`DUPLICATE_KEY`, `FOREIGN_SESSION`, `REJECT_TIME`) oder `EMPTY_COMMIT` divergieren Emission, Persistenz und Besetzungsdruck.

**Reparatur:** `commit()` liefert die Anzahl committeter Zeilen; `owner.releaseCommitted(committedRowCount)`. Abgelehnte Stufungen erzeugen **explizite** Dispositionen und werden als `unresolved` bilanziert (nie stillschweigend verworfen). Bei `EMPTY_COMMIT`/Interruption bleibt der Sample in `outstanding` und wird als `unresolved` gezählt.

## SPEC-E03-4 · Komponentenübergreifende Bilanzgleichung

```text
N_offered_unique = N_committed + N_rejected + N_pending + N_unresolved
  N_offered_unique : erstmalige Angebote nach Record-ID
  N_committed      : persistierte Zeilen (Writer-Bestätigung)
  N_rejected       : LATE_REJECT + OVERFLOW_REJECT (+ Queue-Cap), begründet
  N_pending        : im Reorder gehaltene, noch nicht emittierte Record-IDs
  N_unresolved     : emittiert, aber nicht persistiert bestätigt; explizit,
                     nicht silent; blockiert SuccessSeal
```
Mengen sind disjunkt, an Record-Identitäten prüfbar; Retries (`DUPLICATE_IDEMPOTENT`, `CONFLICT_REJECT`) werden **separat** geführt. Der VC29-Code besitzt keinen `unresolved`-Zähler (Befund N2/N3): `test_n02` zeigt den stillen Verlust mit ausgeglichener Besetzung, `test_n04` den „Ghost-Emission"-Verlust nach Commit-Fehlern.

## SPEC-E03-5 · Bounded Heap und Overflow

Die Wartemenge ist kapazitätsbegrenzt (`heap_cap`). Überschreitung ist eine **explizite** Disposition `OVERFLOW_REJECT` mit Bilanzeintrag — nie stille Verwerfung, nie Blockieren des Sensorpfads. Kombiniert mit IR0–IR6: Overflow-Rate ist Diagnosegröße, nicht Fehlerzustand der Session.

## SPEC-E03-6 · Chunk-Invarianz und Vollständiger Flush

**Verletzung (N5, neu):** Chunking verändert die Emissionsmultiplizität im VC29-Verhalten (Rohlog; `test_n03`). **Anforderung:** Das Emissionsergebnis ist invariant gegenüber Zerlegung der Angebotsfolge in Aufrufe (Property-Test über 120 Permutationen, `test_p07`). `seal()` führt einen vollständigen Flush in kanonischer Ordnung aus; danach ist die Maschine terminal (`SEALED` ist absorberend, Reaktivierung unmöglich).

## Minimal-Diff (Konfidential)

Der zeilengetreue minimale Kotlin-Diff (gebunden an die Original-SHA-256, ohne Textwiedergabe hier) ist als konfidentielle Supplement-Datei über die private Custody (Issue #141) übergeben:
`e03_r52_25_confidential_minimal_diff.md` — enthält: Gate-`isLate`-Neufassung (SPEC-E03-1), Gate-Duplicate-Disposition, Pfad-`outstanding`-Map mit One-Time-Admission (SPEC-E03-2), Commit-Zeilen-Freisetzung (SPEC-E03-3), `unresolved`-Zähler (SPEC-E03-4).

## Tests (Positiv/Negativ/Mutation)

- **Positiv:** 18 Unit-Tests inkl. 120-Permutationen-Chunk-Invarianz und Bilanzschluss (`e03_r52_25_tests.py`, alles PASS).
- **Negativ:** Das exakte VC29-Semantikport fällt die Vertragssuite (`original_fails_contract_suite: true`); alle sechs Befunde mit Rohlogs in `e03_r52_25_results.json`.
- **Mutation:** 6/6 Mutanten detektiert (Klausel-b wiederhergestellt, Tie-Order invertiert, Late-Check entfernt, exklusive Freigabe, Flush entfernt, Re-Admission zugelassen).
