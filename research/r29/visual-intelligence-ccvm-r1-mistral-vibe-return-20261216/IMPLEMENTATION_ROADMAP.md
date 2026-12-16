# NEXUS CCVM — Implementierungs-Roadmap (IMPLEMENTATION_ROADMAP.md)

**Objekt:** NEXUS_OMEGA_AXIOM_VISUAL_INTELLIGENCE_AND_CCVM_R1_RETURN_MISTRAL_VIBE_R0
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY

---

## 1. Phasenplan (Order Abschnitt XIV, präzisiert)

| Phase | Aufgabe | Runtime-Eingriff | Abhängigkeit | Exit-Kriterium (falsifizierbar) |
|---|---|---|---|---|
| CCVM-0 | Wissenschaftliche Qualifikation (diese Runde) | Nein | — | Alle 13 Pflichtresultate vorliegen, Return versiegelt |
| CCVM-1 | JSON-Schema + statischer Validator | Nein | CCVM-0 | Validator besteht C03/C04/C05 und Schema-Konformität an Beispielmanifesten |
| CCVM-2 | Historische Originale erfassen (B1–B3 der Backfill-Politik) | Nein | Bytezugriff auf Originale | Zwei-Quellen-Nachweis je historischem Artefakt oder dokumentierte Lücke |
| CCVM-3 | VC25-Manifest als Laborkandidat | Nein | CCVM-2 | Manifest-ID aus echtem APK-Rehash, Klasse LAB_CANDIDATE |
| CCVM-4 | Signierte unabhängige Attestierungen | **Separat freigeben** | CCVM-3 + Schlüsselpolitik | Mindestens eine Produzenten- und eine Prüfer-Attestierung mit getrennten Schlüsseln |
| CCVM-5 | Build-Pipeline-Integration | **Separat freigeben** | CCVM-4 | Jeder neue Build erzeugt Provenance + Manifest automatisch |
| CCVM-6 | Inerte Versionsansicht (Visual Scope) | Visuell, inert | CCVM-3 | VERSION-INTELLIGENCE-Ansicht zeigt ausschließlich CCVM-Evidenz; C24-Verhalten nachgewiesen |
| CCVM-7 | Wissenschaftliche Endabnahme | **Separat freigeben** | CCVM-6 | Adversariale Stichprobe aus C01–C24 bestanden |
| CCVM-8 | Update-Distribution + App-Integration | **Separat freigeben** | CCVM-7 | Monotonie-/Freeze-/Rollback-Policy im Update-Pfad aktiv |
| CCVM-9 | Erweiterung auf WWW/ORBIS/Nodes | Spätere Phase | CCVM-8 | Produktübergreifende Registry, keine Vermischung der Produktlinien |

**R52_FINAL bleibt unverändert** und wird nicht rückwirkend um neue Gates erweitert.
CCVM ist paralleler Forschungskandidat bis zu wissenschaftlich und operativ
gerechtfertigter Integration.

## 2. Minimaler Implementierungspfad für Cursor (Visual-Strang)

Der AXIOM-Befund „fehlender produktiver Quellstand blockiert die visuelle
Weiterentwicklung nicht vollständig" wird wie folgt umgesetzt:

1. **Nichtdestruktive Quellenbindung (E2):** Cursor arbeitet auf der isolierten
   Designhülle als eigenständigem Branch-Objekt; jede Änderung referenziert
   BASE_COMMIT `c88690f9…` und IMPLEMENTATION_COMMIT `fcc95f5c…` als
   Herkunftsangabe, ohne den Produktionsbaum zu beschreiben.
2. **Reparaturregister zuerst:** R-01, R-02, R-07, R-08 (P0-Einträge aus
   `VISUAL_VERSION_INTELLIGENCE.md` Abschnitt 2) — alle vier ohne Sensor-/Karten-
   oder Runtimezugriff implementierbar.
3. **Dann 14 DESIGN_ONLY-Ansichten** nach dem Zieldefinitionsmuster Abschnitt 3,
   je Ansicht GESTALTET_INERT deklariert.
4. **VERSION INTELLIGENCE** als Unteransicht nach Abschnitt 4 (liest nichts,
   zeigt statische CCVM-Struktur mit expliziten UNBELEGT-Zuständen).
5. **Jeder Lieferschritt** mit Hash-manifestiertem Return (ZIP + SHA256SUMS),
   damit die AXIOM-Adjudikation bytegenau rehashen kann.

## 3. Source Reconciliation (HARD-Strang) — paralleler Pfad

Unabhängig vom Visual-Pfad, aber nicht blockierend für ihn:

- V01/V02-Lücken (Module fehlen, funktionale Baseline fehlt) durch Erfassung der
  Originale schließen (CCVM-2).
- 500er-Routen (/, /research/, /research/bodytwin/) sind Produzentenberichte;
  sie dürfen erst nach unabhängigem Routennachweis als Regression des
  Visual-Patch ODER als präexistenter Defekt klassifiziert werden — aktuell
  UNKLASSIFIZIERT.
- Fünf geänderte Quelldateien + vollständiger Git-Diff fehlen im Return-Paket:
  Nachforderung an den Produzenten (eine Lücke pro Punkt, präzise zerlegbar).

## 4. Ressourcen- und Risikoabschätzung

- CCVM-1 ist mit einem statischen Validator (Schema + JCS + Rehash) in wenigen
  hundert Zeilen implementierbar — keine Abhängigkeiten außer einer
  RFC-8785-konformen Kanonisierungsbibliothek oder einer geprüften Eigenimplementierung.
- Höchstes technisches Risiko: historische Source Gaps (VC22/VC24) — begrenzt durch
  Backfill-Politik (Lücken bleiben Lücken).
- Höchstes Governance-Risiko: vorzeitige Claim-Promotion — begrenzt durch
  C1-Deckel bis CCVM-7.
