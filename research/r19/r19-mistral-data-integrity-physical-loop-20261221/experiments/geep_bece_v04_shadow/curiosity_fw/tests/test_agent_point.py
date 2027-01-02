# -*- coding: utf-8 -*-
"""tests.test_agent_point — Read-Permit-Contract des Agent-Punkts (R0-Findings).

open_permit -> AUTHORIZED_ONE_READ (einmalig, Closed Vocabulary);
close_permit -> SELF_CERTIFIED_GAIN_REJECTED mit acceptance=NOT_GRANTED,
independence=SELF_REPORTED. Kein Netzwerk, keine ADB, rein synthetisch.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent_point import (ACCEPTANCE, AgentPoint, AgentPointError, CLOSE_OUTCOME,
                         INDEPENDENCE, PERMIT_OPEN, PERMIT_REFUSED)

TARGETS = {"hash-t1", "hash-t2"}


class TestAgentPoint(unittest.TestCase):

    def setUp(self):
        self.point = AgentPoint(TARGETS)

    def test_open_permit_authorized_one_read(self):
        permit = self.point.open_permit("hash-t1")
        self.assertTrue(permit.granted)
        self.assertEqual(permit.state, PERMIT_OPEN)
        self.assertEqual(permit.reads_left, 1)
        self.assertEqual(permit.consume(), "hash-t1")
        self.assertEqual(permit.state, "CONSUMED")

    def test_open_permit_out_of_scope_refused(self):
        permit = self.point.open_permit("hash-unknown")
        self.assertFalse(permit.granted)
        self.assertEqual(permit.state, PERMIT_REFUSED)
        self.assertEqual(self.point.open_count(), 0)

    def test_permit_is_single_use(self):
        permit = self.point.open_permit("hash-t1")
        permit.consume()
        with self.assertRaises(AgentPointError):
            permit.consume()  # zweiter Lesezugriff ist defekt
        again = self.point.open_permit("hash-t1")  # zweiter Permit fuer Ziel: REFUSED
        self.assertFalse(again.granted)

    def test_close_permit_rejects_self_certified_gain(self):
        permit = self.point.open_permit("hash-t2")
        record = self.point.close_permit(permit, {"gain": 0.42})
        self.assertEqual(record["outcome"], CLOSE_OUTCOME)
        self.assertEqual(record["acceptance"], ACCEPTANCE)
        self.assertEqual(record["independence"], INDEPENDENCE)

    def test_close_permit_does_not_touch_witness(self):
        permit = self.point.open_permit("hash-t2")
        record = self.point.close_permit(permit, {"witness": {"t1": "MISMATCH"}})
        # Selbstdeklaration erzeugt kein MATCH; Witness-Spiegel nur gespiegelt.
        self.assertEqual(record["witness"], {"t1": "MISMATCH"})
        self.assertNotIn("MATCH", record["witness"].values())
        self.assertNotEqual(record["outcome"], "MATCH")

    def test_compass_lane_does_not_alter_permits(self):
        # Strikte Kopplung (ADR-004): Compass-Lane bleibt Vorschlag; Permit-Entscheidungen
        # sind identisch, egal welche Lane der Router empfiehlt.
        from epistemic_compass import CompassCase, EpistemicCompass
        compass = EpistemicCompass()
        verdict = compass.route(CompassCase(probe_id="AP-1", age_days=10, citations=0,
                                            field_median_citations=50,
                                            explicit_refutation_criteria=True,
                                            has_hash=True, scope_boundaries=True))
        lane = verdict["recommended_lane"]
        permit = self.point.open_permit("hash-t1")
        record = self.point.close_permit(permit, {"gain": 0.9})
        self.assertEqual(lane, "NOVEL_LOW_CITE_SANDBOX")  # Empfehlung existiert...
        self.assertEqual(record["outcome"], CLOSE_OUTCOME)  # ...und aendert NICHTS.
        self.assertEqual(record["acceptance"], "NOT_GRANTED")


if __name__ == "__main__":
    unittest.main()
