# E07_GLM — Android lifecycle / Privacy / Offline

Geltung: 00_EXPERT_ORDER.md. Phase A unabhängig, Phase B erst nach A-Seal, Phase C Kreuzvalidierung.

**Quellenscope:** ScientificImuCaptureEngine, RestrictedIdentifierProbe, permitted manifest metadata.

**Arbeitsauftrag:** Bounded callback/offload, rejected tasks, timeout/shutdown and generation fencing; SensorEventListener2 flush contract; identify actual app/OS runtime unknowns; exported activity/caller guards, INTERNET/cleartext/backup/permission policy, no serial escalation. Distinguish permissions from functional offline. No devices.

**Kreuzprüfung:** E01 time, E05 async writer, E04 binary manifest.

Liefern: konkrete patchfähige Spezifikation, minimaler Diff falls Original verfügbar, tatsächliche Positiv-/Negativ-/Mutationstests mit Rohlogs, unabhängiges Orakel, restliche Blocker und Gate-Delta. Keine operative Cursor-Anweisung, kein Gerätezugriff. Wenn fehlende Originale eine konkrete Aussage verhindern: SOURCE_GAP und exakte benötigte Dateien nennen, unabhängige Aufgaben weiterführen. Keine Befundübernahme ohne Reproduktion.
