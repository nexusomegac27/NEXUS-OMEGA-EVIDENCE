# -*- coding: utf-8 -*-
"""anti_noisy_tv.py — Stall-Zyklus-Zaehler (F1/F5: CERMIC + Noisy-TV-Diagnose).

Anti-Noisy-TV-Gate: Wiederholt sich derselbe UNKNOWN-/Mismatch-Befund
ueber k Zyklen OHNE neues delta_u und OHNE neuen parent_hash, wird der
Pfad gesperrt (HOLD_QUARANTINE). Ein neuer Hash ODER ein neues delta_u
(> epsilon) ODER ein MATCH-Befund resettet den Zaehler.

Falsifikationskriterium dieses Moduls:
  Liefert der Tracker stall_cycles >= max_stall_cycles, obwohl zwischen
  den Befunden ein neuer Hash oder ein neues delta_u auftrat, ist die
  Stall-Logik defekt (test_anti_noisy_tv.py).
"""
from __future__ import annotations

_EPSILON = 1e-9


class StallTracker:
    """Deterministischer Stall-Zaehler pro Proben-Pfad."""

    def __init__(self, max_stall_cycles: int, require_new_hash_or_delta: bool = True) -> None:
        if max_stall_cycles < 1:
            raise ValueError("max_stall_cycles muss >= 1 sein")
        self.max_stall_cycles = max_stall_cycles
        self.require_new_hash_or_delta = require_new_hash_or_delta
        self._stall = 0
        self._last_delta_u: float | None = None
        self._last_hash: str | None = None

    def record(self, delta_u: float, artifact_hash: str, witness_state: str) -> int:
        """Nimmt einen Befund auf und liefert den aktuellen Stall-Stand.

        artifact_hash = Readback-Hash des beobachteten Ziels (NICHT der
        Ledger-Kettenlink): wiederholtUNKNOWN auf identischem Readback
        ohne neues delta_u ist ein Stall; neuer Readback/Hash, neues
        delta_u (> epsilon) oder ein MATCH-Befund ist neuer Gewinn.
        """
        new_evidence = False
        if self._last_delta_u is None or abs(delta_u - self._last_delta_u) > _EPSILON:
            new_evidence = True
        if self._last_hash is None or artifact_hash != self._last_hash:
            new_evidence = True
        if witness_state == "MATCH":
            new_evidence = True
        if new_evidence:
            self._stall = 0
        else:
            self._stall += 1
        self._last_delta_u = delta_u
        self._last_hash = artifact_hash
        return self._stall

    def stalled(self, stall_cycles: int) -> bool:
        """True ab max_stall_cycles wiederholten Befunden ohne neuen Gewinn."""
        if not self.require_new_hash_or_delta:
            return False
        return stall_cycles >= self.max_stall_cycles

    def reset(self) -> None:
        self._stall = 0
        self._last_delta_u = None
        self._last_hash = None
