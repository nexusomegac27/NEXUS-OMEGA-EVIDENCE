# E03_MISTRAL_VIBE — Event-time reorder / Fusion

Geltung: 00_EXPERT_ORDER.md. Phase A unabhängig, Phase B erst nach A-Seal, Phase C Kreuzvalidierung.

**Quellenscope:** R52ReorderGate, R52AuthoritativeSamplePath.

**Arbeitsauftrag:** Persistent H/last K, one-time admission, bounded heap, chunk invariance, equality tie, overflow, idempotent retry, full flush; synthetic permutations with independent sort/permutation oracle. Actual SRUKF/f,h,Q,R binding or SOURCE_GAP; linear KF not SRUKF. Historical T18 replay internal AXIOM, no external raw data.

**Kreuzprüfung:** E02 identity, E01 stop barrier, E05 commit handoff.

Liefern: konkrete patchfähige Spezifikation, minimaler Diff falls Original verfügbar, tatsächliche Positiv-/Negativ-/Mutationstests mit Rohlogs, unabhängiges Orakel, restliche Blocker und Gate-Delta. Keine operative Cursor-Anweisung, kein Gerätezugriff. Wenn fehlende Originale eine konkrete Aussage verhindern: SOURCE_GAP und exakte benötigte Dateien nennen, unabhängige Aufgaben weiterführen. Keine Befundübernahme ohne Reproduktion.
