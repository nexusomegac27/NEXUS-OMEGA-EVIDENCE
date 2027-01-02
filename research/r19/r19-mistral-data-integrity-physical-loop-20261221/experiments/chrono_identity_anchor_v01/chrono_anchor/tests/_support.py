# -*- coding: utf-8 -*-
"""Shared test support: deterministic config, stack factory, path handling."""
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

GENESIS_KEY = b"nexus-genesis-key-0001"
GENESIS_KEY_HEX = "6e657875732d67656e657369732d6b65792d30303031"

BASE_CONFIG = {
    "genesis_key": GENESIS_KEY,
    "work_period_start_ts": 1700000000000,
    "work_period_end_ts": 1700003600000,
    "work_period_deadline_ts": 1700003000000,
    "grace_period_ms": 5000,
    "max_clock_uncertainty_ms": 500,
    "max_memory_age_ms": 60000,
    "min_action_budget_ms": 1000,
}


def make_config(**overrides):
    config = dict(BASE_CONFIG)
    config.update(overrides)
    return config


def make_stack(tmp_dir, **overrides):
    """Deterministic stack with a ScriptedTimeSource at a known 'now'."""
    from chrono_anchor import ChronoStack, ScriptedTimeSource

    source = ScriptedTimeSource(
        monotonic_ns=int(overrides.pop("monotonic_ns", 1_000_000_000)),
        wall_clock_ms=int(overrides.pop("wall_clock_ms", 1700000100000)),
        uncertainty_ms=int(overrides.pop("uncertainty_ms", 0)),
    )
    ledger_name = overrides.pop("ledger_name", "ledger.jsonl")
    stack = ChronoStack.from_config(make_config(**overrides),
                                    Path(tmp_dir) / ledger_name,
                                    time_source=source)
    return stack, source


def tamper_timestamp(ts, field, value):
    """Return a manipulated copy of an atomic timestamp (negative tests)."""
    return ts._replace(**{field: value})


__all__ = ["BASE_CONFIG", "GENESIS_KEY", "GENESIS_KEY_HEX", "ROOT",
           "make_config", "make_stack", "tamper_timestamp"]

if __name__ == "__main__":  # pragma: no cover
    raise SystemExit("test support module — import only")
