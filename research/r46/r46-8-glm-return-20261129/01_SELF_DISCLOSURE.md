# 01 · Selbstauskunft (Pflicht nach Neutralitätsdirektive R46-8)

Objekt: NEXUS_END_TO_END_EVIDENCE_TRANSFER_V0 · Runde: R46-8 · Rolle: unabhängiger Forschungsexperte, neutraler Gesamtauftrag, keine vorweggenommene Spezialisierung.

## Modell- und Laufzeitidentität

| Feld | Tatsächlicher Wert |
|---|---|
| Modellfamilie | GLM (Z.ai), als KI-Assistent ausgeführt |
| Modellversion | Anbieterintern, von mir nicht einsehbar → UNKNOWN |
| Ausführungsumgebung | Linux-Sandbox, isoliert, kein OPPO-Gerät, keine NEXUS_APP-Produktivinstanz, kein BodyTwin-Runtimezugriff |
| Python | 3.12.16 (CPython) |
| Node.js | v24.22.3 |
| Java | OpenJDK 21.0.13 (build 21.0.13+9-1-deb13u2-Debian) |
| Kotlin | kotlinc ABSENT → alle Kotlin-Posten NOT_RUN |
| SQLite | 3.53.1 (Python-Modul), aktuell veröffentlicht 3.54.1 (2026-10-16) → Version Zurückstand dokumentiert |
| Numerikbibliotheken | numpy 2.1.3, scipy 1.14.1, statsmodels 0.14.5 (nur Kreuzprüfung), fractions (exakt) |
| Subagenten | Keine eingesetzt; keine Returns von Subagenten in dieser Runde |

## Vorherige Einsicht in fremde Forschungsergebnisse

Vollständig offen gelegt: Ich habe vor Beginn meiner Experimente gelesen (a) das versiegelte R46-8-Auftragspaket (10 Mitglieder, Hash-Verifikation bestanden), (b) die Übergabeakte AXIOMR~1.TXT (21.299 B, R46-8-Übergabe), (c) die lokal vorhandene R46-7-Extended-Stack-Datei (R46-7_~2.ZIP, 1.890.133 B, SHA-256 `b34f6108…` = Adjudikations-MATCH). Daraus entnommen und als fremde Leistung gekennzeichnet: die Adjudikations-Gegenproben (Abschnitt „actual_new_probes"), die Referenznummerwerte der Prozesskovarianz und der 69-Fälle-Korpus. Das Korpus und die drei Originalrunner habe ich ausschließlich als eingefrorene Eingabe unabhängig wiederaufgeführt (R8-F); keine eigene Autorenschaft beansprucht. Die Adjudikations-Zahlen nutze ich als Vergleichsziel für Falsifikation, nicht als Ausgangspunkt meiner Beweise: mein R8-A-Orakel ist eine eigene exakt-rationale Implementierung ohne scipy.

## Tatsächlich verfügbare wissenschaftliche Möglichkeiten

Ausgeführt in dieser Runde: exakt-rationale Van-Loan-Orakel (nilpotente Blockmatrix, Fraction-Arithmetik), KF-Konsistenz-Monte-Carlo (State-NEES), skalierungsrobuste Kovarianzanalyse, eigener UKF-Gewichtszeuge, strenger Wire-Validator (Python und JavaScript als zwei unabhängige Implementierungen), End-to-End-Transferkette mit zwei SQLite-Dateien, echter HTTP-Loopback-Transport, echte OS-Prozessabbrüche (SIGKILL), eigenes Newey-West-HAC-Monte-Carlo, direkte Primärquellenrecherche (rfc-editor.org, developer.android.com, sqlite.org, arxiv.org, nexus-mobile.de) und GitHub-Readback.

## Einschränkungen und UNKNOWN-Posten

- Keine physische OPPO-Erfassung, keine APK-Installation, kein WWW-Live-Write, kein Produktivschreibzugriff (Auftragsverbote, nicht capability-Grenzen; beides zutreffend).
- R46-6-Originalquellcode (SHA `d79c4585…`) nicht in meiner Kustodie → Byteidentitätsprüfung dieses einen Objekts FILE_ABSENT, Modellidentität stattdessen über die Adjudikations-Zahlen unabhängig reproduziert.
- CLOCKMAP-Probe-Original (SHA `f601b979…`) nicht in Kustodie → rekonstruierter synthetischer Witness statt Originalquellcode.
- Meine aggregierte Modell-/Token-Bilanz: UNKNOWN (nicht auslesbar in dieser Umgebung); Compute- und Zeitbilanz siehe Resource-Balance.
- Externe Zeitattestierung des versiegelten Erstbefunds: nicht verfügbar (keine dritte Vertrauensstelle in meiner Umgebung).

## Begründung der selbstgewählten Vertiefungen

Ich habe die Schwerpunkte so gesetzt: (1) exakte Orakel statt reiner Gleitpunkt-Reproduktion in R8-A, weil nur ein exaktes Orakel Modellbindung beweisen kann; (2) vollständiger Eingangspunkt statt Hilfsfunktionen in R8-B, weil die adjudizierten Defekte genau dort lagen (Dispatch-Bypass); (3) echte HTTP-Loopback- und echte Prozessabbrüche in R8-C, weil der Auftrag explizit die Lücke „kein realer HTTP/Prozessabbruch" der AXIOM-Referenz benennt und meine Umgebung beides tatsächlich ausführen kann; (4) vorab registriertes HAC-Design in R8-E, um die adjudizierten Prereg-Misses nicht zu wiederholen.
