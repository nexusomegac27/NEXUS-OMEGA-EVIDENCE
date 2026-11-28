# 04 · R8-B — Strikte Intake-Validierung und sichere Ergebnisprojektion

Status: PASS_CANDIDATE (C1) · Ausgeführt: ja · Skript: `scripts/r8b_intake_validator.py` · Ergebnisse: `results/R8B_results.json`, eingefrorene Vektoren: `results/R8F_vectors.json`

## 1. Design

Zwei Implementierungen, klar getrennt:

1. **Strikter Validator** (`wire_validate_v2`, vollständiger öffentlicher Eingangspunkt): exakte Eingabebytes vor dem Parsen festgehalten (SHA-256 im Evidence), striktes UTF-8, Dublettenerkennung **nach Unicode-Dekodierung pro Objekt** (objektweise, keine rohen-Text-Substrings), Verwerfen von NaN/Infinity-Konstanten auf Parse-Ebene, Lone-Surrogate abgelehnt, **Schema-Diskriminator vor jedem anderen Zweig** (kein Fallthrough), kanonische Dezimalstrings (Vollmatch, kein Newline, kein „−0", kein „--1", kein Long-Overflow), Quellenklasse nur aus vertrauter Registry (SYNTHETIK als physisch umzuetikettieren ist DENIED), NIS nur mit Innovationsvoraussetzungen, Kovarianzprüfung skaliert und robust (aus R8-A), Gültigkeitsfenster der Clock-Mapping **getrennt** von Quellalter-TTL, Tiefen-/Schlüssel-/String-Limits typisiert fail-closed, L3-Projektion rekursiv mit erlaubten typisierten Feldern, privaten Schlüsselmustern (`private*`, `*_raw`, `*digest*`, `*path*`, `*serial*`, `*identifier*`) und Verbot von Nicht-Finitem, unverifizierbaren physischen/live-Klassen und No-Data-Nummern.
2. **Naive Baseline** — ein **SYNTHETISCHER WITNESS**: sie rekonstruiert die in der Adjudikation dokumentierten Restdefekte (Substrat-Duplikatcheck über Objektgrenzen, „NaN"-Substratkette, permissive Dezimalziele ohne Registry, keine PSD-Prüfung, TTL ohne Gültigkeitsfenster, ungefilterte Projektion). Sie ist ausdrücklich **nicht** der Original-Expertencode; die Originale (SHA `b75d8690…`, `f601b979…`, `d43daddb…`) lagen außerhalb meiner Kustodie bzw. sind nur als Korpus-Runner verfügbar.

## 2. Probe-Suite: 18/18

Ergebnis: **strikter Validator 18/18 korrekt**, **naive Baseline reproduziert 18/18 die adjudizierten Beobachtungen**. Kernzeilen:

| Probe | Strikt | Naive (Witness) | Adjudiziert beobachtet |
|---|---|---|---|
| R8-N06 Mock als physisch umetikettiert | DENIED_KIND_SOURCE_MISMATCH | OK | OK |
| R8-N07 Newline-Dezimaltick (`"1\n"`) | DENIED_DECIMAL_FORMAT | OK | OK |
| R8-N03/N-Cov Overflow [[1e308,1.5e308],…] | DENIED_COV_INDEFINITE | OK | OK |
| R8-N13 NIS ohne Modell | DENIED_NIS_WITHOUT_PREREQ | OK | OK |
| R8-N08 Offset „--1" | DENIED_DECIMAL_FORMAT | OK | OK |
| R8-N14 abgelaufenes Mapping im TTL-Fenster | OK + **EXPIRED** (getrennt vom Alter) | OK | OK/FRESH |
| R8-N15 nichtfinites Öffentliches | WITHHELD_NONFINITE | PROJECTED | PROJECTED inkl. inf |
| R8-N09 dekodierte Dublette (`\u0061`) | DENIED_DUPLICATE_KEY | OK | OK |
| R8-N10 gleicher Schlüssel in verschiedenen Objekten | OK (objektweise korrekt) | DUPLICATE_KEY (falsch) | DUPLICATE_KEY |
| R8-N11 „NaN is a string" | OK (Stringinhalt harmlos) | NONFINITE (falsch) | NONFINITE |
| R8-N12 Lone Surrogate | DENIED_LONE_SURROGATE | OK | OK |
| R8-N05 Dispatch-Bypass (fremdes Schema) | DENIED_UNKNOWN_SCHEMA | OK (Hilfsvalidator) | OK |
| R8-N27 verschachteltes privates Leck | OK, Projektion **stript rekursiv** | OK | — |
| R8-N28 SYNTHETIC als LIVE projiziert | DENIED_UNVERIFIABLE_… | PROJECTED | — |
| R8-P06 typisiertes No-Data | DENIED_VALUE_… (kein Null-Platzhalter) | OK | — |
| POS SPD-Kovarianz | OK+**SPD** (Klasse explizit) | OK | — |
| R8-P05 Freshness aus Quellalter | OK+FRESH (age=10≤15) | OK | — |

Damit sind alle acht neuen adjudizierten Gegenproben aus 02_ADJUDICATION.json als rekonstruierte Witnesses reproduziert und durch einen vollständigen Eingangspunkt behoben; dazu kommen eigene Zusatzproben (N27, N28, P06, SPD-Positivkontrolle).

## 3. Integration

- Der Transferkern (R8-C) ruft genau diesen Eingangspunkt auf: **Validierung vor Duplikatbehandlung** ist dort strukturell erzwungen.
- 16 Vektoren wurden als eingefrorenes Korpus (`R8F_vectors.json`, Raw-Bytes als Hex + erwartete Urteilsklasse) exportiert und in R8-F über Python **und** eine zweite, unabhängige JavaScript-Implementierung bytegleich wiederaufgeführt.
- Typisierte Statusfamilie: OK / DENIED(reason) / WITHHELD(reason) / VERIFIED_MOCK / HOLD_MISMATCH / UNKNOWN — DISTINCT-Status, keine numerischen Ersatzwerte.

## Restgrenzen

Die Registry enthält zwei synthetische Quellen; eine echte Quellenidentitätsprüfung gegen Produktivsysteme ist ausgeklammert (Auftragsverbot). Die naive Baseline ist ein Witness, kein Beweis über fremden Originalcode. Rekursive L3-Rekonstitution ist auf die erlaubten Typen begrenzt implementiert; eine formale Grammatikspezifikation bleibt R46-9-Work.
