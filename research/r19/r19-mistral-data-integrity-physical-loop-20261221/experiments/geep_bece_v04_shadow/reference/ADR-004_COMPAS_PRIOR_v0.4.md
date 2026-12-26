# ADR-004 — COMPAS_PRIOR_v0.4: Epistemic Compass als vorvalidierender Prior-Router

- **Status:** Angenommen (2026-12-26, implementiert und getestet; finalisierte Fassung des Drafts `ADR-004_COMPAS_PRIOR_v0.4_DRAFT`)
- **Kontext:** Der Auftraggeber will das Framework um eine vorvalidierende Bewertungsschicht erweitern — metaphorisch eine "geistige Intuition" in Form eines Kompasses, der Seriosität über Zitationshäufigkeit, Quellen und Struktur als **Statistik und Wahrscheinlichkeit** einordnet, ohne abschließend zu bewerten und ohne wenig zitierten Quellen den Wahrheitsanspruch abzusprechen. Zitationshäufigkeit ist ein verzögertes Sozial- und Sichtbarkeitssignal (Matthew-Effekt, Feldgröße, Altersverzerrung); ein hartes Urteil daraus würde genau das töten, was der Stack sucht: frühe Anomalien und Gegenbeispiele.
- **Claim-Ceiling:** `C1_IMPLEMENTATION_PROTOTYPE`; kein Gate-Eingriff; kein `R32`-Bezug.

## 1. Entscheidung

Vor `agent_point.py` / `CuriosityGate.decide()` wird ein **Epistemic Compass / Prior-Router** (`curiosity_fw/epistemic_compass.py`, nur Standardbibliothek) vorgelagert. Er liefert ausschließlich `prior_band` und `recommended_lane` (`mode: PRE_VALIDATION_PRIOR_ONLY`, `truth_claim_allowed: false`) und darf `CuriosityGate.decide()`, die Witness-Zustände `MATCH`/`MISMATCH`/`UNKNOWN` sowie `SELF_CERTIFIED_GAIN_REJECTED` **niemals aufweichen** (durch Test `test_gate_decision_unaffected_by_compass` und `test_compass_lane_does_not_alter_permits` erzwungen).

### 1.1 Vier getrennte Achsen (kein einzelner Seriositäts-Score)

| Achse | Implementierung | Bedeutung |
|---|---|---|
| `citation_prior` (P_cite) | alters- und feldnormierter Beta-Posterior; Erwartungsmasse = `field_median × Alter`; Halbwerts-Decay der Evidenzmasse (`DECAY_HALF_LIFE_DAYS = 90`) | Misst Einbettung/Sichtbarkeit, nicht Wahrheit; alte Bewertungen werden breiter statt fester |
| `independence_prior` (P_ind) | 0.55×Replikationen (cap 2) + 0.30×getrennte Infrastruktur + 0.15×Rohartefakt-Bindung; `self_reported_only` deckelt auf 0.15 (knüpft an R31 an) | Gegen Selbstbezeugung; Unabhängigkeit wird nicht deklariert, sondern konstruiert |
| `falsifiability_signal` (S_fals) | Anteil von expliziten Widerlegungskriterien, Hash-Bindung, Scope-Grenzen | Unabhängig von der Zitationszahl |
| `tension_flag` (T_ledger) | `LEDGER_HASH_MISMATCH` oder `CONTRADICTION_WITH_COUNTEREXAMPLE` | Offener Zeiger, kein Endurteil |

### 1.2 Asymmetrisches Routing (der Kompass entscheidet nur über den Prüfpfad)

| Lane | Bedingung | Schutzwirkung |
|---|---|---|
| `NOVEL_LOW_CITE_SANDBOX` | Niedrige Zitation (`cite_mean < 0.30`, inkl. Null-Zitat) **und** Struktur ≥ 0.5; im Batch zusätzlich Quoten-Promotion | Null-/Niedrig-Zitate lösen **keinen** Wahrheitsabzug aus; kein `REJECTED` |
| `BASELINE_CORROBORATION` | Mittlere Einbettung | Normalprüfung |
| `AUTHORITY_BIAS_CHECK` | Hohe Zitation (`cite_mean > 0.70`) | Extra Wachsamkeit gegen Zirkelzitate, veraltete Annahmen, Gruppenblindheit; **kein** automatisches `VERIFIED` |
| `QUARANTINE_UNVERIFIED` | `tension_flag` gesetzt (Hash-Bruch trotz Reife oder Gegenbeispiel-Widerspruch) | Sofortiger HOLD-Pointer bis zur Klärung, kein Endurteil |

### 1.3 Anti-Zementierungs-Regeln (verbindlich)

1. `reserved_novelty_quota: 0.20` — mindestens 20 % des Prüfbudgets bleiben für `NOVEL_LOW_CITE_SANDBOX` reserviert (Mindestreservierung als Floor `ceil(0.20 × n)`, soweit geeignete Kandidaten existieren; kein Deckel, keine Pseudo-Abdeckung ohne Kandidaten — GAP-8).
2. `decay_stale_priors: true` — die Evidenzmasse der Priors verfällt halbwertsmäßig (90 Tage); das Unsicherheitsband wird mit dem Alter breiter, nichts "härtet" zu einer Dogme aus.
3. `weight_changes_require: versioned_adr_note` — jede Schwellen-/Gewichtsänderung verweigert sich ohne versionierte ADR-Notiz (`AntiCementationError`, getestet); jede Anpassung ist im Ledger nur als Versionspunkt nachvollziehbar, nie als "endgültige Wahrheit".
4. Fail-Closed-Trennung: Jede Lane bleibt ein **Vorschlag** an den Guard; `acceptance=NOT_GRANTED` und `independence=SELF_REPORTED` bleiben unverändert.

## 2. Contract- und Schema-Integration

- `gate_contract.yaml` → Version `0.4` mit neuem Abschnitt `epistemic_compass` (Achsen, Lanes, Anti-Zementierung, Kopplung).
- Loader-Politik dokumentiert (kein stiller Schema-Bruch): `0.4` verlangt den Compass-Block mit `truth_claim_allowed: false`, den vier Lanes, der Quote 0.20 und `versioned_adr_note`; `0.3` bleibt als Vorläufer lesbar; `fallback_on_unsupported` ist entfernt und jede Wiedereinführung wird verweigert (R0-Finding 1).

## 3. Testfälle und Belege

- **TC-01 (frisches Null-Zitat-Gegenbeispiel):** `NOVEL_LOW_CITE_SANDBOX`, kein `REJECTED`, Übergabe nach `AUTHORIZED_ONE_READ` möglich.
- **TC-02 (populärer Zirkel-Claim):** `AUTHORITY_BIAS_CHECK`, kein automatisches `VERIFIED` (kein Lane-Element namens `VERIFIED`).
- **TC-03 (Hash-Bruch trotz Reife):** `QUARANTINE_UNVERIFIED`, sofortiger HOLD, kein `CLOSED_LEDGER_ENTRY` als Beleg.
- Plus TC-04 (Baseline) und TC-05 (Gegenbeispiel-Widerspruch); Fixtures: `fixtures/compass_cases.jsonl`; Suite: `tests/test_epistemic_compass.py` (11 Tests). Gesamtsuite: **77/77 grün**, M1–M9 erfüllt (`REPORT.json`).

## 4. Grenzen und Falsifikatoren

- **Grenzen:** Alle Compass-Schwellen (0.30/0.70, Beta-Prior 1/2, Halbwertszeit 90 Tage, Quote 0.20) sind Struktur-Defaults ohne empirische Kalibrierung (GAP-7); Zitationszahlen sind Fixture-Inputs, keine Abfrage realer Zitationsdatenbanken; `agent_point.py` ist eine Rekonstruktion aus dem R0-Finding-Contract, da das R0-Artefakt in diesem Stack nicht vorlag.
- **Falsifikator 1:** Führt eine Lane zu einem Wahrheitsurteil (`truth_claim_allowed` je true) oder erzeugt niedrige Zitation einen `REJECTED`-artigen Ausgang, ist der Compass defekt.
- **Falsifikator 2:** Ändert dieselbe Gate-Probe ihr Ergebnis, weil vorgelagert ein Compass lief, ist die Kopplung gebrochen.
- **Falsifikator 3:** Akzeptiert `update_thresholds` eine Änderung ohne `versioned_adr_note` oder bleibt das Band bei hohem Alter schmaler als bei jungem, ist die Anti-Zementierung defekt.
