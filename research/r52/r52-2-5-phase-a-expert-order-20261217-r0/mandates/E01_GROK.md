# E01_GROK — TIME / Lifecycle / Concurrency

Geltung: 00_EXPERT_ORDER.md. Phase A unabhängig, Phase B erst nach A-Seal, Phase C Kreuzvalidierung.

**Quellenscope:** R52SessionOwner, R52AuthoritativeSamplePath, ScientificImuCaptureEngine.

**Arbeitsauftrag:** Linearisation von START/STOP/offer/seal; event clock vs admission time; STOP-first race; delayed prior-deadline callback, flush/unregister/barrier; state table and interleaving tests; no second owner.

**Kreuzprüfung:** E05 commit/terminal state, E07 Android lifecycle.

Liefern: konkrete patchfähige Spezifikation, minimaler Diff falls Original verfügbar, tatsächliche Positiv-/Negativ-/Mutationstests mit Rohlogs, unabhängiges Orakel, restliche Blocker und Gate-Delta. Keine operative Cursor-Anweisung, kein Gerätezugriff. Wenn fehlende Originale eine konkrete Aussage verhindern: SOURCE_GAP und exakte benötigte Dateien nennen, unabhängige Aufgaben weiterführen. Keine Befundübernahme ohne Reproduktion.
