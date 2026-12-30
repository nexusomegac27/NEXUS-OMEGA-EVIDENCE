"""AXIOM synthetic regression probes against the supplied BTRF 0.1.0.
Run with that package on PYTHONPATH. No network, app, or device access.
--require-fixed exits nonzero while any required behavior is absent.
"""
import argparse
import json

from btrf.budget import Budget, Cost
from btrf.clock import FakeClock
from btrf.machine import DictWorkspace, RepairLoop
from btrf.reconcile import Event, reconcile
from btrf.testing import WS_INITIAL, ContractVerifier, ScriptedProposer


def probe():
    rows = []
    left = Event("k", "dispositions", 0, 10, 20, "a")
    right = Event("k", "callbacks", 0, 10, 20, "b")
    report = reconcile([left], [right])
    rows.append(dict(id="BTRF-N01", invariant="same key different comparable payload must not be balanced",
                     observed={"balanced": report.balanced, "collisions": list(report.collisions)},
                     required_met=not report.balanced))
    other = Event("k", "callbacks", 0, 10, 20, "a")
    report = reconcile([left, left], [other])
    rows.append(dict(id="BTRF-N02", invariant="Nexus strict multiplicity: duplicate must not qualify as exact balance",
                     observed={"balanced": report.balanced, "duplicates_left": report.duplicates_left},
                     required_met=not report.balanced))
    # Generic set reconciliation may define balance differently; N02 is an adapter-specific policy.
    clock = FakeClock()
    ws = DictWorkspace(WS_INITIAL)
    cv = ContractVerifier()
    p = ScriptedProposer(["PASS"], clock=clock)

    def slow():
        clock.advance(11)
        return None

    loop = RepairLoop(verifier=cv, proposer=p, workspace=ws,
                      budget=Budget(max_seconds=10), clock=clock,
                      call_estimate=Cost(tokens=100, seconds=1), reconcile=slow)
    result = loop.run(cv.verify(ws))
    rows.append(dict(id="BTRF-N03", invariant="do not invoke proposer after deterministic work exhausts budget",
                     observed={"calls": p.calls, "elapsed_s": result.elapsed, "reason": result.reason},
                     required_met=p.calls == 0))

    class FaultyFinalVerifier:
        def __init__(self):
            self.n = 0

        def verify(self, workspace):
            self.n += 1
            if self.n == 3:
                raise RuntimeError("synthetic final verifier fault")
            return cv.verify(workspace)

    w = DictWorkspace(WS_INITIAL)
    loop = RepairLoop(verifier=FaultyFinalVerifier(), proposer=ScriptedProposer(["PASS"]),
                      workspace=w, budget=Budget(max_steps=4), call_estimate=Cost(tokens=100))
    try:
        result = loop.run(cv.verify(w))
        terminal = result.state.value
        detail = result.reason
        refused = not result.ok
    except Exception as exc:
        terminal = loop.ledger.states()[-1]
        detail = type(exc).__name__
        refused = False
    rows.append(dict(id="BTRF-N04", invariant="final verifier exception restores original workspace and returns terminal refusal",
                     observed={"workspace_original": w.files == WS_INITIAL, "state": terminal, "detail": detail},
                     required_met=refused and w.files == WS_INITIAL))
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--require-fixed", action="store_true")
    args = ap.parse_args()
    rows = probe()
    print(json.dumps({"scope": "SYNTHETIC_PROTOTYPE", "cases": rows}, indent=2))
    raise SystemExit(1 if args.require_fixed and not all(x["required_met"] for x in rows) else 0)
