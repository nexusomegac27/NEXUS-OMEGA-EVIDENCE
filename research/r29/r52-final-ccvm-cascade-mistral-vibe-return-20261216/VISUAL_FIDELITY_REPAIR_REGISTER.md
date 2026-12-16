# VISUAL_FIDELITY_REPAIR_REGISTER.md

**Objekt:** NEXUS_OMEGA_AXIOM_R52_FINAL_CCVM_CASCADE_RETURN_MISTRAL_VIBE_R0
**Auftrag:** Abschnitt 5 — Visual Fidelity (Linie B), bestehenden isolierten Visual-Branch erhalten
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY

**Grenze der Zugriffe:** Wie in R29 liegen die visuellen Originale (Visual Foundation,
Cursor-Return) dieser Instanz nicht bytegenau vor. Das Register übernimmt die
AXIOM-Adjudikation als Arbeitsdiagnose und richtet die Reparatur; pixelgenaue
Messungen bleiben NOT_EXECUTED bis zum Originalzugriff.

---

## 1. Reparaturregister (AXIOM-Prioritäten, Abschnitt XII, übernommen und präzisiert)

| # | Priorität | Aufgabe | Abgrenzung | Status |
|---|---|---|---|---|
| V-01 | P0 | Wiederherstellung der wissenschaftlichen CORE-Informationshierarchie (Abschlussmatrix, kritischer Pfad, Arbeitsflächen statt Modulverzeichnis) | rein visuell, inert | OFFEN |
| V-02 | P0 | Gruppierte und kompakte mobile Navigation (thematische Gruppen statt 17 Flacheinträge; Arbeitsinhalt im ersten Screen) | rein visuell | OFFEN |
| V-03 | P0 | Vollständig gestaltete, inerte TwinLab-Ansicht (Geräte-/Messansichten, alles DESIGN_ONLY) | inert, keine Sensorik | OFFEN |
| V-04 | P0 | Illustrative ORBIS-Arbeitsfläche mit Quellenregister (illustrativer Globus, Ebenenregister) | inert, keine Kartenverbindung | OFFEN |
| V-05 | P1 | Kalibrierungs- und Pose-Atlas-Ansicht | inert, keine Messdaten | OFFEN |
| V-06 | P1 | VERSION INTELLIGENCE als CORE-Unteransicht (keine neue Navigationsebene; 17 Hauptansichten bleiben erhalten) | zeigt nur CCVM-Evidenz | OFFEN |
| V-07 | P1 | Synchronisations- und Evidenzstatus (S1–S4-Klassen getrennt dargestellt) | DESIGN_ONLY | OFFEN |
| V-08 | P1 | Kontrast-, Fokus- und responsive Prüfungen (WCAG-Kontrast ≥ 4.5:1, Touch-Ziele, Focus-States) | messbar an der Hülle | OFFEN |

## 2. VERSION INTELLIGENCE — getrennte Informationszonen (Abschnitt 5 des Auftrags)

Die AXIOM-Illustrativstruktur wird als Zielbild übernommen und in vier streng
getrennte Zonen zerlegt:

1. **Kausalhistorie** — DAG-Darstellung mit Gap-Ereignissen als sichtbare,
   eigene Knoten (`?` bleibt `?`, bis ein rehash-geprüftes Original die Lücke auflöst);
   die dargestellte VC22→VC24→VC25-Abstammung bleibt vor kanonischer Verwendung belegungspflichtig.
2. **Evidenzstatus** — JVM-Tests, Lint, Physical Validation, Kalibrierübernahme;
   synthetische Prüfungen werden optisch von physischer Validierung getrennt (C18).
3. **Artefaktidentität** — APK-Identität, Manifest-Status (`NOT SEALED`), Parent-Binding.
4. **Synchronisationszustand** — Artifact Custody, Device Time Sync (`NOT ESTABLISHED`),
   Review-Referenz.

**Verbot des fingierten Live-Zustands:** Jede Zone zeigt ausschließlich Daten aus
CCVM-/Evidenzobjekten; fehlende Belege erscheinen als `NOT SEALED` / `NOT RUN` /
`NOT ESTABLISHED` — niemals als optimistische Standardwerte (C24, S34).

## 3. Designhypothesen (nicht verallgemeinerbar)

- Die 25-%-Viewport-Regel für die mobile Navigation wird gemäß AXIOM als
  **zu prüfende Designhypothese** geführt, nicht als wissenschaftlicher Universalwert.
  Prüfdesign: messbare Navigationsfläche über die drei mobilen Referenzbreiten,
  Ziel: Arbeitsinhalt im ersten Screen; Akzeptanzschwelle vor Messung festlegen.
- Kontrastprüfung (V-08) ist automatisierbar an der statischen Hülle und
  ausdrücklich kein Ersatz für eine vollständige WCAG-Konformitätsprüfung.

## 4. Reparaturstrategie ohne Originalblockade

Wie in R29: die isolierte Designhülle wird als eigenständiges Branch-Objekt
weitergeführt; jede Änderung referenziert BASE-/IMPLEMENTATION-Commit als
Herkunft; Reihenfolge V-01 → V-02 → V-03/V-04 → V-05…V-08; jeder Lieferschritt
hash-manifestiert (ZIP + SHA256SUMS ohne Selbsthash).

## 5. Status

Alle V-01…V-08: OFFEN (nicht implementiert in dieser Forschungsrunde).
Diese Return liefert Register, Zielstruktur und Prüfdesigns — keine Pixel.
