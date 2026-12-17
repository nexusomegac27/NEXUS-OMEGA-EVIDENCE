# Fixtures & Byte-Oracles — R52_2_8 · Revision r0

Alle Fixtures werden **im Kandidat selbst** deterministisch erzeugt (keine externen Binärdateien, keine Netzabhängigkeit, kein Python-Nebenmodell); die Generatorfunktion ist Teil des geprüften Quellstands. Bitgenaue 50-byte-Legacy-Records (BE) werden über `Legacy50.encode` erzeugt und über die tatsächlich ausgeführte Kotlin-Logik replays.

| Fixture | Generator (Source-Locator) | Parameter | Identität (beobachtet, ACTUAL_EXECUTION) |
|---|---|---|---|
| Korrelierte 48×12-Kalibriermatrix | `Calib.correlatedFixture` (src/nexus/r8/Calib.kt) | rows=48, seed=527, known σ=0.01 | Fixture-SHA-256 `e0320b9f1c25df89…` (R8-D29) |
| Analytischer 2-Parameter-Fall | inline in R7-C22 (TestSuiteB) | X=diag(10,2)-Pattern, y=[10,4,10,4], σ=1 | θ=[1,2], cov-Diagonale [0.005,0.125] exakt (C22) |
| End-to-End-Synthetic-Korpus | inline in R8-D27 (TestSuiteB) | n=300, Streams 0/1 alternierend, t0=i·5 | Payload-Digest `b4b17f6cc0112c37…` **stabil über Partitionen 1/7/128/300** (D27) |
| Reorder-Ankunftsfolgen | inline in D26/C12/C13/C14 | [100,300,50], W=100; 5 Schlüssel × 120 Permutationen × 3 Partitionen | disposition-invariant (D26/C14) |
| 50-byte-Legacy-Record | `Legacy50.encode` (Core.kt) | t0≤t1≤t2, flags∈{0,1}, stream∈{0,1}, seq>0, finite samples | bitgenau; -0.0f vs +0.0f über Rohbits konfligiert (C01) |
| V1-Legacy-DB | `Migration.createV1` (Support.kt) | records(seq,blob), journal_mode=DELETE | Inventar `seq:sha256(blob)` (D31) |

Unabhängiges Byte-/Numerik-Orakel: `Calib.solveReference` (Jacobi-Eigenzerlegung der Normalengleichungen) bzw. Roheitsvergleich der BLOB-Bytes (Fresh Readback). Die Byte-Orakel-Logik ist von der Kandidatenlogik getrennt (separate Verbindung, Rehash).
