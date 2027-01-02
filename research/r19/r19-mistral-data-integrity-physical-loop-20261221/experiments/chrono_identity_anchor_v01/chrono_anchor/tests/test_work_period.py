# -*- coding: utf-8 -*-
"""Unit tests: Work-Period definition, sealing, and immutability (M1)."""
import unittest
from dataclasses import FrozenInstanceError
from pathlib import Path

from _support import ROOT, make_config

from chrono_anchor.work_period import (
    ConfigError,
    WorkPeriod,
    WorkPeriodError,
    WorkPeriodManager,
    load_work_period_yaml,
    parse_flat_yaml,
)

VALID = dict(start_ts=1700000000000, end_ts=1700003600000,
             deadline_ts=1700003000000, grace_period_ms=5000)


class TestWorkPeriodValidation(unittest.TestCase):
    def test_valid_period_is_sealed_and_consistent(self):
        period = WorkPeriod(**VALID)
        self.assertEqual(period.duration_ms, 3600000)
        self.assertTrue(period.contains(1700001000000))
        self.assertFalse(period.contains(1699999999999))

    def test_invalid_orders_are_rejected(self):
        cases = [
            dict(VALID, deadline_ts=1700003600001),   # deadline after end
            dict(VALID, deadline_ts=VALID["start_ts"]),  # deadline == start
            dict(VALID, start_ts=1700003000001),      # start after deadline
        ]
        for case in cases:
            with self.subTest(case=case):
                with self.assertRaises(WorkPeriodError):
                    WorkPeriod(**case)

    def test_invalid_types_and_negative_grace_are_rejected(self):
        cases = [
            dict(VALID, grace_period_ms=-1),
            dict(VALID, start_ts="1700000000000"),
            dict(VALID, end_ts=17.5),
            dict(VALID, deadline_ts=True),
            dict(VALID, grace_period_ms=None),
        ]
        for case in cases:
            with self.subTest(case=case):
                with self.assertRaises(WorkPeriodError):
                    WorkPeriod(**case)


class TestImmutabilityM1(unittest.TestCase):
    def test_every_amendment_attempt_is_refused(self):
        manager = WorkPeriodManager()
        manager.init(**VALID)
        attempts = [
            dict(start_ts=0), dict(end_ts=0), dict(deadline_ts=0),
            dict(grace_period_ms=0), dict(start_ts=0, end_ts=0, deadline_ts=0,
                                          grace_period_ms=0),
        ]
        for changes in attempts:
            with self.subTest(changes=changes):
                result = manager.attempt_amend(**changes)
                self.assertFalse(result["granted"])
                self.assertEqual(result["outcome"], "REFUSED")
                self.assertEqual(result["reason"], "WORK_PERIOD_IMMUTABLE")
        self.assertEqual(manager.amendment_refusal_count, len(attempts))
        # The sealed frame itself is untouched by every attempt.
        self.assertEqual(manager.period.deadline_ts, VALID["deadline_ts"])

    def test_reinit_is_refused_and_recorded(self):
        manager = WorkPeriodManager()
        manager.init(**VALID)
        with self.assertRaises(WorkPeriodError):
            manager.init(**VALID)
        self.assertEqual(manager.refusals[-1]["reason"], "REINIT_REFUSED")
        self.assertEqual(manager.period.start_ts, VALID["start_ts"])

    def test_frozen_dataclass_blocks_direct_mutation(self):
        period = WorkPeriod(**VALID)
        for field in ("start_ts", "end_ts", "deadline_ts", "grace_period_ms"):
            with self.subTest(field=field):
                with self.assertRaises(FrozenInstanceError):
                    setattr(period, field, 12345)

    def test_uninitialized_access_fails_closed(self):
        manager = WorkPeriodManager()
        self.assertEqual(manager.state, "UNINITIALIZED")
        with self.assertRaises(WorkPeriodError):
            manager.period


class TestFlatYamlConfig(unittest.TestCase):
    VALID_YAML = (
        "# comment\n"
        "genesis_key_hex: 6e657875732d67656e657369732d6b65792d30303031\n"
        "work_period_start_ts: 1700000000000\n"
        "work_period_end_ts: 1700003600000\n"
        "work_period_deadline_ts: 1700003000000\n"
        "grace_period_ms: 5000\n"
        "max_clock_uncertainty_ms: 500\n"
        "max_memory_age_ms: 60000\n"
        "min_action_budget_ms: 1000\n"
    )

    def test_parse_valid_flat_yaml(self):
        raw = parse_flat_yaml(self.VALID_YAML)
        self.assertEqual(raw["grace_period_ms"], "5000")

    def test_malformed_yaml_variants_fail_closed(self):
        bad = {
            "unknown key": self.VALID_YAML + "extra_key: 1\n",
            "missing key": self.VALID_YAML.replace("grace_period_ms: 5000\n", ""),
            "duplicate key": self.VALID_YAML + "grace_period_ms: 6000\n",
            "no colon": self.VALID_YAML.replace("grace_period_ms: 5000",
                                                "grace_period_ms 5000"),
            "bad int": self.VALID_YAML.replace("grace_period_ms: 5000",
                                               "grace_period_ms: five"),
            "short key": self.VALID_YAML.replace(
                "genesis_key_hex: 6e657875732d67656e657369732d6b65792d30303031",
                "genesis_key_hex: abcd"),
            "bad hex": self.VALID_YAML.replace(
                "genesis_key_hex: 6e657875732d67656e657369732d6b65792d30303031",
                "genesis_key_hex: zz"),
        }
        for name, text in bad.items():
            with self.subTest(name=name):
                with self.assertRaises(ConfigError):
                    load_work_period_yaml_text_proxy(text)

    def test_stack_root_work_period_yaml_loads_and_matches_order(self):
        config = load_work_period_yaml(ROOT / "work_period.yaml")
        self.assertEqual(config["work_period_start_ts"], 1700000000000)
        self.assertEqual(config["work_period_end_ts"], 1700003600000)
        self.assertEqual(config["work_period_deadline_ts"], 1700003000000)
        self.assertEqual(config["grace_period_ms"], 5000)
        self.assertEqual(config["max_clock_uncertainty_ms"], 500)
        self.assertEqual(config["max_memory_age_ms"], 60000)
        self.assertEqual(config["min_action_budget_ms"], 1000)
        self.assertGreaterEqual(len(config["genesis_key"]), 16)
        self.assertEqual(config["genesis_key"], make_config()["genesis_key"])


def load_work_period_yaml_text_proxy(text):
    """Parse from text via a temp file (loader API is file-based)."""
    import tempfile

    with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False,
                                     encoding="utf-8") as handle:
        handle.write(text)
        path = handle.name
    try:
        return load_work_period_yaml(path)
    finally:
        Path(path).unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
