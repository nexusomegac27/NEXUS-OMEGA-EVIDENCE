# NEXUS CCVM — Vergleichsanalyse der sechs Verpflichtungsmodelle (COMPARATIVE_ANALYSIS.md)

**Objekt:** NEXUS_OMEGA_AXIOM_VISUAL_INTELLIGENCE_AND_CCVM_R1_RETURN_MISTRAL_VIBE_R0
**Order:** Abschnitt 6 — „Verpflichtende Vergleichsmodelle"
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY — deskriptive Bewertung, keine Implementierungsbehauptung.

Bewertungskriterien je Modell: Sicherheit, Reproduzierbarkeit, wissenschaftliche
Eignung, Offline-Fähigkeit, Aufwand, Recovery, Erweiterbarkeit, notwendige
Abhängigkeiten. Skala: ●●● (stark) / ●●○ (mittel) / ●○○ (schwach).

---

## A — Lineare Hashkette

| Kriterium | Bewertung | Begründung |
|---|---|---|
| Sicherheit | ●●○ | Fälschung wird durch Kettensplitting sichtbar, aber Rollen-/Schwellenschutz fehlt |
| Reproduzierbarkeit | ●●● | Trivial nachprüfbar: SHA256(n) = H(n-1 ∥ payload) |
| Wissenschaftliche Eignung | ●○○ | Forks/Merges (VC25-Rebuild, Visual Branch) sind strukturell nicht abbildbar |
| Offline-Fähigkeit | ●●● | Nur lokale Hashes |
| Aufwand | ●●● | Minimal |
| Recovery | ●○○ | Ein abgebrochener Link bricht die Gesamtkette |
| Erweiterbarkeit | ●○○ | Lineares Anfügen nur |
| Abhängigkeiten | Keine | — |

**Falsifikationsbefund:** A scheitert bereits an der belegten NEXUS-Historie
(Verzweigungen bei VC25). Nur als Lehr-/Referenzmodell verwendbar.

## B — Content-addressed Merkle-DAG

| Kriterium | Bewertung | Begründung |
|---|---|---|
| Sicherheit | ●●● | Content-Adressierung: jede Mutation ändert alle Nachfolger-Hashes (IPFS/Git/SWH-Merkle-Struktur, Runde R5/R6) |
| Reproduzierbarkeit | ●●● | Identität = Inhalt |
| Wissenschaftliche Eignung | ●●● | Forks, Merges, mehrfache Vorgänger nativ abbildbar |
| Offline-Fähigkeit | ●●● | Vollständig lokal |
| Aufwand | ●●○ | DAG-Registry und Zyklusprüfung nötig |
| Recovery | ●●● | Teilgraphen unabhängig verifizierbar |
| Erweiterbarkeit | ●●● | Neue Produktlinien ohne Umbau |
| Abhängigkeiten | Keine zwingenden | Eigene Registry reicht |

**Falsifikationsbefund:** B deckt C01–C08, C10, C22 strukturell ab; Signatur-/Zeitschichten fehlen und müssen aus E/F hinzukommen.

## C — SLSA/in-toto mit unabhängigem Evidenzregister

| Kriterium | Bewertung | Begründung |
|---|---|---|
| Sicherheit | ●●● | Attestierungen binden Build-Prozess, Eingaben, Plattform (SLSA v1.2 Provenance, Runde R2) |
| Reproduzierbarkeit | ●●○ | Beweist Herkunft, nicht byte-identische Reproduktion |
| Wissenschaftliche Eignung | ●●● | Attestierungsschichten = wissenschaftliche Prüfreceipts |
| Offline-Fähigkeit | ●●○ | Verifikation lokal, Registrierung typischerweise online |
| Aufwand | ●○○ | Höchster der sechs Modelle |
| Recovery | ●●○ | Über neue Attestierungen |
| Erweiterbarkeit | ●●● | Standardisierte Prädikate |
| Abhängigkeiten | in-toto-Envelope, Sigstore-Infrastruktur optional | — |

**Falsifikationsbefund:** C liefert die Evidenz-Schicht (C16, C23), ersetzt aber
weder Lineage (B) noch Update-Policy (D).

## D — TUF-gestützte Update-Distribution

| Kriterium | Bewertung | Begründung |
|---|---|---|
| Sicherheit | ●●● | Rollentrennung, Thresholds, Freeze-/Rollback-Schutz (Runde R4) |
| Reproduzierbarkeit | ●○○ | Fokus auf Distribution, nicht auf Build |
| Wissenschaftliche Eignung | ●○○ | Kein Forschungsprovenienzkonzept |
| Offline-Fähigkeit | ●●○ | Client offline verifizierbar, Metadaten-Frische nötig |
| Aufwand | ●○○ | Volle Rollen-Infrastruktur |
| Recovery | ●●● | Key-Rotation und Recovery sind Kernbestandteil |
| Erweiterbarkeit | ●●○ | Produktfokus, teilweise repo-zentrisch |
| Abhängigkeiten | TUF-Stack | — |

**Falsifikationsbefund:** D ist die einzige Schicht mit belastbarem
Downgrade-/Freeze-Schutz (C13/C14); als Gesamtsystem zu schwer für NEXUS-CCVM-0.

## E — Wissenschaftliche Provenienzprojektion (PROV-O + RO-Crate)

| Kriterium | Bewertung | Begründung |
|---|---|---|
| Sicherheit | ●○○ | Modellierung, keine kryptographische Bindung an sich |
| Reproduzierbarkeit | ●●○ | Exzellente Dokumentation, Verifikation extern (z. B. SWH) |
| Wissenschaftliche Eignung | ●●● | Entity/Activity/Agent deckt Forschungsableitungen exakt ab (Runde R4b); RO-Crate bündelt reproduzierbare Abläufe |
| Offline-Fähigkeit | ●●○ | CRATE lokal, Verifikation oft extern |
| Aufwand | ●●○ | Mittel (Serialisierung, keine Infrastruktur) |
| Recovery | ●○○ | Keine eigene Integritätsreparatur |
| Erweiterbarkeit | ●●● | Ontologieoffen, produktübergreifend |
| Abhängigkeiten | JSON-LD-Kontexte | — |

**Falsifikationsbefund:** E ist die Übersetzungsschicht zu wissenschaftlicher
Dokumentation (E6-Mandat), keine Verteidigungsschicht.

## F — Minimaler hybrider NEXUS-Ansatz (Empfehlung)

Komposition: **B** (Merkle-DAG-Lineage, `CAUSAL_LINEAGE_MODEL.md`) + **C**
(in-toto/SLSA-Prädikate für Build- und Prüfevidenz) + **D-reduziert**
(vier CCVM-Schlüsselrollen mit Threshold, Monotonie-Policy, RFC 3161) +
**E** (PROV-O-Projektion der Forschungskette, RO-Crate-Verpackung des Returns).

| Kriterium | Bewertung | Begründung |
|---|---|---|
| Sicherheit | ●●● | Alle Angriffsflächen der 24 Negativkontrollen mindestens einer Schicht zugeordnet |
| Reproduzierbarkeit | ●●● | Content-Adressierung + JCS |
| Wissenschaftliche Eignung | ●●● | Evidenzidentität und Forschungslinie sind erstklassige Graphknoten |
| Offline-Fähigkeit | ●●● | Kernverifikation vollständig lokal |
| Aufwand | ●●○ | In CCVM-1 (statischer Validator) beginnend machbar |
| Recovery | ●●○ | Threshold-Rotation definiert; Instrumentierung später |
| Erweiterbarkeit | ●●● | Auf WWW, ORBIS, Nodes erweiterbar (Order Abschnitt II-Vision) |
| Abhängigkeiten | Keine harten; SHA-256, RFC 8785-Teilmenge, RFC 3161 optional | — |

**Kein Blockchain-Zwang:** F benötigt kein verteiltes Konsenssystem; Integrität
entsteht aus Hashbindung, nicht aus Konsens. Die adversariale Prüfung (C01–C24)
bestimmt, ob F diese Bewertungen in späteren Runden empirisch hält.

## Fazit

F wird als Zielarchitektur empfohlen, A als Negativmodell dokumentiert. Diese
Bewertung ist **deskriptiv (C1)**: sie vergleicht Architekturen anhand
verifizierter Primärquellen, ohne dass eines der Modelle in NEXUS implementiert
oder gegen reale Originale geprüft wurde.
