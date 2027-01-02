# -*- coding: utf-8 -*-
"""witness.py — Per-Target-Witness-Zustaende und Cross-Witness-Check.

Soft-Twin-Kopplung (GEMINI Build Order, Punkt 1.3): Fuer JEDES Ziel
(Probe-Segment, Oppo/Pixel-Segment im Kanon) wird ein getrennter
Zustand gefuehrt: MATCH / MISMATCH / UNKNOWN. Quorum-Abkuerzungen sind
verboten (CX1/CX2-Schutz aus R31):

  CX1 — teilweise kompromittierter Empfaenger: Ein einziger Ziel-
        zustand != MATCH (MISMATCH oder UNKNOWN) -> kein GREEN.
  CX2 — leere Zielmenge: Kein Witness -> kein GREEN.

GREEN heisst ausschliesslich: alle Zielzustaende MATCH (strikte
ALL_MATCH-Regel, Fail-Closed). Selbstdeklaration gilt nicht als
Unabhaengigkeit.

Falsifikationskriterium dieses Moduls:
  Gibt cross_witness_check GREEN bei leerer Zielmenge oder bei einem
  MISMATCH/UNKNOWN-Ziel zurueck, ist der Check defekt
  (test_counterprobes.py: CX1/CX2).
"""
from __future__ import annotations

from typing import Dict

MATCH = "MATCH"
MISMATCH = "MISMATCH"
UNKNOWN = "UNKNOWN"
WITNESS_STATES = (MATCH, MISMATCH, UNKNOWN)


class WitnessError(ValueError):
    """Fail-Closed: ungueltiger Witness-Zustand."""
    pass


def normalize_witness(witness: Dict[str, str] | None) -> Dict[str, str]:
    """Validiert das Witness-Dictionary; unbekannte Zustaende -> Fail-Closed."""
    if witness is None:
        return {}
    normalized: Dict[str, str] = {}
    for target, state in witness.items():
        state_upper = str(state).upper()
        if state_upper not in WITNESS_STATES:
            raise WitnessError(f"unbekannter Witness-Zustand: {state!r}")
        normalized[str(target)] = state_upper
    return normalized


def cross_witness_check(witness: Dict[str, str] | None) -> str:
    """Liefert GREEN nur bei nicht-leerer Zielmenge und alle MATCH.

    Rueckgabe: GREEN | NO_GREEN_CX1 | NO_GREEN_CX2.
    """
    normalized = normalize_witness(witness)
    if not normalized:
        return "NO_GREEN_CX2"          # leere Zielmenge -> kein GREEN
    for _target, state in normalized.items():
        if state != MATCH:
            # CX1: teilweise kompromittiert / unbestaetigt -> kein GREEN.
            return "NO_GREEN_CX1"
    return "GREEN"
