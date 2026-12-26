# -*- coding: utf-8 -*-
"""epistemic_compass.py — Vorvalidierender Prior-Router (ADR-004_COMPAS_PRIOR_v0.4).

Ein "geistiger Kompass": vier orthogonale Achsen statt eines Seriositaets-Scores.
Er richtet Aufmerksamkeit und Prueftiefe aus (recommended_lane), spricht aber
NIEMALS Wahrheit zu- oder ab (truth_claim_allowed: false, mode:
PRE_VALIDATION_PRIOR_ONLY). Wenig oder nicht zitierte Quellen erleiden keinen
Wahrheitsabzug — niedrige Zitation markiert nur unreife/frische Einbettung.

Achsen:
  citation_prior    alters- und feldnormierter Beta-Posterior (Einbettung, nicht Wahrheit)
  independence_prior Herkunftslinie, Modell-/Infrastruktur-Trennung, Rohartefakt-Bindung
  falsifiability_signal explizite Widerlegungskriterien, Hashes, Scope-Grenzen
  tension_flag      Widerspruch zu Gegenbeispielen oder Bruch einer Hash-Kette

Asymmetrisches Routing (Lanes) mit fester Außenseiter-Quote
(reserved_novelty_quota = 0.20, Mindestreservierung fuer NOVEL_LOW_CITE_SANDBOX).

Anti-Zementierung: Gewichtsaenderungen NUR mit versionierter ADR-Notiz
(weight_changes_require: versioned_adr_note); alte Priors verfallen, indem das
Unsicherheitsband mit dem Alter breiter wird (decay_stale_priors: true).

Strikte Kopplung: Dieses Modul liefert AUSSCHLIESSLICH prior_band und
recommended_lane. Es darf CuriosityGate.decide(), MATCH/MISMATCH/UNKNOWN oder
SELF_CERTIFIED_GAIN_REJECTED niemals aufweichen (durch Tests erzwungen).
"""
from __future__ import annotations

import math
from typing import Dict, List, Optional, Tuple

MODE = "PRE_VALIDATION_PRIOR_ONLY"
TRUTH_CLAIM_ALLOWED = False
LANES = ("NOVEL_LOW_CITE_SANDBOX", "BASELINE_CORROBORATION",
         "AUTHORITY_BIAS_CHECK", "QUARANTINE_UNVERIFIED")
TENSION_HASH = "LEDGER_HASH_MISMATCH"
TENSION_COUNTEREXAMPLE = "CONTRADICTION_WITH_COUNTEREXAMPLE"
RESERVED_NOVELTY_QUOTA = 0.20
DECAY_HALF_LIFE_DAYS = 90.0  # decay_stale_priors: Priors verlieren Halbwertszeit-gemaess Masse


class AntiCementationError(RuntimeError):
    """Fail-Closed: Gewichts- oder Parameteraenderung ohne versionierte ADR-Notiz."""
    pass


class CompassCase:
    """Synthetischer Quellen-/Sonden-Fall fuer den Prior-Router (nur Stdlib-Felder)."""

    def __init__(self, probe_id: str, age_days: float, citations: float,
                 field_median_citations: float, replications: int = 0,
                 separate_infra: bool = False, raw_artifact_hash: bool = False,
                 self_reported_only: bool = True,
                 explicit_refutation_criteria: bool = False,
                 has_hash: bool = False, scope_boundaries: bool = False,
                 parent_hash_mismatch: bool = False,
                 contradicts_counterexamples: bool = False) -> None:
        self.probe_id = str(probe_id)
        self.age_days = float(age_days)
        self.citations = float(citations)
        self.field_median_citations = float(field_median_citations)
        self.replications = int(replications)
        self.separate_infra = bool(separate_infra)
        self.raw_artifact_hash = bool(raw_artifact_hash)
        self.self_reported_only = bool(self_reported_only)
        self.explicit_refutation_criteria = bool(explicit_refutation_criteria)
        self.has_hash = bool(has_hash)
        self.scope_boundaries = bool(scope_boundaries)
        self.parent_hash_mismatch = bool(parent_hash_mismatch)
        self.contradicts_counterexamples = bool(contradicts_counterexamples)


class EpistemicCompass:
    """Prior-Router: vier Achsen -> prior_band + recommended_lane (kein Wahrheitsurteil)."""

    def __init__(self, beta_alpha: float = 1.0, beta_beta: float = 2.0,
                 novel_cite_threshold: float = 0.30,
                 authority_cite_threshold: float = 0.70,
                 quota: float = RESERVED_NOVELTY_QUOTA) -> None:
        self.beta_alpha = float(beta_alpha)
        self.beta_beta = float(beta_beta)
        self.novel_cite_threshold = float(novel_cite_threshold)
        self.authority_cite_threshold = float(authority_cite_threshold)
        self.quota = float(quota)
        self._lane_counts: Dict[str, int] = {lane: 0 for lane in LANES}

    # ── Achsen ────────────────────────────────────────────────────────────
    def citation_prior(self, case: CompassCase) -> Tuple[float, Tuple[float, float]]:
        """Beta-Posterior-Mittel ueber alters-/feldnormierte Erwartung (kein Wahrheitsabzug).

        decay_stale_priors: Die effektive Evidenzmasse verfaellt mit Halbwertszeit
        DECAY_HALF_LIFE_DAYS — alte Bewertungen werden unsicherer (Band breiter),
        statt sich zu zementieren. Mittelwert bleibt erhalten, nur das Band wächst."""
        age_years = max(case.age_days, 0.0) / 365.0
        expected = max(case.field_median_citations, 1.0) * age_years
        alpha = self.beta_alpha + max(case.citations, 0.0)
        beta = self.beta_beta + max(expected - case.citations, 0.0)
        mean = alpha / (alpha + beta)
        decay = 0.5 ** (case.age_days / DECAY_HALF_LIFE_DAYS)
        n_eff = max((alpha + beta) * decay, 1e-6)
        width = 1.0 / math.sqrt(n_eff)
        low = max(0.0, mean - width / 2.0)
        high = min(1.0, mean + width / 2.0)
        return mean, (low, high)

    def independence_prior(self, case: CompassCase) -> Tuple[float, Tuple[float, float]]:
        """Trennt Replikation/Infrastruktur/Rohartefakt von Selbstdeklaration."""
        replication_component = min(case.replications, 2) / 2.0
        infra_component = 1.0 if case.separate_infra else 0.0
        artifact_component = 1.0 if case.raw_artifact_hash else 0.0
        score = (0.55 * replication_component + 0.30 * infra_component
                 + 0.15 * artifact_component)
        if case.self_reported_only:
            score = min(score, 0.15)  # Selbstdeklaration = keine Unabhaengigkeit
        # Band nach Evidenzvollstaendigkeit: mehr Komponenten belegt -> schmales Band.
        evidence = sum(1 for flag in (case.replications > 0, case.separate_infra,
                                      case.raw_artifact_hash) if flag)
        width = 0.6 - 0.15 * evidence
        return score, (max(0.0, score - width / 2.0), min(1.0, score + width / 2.0))

    def falsifiability_signal(self, case: CompassCase) -> float:
        """Struktur-Signal unabhaengig von der Zitationszahl."""
        parts = (case.explicit_refutation_criteria, case.has_hash, case.scope_boundaries)
        return sum(1.0 for p in parts if p) / 3.0

    def tension_flag(self, case: CompassCase) -> Optional[str]:
        """Widerspruch zu Gegenbeispielen oder Bruch der Hash-Kette."""
        if case.parent_hash_mismatch:
            return TENSION_HASH
        if case.contradicts_counterexamples:
            return TENSION_COUNTEREXAMPLE
        return None

    # ── Asymmetrisches Routing ────────────────────────────────────────────
    def route(self, case: CompassCase) -> Dict[str, object]:
        """Einzelfall-Routing; liefert AUSSCHLIESSLICH prior_band + recommended_lane."""
        cite_mean, cite_band = self.citation_prior(case)
        ind_mean, ind_band = self.independence_prior(case)
        fals = self.falsifiability_signal(case)
        tension = self.tension_flag(case)

        if tension is not None:
            lane = "QUARANTINE_UNVERIFIED"          # Bruch/Widerspruch -> HOLD-Pointer
        elif cite_mean < self.novel_cite_threshold and fals >= 0.5:
            lane = "NOVEL_LOW_CITE_SANDBOX"         # kein Wahrheitsabzug, keine REJECTED
        elif cite_mean > self.authority_cite_threshold:
            lane = "AUTHORITY_BIAS_CHECK"           # kein automatisches VERIFIED
        else:
            lane = "BASELINE_CORROBORATION"
        self._lane_counts[lane] += 1
        return {
            "probe_id": case.probe_id,
            "mode": MODE,
            "truth_claim_allowed": TRUTH_CLAIM_ALLOWED,
            "prior_band": {"citation": cite_band, "independence": ind_band,
                           "falsifiability": fals, "citation_mean": cite_mean},
            "tension": tension,
            "recommended_lane": lane,
        }

    def allocate_lanes(self, cases: List[CompassCase]) -> List[Dict[str, object]]:
        """Batch-Routing mit Außenseiter-Quote: mind. quota der Faelle in NOVEL,
        soweit geeignete Kandidaten (Niedrig-Zitate, Struktur >= 0.5) existieren."""
        verdicts = [self.route(c) for c in cases]
        floor = math.ceil(self.quota * len(cases))
        eligible = [(i, cases[i]) for i in range(len(cases))
                    if verdicts[i]["recommended_lane"] != "QUARANTINE_UNVERIFIED"
                    and self.citation_prior(cases[i])[0] < self.novel_cite_threshold
                    and self.falsifiability_signal(cases[i]) >= 0.5]
        novel_now = sum(1 for v in verdicts if v["recommended_lane"] == "NOVEL_LOW_CITE_SANDBOX")
        for i, _ in eligible:
            if novel_now >= floor:
                break
            if verdicts[i]["recommended_lane"] != "NOVEL_LOW_CITE_SANDBOX":
                verdicts[i]["recommended_lane"] = "NOVEL_LOW_CITE_SANDBOX"
                verdicts[i]["quota_promoted"] = True
                novel_now += 1
        for v in verdicts:
            self._lane_counts[v["recommended_lane"]] += 0  # Counts schon in route()
        return verdicts

    def quota_snapshot(self) -> Dict[str, object]:
        """Aktuelle Lane-Verteilung inkl. Erfuellung der Mindest-Quote."""
        total = sum(self._lane_counts.values())
        novel = self._lane_counts["NOVEL_LOW_CITE_SANDBOX"]
        return {"lanes": dict(self._lane_counts), "total": total,
                "novel_ratio": (novel / total) if total else 0.0,
                "quota": self.quota,
                "quota_met": novel >= math.ceil(self.quota * total) if total else True}

    # ── Anti-Zementierung ────────────────────────────────────────────────
    def update_thresholds(self, adr_note: Optional[str] = None, **weights) -> None:
        """Gewichts-/Schwellenaenderung NUR mit versionierter ADR-Notiz (kein Dogma)."""
        if not adr_note or not str(adr_note).strip():
            raise AntiCementationError(
                "weight_changes_require: versioned_adr_note — Aenderung verweigert")
        allowed = {"beta_alpha", "beta_beta", "novel_cite_threshold",
                   "authority_cite_threshold", "quota"}
        unknown = set(weights) - allowed
        if unknown:
            raise AntiCementationError(f"Unbekannte Parameter: {sorted(unknown)}")
        for key, value in weights.items():
            setattr(self, key, float(value))
