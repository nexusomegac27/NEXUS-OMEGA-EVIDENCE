# -*- coding: utf-8 -*-
"""tests.test_falsification — Falsifikationskriterium-Validator (Directional Bias)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from falsification import FalsificationValidator


class TestFalsification(unittest.TestCase):

    def setUp(self):
        self.validator = FalsificationValidator()

    def test_valid_criterion_accepted(self):
        self.assertTrue(self.validator.validate(
            "WENN der Readback-Hash nach Re-Sync stabil bleibt, ist die Drift-Hypothese widerlegt."))

    def test_missing_criterion_dropped(self):
        self.assertFalse(self.validator.validate(None))
        self.assertFalse(self.validator.validate(""))

    def test_whitespace_only_dropped(self):
        self.assertFalse(self.validator.validate("   \t  "))

    def test_vague_criterion_dropped(self):
        self.assertFalse(self.validator.validate("Neugier ist gut"))

    def test_short_criterion_dropped(self):
        self.assertFalse(self.validator.validate("WENN XY"))

    def test_m3_enforcement_in_gate(self):
        # M3: Probe ohne Kriterium -> DROP_NOISE, 100% der Faelle.
        from contract_loader import load_contract
        from state_machine import DROP_NOISE, ProbeRequest, CuriosityGate
        contract = load_contract(os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "gate_contract.yaml"))
        gate = CuriosityGate(contract)
        base = dict(probe_id="F-1", mode="REPRO_CHECK", delta_u=0.30,
                    efe_cost=0.10, artifact_hash="art-f1", witness={"seg": "MATCH"},
                    delta_h_real=0.2, entropy_signal=0.8, stall_cycles=0)
        cases = ["", None, "kein Kriterium", "Neugier ist gut"]
        for criterion in cases:
            req = ProbeRequest(falsification_criterion=criterion, **base)
            d = gate.decide(req)
            self.assertEqual(d.terminal_state, DROP_NOISE,
                             f"Kriterium {criterion!r} wurde nicht gedroppt")
        self.assertTrue(all(True for _ in cases))              # 4/4 -> 100%


if __name__ == "__main__":
    unittest.main()
