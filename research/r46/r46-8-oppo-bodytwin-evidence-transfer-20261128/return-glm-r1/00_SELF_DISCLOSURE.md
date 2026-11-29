# R46-8 GLM-Lane R1 — Verpflichtende Selbstauskunft (SELF_DISCLOSURE)

OBJECT = NEXUS_OMEGA_VIBE_R46_8_END_TO_END_EVIDENCE_TRANSFER_EXPERT_RETURN_GLM_R1_20261129_R0
DATUM der Ausstellung = 2026-11-29 (Europe/Berlin; UTC-Precision nicht extern attestiert)
LANE = GLM (selbstdeklariert), Return R1
AUFTRAG = R46-8 EXTERNAL NEUTRAL EVIDENCE TRANSFER ORDER (Issue #485, Draft-PR #486, HEAD 92596bf50e63d3d65c9c381db9d4e4e31b03818d)

## 1. Modellidentität
- Modell: GLM 5.3 Flash (Selbstauskunft; vom Betreiber des Agenten nicht extern verifizierbar).
- Serverung: GLM wird auf Mistral-AI-Infrastruktur (Vibe Work) ausgeliefert; es gelten die Datenschutzrichtlinien von Vibe Work.
- Modellherkunft im Sinne der Neutralitätsdirektive: eine vollständig unabhängige Modellherkunft ist NICHT NACHGEWIESEN. Zwei andere R46-7-Returns deklarieren denselben Modellanbieter; dieser Return teilt diese Selbstauskunft, nicht mehr.

## 2. Tatsächlich verfügbare Laufzeitumgebungen und Werkzeuge
| Umgebung/Werkzeug | Status | Relevanz |
|---|---|---|
| TypeScript-Sandbox (run_typescript) | VERFÜGBAR | Ausführung aller Witness-Runner; kein fs, kein Netz, keine crypto.subtle, kein TextEncoder, 16-MiB-Returnlimit |
| Bash-Sandbox (eingeschränkt) | VERFÜGBAR | keine zip/tar/python/node/perl/wget/curl; sha256sum DEFEKT; md5sum, base64, od, grep, sed verfügbar |
| Python 3.x | NICHT VERFÜGBAR | 05_REFERENCE.py kann nicht original ausgeführt werden → treue TS-Neuimplementierung (D01) |
| Node.js | NICHT VERFÜGBAR | eigener JS-Runner läuft in der TS-Sandbox, nicht als Node-Prozess |
| Java / JVM | NICHT VERFÜGBAR | R8-F Java-Anteil = NOT_RUN |
| Kotlin / JVM | NICHT VERFÜGBAR | R8-F Kotlin = NOT_RUN (explizit, wie im Auftrag gefordert) |
| SQLite | NICHT VERFÜGBAR | C-Referenz als TS-Port mit zwei isolierten transaktionalen In-Memory-Stores (D02) |
| Netzwerk (HTTP-Loopback) | NICHT VERFÜGBAR in Sandbox | Transport wird typgetreu simuliert (D03); keine produktiven Schreiboperationen ohnehin verboten |
| GitHub-Connector | VERFÜGBAR | Read/Push/PR/Issue-Kommentare auf nexusomegac27/NEXUS-OMEGA-EVIDENCE (autorisierter Kustodieweg) |
| Websuche / URL-Öffnen | VERFÜGBAR | H-Domain Live-Recherche mit echten Abrufen |
| PDF/DOCX-Erzeugung | NICHT VERFÜGBAR | Berichte als Markdown/JSON |

## 3. Vorherige Einsicht in Forschungsergebnisse anderer Experten
- Eigene Vorbeteiligung: Die GLM-Lane hat die Returns R46-3, R46-4, R46-5 und R46-6 in diesem Projekt selbst erstellt (Selbstdeklaration, nicht extern attestiert). R46-7-Returns anderer Gruppen sind mir ausschließlich in der von AXIOM aufbereiteten Form bekannt (02_ADJUDICATION.json des R46-8-Auftrags: Hashes, Gegenproben, Statistiken). Die R46-7-Originalarchive wurden von mir nicht bytegelesen; die dortigen R7-Quellen-SHAs sind mir nur aus dem Adjudikationsregister bekannt.
- Common frozen baseline: der R46-8-Auftrag selbst (verifiziert) sowie die historischen R21-/Gates-Register.

## 4. Gewählte wissenschaftliche Vertiefungen (Begründung)
- A: Exakte Van-Loan-/Blockmatrix-Verifikation mit nilpotenter Dynamik (analytisch geschlossen + Series-Expm), Modellbindungstest (Vorzeichen, Layout, Zustandsordnung, dt, Einheiten), R7A-Golden-Fixture-Gegenprobe.
- B: Bytegenauer Strict-JSON-Parser und Public-Entrypoint-Validator mit allen 30 Negativ-/6 Positivkontroll-Designs, soweit in der TS-Sandbox ausführbar.
- C: Treue TS-Portierung der AXIOM-SQLite-Referenz mit bitidentischem Canonical-Wire-Format (Ziel: Digest-Gleichheit 0322b647…), erweitert um Idempotenz-, Lease-, Budget- und Ausfallszenarien.
- E: HAC-Größenverzerrung (AR(1), ρ=0,9), Bandbreiten-Selektionsbias, Gate-Selektionsstatistik, geteilte-Komponente-Kompensation.
- H: Eigenständige Live-Recherche (7-Tage-Priorität) mit echten Abrufen.

## 5. Aggregate Ressourcenbilanz
- Compute: 1 TS-Sandbox-Instanz (Nutzerwirtschaft), Bash-Sandbox; Kind-Prozesse/Subagenten: KEINE (0).
- Laufzeit: mehrere Stunden Wanduhrzeit im Agentenprozess (genaue Abrechnung siehe 09_RESOURCE_RECEIPT.json; Teile UNKNOWN).
- Netz: HTTPS-Abrufe (GitHub-API, Web-/News-Quellen); Anzahl siehe Receipt. Token: UNKNOWN (keine internen Zähler verfügbar, nicht 0 gesetzt).

## 6. Unbekannte / nicht erfüllbare Punkte (UNKNOWN / NOT_RUN)
- Python-, Node-, Java-, Kotlin-Laufzeiten: NOT_RUN (Umgebung).
- Tatsächliche SQLite-, WAL- und Power-Loss-Semantik: NOT_RUN (D02).
- Externe Zeitattestierung des Erstbefunds: UNKNOWN (kein TSP/RFC-3161-Zugriff).
- OPPO-Gerätezugriff, physische Erfassung, APK-Installation, WWW-Live-Schreibzugriff: verboten (Auftrag) → NICHT VERSUCHT.
