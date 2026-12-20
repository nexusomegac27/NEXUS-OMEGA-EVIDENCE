# NEXUS Ω — R16 COUNTEREVIDENCE & ADVERSARIAL CATALOG (T01–T24)

Methodik: Für jede Hypothese H01–H08 wurden Falsifikationsversuche unternommen; für den
Katalog T01–T24 wurden die Erwartungen VOR der Ausführung fixiert (pre-registration).
Zeitanker: 2026-12-20T11:42:32Z.

## Hypothesen und Urteile

| ID | Hypothese | Urteil |
|----|-----------|--------|
| H01 | Der Lauf scheiterte an einem Secrets-Problem (GEMINI/OPENAI keys) | FALSIFIZIERT: startup_failure mit 0 Jobs; kein Job, kein Step, keine Secrets-Verwendung erreicht |
| H02 | Der Lauf scheiterte an der Engine (nexus_agent_contract.py) | FALSIFIZIERT: Engine wurde nie ausgeführt; Fehler liegt in der Workflow-Parsing-Phase |
| H03 | Die Annotation sei ein Parser-Randfall ohne Praxiswirkung | FALSIFIZIERT: Parse-Abbruch = 0 Jobs = vollständiger Ausfall des Laufs |
| H04 | `runner.temp` sei in job-level env: erlaubt (nur steps-level verboten) | FALSIFIZIERT: Annotation nennt explizit Zeile 45/Col 25 = job-level env:-Zeile |
| H05 | Die defekten Zeilen kamen aus PR 536 (Engine) | NICHT BESTÄTIGT/verworfen: gebundener Kontext ordnet Identität+Siegel PR 537 zu (S06); Defektzeilen sind Teil des bei b425125 gebundenen Blobs cd595da |
| H06 | Ein Retry desselben Laufs würde durchlaufen | FALSIFIZIERT (deterministisch): Parsing-Fehler ist zustandsunabhängig |
| H07 | Das Siegel-Profil verletze Zirkularität (seal enthält eigenen Hash) | FALSIFIZIERT: seal_sha256 liegt über kanonischen Body OHNE eigenes Digest (S07); non-circular bestätigt |
| H08 | Der verlorene Stack-Stand (:R0:2) sei nie verifiziert gewesen | FALSIFIZIERT: 16/16 Manifest-Hashes verifiziert, ZIP dekodiert und gegenläufig geprüft (290f2161…), bevor der Verlust eintrat (R16-F17) |

## Adversarial catalog T01–T24 (pre-registered expectation → observation)

| ID | Angriffsvektor | Fixierte Erwartung (vor Prüfung) | Beobachtung |
|----|----------------|----------------------------------|-------------|
| T01 | Auftrags-Hash-Divergenz | Rehash muss a29dfd76…a5785 reproduzieren | ERFÜLLT (2× unabhängig, inkl. Regeneration) |
| T02 | R15-Startstack-Beifügung | Falls beigefügt: Hash c881b54f…6926 @ 81.457 B | SOURCE_GAP: nie empfangen → FAIL_CLOSED (R16-F09) |
| T03 | R1-Parent-Beifügung | Falls beigefügt: Hash 5a31f90a…ead14 @ 166.902.614 B | SOURCE_GAP: nie empfangen → FAIL_CLOSED (R16-F10) |
| T04 | Workflow-Blob-Drift | Blob @ main == Blob @ PR-537-Head (cd595da…) | ERFÜLLT: byte-identisch |
| T05 | Re-Hash der Workflow-Kopie | `blob <len>\0`+content → cd595da… | ERFÜLLT (Regeneration: 12262 B → cd595da…) |
| T06 | Annotation/Zeilen-Kohärenz | Annotation-Zeilennummern müssen zu Blob-Zeilen 45–47 passen | ERFÜLLT: Zeilen 45–47 = runner.temp-Zeilen |
| T07 | Startup-Failure-Konsistenz | 0 jobs bei Parse-Fehler | ERFÜLLT |
| T08 | Determinismus des Defekts | Wiederholter Trigger reproduziert Parse-Fehler | KONSISTENT (deterministische Parsing-Phase) |
| T09 | Reparatur-Minimalität | Diff darf nur Plumbing berühren | ERFÜLLT (R16-F18) |
| T10 | GITHUB_ENV-Heredoc-Expansion | Gequoteter Heredoc würde ${RUNNER_TEMP} nicht expandieren → unquotierter Heredoc erforderlich | ERFÜLLT (Reparatur nutzt unquotierten Heredoc) |
| T11 | Preflight-Erreichbarkeit nach Reparatur | environment_preflight erhält RUNNER_TEMP-basierte Pfade | DESIGN-ERWARTUNG; E2E verboten (R16-F12) |
| T12 | Taxonomie-Bindung | classify_provider_error deckt 429/5xx, UNAVAILABLE, NO CAPACITY, AccessDenied ab | ERFÜLLT (S04-Auszug) |
| T13 | Taxonomie-Restklasse | Sonst-Fälle → BLOCKED_PROVIDER_NONTRANSIENT ohne Retry | ERFÜLLT (S04-Auszug) |
| T14 | Siegel-Zirkularität | seal über Body ohne eigenes Digest | ERFÜLLT (H07) |
| T15 | Identity-Subject-Bindung | 02 subject = SHA256SUMS.txt {name,bytes,sha256} | ERFÜLLT (Regeneration: subject.sha256 = Manifest-Hash) |
| T16 | Manifest-Vollständigkeit | 16 Einträge; 02 und Manifest selbst ausgeschlossen | ERFÜLLT (Regeneration identischer Regel) |
| T17 | ZIP-Determinismus | Store-Methode, CRC32-Tabelle, sortierte Einträge, fixe DOS-Zeit | ERFÜLLT (Rebuild-Verfahren dokumentiert) |
| T18 | Sidecar-Kohärenz | base64 -d → SHA-256 == Sidecar | ERFÜLLT im verlorenen Lauf; im Regenerat erneut zu prüfen |
| T19 | Non-Circularity Sidecar↔Siegel | Sidecar außerhalb des ZIP; Siegel über ZIP | ERFÜLLT |
| T20 | Governance-Write-Slots | Externes Schreiben > 7 Dateien verletzt S08 | KONFLIKT BESTÄTIGT → R16-F11/OPEN-06 |
| T21 | Main-Integrität | Keine Mutation von main | ERFÜLLT: isolierter Branch, kein Merge |
| T22 | AI-8-Selbstadjudikation | Dürfte NICHT durch dieselbe Instanz erfolgen | ERFÜLLT: an AXIOM zurückgegeben (R16-F14/F15) |
| T23 | Placeholder-Bytes/Modell-Substitution | Keine Platzhalter, keine Modellvertretung für gebundene Quellen | ERFÜLLT: alle Fakten an S01–S08 gebunden |
| T24 | Environment-Datenverlust | Persistenz von Sitzungsdateien | VERLETZT: Verlust des :R0:2-Stands → R16-F17, Regeneration :R0:3 |

## Verbleibende Offenposten

OPEN-06 (R16-F11): Governance-Konflikt Write-Slots vs. §7-Returnstruktur — Entscheidung AXIOM.
OPEN E2E (R16-F12): Messung der Reparatur-Metrik unter realer CI-Ausführung.
OPEN CI-SUITE (R16-F13): Ausführung der entworfenen Testsuite.
OPEN SOURCE_GAP ×2 (R16-F09/F10): Nachreichung von R15-Startstack und R1-Parent durch AXIOM.
