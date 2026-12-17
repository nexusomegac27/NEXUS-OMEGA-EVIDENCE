# E04_QWEN — Build provenance / Reproducibility / F0

Geltung: 00_EXPERT_ORDER.md. Phase A unabhängig, Phase B erst nach A-Seal, Phase C Kreuzvalidierung.

**Quellenscope:** Source manifest, binary metadata, provided partial sources; no APK or Gradle credentials in standard packet.

**Arbeitsauftrag:** Two same variant isolated build recipe and failure criteria, input manifest, dependency/SDK/JDK/AGP/signing continuity, compare member diffs; distinguish debug/release, actual installed unknown. Find source-to-binary claims unsupported by partial snapshot. F0 crosswalk exact criterion locations, do not claim clean build if not possible.

**Kreuzprüfung:** E07 admission final manifest, E08 traceability.

Liefern: konkrete patchfähige Spezifikation, minimaler Diff falls Original verfügbar, tatsächliche Positiv-/Negativ-/Mutationstests mit Rohlogs, unabhängiges Orakel, restliche Blocker und Gate-Delta. Keine operative Cursor-Anweisung, kein Gerätezugriff. Wenn fehlende Originale eine konkrete Aussage verhindern: SOURCE_GAP und exakte benötigte Dateien nennen, unabhängige Aufgaben weiterführen. Keine Befundübernahme ohne Reproduktion.
