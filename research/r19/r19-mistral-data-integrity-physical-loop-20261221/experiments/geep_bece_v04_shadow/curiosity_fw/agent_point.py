# -*- coding: utf-8 -*-
"""agent_point.py — Agent-Punkt mit Read-Permit-Contract (lokal, ohne Netz/DB/ADB).

Rekonstruktion auf Basis der Vorlauf-Findings der Kreuzvalidierung
(NEXUS_OMEGA_GROK_GEEP_CROSSVALIDATION_AND_AGENT_POINT_20261226_R0), da das
R0-Artefakt in diesem Stack nicht vorliegt; der Contract laut Finding:

  1. open_permit  ->AUTHORIZED_ONE_READ  (genau EIN read-only-Lesezugriff,
     Closed Vocabulary auf Ziel-Artefakte; ausserhalb -> REFUSED, fail-closed).
  2. close_permit ->SELF_CERTIFIED_GAIN_REJECTED mit acceptance=NOT_GRANTED
     und independence=SELF_REPORTED: Selbstdeklaration gilt NICHT als
     Unabhaengigkeit und wird nie zu einem Witness-MATCH.

Zero-Privilege: Der Agent-Punkt verleiht keine Schreib-, Merge- oder
Release-Rechte und greift nicht in CuriosityGate.decide() ein. Falsifikations-
kriterium: Gibt close_permit ein nicht abgelehntes Selbstzertifikat oder
open_permit einen zweiten Lesezugriff, ist der Punkt defekt.
"""
from __future__ import annotations

from typing import Dict, Optional, Set

PERMIT_OPEN = "AUTHORIZED_ONE_READ"
PERMIT_REFUSED = "REFUSED"
CLOSE_OUTCOME = "SELF_CERTIFIED_GAIN_REJECTED"
ACCEPTANCE = "NOT_GRANTED"
INDEPENDENCE = "SELF_REPORTED"


class AgentPointError(RuntimeError):
    """Fail-Closed: Permit-Vertrag verletzt (z. B. zweiter Lesezugriff)."""
    pass


class ReadPermit:
    """Einmal-Leseerlaubnis fuer genau ein Ziel-Artefakt (read-only)."""

    def __init__(self, target_hash: str, granted: bool, reason: str = "") -> None:
        self.target_hash = target_hash
        self.granted = granted
        self.reason = reason
        self.state = PERMIT_OPEN if granted else PERMIT_REFUSED
        self.reads_left = 1 if granted else 0

    def consume(self) -> str:
        """Fuehrt genau einen Lesezugriff aus; danach ist der Permit verbraucht."""
        if not self.granted:
            raise AgentPointError("REFUSED-Permit hat keinen Lesezugriff")
        if self.reads_left <= 0:
            raise AgentPointError("Permit bereits verbraucht (ein Lesen maximal)")
        self.reads_left -= 1
        if self.reads_left == 0:
            self.state = "CONSUMED"
        return self.target_hash


class AgentPoint:
    """Vergibt Einmal-Lese-Permits gegen ein Closed Vocabulary von Ziel-Hashes."""

    def __init__(self, allowed_targets: Set[str]) -> None:
        self._allowed: Set[str] = set(allowed_targets)
        self._issued: Dict[str, ReadPermit] = {}

    def open_permit(self, target_hash: str) -> ReadPermit:
        """Erteilt GENAU EINEN read-only-Lesezugriff oder REFUSED (fail-closed)."""
        target = str(target_hash)
        if target not in self._allowed:
            return ReadPermit(target, granted=False,
                              reason="ZIEL AUSSERHALB DES CLOSED VOCABULARY")
        if target in self._issued:
            return ReadPermit(target, granted=False,
                              reason="PERMIT FUER ZIEL BEREITS VERGEBEN")
        permit = ReadPermit(target, granted=True,
                            reason="INNERHALB DES CLOSED VOCABULARY")
        self._issued[target] = permit
        return permit

    def close_permit(self, permit: ReadPermit,
                     gain_claim: Optional[Dict[str, object]] = None) -> Dict[str, object]:
        """Schliesst einen Permit; Selbstzertifikate werden IMMER abgelehnt."""
        record: Dict[str, object] = {
            "target_hash": permit.target_hash,
            "permit_state": permit.state,
            "outcome": CLOSE_OUTCOME,
            "acceptance": ACCEPTANCE,
            "independence": INDEPENDENCE,
            "witness": dict((gain_claim or {}).get("witness", {})),
        }
        # Harte Trennung: Ein Selbstzertifikat kann den Witness-Spiegel nicht
        # zu MATCH erheben; uebergebene Zustaende werden unveraendert gespiegelt.
        return record

    def open_count(self) -> int:
        return len(self._issued)
