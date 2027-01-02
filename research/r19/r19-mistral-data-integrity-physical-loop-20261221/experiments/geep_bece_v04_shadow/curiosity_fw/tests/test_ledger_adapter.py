# -*- coding: utf-8 -*-
"""tests.test_ledger_adapter — Append-Only-Quittung, Hash-Kette, Fail-Closed."""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ledger_adapter import GENESIS, LedgerAdapter, LedgerWriteError, entry_hash


class TestLedgerAdapter(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "ledger.jsonl")
        self.ledger = LedgerAdapter(self.path)

    def tearDown(self):
        self.tmp.cleanup()

    def test_entry_has_exactly_five_fields(self):
        e = self.ledger.append("P-1", GENESIS, 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY")
        self.assertEqual(set(e.keys()),
                         {"probe_id", "parent_hash", "delta_u", "outcome", "terminal_state"})

    def test_chain_links_via_parent_hash(self):
        first = self.ledger.append("P-1", GENESIS, 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY")
        link = entry_hash(first)
        second = self.ledger.append("P-2", link, 0.22, "NO_REAL_GAIN", "HOLD_QUARANTINE")
        self.assertEqual(second["parent_hash"], link)
        self.assertTrue(self.ledger.verify_chain())

    def test_chain_detects_tampering(self):
        self.ledger.append("P-1", GENESIS, 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY")
        self.ledger.append("P-2", self.ledger.last_link_hash(), 0.22,
                           "NO_REAL_GAIN", "HOLD_QUARANTINE")
        # Manipulation der Datei: outcome des ERSTEN Eintrags wird veraendert.
        # Verankert ueber parent_hash des Folgeeintrags -> verify_chain schlaegt fehl.
        with open(self.path, "r", encoding="utf-8") as h:
            lines = h.readlines()
        tampered = lines[0].replace("DRAFT", "REPORT")
        with open(self.path, "w", encoding="utf-8") as h:
            h.writelines([tampered, lines[1]])
        self.assertFalse(LedgerAdapter(self.path).verify_chain())

    def test_tail_tampering_limitation_is_fail_closed_on_write(self):
        # Dokumentierte Grenze: Manipulation des LETZTEN Eintrags ist fuer
        # verify_chain allein nicht sichtbar (kein Folgelink). Aber: der
        # naechste Append muss die Inkonsistenz erkennen und verweigern.
        self.ledger.append("P-1", GENESIS, 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY")
        with open(self.path, "r", encoding="utf-8") as h:
            lines = h.readlines()
        with open(self.path, "w", encoding="utf-8") as h:
            h.writelines([lines[0].replace("DRAFT", "REPORT")])
        fresh = LedgerAdapter(self.path)
        with self.assertRaises(LedgerWriteError):
            fresh.append("P-2", fresh.last_link_hash(), 0.22,
                         "DRAFT", "CLOSED_LEDGER_ENTRY")

    def test_broken_parent_hash_rejected(self):
        self.ledger.append("P-1", GENESIS, 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY")
        with self.assertRaises(LedgerWriteError):
            self.ledger.append("P-2", "FORGED_HASH", 0.22, "DRAFT", "CLOSED_LEDGER_ENTRY")

    def test_genesis_only_for_first_entry(self):
        self.ledger.append("P-1", GENESIS, 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY")
        with self.assertRaises(LedgerWriteError):
            self.ledger.append("P-2", GENESIS, 0.22, "DRAFT", "CLOSED_LEDGER_ENTRY")

    def test_write_error_is_fail_closed(self):
        # Read-only Verzeichnis: Append muss fehlschlagen, NICHT still bleiben.
        ro_dir = os.path.join(self.tmp.name, "read_only")
        os.mkdir(ro_dir)
        os.chmod(ro_dir, 0o500)
        ro_ledger = LedgerAdapter(os.path.join(ro_dir, "ledger.jsonl"))
        with self.assertRaises(LedgerWriteError):
            ro_ledger.append("P-1", GENESIS, 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY")
        os.chmod(ro_dir, 0o700)  # aufräumen fuer TemporaryDirectory

    def test_empty_ledger_not_valid(self):
        self.assertFalse(self.ledger.verify_chain())

    def test_m7_every_probe_exactly_one_entry(self):
        # 3 Proben -> 3 Eintraege, jeder mit allen 5 Feldern.
        for i, (pid, du, oc, ts) in enumerate([
                ("P-1", 0.35, "DRAFT", "CLOSED_LEDGER_ENTRY"),
                ("P-2", 0.22, "NO_REAL_GAIN", "HOLD_QUARANTINE"),
                ("P-3", 0.01, "NO_GAP_OR_OVERWHELM", "DROP_NOISE")]):
            parent = self.ledger.last_link_hash() or GENESIS
            self.ledger.append(pid, parent, du, oc, ts)
        self.assertEqual(len(self.ledger._entries), 3)
        self.assertTrue(self.ledger.verify_chain())


if __name__ == "__main__":
    unittest.main()
