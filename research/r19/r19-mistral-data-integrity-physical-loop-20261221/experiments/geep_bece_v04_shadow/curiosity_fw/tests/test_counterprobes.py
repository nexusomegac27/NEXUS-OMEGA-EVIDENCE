# -*- coding: utf-8 -*-
"""tests.test_counterprobes — Synthetische Gegenproben CX1, CX2, NOISY_TV_STALL, DRAIN_TIMEOUT.

Quelle: R31-Gegenbeweise (CX1/CX2) und R4-Laufzeitprobleme (VC55) aus dem
kanonischen Verlauf. Kein Netzwerk, keine ADB, kein Hostinger — rein synthetisch.
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from contract_loader import load_contract, validate_contract
from pipeline import run_fixture
from state_machine import HOLD_QUARANTINE, ProbeRequest, CuriosityGate
from witness import cross_witness_check, normalize_witness, WitnessError

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def contract():
    full = load_contract(os.path.join(ROOT, "gate_contract.yaml"))
    validate_contract(full)  # Fail-Closed bei Pflichtfeld-/Versionsfehlern
    return full


def request(**overrides):
    base = dict(
        probe_id="CX-0", mode="COUNTEREXAMPLE_SEEK", delta_u=0.35,
        efe_cost=0.10, falsification_criterion="WENN der Gegenprobe-Hash identisch bleibt, ist die Drift-Hypothese widerlegt.",
        artifact_hash="art-cx0", witness={"seg": "MATCH"}, delta_h_real=0.30,
        entropy_signal=0.80, stall_cycles=0, drain_deadline_hit=False,
        requested_action="DRAFT",
    )
    base.update(overrides)
    return ProbeRequest(**base)


class TestCounterprobes(unittest.TestCase):

    def setUp(self):
        self.gate = CuriosityGate(contract())

    # --- CX1: teilweise kompromittierter Empfaenger -> kein GREEN -----------
    def test_cx1_mismatch_blocks_commit(self):
        d = self.gate.decide(request(witness={"seg_a": "MATCH", "seg_b": "MISMATCH"}))
        self.assertEqual(d.terminal_state, HOLD_QUARANTINE)
        self.assertEqual(d.outcome, "NO_GREEN_CX1")

    def test_cx1_unknown_blocks_commit(self):
        d = self.gate.decide(request(witness={"seg_a": "MATCH", "seg_b": "UNKNOWN"}))
        self.assertEqual(d.terminal_state, HOLD_QUARANTINE)

    def test_cx1_never_green_even_with_majority(self):
        # Mehrheits-Abkuerzung ist verboten: 2 MATCH + 1 MISMATCH bleibt kein GREEN.
        self.assertEqual(cross_witness_check(
            {"a": "MATCH", "b": "MATCH", "c": "MISMATCH"}), "NO_GREEN_CX1")

    # --- CX2: leere Zielmenge -> kein GREEN ----------------------------------
    def test_cx2_empty_target_set_blocks_commit(self):
        self.assertEqual(cross_witness_check({}), "NO_GREEN_CX2")
        d = self.gate.decide(request(witness={}))
        self.assertEqual(d.terminal_state, HOLD_QUARANTINE)
        self.assertEqual(d.outcome, "NO_GREEN_CX2")

    def test_cx2_none_witness_blocks_commit(self):
        d = self.gate.decide(request(witness=None))
        self.assertEqual(d.terminal_state, HOLD_QUARANTINE)

    # --- NOISY_TV_STALL: wiederholter UNKNOWN ohne neuen Gewinn --------------
    def test_noisy_tv_stall_fixture_locks_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_fixture(os.path.join(ROOT, "gate_contract.yaml"),
                                 os.path.join(ROOT, "fixtures", "noisy_tv.jsonl"),
                                 os.path.join(tmp, "ledger.jsonl"))
        self.assertTrue(result["all_ok"])
        self.assertEqual(result["lines"][3]["outcome"], "NOISY_TV_STALL")
        self.assertTrue(all(l["terminal_state"] == HOLD_QUARANTINE
                            for l in result["lines"]))

    # --- DRAIN_TIMEOUT: sofortiger Abbruch, kein Hot-Path-Eingriff -----------
    def test_drain_timeout_immediate_abort(self):
        d = self.gate.decide(request(drain_deadline_hit=True))
        self.assertEqual(d.terminal_state, HOLD_QUARANTINE)
        self.assertEqual(d.outcome, "DRAIN_TIMEOUT_HARD_ABORT")
        self.assertEqual(len(d.route), 2)  # OBSERVE_GAP -> HOLD_QUARANTINE (sofort)

    def test_drain_timeout_fixture_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_fixture(os.path.join(ROOT, "gate_contract.yaml"),
                                 os.path.join(ROOT, "fixtures", "montezuma.jsonl"),
                                 os.path.join(tmp, "ledger.jsonl"))
        self.assertEqual(result["lines"][4]["outcome"], "DRAIN_TIMEOUT_HARD_ABORT")
        self.assertTrue(result["all_ok"])

    # --- Witness-Fail-Closed-Ergaenzungen ------------------------------------
    def test_invalid_witness_state_raises(self):
        with self.assertRaises(WitnessError):
            normalize_witness({"seg": "SELF_DECLARED_GREEN"})


if __name__ == "__main__":
    unittest.main()
