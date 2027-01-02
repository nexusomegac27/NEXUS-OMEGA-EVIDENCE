# -*- coding: utf-8 -*-
"""Work-Period definition for CHRONO_IDENTITY_ANCHOR v0.1 (C1_IMPLEMENTATION_PROTOTYPE).

A work period is the explicit, immutable time frame in which the agent works:
``start_ts``, ``end_ts``, ``deadline_ts`` (wall-clock ms) and
``grace_period_ms``.  After INIT the frame is sealed: every amendment attempt
is refused (metric M1).  Fail-closed: invalid frames are rejected, never
repaired.
"""
from __future__ import annotations

from dataclasses import dataclass, FrozenInstanceError
from pathlib import Path
from typing import Dict, Optional

REQUIRED_YAML_KEYS = (
    "genesis_key_hex",
    "grace_period_ms",
    "max_clock_uncertainty_ms",
    "max_memory_age_ms",
    "min_action_budget_ms",
    "work_period_deadline_ts",
    "work_period_end_ts",
    "work_period_start_ts",
)


class WorkPeriodError(RuntimeError):
    """Work-period construction or access violated the fail-closed contract."""


class ConfigError(RuntimeError):
    """work_period.yaml (flat subset) is malformed, incomplete, or unknown."""


def _valid_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


@dataclass(frozen=True)
class WorkPeriod:
    """Immutable work-period frame; frozen after construction (M1, hard part)."""

    start_ts: int
    end_ts: int
    deadline_ts: int
    grace_period_ms: int

    def __post_init__(self) -> None:
        for name in ("start_ts", "end_ts", "deadline_ts", "grace_period_ms"):
            if not _valid_int(getattr(self, name)):
                raise WorkPeriodError(name.upper() + "_INVALID")
        if self.grace_period_ms < 0:
            raise WorkPeriodError("GRACE_PERIOD_NEGATIVE")
        if not (self.start_ts < self.deadline_ts <= self.end_ts):
            raise WorkPeriodError("WORK_PERIOD_ORDER_INVALID")

    @property
    def duration_ms(self) -> int:
        return self.end_ts - self.start_ts

    def contains(self, wall_clock_ms: int) -> bool:
        return self.start_ts <= wall_clock_ms <= self.end_ts


class WorkPeriodManager:
    """Seals the work period at INIT and refuses every later amendment (M1)."""

    def __init__(self) -> None:
        self._period: Optional[WorkPeriod] = None
        self.refusals = []

    @property
    def state(self) -> str:
        return "SEALED" if self._period is not None else "UNINITIALIZED"

    @property
    def period(self) -> WorkPeriod:
        if self._period is None:
            raise WorkPeriodError("WORK_PERIOD_NOT_INITIALIZED")
        return self._period

    @property
    def amendment_refusal_count(self) -> int:
        return len(self.refusals)

    def init(self, start_ts: int, end_ts: int, deadline_ts: int,
             grace_period_ms: int) -> WorkPeriod:
        """Create and seal the frame; a second init is refused (fail-closed)."""
        if self._period is not None:
            self._record("REINIT_REFUSED", ["start_ts", "end_ts", "deadline_ts", "grace_period_ms"])
            raise WorkPeriodError("WORK_PERIOD_ALREADY_SEALED")
        self._period = WorkPeriod(start_ts, end_ts, deadline_ts, grace_period_ms)
        return self._period

    def attempt_amend(self, **changes) -> Dict[str, object]:
        """Explicit amendment attempt on a sealed frame: always REFUSED (M1)."""
        self._record("WORK_PERIOD_IMMUTABLE", sorted(changes))
        return dict(self.refusals[-1])

    def _record(self, reason: str, attempted_fields) -> None:
        self.refusals.append({
            "granted": False,
            "outcome": "REFUSED",
            "reason": reason,
            "attempted_fields": list(attempted_fields),
            "state": self.state,
        })


def parse_flat_yaml(text: str) -> Dict[str, str]:
    """Parse the flat ``key: value`` YAML subset used by work_period.yaml.

    Strict and fail-closed: unknown keys, duplicates, malformed lines, and
    missing keys raise ConfigError.  Inline ``#`` comments are stripped (the
    known keys carry no ``#`` inside values).
    """
    raw: Dict[str, str] = {}
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.split("#", 1)[0].strip()
        if not stripped:
            continue
        if ":" not in stripped:
            raise ConfigError("YAML_LINE_INVALID:%d" % lineno)
        key, _, value = stripped.partition(":")
        key, value = key.strip(), value.strip()
        if not key or not value:
            raise ConfigError("YAML_KEY_OR_VALUE_EMPTY:%d" % lineno)
        if key in raw:
            raise ConfigError("YAML_DUPLICATE_KEY:%s" % key)
        raw[key] = value
    unknown = sorted(set(raw) - set(REQUIRED_YAML_KEYS))
    if unknown:
        raise ConfigError("YAML_UNKNOWN_KEYS:" + ",".join(unknown))
    missing = sorted(set(REQUIRED_YAML_KEYS) - set(raw))
    if missing:
        raise ConfigError("YAML_MISSING_KEYS:" + ",".join(missing))
    return raw


def load_work_period_yaml(path) -> Dict[str, object]:
    """Load work_period.yaml into a validated config dict (fail-closed)."""
    text = Path(path).read_text(encoding="utf-8")
    raw = parse_flat_yaml(text)
    ints: Dict[str, int] = {}
    for key in REQUIRED_YAML_KEYS:
        if key == "genesis_key_hex":
            continue
        try:
            ints[key] = int(raw[key], 10)
        except ValueError as exc:
            raise ConfigError("YAML_INT_INVALID:%s" % key) from exc
        if ints[key] < 0:
            raise ConfigError("YAML_INT_NEGATIVE:%s" % key)
    try:
        genesis_key = bytes.fromhex(raw["genesis_key_hex"])
    except ValueError as exc:
        raise ConfigError("GENESIS_KEY_HEX_INVALID") from exc
    if len(genesis_key) < 16:
        raise ConfigError("GENESIS_KEY_TOO_SHORT")
    return {"genesis_key": genesis_key, **ints}


__all__ = [
    "ConfigError",
    "FrozenInstanceError",
    "REQUIRED_YAML_KEYS",
    "WorkPeriod",
    "WorkPeriodError",
    "WorkPeriodManager",
    "load_work_period_yaml",
    "parse_flat_yaml",
]
