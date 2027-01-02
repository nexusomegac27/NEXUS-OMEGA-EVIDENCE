# -*- coding: utf-8 -*-
"""Append-only Anchor Registry for CHRONO_IDENTITY_ANCHOR v0.1.

An anchor is a named point in time at which the agent measures its progress:

    {"anchor_id", "ts", "label", "expected_completion", "status"}

Status model (spec 4.5): an anchor transitions exactly once from OPEN to
RESOLVED or MISSED.  Any second transition is refused (M5).  A MISSED anchor
is produced by ``evaluate_deadlines`` when ``expected_completion_ms + grace``
has passed; the geep state machine turns it into HOLD_QUARANTINE (M6).

State is reconstructed by strict replay of the ledger events (append-only);
a replay that contains an invalid history fails closed.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, List, Mapping, Optional

from .atomic_clock import AtomicClock
from .ledger_adapter import ChronoLedger, ChronoLedgerError


class AnchorError(RuntimeError):
    """Fail-closed registry error (invalid history or unusable ledger)."""


STATUS_OPEN = "OPEN"
STATUS_RESOLVED = "RESOLVED"
STATUS_MISSED = "MISSED"


def _refusal(reason: str, anchor_id: Optional[str] = None) -> Dict[str, object]:
    refusal: Dict[str, object] = {
        "granted": False,
        "outcome": "REFUSED",
        "reason": reason,
    }
    if anchor_id is not None:
        refusal["anchor_id"] = anchor_id
    return refusal


def _normalize_expected_completion(expected) -> Optional[int]:
    """Accept None, int ms (>= 0), or ISO-8601 UTC (``...Z``); else ValueError."""
    if expected is None:
        return None
    if isinstance(expected, bool):
        raise ValueError("EXPECTED_COMPLETION_INVALID")
    if isinstance(expected, int):
        if expected < 0:
            raise ValueError("EXPECTED_COMPLETION_INVALID")
        return expected
    if isinstance(expected, str):
        text = expected.strip()
        if not text.endswith("Z"):
            raise ValueError("EXPECTED_COMPLETION_NOT_UTC")
        moment = datetime.fromisoformat(text[:-1] + "+00:00")
        if moment.tzinfo is None:
            raise ValueError("EXPECTED_COMPLETION_NOT_UTC")
        return int(moment.astimezone(timezone.utc).timestamp() * 1000)
    raise ValueError("EXPECTED_COMPLETION_INVALID")


class AnchorRegistry:
    """Append-only anchor registry with single-transition status model (M5)."""

    def __init__(self, clock: AtomicClock, ledger: ChronoLedger,
                 grace_period_ms: int) -> None:
        if not isinstance(grace_period_ms, int) or isinstance(grace_period_ms, bool) \
                or grace_period_ms < 0:
            raise AnchorError("GRACE_PERIOD_INVALID")
        self._clock = clock
        self._ledger = ledger
        self._grace_period_ms = grace_period_ms
        self._anchors: Dict[str, Dict[str, object]] = {}
        self._replay()

    # ----------------------------------------------------------------- replay
    def _replay(self) -> None:
        self._anchors.clear()
        for entry in self._ledger.entries():
            event_type = entry["event_type"]
            payload = entry["payload"]
            if event_type not in ("ANCHOR_SET", "ANCHOR_RESOLVED", "ANCHOR_MISSED"):
                continue
            anchor_id = payload.get("anchor_id")
            if not isinstance(anchor_id, str) or not anchor_id:
                raise AnchorError("REGISTRY_HISTORY_INVALID")
            if event_type == "ANCHOR_SET":
                if anchor_id in self._anchors:
                    raise AnchorError("REGISTRY_HISTORY_INVALID")
                self._anchors[anchor_id] = {
                    "anchor_id": anchor_id,
                    "label": payload.get("label"),
                    "expected_completion_ms": payload.get("expected_completion_ms"),
                    "status": STATUS_OPEN,
                }
            else:
                anchor = self._anchors.get(anchor_id)
                if anchor is None or anchor["status"] != STATUS_OPEN:
                    raise AnchorError("REGISTRY_HISTORY_INVALID")
                anchor["status"] = STATUS_RESOLVED if event_type == "ANCHOR_RESOLVED" \
                    else STATUS_MISSED

    # ------------------------------------------------------------------- ops
    def set_anchor(self, anchor_id: str, label: str,
                   expected_completion=None) -> Dict[str, object]:
        """Append ANCHOR_SET; duplicate anchor_id is refused (append-only)."""
        if not isinstance(anchor_id, str) or not anchor_id.strip():
            return _refusal("ANCHOR_ID_INVALID")
        if not isinstance(label, str) or not label.strip():
            return _refusal("ANCHOR_LABEL_INVALID")
        try:
            ec_ms = _normalize_expected_completion(expected_completion)
        except (ValueError, OverflowError):
            return _refusal("EXPECTED_COMPLETION_INVALID")
        if anchor_id in self._anchors:
            return _refusal("ANCHOR_ID_ALREADY_SET", anchor_id)
        try:
            ts = self._clock.stamp("ANCHOR_SET:" + anchor_id)
            self._ledger.append("ANCHOR_SET", ts, {
                "anchor_id": anchor_id,
                "label": label,
                "expected_completion": expected_completion if expected_completion is None
                or isinstance(expected_completion, int) else str(expected_completion),
                "expected_completion_ms": ec_ms,
                "event_key": "E:" + ts.chain_hash,
            })
        except ChronoLedgerError:
            raise
        self._anchors[anchor_id] = {
            "anchor_id": anchor_id,
            "label": label,
            "expected_completion_ms": ec_ms,
            "status": STATUS_OPEN,
        }
        return {
            "granted": True,
            "outcome": "ANCHOR_SET",
            "anchor_id": anchor_id,
            "status": STATUS_OPEN,
            "ts": ts._asdict(),
        }

    def resolve_anchor(self, anchor_id: str) -> Dict[str, object]:
        """Atomic single transition OPEN -> RESOLVED; any re-transition refused."""
        anchor = self._anchors.get(anchor_id)
        if anchor is None:
            return _refusal("ANCHOR_UNKNOWN", anchor_id)
        if anchor["status"] != STATUS_OPEN:
            return _refusal("ANCHOR_TRANSITION_REFUSED", anchor_id)
        ts = self._clock.stamp("ANCHOR_RESOLVED:" + anchor_id)
        self._ledger.append("ANCHOR_RESOLVED", ts, {
            "anchor_id": anchor_id,
            "from_status": STATUS_OPEN,
            "to_status": STATUS_RESOLVED,
            "event_key": "E:" + ts.chain_hash,
        })
        anchor["status"] = STATUS_RESOLVED
        return {
            "granted": True,
            "outcome": "ANCHOR_RESOLVED",
            "anchor_id": anchor_id,
            "status": STATUS_RESOLVED,
            "ts": ts._asdict(),
        }

    def evaluate_deadlines(self) -> List[str]:
        """Move overdue OPEN anchors to MISSED once grace has passed (M6 source).

        Deterministic: anchors are evaluated in sorted anchor_id order.  Each
        transition appends exactly one ANCHOR_MISSED event.
        """
        now = self._clock.time_source.wall_clock_ms()
        newly_missed: List[str] = []
        for anchor_id in sorted(self._anchors):
            anchor = self._anchors[anchor_id]
            if anchor["status"] != STATUS_OPEN:
                continue
            expected = anchor["expected_completion_ms"]
            if expected is None:
                continue
            if now >= int(expected) + self._grace_period_ms:
                ts = self._clock.stamp("ANCHOR_MISSED:" + anchor_id)
                self._ledger.append("ANCHOR_MISSED", ts, {
                    "anchor_id": anchor_id,
                    "from_status": STATUS_OPEN,
                    "to_status": STATUS_MISSED,
                    "grace_period_ms": self._grace_period_ms,
                    "event_key": "E:" + ts.chain_hash,
                })
                anchor["status"] = STATUS_MISSED
                newly_missed.append(anchor_id)
        return newly_missed

    # ----------------------------------------------------------------- query
    def status_of(self, anchor_id: str) -> Optional[str]:
        anchor = self._anchors.get(anchor_id)
        return None if anchor is None else str(anchor["status"])

    def anchors_open(self) -> List[str]:
        return sorted(k for k, v in self._anchors.items() if v["status"] == STATUS_OPEN)

    def anchors_missed(self) -> List[str]:
        return sorted(k for k, v in self._anchors.items() if v["status"] == STATUS_MISSED)

    def all_anchors(self) -> Dict[str, Dict[str, object]]:
        return {k: dict(v) for k, v in self._anchors.items()}


__all__ = [
    "AnchorError",
    "AnchorRegistry",
    "STATUS_MISSED",
    "STATUS_OPEN",
    "STATUS_RESOLVED",
]
