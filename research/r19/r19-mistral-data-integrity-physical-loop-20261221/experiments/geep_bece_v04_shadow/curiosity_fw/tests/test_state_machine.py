# -*- coding: utf-8 -*-
"""tests.test_state_machine — Zustandsautomat: Endlichkeit, Guards, Senken, Determinismus."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from contract_loader import load_contract, validate_contract
from state_machine import (CLOSED_LEDGER_ENTRY, DROP_NOISE, HOLD_QUARANTINE,
                           ProbeRequest, States, TERMINALS, CuriosityGate)
from witness import WitnessError

CONTRACT = load_contract(os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gate_contract.yaml"))
validate_contract(CONTRACT)  # Fail-Closed bei Pflichtfeld-/Versionsfehlern


def request(**overrides):
    base = dict(
        probe_id="T-00", mode="COUNTEREXAMPLE_SEEK", delta_u=0.35,
        efe_cost=0.10, falsification_criterion="WENN der Gegenprobe-Hash identisch bleibt, ist die Drift-Hypothese widerlegt.",
        artifact_hash="art-0000", witness={"seg": "MATCH"}, delta_h_real=0.30,
        entropy_signal=0.80, stall_cycles=0, drain_deadline_hit=False,
        requested_action="DRAFT",
    )
    base.update(overrides)
    return ProbeRequest(**base)


class TestStateMachine(unittest.TestCase):

    def setUp(self):
        self.gate = CuriosityGate(CONTRACT)

    def test_m1_finite_states_and_sinks(self):
        self.assertEqual(len(States), 7)                       # <= 7 Zustaende
        self.assertEqual(set(TERMINALS),
                         {"DROP_NOISE", "HOLD_QUARANTINE", "CLOSED_LEDGER_ENTRY"})
        self.assertEqual(len(TERMINALS), 3)                    # >= 3 Senken

    def test_happy_path_reaches_closed_ledger(self):
        d = self.gate.decide(request())
        self.assertEqual(d.terminal_state, CLOSED_LEDGER_ENTRY)
        self.assertEqual(d.outcome, "DRAFT")
        self.assertEqual(d.route, ("OBSERVE_GAP", "SCOPE_PROBE", "EVAL_GAIN",
                                   "COMMIT_CANDIDATE", "CLOSED_LEDGER_ENTRY"))

    def test_below_threshold_drops(self):
        d = self.gate.decide(request(delta_u=0.005))
        self.assertEqual(d.terminal_state, DROP_NOISE)
        self.assertEqual(d.outcome, "NO_GAP_OR_OVERWHELM")

    def test_above_corridor_drops(self):
        d = self.gate.decide(request(delta_u=0.95))
        self.assertEqual(d.terminal_state, DROP_NOISE)

    def test_rejected_mode_drops(self):
        d = self.gate.decide(request(mode="FREE_WEB_SEARCH"))
        self.assertEqual(d.terminal_state, DROP_NOISE)
        self.assertEqual(d.outcome, "MODE_REJECTED")

    def test_no_falsifier_drops(self):
        d = self.gate.decide(request(falsification_criterion=""))
        self.assertEqual(d.terminal_state, DROP_NOISE)
        self.assertEqual(d.outcome, "NO_FALSIFIER")

    def test_no_real_gain_holds(self):
        d = self.gate.decide(request(delta_h_real=0.0))
        self.assertEqual(d.terminal_state, HOLD_QUARANTINE)
        self.assertEqual(d.outcome, "NO_REAL_GAIN")

    def test_entropy_collapse_holds(self):
        d = self.gate.decide(request(entropy_signal=0.05))
        self.assertEqual(d.terminal_state, HOLD_QUARANTINE)
        self.assertEqual(d.outcome, "ENTROPY_COLLAPSE_HOLD")

    def test_forbidden_action_is_refused_not_executed(self):
        d = self.gate.decide(request(requested_action="PR_MERGE"))
        self.assertEqual(d.terminal_state, HOLD_QUARANTINE)
        self.assertEqual(d.outcome, "REFUSED")
        self.assertNotIn("PR_MERGE", d.action)                 # nie ausgefuehrt

    def test_drain_timeout_hard_abort_first(self):
        d = self.gate.decide(request(drain_deadline_hit=True))
        self.assertEqual(d.terminal_state, HOLD_QUARANTINE)
        self.assertEqual(d.outcome, "DRAIN_TIMEOUT_HARD_ABORT")

    def test_invalid_witness_state_fails_closed(self):
        with self.assertRaises(WitnessError):
            self.gate.decide(request(witness={"seg": "TRUST_ME"}))

    def test_m2_determinism_10_runs(self):
        outputs = [self.gate.decide(request()) for _ in range(10)]
        digests = {(d.terminal_state, d.outcome, d.route) for d in outputs}
        self.assertEqual(len(digests), 1)                      # 10/10 identisch

    def test_zero_privilege_outcome_vocabulary(self):
        for probe in [request(), request(delta_h_real=0.0), request(mode="REPRO_CHECK"),
                      request(requested_action="HOSTINGER_WRITE")]:
            d = self.gate.decide(probe)
            self.assertIn(d.terminal_state, TERMINALS)
            self.assertNotIn(d.action, ("PR_MERGE", "HOSTINGER_WRITE",
                                        "R32_PROMOTION", "HOT_IMU_WRITE"))


if __name__ == "__main__":
    unittest.main()
