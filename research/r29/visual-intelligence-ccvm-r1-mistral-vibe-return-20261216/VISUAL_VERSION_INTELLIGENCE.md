# NEXUS Visual Intelligence + Version Intelligence (VISUAL_VERSION_INTELLIGENCE.md)

**Objekt:** NEXUS_OMEGA_AXIOM_VISUAL_INTELLIGENCE_AND_CCVM_R1_RETURN_MISTRAL_VIBE_R0
**Mandate:** E1–E4 (Visual Intelligence) und Order Abschnitt 4/7 (VERSION INTELLIGENCE als Unteransicht)
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY

**Wichtige Grenze der Zugriffe:** Die Originalarchive (Visual Foundation 949.922 B,
Implementation Order 6.387 B, Cursor Return 521.944 B) lagen dieser Runde **nicht im
Original vor** — nur die AXIOM-Adjudikation mit deren Hashes und visuellen Befunden.
Alle Aussagen zu konkreten Ansichten stützen sich daher auf die dokumentierten AXIOM-Befunde;
eigene pixelgenaue Vergleiche sind **NOT_EXECUTED — ORIGINAL_ARCHIVES_NOT_AVAILABLE**.

---

## 1. Diagnose-Übernahme und Fidelity-Vektor

Die AXIOM-Adjudikation berichtet: 3/17 Ansichten IMPLEMENTED, 14/17 DESIGN_ONLY,
flache 17-Einträge-Navigation, ORBIS/TwinLab als TEXT-Platzhalter, Mobile-Navigation
verdrängt Arbeitsinhalte, Kontrastprobleme im Designsystem. Wir übernehmen diese
Befunde als Arbeitsdiagnose und operationalisieren sie mit dem vorgeschlagenen
Fidelity-Vektor (Order Abschnitt VII):

| Dimension | Operationalisierung (Messbarkeit ohne Runtime) | Gegenprüfung |
|---|---|---|
| Visual Fidelity | Layout-/Farb-/Typo-Übereinstimmung mit Foundation-Referenzrenderings; pixel-/komponentenbezogener Diff | Visuelle Regression gegen eingefrorene Referenzscreenshots |
| Semantic Fidelity | Erhalt der Informationsstruktur: Anzahl/Art der Informationsblöcke je Ansicht gegen Foundation-Inventar | Strukturinventar-Vergleich (checklistenbasiert, maschinell zählbar) |
| Epistemic Fidelity | Jeder Messwert-/Evidenzbereich trägt Quelle, Unsicherheit, Status (DESIGN_ONLY/ACTIVE); kein fingierter Live-Zustand | Negativkontrolle: Ansicht mit erfundenem Messwert muss FAIL liefern |
| Ergonomic Fidelity | WCAG-Kontrast (≥ 4.5:1 Text), Touch-Zielgrößen, Navigationsfläche ≤ 1/3 des ersten Screens | Automatisierter Kontrast- und Touch-Target-Scan der statischen Hülle |
| Functional Fidelity | Bestehende Funktionen im autorisierten Scope bleiben intakt (Regression gegen Baseline) | Funktionsinventar vor/nach Patch |

**Verbot des Durchschnitts:** Der 5-dimensionale Vektor V = (visual, semantic,
epistemic, ergonomic, functional) darf nicht zu einem Einzelwert aggregiert werden;
eine materielle Verletzung einer Dimension verhindert bestanden unabhängig von den
übrigen (Order Abschnitt VII).

## 2. Komponentenbezogenes Reparaturregister (aus AXIOM-Befunden abgeleitet)

| # | Komponente | Befund laut Adjudikation | Reparaturauftrag | Priorität |
|---|---|---|---|---|
| R-01 | Navigation | Flach, 17 Einträge | Thematisch gruppierte Arbeitsbereiche (max. 5–7 Gruppen) | P0 |
| R-02 | NEXUS CORE | Modulverzeichnis statt Cockpit | Abschlussmatrix + kritischer Pfad + Arbeitsflächen wiederherstellen | P0 |
| R-03 | ORBIS | Textplatzhalter | Illustrativer Globus + Ebenenregister + Quellenstatus, inerte Darstellung | P1 |
| R-04 | TwinLab | Textplatzhalter | Differenzierte Geräte-/Messansichten, vollständig inert | P1 |
| R-05 | ICEBERG | Einzelne Textkarte | Eigenständige öffentliche Homepage-Vorschau | P1 |
| R-06 | Kalibrierung | Kein Rendering | Pose-Atlas + Diagnostikdarstellung | P2 |
| R-07 | Designsystem | 8 Farbfelder, Kontrastlücken | Token-Vertrag + WCAG-Kontrastprüfung aller Kombinationen | P0 |
| R-08 | Mobile Navigation | Menü verdrängt Inhalte | Kompakte Navigation, Arbeitsinhalt im ersten Screen | P0 |
| R-09 | 14 DESIGN_ONLY-Ansichten | Platzhalter | Vollständig gestaltete inerte Ansichten, deutlich gekennzeichnet | P1 |

Jede inerte, vollständig gestaltete Ansicht trägt ein sichtbares
`DESIGN_ONLY`-Kennzeichen und unterscheidet sich dadurch explizit von aktivierter
Runtime (Order Abschnitt 4).

## 3. Visuelle Zieldefinition für alle 17 Ansichten

Definitionsmuster je Ansicht (implementierbar ohne Runtime, ohne Sensorzugriff,
ohne externe Daten — der zentrale Einwand der Adjudikation):

```
ANSICHT <n>:
  ZWECK           — wissenschaftliche Frage, die die Ansicht beantwortet
  INFORMATIONSBLÖCKE — Inventar der Blöcke mit Quelle im Foundation-Original
  DATENMODUS      — INERT_STatisch | DESIGN_ONLY_Platzhalter (niemals LIVE simuliert)
  EPISTEMIK       — sichtbarer Unsicherheits-/Statusbereich
  DESKTOP-MOBIL   — Layoutziel beider Referenzbreiten
  AKZEPTANZ       — Fidelity-Vektor-Schwellen je Dimension
```

Die 17 Ansichten sind in vier Gruppen zu führen: (1) Cockpit/Übersicht,
(2) wissenschaftliche Arbeitsflächen (ORBIS, TwinLab, Kalibrierung),
(3) Evidenz/Dokumentation, (4) System/Governance. Die Differenzierung
`GESTALTET_INERT` vs. `AKTIV` ist je Ansicht zu deklarieren.

## 4. VERSION INTELLIGENCE (Unteransicht, CCVM-Sichtbarkeit)

Neue Unteransicht gemäß Order Abschnitt VII, in die bestehende Architektur
eingehängt (keine neue Navigationsebene). Inhaltlich entspricht sie der
Zehn-Zeilen-Tabelle der Order: Aktuelle Version, Entwicklungshistorie
(kausale Vorgänger aus CCVM-DAG), Was ist neu?, Wissenschaftliches Fundament,
Validierung, Kalibrierung, Bekannte Einschränkungen, Update-Provenienz,
Recovery, Update-Manifest.

Designentscheidung: Die Ansicht zeigt ausschließlich Daten aus CCVM-Objekten
der lokalen Evidenzhistorie. **Fehlt ein Receipt (z. B. Device-Installation),
wird „NICHT INSTALLIERT/UNBELEGT" angezeigt** — niemals ein optimistischer
Zustand (Negativkontrolle C24).

## 5. Design-to-Code-Methodik (E1) und Human-AI Interaction (E3)

**E1 — Methodik (reproduzierbar):**
1. Foundation-Referenzrenderings als eingefrorene Zielbilder (Hash-gebunden).
2. Komponentenzerlegung vor Generierung (Tokens → Atome → Blöcke → Ansichten).
3. Multimodale Generierung nur auf geprüften Forschungskapseln, nie auf privaten
   Originalen (Order Abschnitt 3).
4. Bewertung nach Design2Code-Prinzipien (visuelle Ähnlichkeit + Elementübereinstimmung
   + Position; wissenschaftliche Referenz: arXiv:2403.03163, verifiziert Runde R7).
5. Menschliche Abnahme nur gegen den Fidelity-Vektor, nie gegen Modell-Selbstauskunft.

**E3 — Epistemische Ergonomie:**
- Unsicherheitsvisualisierung beeinflusst nachweislich Vertrauen und
  Entscheidungen (Frontiers in Computer Science, 2025, verifiziert Runde R8):
  jede wissenschaftliche Ansicht braucht einen festen Unsicherheitsbereich.
- Informationshierarchie: Forschungscockpit vor Modulverzeichnis (R-02).
- Mobile Ergonomie: Navigation ≤ 1/3 des ersten Screens (R-08); Touch-Ziele
  gemäß WCAG 2.2-Empfehlungen.

## 6. Falsifikation (E4) — visual-spezifische Negativkontrollen

| Prüfung | Erwartung |
|---|---|
| V-F1: Kontrastprüfung aller Token-Kombinationen (Hell-auf-Hell-Fund) | Alle Kombinationen ≥ 4.5:1 oder dokumentierte Ausnahme |
| V-F2: Ansicht zeigt Messwert ohne Quelle/Unsicherheit | FAIL in epistemic Fidelity |
| V-F3: DESIGN_ONLY-Ansicht ohne Kennzeichen | FAIL |
| V-F4: Visuelle Regression gegen eingefrorene Referenz | Keine unkommentierte Abweichung |
| V-F5: Mobile-Layout: Navigationsfläche | ≤ 1/3 erster Screen |
| V-F6: Fidelity-Durchschnittsbildung trotz Einzeldimension-Fail | Verboten; Vektor bleibt Vektor |

## 7. Status

Alle V-F-Prüfungen und pixelgenauen Vergleiche: **NOT_EXECUTED** (Originale fehlen).
Diese Datei ist die ausführbare Anleitung für die erste messbare Visual-Runde,
sobald die Originale dem Gutachter bytegenau vorliegen.
