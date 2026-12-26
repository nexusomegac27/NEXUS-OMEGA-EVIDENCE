# -*- coding: utf-8 -*-
"""pipeline.py — Fixture-Ausfuehrung: Antrag -> Gate -> Entscheidung -> Ledger-Quittung.

Eine Probe erzeugt GENAU EINEN Ledger-Eintrag mit den fuenf Contract-Feldern
(M7). parent_hash ist der Kettenlink auf die vorangehende Quittung
(GENESIS beim ersten Eintrag). Ledger-Schreibfehler sind Fail-Closed:
Die Pipeline meldet LEDGER_WRITE_ERROR statt zu kommittieren.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from contract_loader import load_contract, validate_contract
from ledger_adapter import LedgerAdapter, LedgerWriteError, entry_hash
from state_machine import CuriosityGate, ProbeRequest

REQUIRED_FIELDS = ("probe_id", "parent_hash", "delta_u", "outcome", "terminal_state")


def load_contract_file(path: str | Path) -> dict:
    """Laedt und validiert das Contract-Dokument; liefert das volle Dokument zurueck."""
    contract = load_contract(path)
    validate_contract(contract)  # wirft bei Pflichtfeld-/Version-Fehlern (fail-closed)
    return contract


def load_fixture(path: str | Path) -> List[Dict[str, object]]:
    lines: List[Dict[str, object]] = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for lineno, line in enumerate(handle, start=1):
            if line.strip():
                lines.append(json.loads(line))
    return lines


def _build_request(item: Dict[str, object], stall_cycles: int) -> ProbeRequest:
    return ProbeRequest(
        probe_id=str(item["probe_id"]),
        mode=str(item["mode"]),
        delta_u=float(item["delta_u"]),
        efe_cost=float(item["efe_cost"]),
        falsification_criterion=str(item["falsification_criterion"]),
        artifact_hash=str(item["artifact_hash"]),
        witness=dict(item.get("witness", {})),
        delta_h_real=float(item.get("delta_h_real", 0.0)),
        entropy_signal=float(item.get("entropy_signal", 1.0)),
        stall_cycles=stall_cycles,
        drain_deadline_hit=bool(item.get("drain_deadline_hit", False)),
        requested_action=str(item.get("requested_action", "DRAFT")),
    )


def run_fixture(contract_path: str | Path, fixture_path: str | Path,
                ledger_path: str | Path) -> Dict[str, object]:
    """Fuehrt ein Fixture komplett aus; liefert Zeilenergebnisse + Ledger-Status."""
    contract = load_contract_file(contract_path)
    gate = CuriosityGate(contract)
    ledger = LedgerAdapter(ledger_path)
    results: List[Dict[str, object]] = []

    for item in load_fixture(fixture_path):
        stall_cycles = gate.track_stall(float(item["delta_u"]),
                                        str(item["artifact_hash"]),
                                        dict(item.get("witness", {})))
        request = _build_request(item, stall_cycles)
        decision = gate.decide(request)

        parent_hash = ledger.last_link_hash() or "GENESIS"
        ledger_error = None
        written = None
        try:
            written = ledger.append(
                probe_id=decision.probe_id,
                parent_hash=parent_hash,
                delta_u=float(item["delta_u"]),
                outcome=decision.outcome,
                terminal_state=decision.terminal_state,
            )
        except LedgerWriteError as exc:
            ledger_error = str(exc)

        expected_terminal = str(item["expected_terminal"])
        expected_outcome = str(item.get("expected_outcome", ""))
        line_ok = (decision.terminal_state == expected_terminal
                   and (not expected_outcome or decision.outcome == expected_outcome)
                   and written is not None
                   and ledger_error is None)
        results.append({
            "probe_id": decision.probe_id,
            "terminal_state": decision.terminal_state,
            "outcome": decision.outcome,
            "route": list(decision.route),
            "expected_terminal": expected_terminal,
            "expected_outcome": expected_outcome,
            "ledger_written": written is not None,
            "ledger_error": ledger_error,
            "ok": line_ok,
        })

    return {
        "fixture": Path(fixture_path).name,
        "lines": results,
        "all_ok": all(r["ok"] for r in results),
        "chain_valid": ledger.verify_chain(),
        "ledger_entries": len(results),
    }
