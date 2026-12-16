# NEXUS CCVM — Forschungslog (RESEARCH_LOG.md)

**Objekt:** NEXUS_OMEGA_AXIOM_VISUAL_INTELLIGENCE_AND_CCVM_R1_RETURN_MISTRAL_VIBE_R0
**Anforderung:** Order Abschnitt 3 — „Mindestens zehn dokumentierte Forschungs- und Gegenprüfungsrunden. Keine künstliche Wiederholung bereits geklärter Fragestellungen."

Jede Runde: Frage → Methode/Konnektor → Befund → Gegenprüfung → Offenpunkt.

---

## R1 — Manifest-Kanonisierung
- **Frage:** Ist H_n = SHA256(JCS(M_n)) mit RFC 8785 präzise genug für deterministische Manifest-Identität?
- **Methode:** Primärquelle RFC 8785 (Volltext, datatracker).
- **Befund:** JCS erzwingt invariantes Format über ECMAScript-Serialisierung + I-JSON-Teilmenge; geeignet als Hashbasis.
- **Gegenprüfung:** Eigene Laborimplementierung eines JCS-Teilbereichs; Reorder-Äquivalenz bestätigt (C03-Verhalten, siehe CCVM_EXAMPLE_MANIFESTS).
- **Offen:** Vollständige Konformität (Exponentenform, Unicode-Normalisierung) ungetestet.

## R2 — Build-Provenance
- **Frage:** Reicht das SLSA-v1.2-Provenance-Prädikat für Abschnitt 03 SOURCE?
- **Methode:** Primärquelle slsa.dev/spec/v1.2/build-provenance (Volltext).
- **Befund:** Provenance = Attestierung (Build-Plattform erzeugte Artefakte via buildDefinition); prädikatsfähig für CCVM-Feld `source` + C16-Prüfung.
- **Gegenprüfung:** Abgrenzung zu in-toto-Statement-Layer geprüft (Runde R2b, Snippets).
- **Offen:** SLSA-Level-Zuordnung für den realen NEXUS-Build (Baseline unbekannt, V02=PARTIAL).

## R3 — Android-Signaturkontinuität
- **Frage:** Wie bleibt die APK-Signatur über Rotation und Migration stabil (E7)?
- **Methode:** AOSP-Doku APK Signature Scheme v3 (Volltext).
- **Befund:** v3 unterstützt Key-Rotation mit Proof-of-Rotation-Lineage; rotation-min-sdk-version ist kritischer Parameter für Legacy-Geräte.
- **Gegenprüfung:** apksigner-Dokumentation (Snippet) bestätigt den Parameter.
- **Offen:** Reale Signaturhistorie der VC22–VC25-APKs unbekannt (Originale fehlen).

## R4 — Update-Sicherheit
- **Frage:** Welche TUF-Anforderungen sind ohne vollständigen TUF-Stack übernehmbar (Order Abschnitt IX)?
- **Methode:** TUF-Spec v1.0.37 (Volltext).
- **Befund:** Rollentrennung (root/release/evidence/timestamp-Äquivalente), Threshold, Freeze-/Rollback-Abwehr sind übernehmbar; TUF 1.0.37 ist Stand der Recherche.
- **Gegenprüfung:** Zuordnung der TUF-Angriffsklassen zu C13/C14/C12 in UPDATE_THREAT_MODEL.md.
- **Offen:** Keine TUF-Implementierung; CCVM-8-Phase separat freizugeben.

## R4b — Wissenschaftliche Provenienzmodellierung
- **Frage:** Bildet PROV-O die Forschungskette (E6) adäquat ab?
- **Methode:** W3C PROV-O (Snippet) + RO-Crate-Provenanz (Snippet).
- **Befund:** Entity/Activity/Agent deckt Manifest/Prüfprozess/Gutachter ab; RO-Crate eignet sich als Return-Verpackungsnorm.
- **Gegenprüfung:** Zuordnung: Manifest=Entity, Adjudikation=Activity, AXIOM/Experte=Agent.
- **Offen:** Keine PROV-O-Serialisierung in dieser Runde erzeugt (Kandidat für CCVM-4).

## R5 — Historische Source Gaps
- **Frage:** Wie werden VC22/VC24-Lücken reparaturfähig, ohne sie zu erfinden?
- **Methode:** Software Heritage Datenmodell (Snippet) + Backfill-Politikentwurf.
- **Befund:** Dedupliziertes Merkle-Archiv für öffentliche Quellen; Git-Blob-Hashes für private; Lücken bleiben dokumentierte Lücken.
- **Gegenprüfung:** Zwei-Quellen-Regel gegen C15/C20 geprüft.
- **Offen:** Vorheriger Return (2.091.910 B) weiterhin nicht im Original vorgelegen (AXIOM-Offenpunkt übernommen).

## R6 — Lineage-Struktur
- **Frage:** Kette oder DAG?
- **Methode:** IPFS Merkle-DAG (Snippet) + Historienanalyse der Order (VC25-Rebuild, Visual Branch).
- **Befund:** Lineare Kette scheitert an der belegten Verzweigungshistorie → DAG (CAUSAL_LINEAGE_MODEL.md).
- **Gegenprüfung:** Zyklusverbot (C08) im Kettenprüfalgorithmus verankert.
- **Offen:** Tatsächliche Parent-Beziehungen der Originale unbelegt bis SOURCE_RECONCILIATION.

## R7 — Design-to-Code (E1)
- **Frage:** Gibt es eine belastbare Bewertungsmethodik für multimodale UI-Generierung?
- **Methode:** Design2Code (arXiv:2403.03163, Snippet + Projektseite).
- **Befund:** Visuelle Ähnlichkeit + Elementübereinstimmung + Position als automatisierte Evaluation über 484 reale Webseiten etabliert.
- **Gegenprüfung:** Übertragbarkeit auf NEXUS-Fidelity-Vektor geprüft: ergänzt, ersetzt aber nicht die epistemische Dimension.
- **Offen:** Kein Modell-Benchmark gegen NEXUS-Ansichten ausgeführt.

## R8 — Epistemische Ergonomie (E3)
- **Frage:** Belegt die Literatur den Wert sichtbarer Unsicherheit in wissenschaftlichen UIs?
- **Methode:** Frontiers in Computer Science 2025 (Snippet).
- **Befund:** Unsicherheitsvisualisierung beeinflusst Vertrauen, Konfidenz und Entscheidungen empirisch messbar → fester Unsicherheitsbereich je wissenschaftlicher Ansicht.
- **Gegenprüfung:** Verknüpfung mit epistemic Fidelity (V-F2-Negativkontrolle).
- **Offen:** WCAG-Vollprüfung am realen Designsystem ungeschafft (Originale fehlen).

## R9 — Ordnungsprüfung der AXIOM-Literaturliste
- **Frage:** Existieren die acht in der Order zitierten Arbeiten tatsächlich und mit korrekter Zuordnung?
- **Methode:** Unabhängige Suchverifikation je Titel.
- **Befund:** 4/8 verifiziert (Kettle arXiv:2605.08363; GuixChain DOI 10.1145/3834755; AiiDA 1.0 Sci-Data; ZK-Compilation arXiv:2602.11887). 1/8 nicht auffindbar in dieser Runde; 3/8 nicht einzeln nachgeprüft.
- **Gegenprüfung:** Ergebnisse in SOURCE_LEDGER.json, Feld `order_cited_works_independently_verified`.
- **Offen:** Volltextadjudikation aller Arbeiten steht aus (wurde von AXIOM ebenfalls offen gelassen).

## R10 — Fidelity-Vektor-Gefahr der Durchschnittsbildung
- **Frage:** Wie verhindert die Metrik das Verdecken materieller Fehler durch gute Gesamtwerte?
- **Methode:** Interne Gegenprüfung (kein Konnektor): Vektor-Semantik der Order Abschnitt VII.
- **Befund:** Verbot der Skalaraggregation; Einzeldimension-Fail verhindert bestanden. Operationalisierung in VISUAL_VERSION_INTELLIGENCE.md Abschnitt 1.
- **Gegenprüfung:** V-F6-Negativkontrolle.
- **Offen:** Schwellenwerte je Dimension sind Vorschläge, nicht validiert.

## R11 — Vergleichsmodelle A–F
- **Frage:** Welches der sechs Pflichtmodelle (Order Abschnitt 6) trägt CCVM am besten?
- **Methode:** Bewertung über R1–R6-Ergebnisse, 8 Kriterien je Modell.
- **Befund:** Hybrid F (DAG + in-toto/SLSA + reduziertes TUF + PROV-O/RO-Crate) empfohlen; A als Negativmodell dokumentiert.
- **Gegenprüfung:** Zuordnung aller 24 Negativkontrollen zu mindestens einer Schicht von F.
- **Offen:** Bewertung rein deskriptiv (C1); keine Implementierung.

## R12 — Konsistenzprüfung des eigenen Return
- **Frage:** Widerspricht ein Pflichtresultat einem anderen oder der Order?
- **Methode:** Interne Kreuzprüfung aller 13 Resultate + Grenzen (Abschnitt 10).
- **Befund:** Konsistent; alle nicht ausführbaren Teile als NOT_EXECUTED/NOT_VERIFIED ausgewiesen; Claim Ceiling überall C1; R53 bleibt NOT_AUTHORIZED.
- **Gegenprüfung:** MACHINE_VERDICT.json als maschinenlesbarer Spiegel.
- **Offen:** Externe Kreuzvalidierung durch andere Experten steht aus (Order Abschnitt 9: getrennte Erstgutachten vor Kreuzvalidierung).
