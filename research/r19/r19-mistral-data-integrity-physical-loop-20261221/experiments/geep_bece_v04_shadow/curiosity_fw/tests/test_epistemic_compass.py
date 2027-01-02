# -*- coding: utf-8 -*-
"""tests.test_epistemic_compass — ADR-004_COMPAS_PRIOR_v0.4: Prior-Router ohne Wahrheitsurteil.

Testfaelle TC-01 bis TC-05 aus fixtures/compass_cases.jsonl plus Anti-Zementierung,
Außenseiter-Quote und strikte Gate-Kopplung. Kein Netzwerk, keine ADB, rein synthetisch.
"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from contract_loader import load_contract, validate_contract
from epistemic_compass import (AntiCementationError, CompassCase,
                               EpistemicCompass, LANES, MODE,
                               RESERVED_NOVELTY_QUOTA, TRUTH_CLAIM_ALLOWED)

FW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTRACT_PATH = os.path.join(FW, "gate_contract.yaml")
FIXTURE_PATH = os.path.join(FW, "fixtures", "compass_cases.jsonl")


def load_cases():
    cases = []
    with open(FIXTURE_PATH, "r", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                raw = json.loads(line)
                expected = raw.pop("expected_lane")
                cases.append((CompassCase(**raw), expected, raw["probe_id"]))
    return cases


class TestCompassLanes(unittest.TestCase):

    def setUp(self):
        self.compass = EpistemicCompass()
        self.cases = load_cases()

    def test_tc01_fresh_zero_cite_goes_novel_sandbox(self):
        case, expected, _ = self.cases[0]
        verdict = self.compass.route(case)
        self.assertEqual(verdict["recommended_lane"], "NOVEL_LOW_CITE_SANDBOX")
        self.assertEqual(expected, verdict["recommended_lane"])
        # Kein Wahrheitsabzug: 0 Zitate erzeugen KEINEN REJECTED-artigen Ausgang.
        self.assertNotIn("REJECTED", verdict["recommended_lane"])
        self.assertLess(verdict["prior_band"]["citation_mean"],
                        self.compass.novel_cite_threshold)

    def test_tc02_popular_circular_claim_gets_authority_audit(self):
        case, expected, _ = self.cases[1]
        verdict = self.compass.route(case)
        self.assertEqual(verdict["recommended_lane"], "AUTHORITY_BIAS_CHECK")
        self.assertEqual(expected, verdict["recommended_lane"])
        # Kein automatisches VERIFIED: kein Lane-Element heisst "VERIFIED".
        self.assertNotIn("VERIFIED", LANES)

    def test_tc03_hash_break_despite_maturity_quarantine(self):
        case, expected, _ = self.cases[2]
        verdict = self.compass.route(case)
        self.assertEqual(verdict["recommended_lane"], "QUARANTINE_UNVERIFIED")
        self.assertEqual(expected, verdict["recommended_lane"])
        self.assertEqual(verdict["tension"], "LEDGER_HASH_MISMATCH")

    def test_tc05_counterexample_contradiction_quarantine(self):
        case, expected, _ = self.cases[4]
        verdict = self.compass.route(case)
        self.assertEqual(verdict["recommended_lane"], "QUARANTINE_UNVERIFIED")
        self.assertEqual(expected, verdict["recommended_lane"])
        self.assertEqual(verdict["tension"], "CONTRADICTION_WITH_COUNTEREXAMPLE")

    def test_tc04_baseline_mid_citations(self):
        case, expected, _ = self.cases[3]
        verdict = self.compass.route(case)
        self.assertEqual(verdict["recommended_lane"], "BASELINE_CORROBORATION")
        self.assertEqual(expected, verdict["recommended_lane"])


class TestCompassContract(unittest.TestCase):

    def setUp(self):
        self.compass = EpistemicCompass()
        self.cases = load_cases()

    def test_truth_claim_never_allowed(self):
        for case, _, _ in self.cases:
            verdict = self.compass.route(case)
            self.assertIs(verdict["truth_claim_allowed"], TRUTH_CLAIM_ALLOWED)
            self.assertEqual(verdict["mode"], MODE)

    def test_verdict_carries_only_prior_band_and_lane(self):
        verdict = self.compass.route(self.cases[0][0])
        self.assertIn("prior_band", verdict)
        self.assertIn("recommended_lane", verdict)
        # Strikte Kopplung: kein Gate-Vokabular im Compass-Ausgang.
        for forbidden in ("MATCH", "MISMATCH", "UNKNOWN", "SELF_CERTIFIED_GAIN_REJECTED",
                          "ACCEPTANCE", "CLOSED_LEDGER_ENTRY"):
            self.assertNotIn(forbidden, verdict)

    def test_novelty_quota_floor_in_batch(self):
        # 5 Faelle, darunter TC-01 als einziger NOVEL-Kandidat: Quote 0.20 -> Floor 1.
        verdicts = self.compass.allocate_lanes([c for c, _, _ in self.cases])
        novel = sum(1 for v in verdicts
                    if v["recommended_lane"] == "NOVEL_LOW_CITE_SANDBOX")
        self.assertGreaterEqual(novel, 1)  # ceil(0.20 * 5) = 1
        snapshot = self.compass.quota_snapshot()
        self.assertTrue(snapshot["quota_met"])

    def test_quota_promotes_low_cite_baseline_candidate(self):
        # Zwei NOVEL-geeignete Kandidaten unter 10 Baseline-Faelle -> Floor 2 wird
        # durch Promotion erreicht (Quote ist Mindestreservierung, kein Deckel).
        base, expected, _ = self.cases[3]
        novel_template = self.cases[0][0]
        cases = [novel_template if i % 4 == 0 else base for i in range(10)]
        verdicts = self.compass.allocate_lanes(cases)
        novel = sum(1 for v in verdicts
                    if v["recommended_lane"] == "NOVEL_LOW_CITE_SANDBOX")
        self.assertGreaterEqual(novel, 2)  # ceil(0.20 * 10) = 2

    def test_anti_cementation_blocks_unversioned_weight_change(self):
        with self.assertRaises(AntiCementationError):
            self.compass.update_thresholds(adr_note=None, authority_cite_threshold=0.5)
        with self.assertRaises(AntiCementationError):
            self.compass.update_thresholds(adr_note="   ", authority_cite_threshold=0.5)
        # Mit versionierter ADR-Notiz erlaubt (kein Dogma, nachvollziehbar).
        self.compass.update_thresholds(adr_note="ADR-004 v0.4.1 note", quota=0.25)
        self.assertAlmostEqual(self.compass.quota, 0.25)

    def test_stale_priors_decay_via_widening_band(self):
        fresh = CompassCase(probe_id="fresh", age_days=10, citations=30,
                            field_median_citations=50)
        stale = CompassCase(probe_id="stale", age_days=3600, citations=30,
                            field_median_citations=50)
        _, fresh_band = self.compass.citation_prior(fresh)
        _, stale_band = self.compass.citation_prior(stale)
        self.assertGreater(stale_band[1] - stale_band[0], fresh_band[1] - fresh_band[0])

    def test_gate_decision_unaffected_by_compass(self):
        # Strikte Kopplung: dieselbe Probe entscheidet identisch mit/ohne vorgelagertem
        # Compass — der Router liefert nur Hinweise, das Gate bleibt unangetastet.
        from state_machine import CuriosityGate, ProbeRequest
        contract = load_contract(CONTRACT_PATH)
        validate_contract(contract)  # wirft, wenn Pflichtfelder/Compass fehlen
        request = ProbeRequest(probe_id="CP-G1", mode="COUNTEREXAMPLE_SEEK", delta_u=0.35,
                               efe_cost=0.10, falsification_criterion="CX1 wuerde MATCH brechen",
                               artifact_hash="hash-cp-g1", witness={"t1": "MATCH"},
                               delta_h_real=0.2, entropy_signal=0.5, stall_cycles=0,
                               drain_deadline_hit=False, requested_action="DRAFT")
        gate = CuriosityGate(contract)
        without = gate.decide(request)
        verdict = self.compass.route(self.cases[1][0])  # Authority-Lane als Prior-Hinweis
        with_lane = gate.decide(request)  # Gate kennt den Compass nicht by design
        self.assertEqual(without.terminal_state, with_lane.terminal_state)
        self.assertEqual(without.outcome, with_lane.outcome)
        self.assertEqual(verdict["recommended_lane"], "AUTHORITY_BIAS_CHECK")

    def test_contract_v04_requires_compass_block(self):
        contract = load_contract(CONTRACT_PATH)
        self.assertEqual(contract["curiosity_gate"]["version"], "0.4")
        compass = validate_contract(contract)  # wirft, wenn Compass-Block fehlt
        self.assertIn("epistemic_compass", contract)
        self.assertFalse(contract["epistemic_compass"]["truth_claim_allowed"])
        self.assertAlmostEqual(contract["epistemic_compass"]["anti_cementation"]["reserved_novelty_quota"],
                               RESERVED_NOVELTY_QUOTA)
        gate = compass
        self.assertIn("forbidden_actions", gate)


if __name__ == "__main__":
    unittest.main()
