# -*- coding: utf-8 -*-
"""budget_guard.py — EFE-/Cost-Guard (F2: Active Inference als Context Acquisition).

Regel: Ausfuehrung nur wenn EFE < budget_cap_efe. Der Risk-Term bleibt
explizit (kein Reduzieren auf reinen Informationsgewinn). DRAIN_TIMEOUT
(VC55) fuehrt unabhaengig vom Budget zum Hard-Abort — Fail-Closed.

Falsifikationskriterium dieses Guards:
  Wird ein Antrag mit efe_cost >= cap zugelassen ODER ein
  drain_deadline_hit-Antrag nicht abgebrochen, ist der Guard defekt
  (Unit-Test test_budget_guard.py prueft beide Faelle).
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BudgetVerdict:
    allowed: bool
    reason: str


class BudgetGuard:
    """Deterministischer Kosten-Waechter (EFE = Risk + EpistemicCost, normiert)."""

    def __init__(self, cap_efe: float) -> None:
        if not 0.0 < cap_efe <= 1.0:
            raise ValueError("cap_efe muss in (0, 1] liegen")
        self.cap_efe = cap_efe

    def check(self, efe_cost: float, drain_deadline_hit: bool = False) -> BudgetVerdict:
        if drain_deadline_hit:
            # VC55: DRAIN_TIMEOUT -> Hard-Abort, kein Hot-Path-Eingriff.
            return BudgetVerdict(False, "DRAIN_TIMEOUT_HARD_ABORT")
        if efe_cost is None or efe_cost < 0.0:
            return BudgetVerdict(False, "EFE_INVALID")
        if efe_cost >= self.cap_efe:
            return BudgetVerdict(False, "EFE_BUDGET_EXCEEDED")
        return BudgetVerdict(True, "BUDGET_OK")
