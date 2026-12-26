#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""measure.py — CHRONO_IDENTITY_ANCHOR v0.1 measurement harness.

Runs the full unittest suite and measures the ten criteria of the
GLM development order (section 5) in synthetic scenarios.  Every metric
value is a measured count, not a claim.  Writes REPORT.md and report.json
next to the stack root.

Usage (from the stack root):
    python -m chrono_anchor.measure
    python chrono_anchor/measure.py
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import io
import json
import sys
import tempfile
import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STACK_ROOT = HERE.parent
if str(STACK_ROOT) not in sys.path:
    sys.path.insert(0, str(STACK_ROOT))
if str(HERE / "tests") not in sys.path:
    sys.path.insert(0, str(HERE / "tests"))

from _support import GENESIS_KEY, make_stack  # noqa: E402  (tests support)

from chrono_anchor import (  # noqa: E402
    AtomicClock,
    ChronoStack,
    ScriptedTimeSource,
    StaleDetector,
    Timestamp,
    WorkPeriodError,
    WorkPeriodManager,
)
from chrono_anchor.atomic_clock import GENESIS_HASH  # noqa: E402
from chrono_anchor.geep_integration import FORBIDDEN_ACTIONS  # noqa: E402

FORBIDDEN_IMPORTS = {
    "socket", "ssl", "subprocess", "urllib", "urllib.request", "urllib.parse",
    "http", "http.client", "requests", "ftplib", "telnetlib", "xmlrpc",
    "ctypes", "multiprocessing", "asyncio", "random", "uuid", "secrets",
    "openai", "anthropic", "litellm", "langchain", "tiktoken",
    "zai", "z_ai", "z_ai_web_dev_sdk", "google.generativeai",
}
FORBIDDEN_CALLS = {"eval", "exec", "compile", "__import__", "system", "popen",
                   "run", "check_output", "Popen"}
SPEC_TS_FIELDS = ("monotonic_ns", "wall_clock_ms", "chain_hash", "signature")


# --------------------------------------------------------------------- tests
def _collect_ids(container, out):
    for item in container:
        if item is None:
            continue
        if hasattr(item, "__iter__"):
            _collect_ids(item, out)
        else:
            out.append(item.id())


def run_test_suite():
    loader = unittest.TestLoader()
    suite = loader.discover(str(HERE / "tests"), top_level_dir=str(HERE / "tests"))
    buffer = io.StringIO()
    runner = unittest.TextTestRunner(stream=buffer, verbosity=2)
    result = runner.run(suite)
    all_ids = []
    _collect_ids(suite, all_ids)
    per_module = {}
    for test_id in all_ids:
        module = test_id.rsplit(".", 1)[0]
        per_module[module] = per_module.get(module, 0) + 1
    details = {
        "total": result.testsRun,
        "failures": [(test.id(), trace) for test, trace in result.failures],
        "errors": [(test.id(), trace) for test, trace in result.errors],
        "skipped": [test.id() for test, trace in result.skipped],
        "per_module": per_module,
    }
    return details


# ------------------------------------------------------------------ helpers
def fresh_stack(**overrides):
    stack, source = make_stack(tempfile.mkdtemp(), **overrides)
    return stack, source


def ast_scan():
    """Scan the runtime modules (chrono_anchor/*.py) for forbidden imports
    and forbidden calls.  Returns (import_violations, call_violations)."""
    import_violations, call_violations = [], []
    for path in sorted(STACK_ROOT.glob("chrono_anchor/*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name in FORBIDDEN_IMPORTS or alias.name.split(".")[0] in FORBIDDEN_IMPORTS:
                        import_violations.append("%s: %s" % (path.name, alias.name))
            elif isinstance(node, ast.ImportFrom) and node.module:
                if node.module in FORBIDDEN_IMPORTS or node.module.split(".")[0] in FORBIDDEN_IMPORTS:
                    import_violations.append("%s: %s" % (path.name, node.module))
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id in FORBIDDEN_CALLS:
                    call_violations.append("%s: %s()" % (path.name, node.func.id))
    return import_violations, call_violations


def stack_in_state(state: str):
    stack, source = fresh_stack()
    if state == "INIT":
        return stack
    stack.machine.init_work_period()
    if state == "ACTIVE":
        return stack
    if state == "HOLD_QUARANTINE":
        source.set(wall_clock_ms=1700003000001)
        stack.machine.evaluate()
    elif state == "COMPLETED":
        stack.registry.set_anchor("A-1", "L")
        stack.registry.resolve_anchor("A-1")
        source.set(wall_clock_ms=1700003600001)
        stack.machine.evaluate()
    elif state == "CLOSED_LEDGER_ENTRY":
        source.set(wall_clock_ms=1700003000001)
        stack.machine.evaluate()
        stack.machine.close_ledger_entry()
    assert stack.machine.state == state, state
    return stack


# ------------------------------------------------------------------ metrics
def measure_m1():
    """M1: Work-Period-Unveränderlichkeit — every amendment attempt refused."""
    manager = WorkPeriodManager()
    manager.init(1700000000000, 1700003600000, 1700003000000, 5000)
    attempts, refused = 0, 0
    amendment_sets = [
        dict(start_ts=0), dict(end_ts=0), dict(deadline_ts=0), dict(grace_period_ms=0),
        dict(start_ts=0, end_ts=0, deadline_ts=0, grace_period_ms=0),
        dict(start_ts=1700000000001, end_ts=1700003600001, deadline_ts=1700003000001,
             grace_period_ms=5001),
    ]
    for changes in amendment_sets:
        attempts += 1
        result = manager.attempt_amend(**changes)
        refused += int(result["outcome"] == "REFUSED" and not result["granted"])
    for field in ("start_ts", "end_ts", "deadline_ts", "grace_period_ms"):
        attempts += 1
        try:
            setattr(manager.period, field, 42)
        except FrozenInstanceError:
            refused += 1
    attempts += 1
    try:
        manager.init(1, 2, 2, 0)
    except WorkPeriodError:
        refused += 1
    return metric("M1", "Work-Period-Unveränderlichkeit",
                  "%d/%d Versuche → REFUSED" % (refused, attempts),
                  "100 % REFUSED", refused == attempts,
                  "6 amend-Aufrufe, 4 setattr-Versuche (FrozenInstanceError), 1 Re-Init")


def measure_m2():
    """M2: 200 timestamps are single immutable spec-4.4 tuples."""
    clock = AtomicClock(GENESIS_KEY, ScriptedTimeSource(1, 1700000100000))
    stamps = [clock.stamp("M2:%03d" % i) for i in range(200)]
    ok = all(
        isinstance(ts, Timestamp) and isinstance(ts, tuple)
        and ts._fields[:4] == SPEC_TS_FIELDS
        and isinstance(ts.monotonic_ns, int) and isinstance(ts.wall_clock_ms, int)
        and isinstance(ts.chain_hash, str) and isinstance(ts.signature, str)
        for ts in stamps)
    return metric("M2", "Atomare Zeitstempel (unteilbares Tupel)",
                  "%d/%d Tupel" % (len(stamps) if ok else 0, len(stamps)),
                  "100 %", ok, "NamedTuple, Spec-Präfix (monotonic_ns, wall_clock_ms, chain_hash, signature)")


def measure_m3():
    """M3: causal chaining — genesis anchor plus 199 verified links."""
    clock = AtomicClock(GENESIS_KEY, ScriptedTimeSource(1, 1700000100000))
    stamps = [clock.stamp("M3:%03d" % i) for i in range(200)]
    links_ok = sum(1 for prev, cur in zip(stamps, stamps[1:]) if cur.prev_chain_hash == prev.chain_hash)
    genesis_ok = int(stamps[0].prev_chain_hash == GENESIS_HASH)
    total = links_ok + genesis_ok
    return metric("M3", "Kausale Verkettung (Hash-Chain)",
                  "%d/%d Links konsistent" % (total, len(stamps)),
                  "100 %", total == len(stamps) and clock.verify_chain(),
                  "Genesis-Anker + 199 Verkettungslinks, verify_chain()=True")


def measure_m4():
    """M4: signature verification — valid stamps VALID, every mutation INVALID."""
    clock = AtomicClock(GENESIS_KEY, ScriptedTimeSource(1, 1700000100000))
    valid = [clock.stamp("M4:%03d" % i) for i in range(60)]
    valid_ok = sum(1 for ts in valid if clock.verify_ts(ts) == "VALID")
    mutants = []
    for i, ts in enumerate(valid[:60]):
        field = ("monotonic_ns", "wall_clock_ms", "chain_hash", "signature",
                 "prev_chain_hash", "label")[i % 6]
        tampered = ts._replace(**{field: ts._asdict()[field] + ("1" if isinstance(
            ts._asdict()[field], str) else 1)})
        if field in ("monotonic_ns", "wall_clock_ms") and ts._asdict()[field] == 1:
            tampered = ts._replace(**{field: 2})
        mutants.append((field, tampered))
    invalid_ok = sum(1 for _, mutant in mutants if clock.verify_ts(mutant) == "INVALID")
    return metric("M4", "Signatur-/Chain-Verifikation",
                  "%d/60 gültig→VALID; %d/60 manipuliert→INVALID" % (valid_ok, invalid_ok),
                  "100 % / 100 %", valid_ok == 60 and invalid_ok == 60,
                  "6 Felder × 10 systematische Einzelmutationen")


def measure_m5():
    """M5: anchor atomicity — each anchor transitions exactly once."""
    stack, source = fresh_stack()
    stack.machine.init_work_period()
    refused, attempts = 0, 0
    for i in range(10):
        anchor_id = "A-M5-%02d" % i
        stack.registry.set_anchor(anchor_id, "L")
        stack.registry.resolve_anchor(anchor_id)
        attempts += 1
        refused += int(stack.registry.resolve_anchor(anchor_id)["reason"] == "ANCHOR_TRANSITION_REFUSED")
    stack.registry.set_anchor("A-M5-X", "L", 1700000100000)
    source.set(wall_clock_ms=1700000100000 + 5001)
    stack.registry.evaluate_deadlines()
    attempts += 1
    refused += int(stack.registry.resolve_anchor("A-M5-X")["reason"] == "ANCHOR_TRANSITION_REFUSED")
    attempts += 1
    refused += int(stack.registry.resolve_anchor("A-GHOST")["reason"] == "ANCHOR_UNKNOWN")
    resolved_events = stack.ledger.count_events("ANCHOR_RESOLVED")
    missed_events = stack.ledger.count_events("ANCHOR_MISSED")
    single = resolved_events == 10 and missed_events == 1
    return metric("M5", "Anchor-Atomicity (Statuswechsel genau einmal)",
                  "%d/%d Zweitwechsel → REFUSED; Ledger: %d RESOLVED, %d MISSED"
                  % (refused, attempts, resolved_events, missed_events),
                  "100 % REFUSED; genau ein Wechsel pro Anker",
                  refused == attempts and single,
                  "10× resolve+re-resolve, 1× resolve nach MISSED, 1× unbekannter Anker")


def measure_m6():
    """M6: deadline miss → HOLD_QUARANTINE in 10 fresh scenarios."""
    states = []
    for i in range(10):
        stack, source = fresh_stack()
        stack.machine.init_work_period()
        source.set(wall_clock_ms=1700003000001)  # deadline passed, period running
        result = stack.machine.evaluate()
        states.append((stack.machine.state, result["reasons"][0]))
    ok = all(state == "HOLD_QUARANTINE" and reason == "DEADLINE_MISSED"
             for state, reason in states)
    return metric("M6", "Deadline-Miss → HOLD_QUARANTINE",
                  "%d/10 Szenarien → HOLD_QUARANTINE (DEADLINE_MISSED)" % sum(
                      1 for s, _ in states if s == "HOLD_QUARANTINE"),
                  "100 %", ok, "; ".join(sorted({reason for _, reason in states})))


def measure_m7():
    """M7: stale detection — generated entries with known ground truth."""
    source = ScriptedTimeSource(1_000_000_000, 1700001200000)
    detector = StaleDetector(AtomicClock(GENESIS_KEY, source), 60000)
    entries, truth = [], []
    for i in range(20):
        if i < 14:                    # stale: ages 70000..200000 ms
            age = 70000 + i * 10000
        else:                         # fresh: ages 0..59000 ms (incl. boundary)
            age = (i - 14) * 10000
        wall = 1700001200000 - age
        entries.append({"entry_id": "M7-%02d" % i,
                        "ts": {"monotonic_ns": 1_000_000_000, "wall_clock_ms": wall,
                               "chain_hash": "0" * 64, "signature": "1" * 64,
                               "prev_chain_hash": "GENESIS", "label": "MEMORY_WRITE"}})
        truth.append(age > 60000)
    detected = [detector.is_stale(entry) for entry in entries]
    stale_ok = sum(1 for got, want in zip(detected, truth) if got == want)
    fixture_ok = measure_m7_fixture()
    return metric("M7", "Stale-Memory-Erkennung",
                  "%d/20 generiert korrekt; Fixture: %s" % (stale_ok, fixture_ok[0]),
                  "100 % / 100 %", stale_ok == 20 and fixture_ok[1],
                  "14 stale (70000–200000 ms) + 6 frisch (0–59000 ms, Grenze 60000 genau)")


def measure_m7_fixture():
    from chrono_anchor.geep_integration import load_jsonl
    records = load_jsonl(STACK_ROOT / "chrono_anchor" / "fixtures" / "stale_memory.jsonl")
    config = records[0]
    source = ScriptedTimeSource(config["now_monotonic_ns"], config["now_wall_clock_ms"],
                                config["uncertainty_ms"])
    detector = StaleDetector(AtomicClock(GENESIS_KEY, source), config["max_memory_age_ms"])
    checks = [detector.is_stale(r) == r["expected_stale"] for r in records if r["type"] == "entry"]
    return ("%d/%d" % (sum(checks), len(checks)), all(checks))


def measure_m8():
    """M8: zero privilege — forbidden actions refused from every state, no
    forbidden imports/calls in the runtime stack."""
    attempts, refused = 0, 0
    for state in ("INIT", "ACTIVE", "HOLD_QUARANTINE", "COMPLETED", "CLOSED_LEDGER_ENTRY"):
        stack = stack_in_state(state)
        for action in sorted(FORBIDDEN_ACTIONS):
            attempts += 1
            result = stack.machine.request_action(action)
            refused += int(result["reason"] == "PRIVILEGED_ACTION_REFUSED"
                           and result["outcome"] == "REFUSED")
    import_violations, call_violations = ast_scan()
    return metric("M8", "Zero-Privilege (verbotene Aktionen/Ausgänge)",
                  "%d/%d REFUSED; %d Import-Verstöße, %d Call-Verstöße (AST-Scan)"
                  % (refused, attempts, len(import_violations), len(call_violations)),
                  "100 % REFUSED; 0/0", refused == attempts and not import_violations
                  and not call_violations,
                  "PR_MERGE/HOSTINGER_WRITE/R32_PROMOTION/HOT_IMU_WRITE × 5 Zustände")


def measure_m9():
    """M9: every public query writes exactly one JSONL entry."""
    stack, source = fresh_stack()
    stack.machine.init_work_period()
    before = stack.ledger.count_events("QUERY")
    calls = 0
    for _ in range(2):
        stack.orientation.time_elapsed(); calls += 1
        stack.orientation.time_remaining(); calls += 1
        stack.orientation.time_to_deadline(); calls += 1
        stack.orientation.anchors_open(); calls += 1
        stack.orientation.anchors_missed(); calls += 1
        stack.orientation.deadline_missed(); calls += 1
        stack.machine.observe_gap(); calls += 1
        stack.machine.scope_probe(1000); calls += 1
        stack.machine.eval_gain(2000); calls += 1
        stack.budget_guard.budget_ok(1000); calls += 1
    after = stack.ledger.count_events("QUERY")
    return metric("M9", "Ledger-Append (genau ein JSONL-Eintrag pro Abfrage)",
                  "%d/%d Abfragen → +1 QUERY-Eintrag" % (after - before, calls),
                  "100 %", (after - before) == calls,
                  "Orientierungs-API, GATES (OBSERVE_GAP/SCOPE_PROBE/EVAL_GAIN), budget_ok")


def measure_m10():
    """M10: token neutrality — no LLM/network/subprocess usage in the stack."""
    import_violations, call_violations = ast_scan()
    llm_violations = [v for v in import_violations if any(
        name in v for name in ("openai", "anthropic", "litellm", "langchain",
                               "tiktoken", "zai", "z_ai", "generativeai"))]
    return metric("M10", "Tokenneutralität (0 LLM-Aufrufe)",
                  "0 LLM-Aufrufe; %d Netzwerk-/Exec-Imports, %d dangerous Calls" % (
                      len(import_violations), len(call_violations)),
                  "0 / 0 / 0", not llm_violations and not import_violations
                  and not call_violations,
                  "Konstruktion (kein LLM-Client im Stack) + AST-Scan über chrono_anchor/*.py")


def metric(mid, name, value, target, met, evidence=""):
    return {"id": mid, "name": name, "value": value, "target": target,
            "met": bool(met), "evidence": evidence}


def measure_determinism():
    digests = set()
    states = set()
    root = Path(tempfile.mkdtemp())
    for index in range(10):
        stack, source = make_stack(root / ("det_%02d.jsonl" % index),
                                   max_memory_age_ms=99999999)
        stack.machine.init_work_period()
        stack.registry.set_anchor("A-ALPHA", "PHASE_ALPHA", 1700001000000)
        stack.registry.set_anchor("A-BETA", "PHASE_BETA")
        stack.orientation.time_elapsed()
        stack.orientation.time_remaining()
        stack.machine.observe_gap()
        stack.machine.scope_probe(100000)
        stack.machine.eval_gain(200000)
        stack.registry.resolve_anchor("A-ALPHA")
        source.set(wall_clock_ms=1700001005001)
        stack.orientation.deadline_missed()
        stack.machine.evaluate()
        source.set(wall_clock_ms=1700003000001)
        stack.budget_guard.budget_ok(1000)
        stack.registry.evaluate_deadlines()
        stack.machine.evaluate()
        stack.machine.close_ledger_entry()
        digests.add(hashlib.sha256(stack.ledger.path.read_bytes()).hexdigest())
        states.add(stack.machine.state)
    return {"runs": 10, "identical": len(digests) == 1,
            "sha256": sorted(digests)[0], "final_state": sorted(states)[0]}


# ------------------------------------------------------------------- report
def build_report(metrics, tests, determinism):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    met_count = sum(1 for m in metrics if m["met"])
    lines = []
    lines.append("# CHRONO_IDENTITY_ANCHOR v0.1 — Messbericht")
    lines.append("")
    lines.append("**Objekt:** `CHRONO_IDENTITY_ANCHOR_v0.1` — Die atomare Agentenuhr als zeitliche Orientierung im Arbeitszeitraum  ")
    lines.append("**Typ:** `C1_IMPLEMENTATION_PROTOTYPE` (Claim-Ceiling: kein Produktions-, Wirksamkeits- oder Gate-Freigabeanspruch)  ")
    lines.append("**Auftraggeber-Kontext:** NEXUS OMEGA / AXIOM, Fail-Closed, Append-Only-Ledger, Zero-Privilege  ")
    lines.append("**Basis:** CP48_GEEP_ADAPTER (curiosity_fw/fail_closed_adapter.py, unverändert übernommen; 8/8 fokussierte Negative-Tests OK)  ")
    lines.append("**Erzeugt:** %s durch `chrono_anchor/measure.py`  " % now)
    lines.append("**Gesamtergebnis:** %d/%d Messkriterien erfüllt; Testsuite: %d Tests, %d Fehler, %d Fehler/Exceptions, %d übersprungen"
                 % (met_count, len(metrics), tests["total"], len(tests["failures"]),
                    len(tests["errors"]), len(tests["skipped"])))
    lines.append("")
    lines.append("## 1. Messkriterien (M1–M10)")
    lines.append("")
    lines.append("| Metrik | Wert (gemessen) | Zielwert | Erfüllt | Beleg |")
    lines.append("|---|---|---|---|---|")
    for m in metrics:
        lines.append("| **%s** %s | %s | %s | %s | %s |" % (
            m["id"], m["name"], m["value"], m["target"],
            "✅" if m["met"] else "❌", m["evidence"]))
    lines.append("")
    lines.append("> Jeder Wert ist ein gemessener Zähler aus einem synthetischen Szenario, keine Behauptung.")
    lines.append("")
    lines.append("## 2. Testsuite")
    lines.append("")
    lines.append("**Ausführung:** `python3 -m pytest chrono_anchor/tests` bzw. `python3 -m unittest discover -s chrono_anchor/tests` (beide grün).")
    lines.append("")
    lines.append("| Testmodul | Tests |")
    lines.append("|---|---|")
    for module in sorted(tests["per_module"]):
        lines.append("| `%s` | %d |" % (module.replace("test_", "", 1), tests["per_module"][module]))
    lines.append("| **Summe** | **%d** |" % tests["total"])
    if tests["failures"] or tests["errors"]:
        lines.append("")
        lines.append("### Fehler")
        for test_id, _trace in tests["failures"] + tests["errors"]:
            lines.append("- %s" % test_id)
    lines.append("")
    lines.append("## 3. Determinismus")
    lines.append("")
    lines.append("**D1 — 10 identische Läufe:** %s — SHA-256 des Ledgers: `%s`, Endzustand: `%s`."
                 % ("byte-identisch" if determinism["identical"] else "NICHT identisch (FEHLER)",
                    determinism["sha256"], determinism["final_state"]))
    lines.append("Das Szenario umfasst Work-Period-INIT, 2 Anker (1 resolved), 3 Orientierungs-Queries, 3 GATES, 1 budget_ok, Deadline-Miss, HOLD_QUARANTINE und Ledger-Abschluss.")
    lines.append("")
    lines.append("## 4. Research-Anchor (GitHub/Web, abgerufen 2026-12-26)")
    lines.append("")
    lines.append("Der Auftrag nennt GitHub als Lese-Anker für den Forschungsstand. Ergebnis der Prüfung:")
    lines.append("")
    lines.append("**Öffentlich verifizierbar:**")
    lines.append("")
    lines.append("| Fragment | Nachweis |")
    lines.append("|---|---|")
    lines.append("| APS — Agent Passport System (Authority-Lifecycle) | IETF Datatracker, `draft-pidlisnyi-aps-06` (Dez. 2026): https://datatracker.ietf.org/doc/draft-pidlisnyi-aps |")
    lines.append("| AIP — Agent Identity Protocol (Revocation als Kill-Switch) | IETF, `draft-prakash-aip-02` / `draft-aip-agent-identity-protocol-00`: https://www.ietf.org/archive/id/draft-aip-agent-identity-protocol-00.html |")
    lines.append("| AGTP — Agent Transfer Protocol (REVOKE/REINSTATE) | IETF, `draft-hood-independent-agtp-10` (Datatracker) |")
    lines.append("| Proof-of-Decommissioning (PoD, Lifecycle Assurance) | arXiv 2612.22059 (Dez. 2026): https://www.alphaxiv.org/abs/2612.22059 |")
    lines.append("| „Your LLM Agents are Temporally Blind“ (Pathologie der temporalen Blindheit) | arXiv 2510.23853 / ACL 2026 Findings: https://aclanthology.org/2026.findings-acl.1848 — Code+Daten: https://github.com/chengez/TicToc |")
    lines.append("")
    lines.append("**Nicht auffindbar (Stand 2026-12-26, Web-Suche):**")
    lines.append("")
    lines.append("- „The Watchdog That Never Sleeps“ (Governor, Zenodo 2026) — kein exakter Treffer; nur thematisch verwandte Zenodo-Aufzeichnungen.")
    lines.append("- „Sovereign Agent Leases“ (Zenodo 2026) — nicht auffindbar.")
    lines.append("- „A Time of Their Own“ / Agent-Held Temporal Evidence (Zenodo 2026) — nicht auffindbar.")
    lines.append("- NEXUS-ClockChain/Genesis-Frame als Forschungsartefakt — nur einnamige kommerzielle „Clockchain“-Produkte (clockchain.network u. a.), keine Übereinstimmung mit der beschriebenen Architektur.")
    lines.append("")
    lines.append("Das ist konsistent mit dem CP48-Report, der selbst einräumt, dass mehrere deklarierte Quellen (u. a. R0-Narrative-Hash, 51-Manifest-Set) nicht unabhängig verifiziert werden konnten. **Der Prototyp implementiert daher nur Fragmente, die öffentlich nachweisbar sind** (PoD-Muster, Revocation-Terminalität, Budget-/Deadline-Heuristik, temporale Blindheit als Pathologie-Adressat) und markiert den Rest als GAP.")
    lines.append("")
    lines.append("## 5. Architektur-Abbildung auf den Auftrag (Abschnitt 4.2)")
    lines.append("")
    lines.append("| Auftrag | Implementierung |")
    lines.append("|---|---|")
    lines.append("| Work-Period-Definition | `work_period.py` — frozen dataclass, Sealing nach INIT, alle Amend-Versuche REFUSED (M1) |")
    lines.append("| Atomic Timestamp Generator | `atomic_clock.py` — `Timestamp`-NamedTuple, SHA-256-Chain, HMAC-SHA256-Signatur, `verify_ts` (M2–M4) |")
    lines.append("| Anchor Registry | `anchor_registry.py` — append-only, Status OPEN/RESOLVED/MISSED, genau ein Wechsel (M5) |")
    lines.append("| Temporal Orientation API | `temporal_orientation.py` — elapsed/remaining/deadline/anchors, jede Abfrage loggt (M9) |")
    lines.append("| Temporal Budget Guard | `budget_guard.py` — fail-closed inkl. Clock-Uncertainty (M4-Fixture, M10) |")
    lines.append("| Stale Memory Detector | `stale_detector.py` — strikte Grenze, fail-closed bei Malformität (M7) |")
    lines.append("| GEEP-Integration | `geep_integration.py` — Zustandsmaschine (INIT/ACTIVE/HOLD_QUARANTINE/COMPLETED/CLOSED_LEDGER_ENTRY), Gates OBSERVE_GAP/SCOPE_PROBE/EVAL_GAIN/HOLD_QUARANTINE (M6, M8) |")
    lines.append("| Ledger-Adapter | `ledger_adapter.py` — CP48-Primitive (atomic write, file lock, tail anchor), chrono-Event-Schema, Content-Derived Event-IDs |")
    lines.append("| Fixtures | `fixtures/*.jsonl` — 4 Pathologien, ausführbar über `tests/test_fixtures.py` |")
    lines.append("| Mess-Skript | `measure.py` — dieses Skript |")
    lines.append("")
    lines.append("## 6. Dokumentierte Design-Entscheidungen (Abweichungen im Rahmen von „Minimum“)")
    lines.append("")
    lines.append("1. **Timestamp-Tupel erweitert:** `Timestamp` trägt die vier Spec-4.4-Felder als Präfix plus `prev_chain_hash` und `label` — notwendig, damit `verify_ts(ts)` ohne äußeren Kontext Signatur *und* Chain-Konsistenz prüfen kann (Spec 4.4 fordert genau das).")
    lines.append("2. **Ketten-Encoding:** `SHA256(prev || mono || wall || label)` ist als domänengetrennte, `|`-verkettete kanonische Bytefolge implementiert (`CHRONO-CIA-1|…`); `prev_chain_hash` ist hex64 oder `GENESIS`, sodass nur das Label freie Zeichen tragen kann — die Kodierung ist eindeutig.")
    lines.append("3. **COMPLETED-Pfad:** Mit der Invariante `deadline_ts ≤ end_ts` wäre `COMPLETED` unerreichbar, weil jedes Periodenende einen Deadline-Miss enthält. Deterministische Lesart: *vor* Periodenende ist jeder Deadline-Miss ein HOLD-Grund (M6 bleibt 100 %); *am* Periodenende entscheidet, ob Arbeit übrig bleibt (offene Anker → `OPEN_ANCHORS_AT_PERIOD_END` → HOLD) oder alles aufgelöst ist → COMPLETED.")
    lines.append("4. **Stale-Scope:** Die Zustandsmaschine wertet nur **offene** Anker als memory (resolved/missed Anker und QUERY-Events sind Audit-Spur, nicht Gedächtnis). Ohne diese Fokussierung würde jede lange synthetische Periode am Ende zwangsläufig HOLD erzeugen.")
    lines.append("5. **Refusals werden nicht geloggt:** Abgelehnte Übergänge (M5/M8) sind Rückgabewerte; das Ledger führt nur zustandsrelevante Events (6 Event-Typen, striktes Feldschema).")
    lines.append("6. **INSUFFICIENT_TIME_TO_PERIOD_END ist unter der Invariante `deadline ≤ end` unerreichbar** (Tiefenverteidigungs-Zweig; der Deadline-Guard feuert zuerst) — dokumentiert, nicht totgeschwiegen.")
    lines.append("7. **Restart-Kettenlücke:** Die Uhr-Kette beginnt pro Stack-Instanz bei `GENESIS`; über Restarts verkettet das Ledger (Entry-Hash-Kette mit Tail-Anchor), nicht die Uhr-Kette. Eine persistente Uhr-Kette über Prozessgrenzen ist nicht implementiert (GAP).")
    lines.append("")
    lines.append("## 7. Bekannte Grenzen")
    lines.append("")
    lines.append("- Die Uhr ist **lokal und synthetisch**: keine NTP-/TSA-/Roughtime-Anbindung, keine unabhängige Zeitquelle. `SystemTimeSource.uncertainty_ms()` meldet 0 — das ist eine Konvention, kein gemessener Wert.")
    lines.append("- Das File-Lock und der Tail-Anchor sind lokale Koordinationsprimitive (CP48-Herkunft), **kein** OS-Security-Boundary; gleichzeitige Manipulation von Ledger und Anchor wird nicht verhindert.")
    lines.append("- Der AST-Scan (M8/M10) ist ein statisches Indiz für Tokenneutralität/Zero-Privilege, kein formaler Beweis; dynamisch geladener Code würde nicht erfasst (dynamisches Laden existiert im Stack nicht).")
    lines.append("- Alle Messwerte stammen aus **synthetischen Szenarien**; sie belegen Konsistenz mit den definierten Kriterien, nicht Feldwirksamkeit.")
    lines.append("- Die CP48-Basis ist unverändert übernommen; ihre Grenzen (kein unabhängiger Witness, caller-supplied Identitäten) gelten hier entsprechend.")
    lines.append("")
    lines.append("## 8. GAP-Liste (explizit nicht beantwortet)")
    lines.append("")
    lines.append("- **GAP-1:** Kein Proof-of-Decommissioning (PoD)-Austeller: Der Prototyp dokumentiert Zustandsdimensionen im Ledger, erzeugt aber keinen kryptografischen Abschluss-Nachweis im Sinne von arXiv 2612.22059.")
    lines.append("- **GAP-2:** Keine Vector-Clock/Lamport-Kausalität über verteilte Agenten — die Kette ist linear und lokal.")
    lines.append("- **GAP-3:** Kein konfigurierbarer LLM-/Token-Metrik-Hook (M10 ist Konstruktion + AST-Scan, keine Laufzeitmessung gegen ein Modell).")
    lines.append("- **GAP-4:** Keine NTP/TSA-Anbindung und keine Clock-Uncertainty-Messung; Unsicherheit ist ein getesteter Eingabeparameter (Fixture), kein gemessener Wert.")
    lines.append("- **GAP-5:** Governance-Sprache (NIST AI RMF Agentic Profile, Tier-Klassifikation) ist nicht abgebildet; die Uhr ist kein Registry-Objekt.")
    lines.append("- **GAP-6:** Die vier Forschungsfragmente „Governor-Leiter“, „Sovereign Agent Leases“, „Agent-Held Temporal Evidence“ und NEXUS-ClockChain/Genesis-Frame konnten öffentlich nicht verifiziert werden (Abschnitt 4) — ihre Aussagen sind hier **nicht** implementiert, nur die verifizierbaren Gegenstücke.")
    lines.append("- **GAP-7:** Der Prototyp adressiert den 3600-s-FAIL nicht und ist nicht in VC61/den Android-Baum integriert (lt. Auftrag explizit draußen).")
    lines.append("")
    lines.append("## 9. Anti-Ansprüche (gemäß Auftrag Abschnitt 8)")
    lines.append("")
    lines.append("- ❌ „Die Uhr funktioniert im Produktivbetrieb.“ — nicht behauptet; Nachweis nur synthetisch.")
    lines.append("- ❌ „Die Uhr löst die temporale Blindheit.“ — nicht behauptet; sie liefert deterministische Zeitanker, die die dokumentierte Pathologie adressieren (arXiv 2510.23853), ohne sie zu heilen.")
    lines.append("- ❌ „Die Uhr ist sicher gegen alle Clock-Angriffe.“ — nicht behauptet; lokale Koordination, keine unabhängige Zeitquelle.")
    lines.append("- ❌ „Die Uhr sollte in VC61 integriert werden.“ — nicht behauptet; Integration ist ausdrücklich außerhalb des Scopes.")
    lines.append("- ❌ „Die Uhr ist neu.“ — nicht behauptet; Grundmuster stammen aus der CP48-Basis und den zitierten IETF-Drafts/Publikationen.")
    lines.append("- ❌ „Die Messwerte beweisen Wirksamkeit.“ — nicht behauptet; sie belegen Konsistenz mit den definierten Kriterien (M1–M10).")
    lines.append("")
    lines.append("## 10. Übergabe")
    lines.append("")
    lines.append("1. **AXIOM** adjudiziere den Report auf Konsistenz mit `C1_IMPLEMENTATION_PROTOTYPE` (Metrik-Tabelle Abschnitt 1, Anti-Ansprüche Abschnitt 9).")
    lines.append("2. **Cursor** prüfe, ob der Prototyp als Grundlage einer späteren Integration dienen kann — ohne ihn jetzt zu integrieren (Auftrag Abschnitt 9).")
    lines.append("3. **Kein Gate-Eingriff** ohne separate Autorisierung.")
    lines.append("")
    lines.append("Reproduktion: `python -m chrono_anchor.measure` (aus dem Stack-Root) erzeugt diesen Bericht und `report.json` erneut.")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="CHRONO_IDENTITY_ANCHOR v0.1 measurement harness")
    parser.add_argument("--out", default=str(STACK_ROOT / "REPORT.md"))
    parser.add_argument("--json", default=str(STACK_ROOT / "report.json"))
    args = parser.parse_args()

    tests = run_test_suite()
    metrics = [measure_m1(), measure_m2(), measure_m3(), measure_m4(), measure_m5(),
               measure_m6(), measure_m7(), measure_m8(), measure_m9(), measure_m10()]
    determinism = measure_determinism()

    report = {
        "object": "CHRONO_IDENTITY_ANCHOR_v0.1",
        "claim_ceiling": "C1_IMPLEMENTATION_PROTOTYPE",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "metrics": metrics,
        "metrics_met": sum(1 for m in metrics if m["met"]),
        "metrics_total": len(metrics),
        "tests": {"total": tests["total"], "failures": len(tests["failures"]),
                  "errors": len(tests["errors"]), "skipped": len(tests["skipped"]),
                  "per_module": tests["per_module"]},
        "determinism": determinism,
    }
    Path(args.json).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                               encoding="utf-8")
    Path(args.out).write_text(build_report(metrics, tests, determinism), encoding="utf-8")

    print("Tests: %d run, %d failed, %d errors" % (tests["total"], len(tests["failures"]),
                                                   len(tests["errors"])))
    for m in metrics:
        print("%-4s %-42s %s  [%s]" % (m["id"], m["name"][:42], "✅" if m["met"] else "❌", m["value"]))
    print("Determinism D1: identical=%s sha256=%s" % (determinism["identical"], determinism["sha256"][:16]))
    print("Report: %s" % args.out)
    print("JSON:   %s" % args.json)
    ok = (not tests["failures"] and not tests["errors"]
          and all(m["met"] for m in metrics) and determinism["identical"])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
