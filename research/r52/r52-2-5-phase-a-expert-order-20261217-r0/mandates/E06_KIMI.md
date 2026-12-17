# E06_KIMI — Calibration / Numerical metrology

Geltung: 00_EXPERT_ORDER.md. Phase A unabhängig, Phase B erst nach A-Seal, Phase C Kreuzvalidierung.

**Quellenscope:** R52ShadowSolver, shadowLeastSquares.

**Arbeitsauftrag:** Independent QR/SVD oracle on exact and noisy fixtures; scale-aware rank/condition, stable norm, output finite, degeneracy, shape, reference uncertainty/correlations; covariance12x12 under declared model, MC with seeds, independent synthetic holdout distinct from physical. Parameter and reconstruction error units separate. No adoption.

**Kreuzprüfung:** E08 numeric validation, E03 model/calibration binding.

Liefern: konkrete patchfähige Spezifikation, minimaler Diff falls Original verfügbar, tatsächliche Positiv-/Negativ-/Mutationstests mit Rohlogs, unabhängiges Orakel, restliche Blocker und Gate-Delta. Keine operative Cursor-Anweisung, kein Gerätezugriff. Wenn fehlende Originale eine konkrete Aussage verhindern: SOURCE_GAP und exakte benötigte Dateien nennen, unabhängige Aufgaben weiterführen. Keine Befundübernahme ohne Reproduktion.
