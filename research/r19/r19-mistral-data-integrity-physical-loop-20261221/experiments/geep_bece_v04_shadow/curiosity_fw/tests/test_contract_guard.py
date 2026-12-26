# -*- coding: utf-8 -*-
"""tests.test_contract_guard — Contract-Integritaet v0.4 (R0-Vorlauf-Findings).

1. Abwesenheit von fallback_on_unsupported (Finding 1).
2. Version 0.4 mit epistemic_compass-Pflichtblock (kein stiller Schema-Bruch).
3. 0o500-Schreibbit wird vom Adapter selbst fail-closed durchgesetzt, auch unter
   uid 0 (Finding 2) — stat-basiert, weil root OS-Rechte umgeht.
Kein Netzwerk, keine ADB, rein synthetisch.
"""
import copy
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from contract_loader import ContractSyntaxError, load_contract, validate_contract
from ledger_adapter import LedgerAdapter, LedgerWriteError, entry_hash

FW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTRACT_PATH = os.path.join(FW, "gate_contract.yaml")


class TestFallbackAbsence(unittest.TestCase):

    def test_fallback_on_unsupported_is_removed(self):
        contract = load_contract(CONTRACT_PATH)
        fail_closed = contract["curiosity_gate"]["fail_closed"]
        # Finding 1: nur on_unsupported_action REFUSED_THEN_HOLD_QUARANTINE; kein Legacy-Lesepfad.
        self.assertNotIn("fallback_on_unsupported", fail_closed)
        self.assertNotIn("fallback_on_unsupported", contract["curiosity_gate"])
        self.assertEqual(fail_closed["on_unsupported_action"],
                         "REFUSED_THEN_HOLD_QUARANTINE")

    def test_loader_rejects_reintroduced_fallback(self):
        contract = load_contract(CONTRACT_PATH)
        tampered = copy.deepcopy(contract)
        tampered["curiosity_gate"]["fail_closed"]["fallback_on_unsupported"] = \
            "LEGACY_CANONICAL_READER"
        with self.assertRaises(ContractSyntaxError):
            validate_contract(tampered)


class TestVersionPolicy(unittest.TestCase):

    def test_v04_accepted_with_compass_block(self):
        contract = load_contract(CONTRACT_PATH)
        self.assertEqual(contract["curiosity_gate"]["version"], "0.4")
        validate_contract(contract)  # darf nicht werfen

    def test_v04_without_compass_block_rejected(self):
        contract = load_contract(CONTRACT_PATH)
        tampered = copy.deepcopy(contract)
        del tampered["epistemic_compass"]
        with self.assertRaises(ContractSyntaxError):
            validate_contract(tampered)

    def test_unknown_version_rejected(self):
        contract = load_contract(CONTRACT_PATH)
        tampered = copy.deepcopy(contract)
        tampered["curiosity_gate"]["version"] = "9.9"
        with self.assertRaises(ContractSyntaxError):
            validate_contract(tampered)


class TestWriteBitFailClosed(unittest.TestCase):

    def test_existing_file_0o500_refused_even_as_root(self):
        tmp = tempfile.TemporaryDirectory()
        try:
            path = os.path.join(tmp.name, "ledger.jsonl")
            ledger = LedgerAdapter(path)
            first = ledger.append("P-1", "GENESIS", 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY")
            os.chmod(path, 0o500)
            # Korrekter Kettenlink: die einzige Moeglichkeit zum Scheitern ist das
            # fehlende Schreibbit — auch unter uid 0 (root umgeht OS-Rechte).
            with self.assertRaises(LedgerWriteError):
                ledger.append("P-2", entry_hash(first), 0.10, "DRAFT",
                              "CLOSED_LEDGER_ENTRY")
        finally:
            os.chmod(path, 0o700)
            tmp.cleanup()

    def test_directory_0o500_refused_for_new_file(self):
        tmp = tempfile.TemporaryDirectory()
        try:
            sub = os.path.join(tmp.name, "ro")
            os.mkdir(sub)
            os.chmod(sub, 0o500)
            ledger = LedgerAdapter(os.path.join(sub, "ledger.jsonl"))
            with self.assertRaises(LedgerWriteError):
                ledger.append("P-1", "GENESIS", 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY")
        finally:
            os.chmod(sub, 0o700)
            tmp.cleanup()


if __name__ == "__main__":
    unittest.main()
