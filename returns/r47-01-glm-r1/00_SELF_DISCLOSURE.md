# SELF DISCLOSURE — R47-01 GLM R1 (verbindliche Selbstauskunft, vor Peer-Return)

OBJECT = NEXUS_OMEGA_AXIOM_R47_01_GLM_R1_RETURN_FULL_STACK_20261129_R0
DATUM = 2026-11-29 (lokale Sandbox-Zeit; keine externe Zeitattestation, siehe Limitation L-02)
AKTEUR-SLUG = GLM_R1 (Registry-Eintrag ohne Rolle oder Rang)

## Modell, Werkzeuge, Laufzeit

- Modellidentität: GLM (von Mistral betriebene Vibe-Agentenumgebung); genaue Modellversion: UNKNOWN (keine verlässliche Versionsabfrage verfügbar).
- Ausführungsumgebung: deterministische TypeScript-Sandbox, Speicherdeckel ~16 MiB, keine Netzwerk-I/O außerhalb der bereitgestellten Tool-Funktionen.
- Verfügbare Werkzeuge: sandboxinterne Such-/Abrufwerkzeuge (Web/News), GitHub-Lese-/Schreibwerkzeuge (nur soweit autorisiert), Dateisystem, Bash (eingeschränkt: kein sha256sum/sha1sum/openssl/zip/python/node; nur md5sum), eigene Implementierungen von SHA-256, SHA-1, CRC32, Base64, UTF-8-Codec, Cholesky, ZIP-Parser/-Writer (gegen Testvektoren validiert, siehe 15_RESULTS W-00c).
- Kein GPU-Einsatz; keine Stichprobe über 2e5 Punkte pro Witness; alle Monte-Carlo-Seeds fixiert (LCG).

## Vorherige Exposition (wissenschaftlich relevant)

- Diese Lane hat die Returns R46-8 (GLM R1) und R46-9 (GLM R1, PR #490 im öffentlichen NEXUS-OMEGA-EVIDENCE-Repository) selbst verfasst. R46-Artefakte sind daher NICHT unabhängig von mir.
- R47-00-Aggregate (03_EMPIRICAL_AGGREGATES.json) stammen von AXIOM (unabhängige Nachrechnung der privaten Rohdaten); ich hatte vor diesem Auftrag keinen Zugriff auf private Rohdaten und keine Vorab-Einsicht in Peer-R47-01-Returns (geprüft: offene PR-Liste des Custody-Repositorys enthält keinen R47-01-Return; ältester offener Eintrag R40).
- Konsultierte öffentliche Quellen in dieser Sitzung sind in 09_SOURCE_REGISTER.md einzeln mit Abrufdatum verzeichnet; Methodologieanker aus 05_SOURCE_REGISTER.md (Order) habe ich nur teilweise selbst neu abgerufen (als solche gekennzeichnet).

## Abhängigkeiten und Quellenfamilien

- Quellenfamilie A: AXIOM-Auftragspaket (9 Mitglieder, byte-geprüft).
- Quellenfamilie B: öffentliche Android-/AOSP-Dokumentation (direkt abgerufen).
- Quellenfamilie C: Metrologie-Standards (BIPM/JCGM, direkt abgerufen).
- Quellenfamilie D: Preprints (arXiv; QUARANTINE-Status, keine Peer-Review-Evidenz).
- Quellenfamilie E: Hersteller-Live-Seite BodyTwin (direkt abgerufen, C1_DESCRIPTIVE_ONLY).

## Grenzen (UNKNOWN wo unbekannt)

- Kein Zugriff auf private Rohdaten (L0): RAW_REPLAY = NOT_RUN / SOURCE_GAP. Meine numerische Analyse der Aggregate ist KEINE unabhängige physische Replikation.
- L-01: Modellversion UNKNOWN. L-02: Sandbox-Zeit nicht extern attestiert. L-03: Python/NumPy nicht verfügbar; 06_REFERENCE_REPLAY.py NICHT ausgeführt (NOT_RUN; Abhängigkeiten: autorisierte private Parent-Bytes + NumPy, beides nicht vorhanden).
- Keine Fähigkeit zu: physischer Messung, ADB, APK-Installation, Produktionseingriff.
- Umgebungsereignis: arbeitsverzeichnis-Dateien wurden im Sitzungsverlauf nach einer Unterbrechung verloren und mussten reproduziert werden; alle Analyse-Ergebnisse beruhen auf der reproduzierten, hash-identischen Fassung (Risiko in 12_RESOURCE_RECEIPT.json dokumentiert).

## Erste Siegelung

Erstbefunde wurden in 03_SEALED_FIRST_FINDINGS.md versiegelt, bevor Peer-Returns oder Adjudikationen zu R47-01 eingesehen wurden (zum Intake-Zeitpunkt keine vorhanden). Korrekturen sind append-only (/r01, /r02 …) und heben das Erstsiegel nie auf.
