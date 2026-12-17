# E02_DEEPSEEK — IMU / NXF1 / Record identity

Geltung: 00_EXPERT_ORDER.md. Phase A unabhängig, Phase B erst nach A-Seal, Phase C Kreuzvalidierung.

**Quellenscope:** R52PathSample, R52StoredSample, writer, actual codec if supplied.

**Arbeitsauftrag:** 50-byte BE layout offsets 0 stream,1/9/17 signed64 T0/T1/T2,25/29 opaque4 IDs,33 signed32 seq,37 xyz float32,49 flag. Compare canonical exact bytes and typed new identity; strict syntax vs semantic vs provenance; duplicate conflict and scope; legacy preservation; NXF1 source gap if missing. Build golden parser and real mutations.

**Kreuzprüfung:** E03 order vs identity, E05 store schema.

Liefern: konkrete patchfähige Spezifikation, minimaler Diff falls Original verfügbar, tatsächliche Positiv-/Negativ-/Mutationstests mit Rohlogs, unabhängiges Orakel, restliche Blocker und Gate-Delta. Keine operative Cursor-Anweisung, kein Gerätezugriff. Wenn fehlende Originale eine konkrete Aussage verhindern: SOURCE_GAP und exakte benötigte Dateien nennen, unabhängige Aufgaben weiterführen. Keine Befundübernahme ohne Reproduktion.
