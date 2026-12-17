# E05_CLAUDE — Transactional STORE / Export / Recovery

Geltung: 00_EXPERT_ORDER.md. Phase A unabhängig, Phase B erst nach A-Seal, Phase C Kreuzvalidierung.

**Quellenscope:** R52TransactionalWriter, R52AndroidSqliteMirror, R52AuthoritativeSamplePath, CaptureEngine.

**Arbeitsauftrag:** Commit failure, uncertain timeout, rollback/commit reconciliation, persisted terminal state with identity and counts, sealed DB rejects insert, migration and restart, bounded queues, no false seal. SQLite actual engine and DELETE/FULL qualification; independent snapshot parser; execute SQL on disposable DB, inject faults in original JVM source using labeled shim.

**Kreuzprüfung:** E01 shared state, E02 identity, E03 release acknowledgement.

Liefern: konkrete patchfähige Spezifikation, minimaler Diff falls Original verfügbar, tatsächliche Positiv-/Negativ-/Mutationstests mit Rohlogs, unabhängiges Orakel, restliche Blocker und Gate-Delta. Keine operative Cursor-Anweisung, kein Gerätezugriff. Wenn fehlende Originale eine konkrete Aussage verhindern: SOURCE_GAP und exakte benötigte Dateien nennen, unabhängige Aufgaben weiterführen. Keine Befundübernahme ohne Reproduktion.
