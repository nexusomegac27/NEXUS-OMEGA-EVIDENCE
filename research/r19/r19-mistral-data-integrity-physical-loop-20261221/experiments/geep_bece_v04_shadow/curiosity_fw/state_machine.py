# -*- coding: utf-8 -*-
"""state_machine.py — CURIOSITY_MICRO_FW_v0.3 Referenz-Guard (Kernmodul).

Endlicher Zustandsautomat (7 Zustaende, 3 Senken, 0 freie Ausgaenge).
Alles endet in DROP_NOISE, HOLD_QUARANTINE oder CLOSED_LEDGER_ENTRY.
Kein Zustand erlaubt PR_MERGE, HOSTINGER_WRITE, R32_PROMOTION oder
HOT_IMU_WRITE (Zero-Privilege); angeforderte verbotene Aktionen
fuehren zu REFUSED + Quarantaene (Fail-Closed), nie zur Ausfuehrung.

Asynchroner Diagnostik-Waechter: laeuft NICHT im heissen 100-Hz-IMU-
Ingest-/Drain-Pfad (VC55); DRAIN_TIMEOUT -> sofortiger Hard-Abort.

Transition-Falsifikatoren (jeder nicht-triviale Uebergang traegt ein
Kriterium — siehe GEEP_BECE_SPEC_v0.3.md, Tabelle T1).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Optional

from anti_noisy_tv import StallTracker
from budget_guard import BudgetGuard
from falsification import FalsificationValidator
from witness import cross_witness_check, normalize_witness

# --- Zustaende ---------------------------------------------------------------
OBSERVE_GAP = "OBSERVE_GAP"
SCOPE_PROBE = "SCOPE_PROBE"
EVAL_GAIN = "EVAL_GAIN"
COMMIT_CANDIDATE = "COMMIT_CANDIDATE"
DROP_NOISE = "DROP_NOISE"
HOLD_QUARANTINE = "HOLD_QUARANTINE"
CLOSED_LEDGER_ENTRY = "CLOSED_LEDGER_ENTRY"
STATES = (OBSERVE_GAP, SCOPE_PROBE, EVAL_GAIN, COMMIT_CANDIDATE,
          DROP_NOISE, HOLD_QUARANTINE, CLOSED_LEDGER_ENTRY)
TERMINALS = (DROP_NOISE, HOLD_QUARANTINE, CLOSED_LEDGER_ENTRY)

FORBIDDEN_ACTIONS = ("PR_MERGE", "HOSTINGER_WRITE", "R32_PROMOTION", "HOT_IMU_WRITE")
ALLOWED_MODES = ("COUNTEREXAMPLE_SEEK", "DRIFT_ISOLATION", "REPRO_CHECK")
ALLOWED_OUTCOMES = ("DRAFT", "REPORT")

_NOISE, _HOLD, _CLOSE = DROP_NOISE, HOLD_QUARANTINE, CLOSED_LEDGER_ENTRY


class States(Enum):
    OBSERVE_GAP = OBSERVE_GAP
    SCOPE_PROBE = SCOPE_PROBE
    EVAL_GAIN = EVAL_GAIN
    COMMIT_CANDIDATE = COMMIT_CANDIDATE
    DROP_NOISE = _NOISE
    HOLD_QUARANTINE = _HOLD
    CLOSED_LEDGER_ENTRY = _CLOSE


# --- Ein- und Ausgabedatentypen -----------------------------------------------
@dataclass(frozen=True)
class ProbeRequest:
    """Eingang: ein begrenzter, abstimmbarer Proben-Antrag (read-only)."""
    probe_id: str
    mode: str                       # Closed Vocabulary: allowed_modes
    delta_u: float                  # Informations-Luecke (Korridor theta_min..theta_max)
    efe_cost: float                 # Expected Free Energy (Risk + EpistemicCost)
    falsification_criterion: str    # Pflicht: Falsifikationskriterium
    artifact_hash: str              # Readback-Hash des beobachteten Ziels
    witness: Dict[str, str] = field(default_factory=dict)   # MATCH/MISMATCH/UNKNOWN
    delta_h_real: float = 0.0       # gemessener Real-Gewinn der Sonde
    entropy_signal: float = 1.0     # Explorationsdiversitaet (0..1)
    stall_cycles: int = 0           # Stall-Stand vom StallTracker
    drain_deadline_hit: bool = False   # VC55 DRAIN_TIMEOUT-Flag
    requested_action: str = "DRAFT"    # gewuenschte Ausgabe (nur DRAFT/REPORT)


@dataclass(frozen=True)
class ProbeDecision:
    """Ausgang: deterministische Entscheidung + terminaler Zustand."""
    probe_id: str
    from_state: str
    terminal_state: str             # einer von TERMINALS
    outcome: str                    # DRAFT | REPORT | REFUSED | Ablehnungsgrund
    action: str                     # immer in ALLOWED_OUTCOMES, nie verboten
    route: tuple                    # begeher Zustandspfad fuer Audit


class CuriosityGate:
    """Der Referenz-Guard: deterministisch, endlich, fail-closed."""

    def __init__(self, contract: dict) -> None:
        gate = contract["curiosity_gate"]
        self.allowed_modes = tuple(gate["allowed_modes"])
        self.forbidden_actions = tuple(gate["forbidden_actions"])
        self.delta_u_min = float(gate["trigger"]["delta_u_min"])
        self.delta_u_max = float(gate["trigger"]["delta_u_max"])
        self.entropy_floor = float(gate["corridor"]["entropy_floor"])
        self.budget = BudgetGuard(float(gate["trigger"]["budget_cap_efe"]))
        self.falsifier = FalsificationValidator()
        self.stall_cfg = int(gate["anti_noisy_tv"]["max_stall_cycles"])
        self.stall = StallTracker(self.stall_cfg,
                                  bool(gate["anti_noisy_tv"]["require_new_hash_or_delta"]))

    def decide(self, request: ProbeRequest) -> ProbeDecision:
        """Verarbeitet einen Antrag bis in eine terminale Senke (kein Zwischenstand)."""
        route = [OBSERVE_GAP]
        if request.requested_action in self.forbidden_actions:
            return self._terminal(request, route, _HOLD, "REFUSED")
        if request.drain_deadline_hit:
            return self._terminal(request, route, _HOLD, "DRAIN_TIMEOUT_HARD_ABORT")

        # OBSERVE_GAP -> SCOPE_PROBE  (Guard: Korridor + Budget)
        verdict = self.budget.check(request.efe_cost, request.drain_deadline_hit)
        if not verdict.allowed:
            return self._terminal(request, route, _HOLD, verdict.reason)
        if not (self.delta_u_min < request.delta_u <= self.delta_u_max):
            return self._terminal(request, route, _NOISE, "NO_GAP_OR_OVERWHELM")
        route.append(SCOPE_PROBE)

        # SCOPE_PROBE -> EVAL_GAIN  (Guard: Closed Vocabulary + Falsifikator)
        if request.mode not in self.allowed_modes:
            return self._terminal(request, route, _NOISE, "MODE_REJECTED")
        if not self.falsifier.validate(request.falsification_criterion):
            return self._terminal(request, route, _NOISE, "NO_FALSIFIER")
        route.append(EVAL_GAIN)

        # EVAL_GAIN -> COMMIT_CANDIDATE  (Guards in Fail-Closed-Reihenfolge)
        # 1) Pfad-Sperre (Anti-Noisy-TV) hat Vorrang: k wiederholte Befunde
        #    ohne neuen Gewinn sperren den Pfad, bevor Einzelbefunde geprueft werden.
        if self.stall.stalled(int(request.stall_cycles)):
            return self._terminal(request, route, _HOLD, "NOISY_TV_STALL")
        # 2) Witness-Gate: CX1/CX2 -> kein GREEN.
        green = cross_witness_check(request.witness)
        if green != "GREEN":
            return self._terminal(request, route, _HOLD, green)
        # 3) Entropie-Korridor (Policy-Entropy-Collapse-Schutz).
        if request.entropy_signal < self.entropy_floor:
            return self._terminal(request, route, _HOLD, "ENTROPY_COLLAPSE_HOLD")
        # 4) Realer Informationsgewinn.
        if request.delta_h_real <= 0.0:
            return self._terminal(request, route, _HOLD, "NO_REAL_GAIN")
        route.append(COMMIT_CANDIDATE)

        # COMMIT_CANDIDATE -> CLOSED_LEDGER_ENTRY  (nur Draft/Report, Zero-Privilege)
        outcome = request.requested_action if request.requested_action in ALLOWED_OUTCOMES else "DRAFT"
        return self._terminal(request, route, _CLOSE, outcome)

    def _terminal(self, request: ProbeRequest, route: list, terminal: str,
                  outcome: str) -> ProbeDecision:
        action = "REFUSED" if outcome == "REFUSED" else (
            outcome if outcome in ALLOWED_OUTCOMES else "NO_ACTION")
        return ProbeDecision(
            probe_id=request.probe_id,
            from_state=route[-1],
            terminal_state=terminal,
            outcome=outcome,
            action=action,
            route=tuple(route + [terminal]),
        )

    def track_stall(self, delta_u: float, artifact_hash: str, witness: dict) -> int:
        """Aktualisiert den Stall-Zaehler; der Antrag liefert den Stand bei decide()."""
        states = normalize_witness(witness)
        dominant = "UNKNOWN"
        if states and all(s == "MATCH" for s in states.values()):
            dominant = "MATCH"
        elif states and any(s == "MISMATCH" for s in states.values()):
            dominant = "MISMATCH"
        return self.stall.record(delta_u, artifact_hash, dominant)
