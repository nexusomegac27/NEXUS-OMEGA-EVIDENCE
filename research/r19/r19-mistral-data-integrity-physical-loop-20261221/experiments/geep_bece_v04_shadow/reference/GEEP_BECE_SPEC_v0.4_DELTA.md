# GEEP_BECE_SPEC_v0.4 — Delta zur Spezifikation v0.3

**Typ:** Delta-Dokument (kein Ersatz der v0.3-Spezifikation; diese bleibt in `GEEP_BECE_SPEC_v0.3.pdf`/`.md` unverändert gültig)
**Basis:** `GEEP_BECE_SPEC_v0.3_STACK.zip` (SHA-256 verifiziert: `b6eb00218768fa29eb77772dc6c7cc70a22bed326c9acd64f67e323054d3071b`)
**Anlass:** Anschlussauftrag `GEEP_BECE_v0.4 — Epistemic Compass Integration & Reproducible ZIP-Stack` inkl. `ADR-004_COMPAS_PRIOR_v0.4_DRAFT`

## 1. Was v0.4 am Architekturbild ändert — und was nicht

Unverändert bleiben die sieben Zustände, die drei terminalen Senken (`DROP_NOISE`, `HOLD_QUARANTINE`, `CLOSED_LEDGER_ENTRY`), der Fail-Closed-Guard-Kern `CuriosityGate.decide()`, die Witness-Regeln (`MATCH`/`MISMATCH`/`UNKNOWN`, `ALL_MATCH_STRICT`, CX1/CX2) sowie der 5-Felder-Ledger-Contract mit sha256-Kette. Kapitel 3–8 der v0.3-Spezifikation gelten in vollem Umfang weiter; M1–M8 sind unverändert erfüllt und werden um **M9 (Epistemic Compass)** ergänzt.

Neu ist eine **vorgelagerte, vorvalidierende Prior-Schicht** zwischen Quellen-/Sonden-Kontext und Agent-Punkt: der **Epistemic Compass** (Metapher: "geistige Intuition" als Kompass). Er ordnet Quellen anhand von Statistik und Wahrscheinlichkeit ein — Zitationsreife, Unabhängigkeit, Falsifizierbarkeit, Widerspruch — um Aufmerksamkeit und Prüftiefe zu richten, **ohne** Wahrheit zu- oder abzusprechen. Damit ergänzt das Symbiose-Bild von v0.3 (Soft-Twin ↔ Ledger) eine dritte Instanz auf der Twin-Seite: der Kompass ist ein *Prior-Hinweisgeber*, kein Akteur und kein Gate.

## 2. Die vier Achsen (Zusammenfassung; normativ: ADR-004)

1. **Zitations- & Reife-Prior** — alters- und feldnormierter Beta-Posterior mit Halbwerts-Decay; niedrige Werte markieren unreife/frische Einbettung, kein Wahrheitsabzug.
2. **Unabhängigkeits-Prior** — Replikations-, Infrastruktur- und Rohartefakt-Trennung; Selbstdeklaration deckelt den Prior (R31-Anschluss).
3. **Struktur- & Falsifizierbarkeits-Signal** — explizite Widerlegungskriterien, Hash-Bindung, Scope-Grenzen; unabhängig von Zitationen.
4. **Spannungs-Vektor** — Hash-Ketten-Bruch oder Widerspruch zu bestehenden Gegenbeispielen; bleibt offener Zeiger (`PRIOR_CONTESTED`-Semantik).

Routing in vier Lanes (`NOVEL_LOW_CITE_SANDBOX`, `BASELINE_CORROBORATION`, `AUTHORITY_BIAS_CHECK`, `QUARANTINE_UNVERIFIED`) mit fester Außenseiter-Quote 0.20 als Mindestreservierung. Anti-Zementierung: `decay_stale_priors: true`, `weight_changes_require: versioned_adr_note`.

## 3. Contract-Änderungen (v0.3 → v0.4)

| Stelle | v0.3 | v0.4 |
|---|---|---|
| `curiosity_gate.version` | `"0.3"` | `"0.4"` (Loader akzeptiert 0.3 als lesbarer Vorläufer, verlangt für 0.4 den Compass-Block) |
| `fail_closed` | enthielt `fallback_on_unsupported: LEGACY_CANONICAL_READER` | **entfernt** (R0-Finding 1); Wiedereinführung wird vom Loader verweigert |
| `epistemic_compass` | nicht vorhanden | Pflichtblock (`PRE_VALIDATION_PRIOR_ONLY`, `truth_claim_allowed: false`, 4 Lanes, Quote, Anti-Zementierung) |
| Ledger-Adapter | schreibbit-tolerant | stat-basierte `_ensure_writable`-Prüfung: `0o500` (auch unter `uid 0`) → `LedgerWriteError` (R0-Finding 2) |
| Agent-Punkt | nicht im Stack | `agent_point.py` rekonstruiert aus R0-Finding 3: `open_permit=AUTHORIZED_ONE_READ` (einmalig), `close_permit=SELF_CERTIFIED_GAIN_REJECTED`/`NOT_GRANTED`/`SELF_REPORTED` |

## 4. Messstand nach v0.4

- **Unit-Tests: 77/77 grün** (51 Core + 11 Compass + 6 agent_point + 9 Contract-Guard inkl. 0o500- und Fallback-Abwesenheit), 0 Fehler.
- **Metriken M1–M9 alle erfüllt**, `overall_ok = true` (`REPORT.json`, reproduzierbar via `./measure.sh`).
- Compass-Fixtures: TC-01 → `NOVEL_LOW_CITE_SANDBOX`, TC-02 → `AUTHORITY_BIAS_CHECK`, TC-03/05 → `QUARANTINE_UNVERIFIED`, TC-04 → `BASELINE_CORROBORATION`; Quote-Floor im Batch erfüllt.

## 5. Grenzen des Deltas (übergreifend, normativ)

Der Compass kalibriert nichts empirisch: Schwellen, Beta-Prior, Halbwertszeit und Quote sind Struktur-Defaults (GAP-7); Zitationszahlen sind Fixture-Inputs (GAP-7/8). `agent_point.py` ist eine als solche markierte Rekonstruktion aus dem R0-Finding-Contract. Die strikte Kopplung ist Testpflicht: dieselbe Gate-Probe muss mit und ohne vorgelagertem Compass identisch entscheiden — andernfalls ist die v0.4-Integration defekt.
