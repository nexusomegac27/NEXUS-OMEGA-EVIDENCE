# -*- coding: utf-8 -*-
"""CHRONO_IDENTITY_ANCHOR v0.1 — the atomic agent clock as temporal orientation.

Prototype status: C1_IMPLEMENTATION_PROTOTYPE.  No production, effectiveness,
gate-release, or field claim is made by this package.  Zero-privilege: no
module in this package performs network I/O, subprocess execution, or any
action outside READ_ONLY coordination on local synthetic files.
"""
from .atomic_clock import (
    CHAIN_DOMAIN,
    GENESIS_HASH,
    AtomicClock,
    AtomicClockError,
    ScriptedTimeSource,
    SystemTimeSource,
    TimeSource,
    Timestamp,
    chain_input,
)
from .anchor_registry import AnchorError, AnchorRegistry
from .budget_guard import BudgetGuard
from .geep_integration import (
    ALLOWED_ACTIONS,
    FORBIDDEN_ACTIONS,
    TERMINAL_SINKS,
    ChronoStack,
    GeepStateMachine,
    GeepStateError,
    load_jsonl,
)
from .ledger_adapter import CHRONO_LEDGER_VERSION, ChronoLedger, ChronoLedgerError
from .stale_detector import StaleDetector, StaleDetectorError
from .temporal_orientation import TemporalOrientation
from .work_period import (
    ConfigError,
    WorkPeriod,
    WorkPeriodError,
    WorkPeriodManager,
    load_work_period_yaml,
)

__version__ = "0.1.0"

__all__ = [
    "ALLOWED_ACTIONS",
    "AtomicClock",
    "AtomicClockError",
    "AnchorError",
    "AnchorRegistry",
    "BudgetGuard",
    "CHAIN_DOMAIN",
    "CHRONO_LEDGER_VERSION",
    "ChronoLedger",
    "ChronoLedgerError",
    "ChronoStack",
    "ConfigError",
    "FORBIDDEN_ACTIONS",
    "GENESIS_HASH",
    "GeepStateMachine",
    "GeepStateError",
    "ScriptedTimeSource",
    "StaleDetector",
    "StaleDetectorError",
    "SystemTimeSource",
    "TERMINAL_SINKS",
    "TemporalOrientation",
    "TimeSource",
    "Timestamp",
    "WorkPeriod",
    "WorkPeriodError",
    "WorkPeriodManager",
    "chain_input",
    "load_jsonl",
    "load_work_period_yaml",
]
