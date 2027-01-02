# -*- coding: utf-8 -*-
"""Determinism (10 identical runs -> identical ledger bytes) and zero-privilege
AST scan (no network/exec/LLM imports; no randomness in the runtime stack)."""
import ast
import hashlib
import tempfile
import unittest
from pathlib import Path

from _support import ROOT, make_stack

CHRONO_DIR = ROOT / "chrono_anchor"
RUNTIME_MODULES = [p for p in sorted(CHRONO_DIR.glob("*.py"))]

# Modules that would break the token-neutral / zero-privilege / deterministic
# contract if imported by the runtime stack (chrono_anchor/*.py).
FORBIDDEN_IMPORTS = {
    # network / execution / privilege
    "socket", "ssl", "subprocess", "urllib", "urllib.request", "urllib.parse",
    "http", "http.client", "requests", "ftplib", "telnetlib", "xmlrpc",
    "ctypes", "multiprocessing", "asyncio",
    # non-determinism
    "random", "uuid", "secrets",
    # LLM clients (token neutrality, M10)
    "openai", "anthropic", "litellm", "langchain", "tiktoken",
    "zai", "z_ai", "z_ai_web_dev_sdk", "google.generativeai",
}


def module_imports(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.add(node.module)
    return found


def deterministic_scenario(tmp_root, run_index):
    """One full deterministic scenario; returns (sha256 of ledger bytes, state)."""
    stack, source = make_stack(Path(tmp_root) / ("run_%02d.jsonl" % run_index),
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
    stack.machine.evaluate()  # A-ALPHA resolved; A-BETA open (no EC) -> stays ACTIVE
    source.set(wall_clock_ms=1700003000001)
    stack.budget_guard.budget_ok(1000)
    stack.registry.evaluate_deadlines()  # A-BETA has no EC -> stays open
    stack.machine.evaluate()  # deadline passed before period end -> HOLD_QUARANTINE
    stack.machine.close_ledger_entry()
    data = stack.ledger.path.read_bytes()
    return hashlib.sha256(data).hexdigest(), stack.machine.state


class TestDeterminism(unittest.TestCase):
    def test_ten_identical_runs_produce_identical_ledger_bytes(self):
        digests = set()
        states = set()
        root = Path(tempfile.mkdtemp())
        for index in range(10):
            digest, state = deterministic_scenario(root, index)
            digests.add(digest)
            states.add(state)
        self.assertEqual(len(digests), 1, "all 10 runs must be byte-identical")
        self.assertEqual(states, {"CLOSED_LEDGER_ENTRY"})

    def test_runtime_stack_imports_no_randomness_source(self):
        for path in RUNTIME_MODULES:
            imports = module_imports(path)
            for bad in ("random", "uuid", "secrets"):
                self.assertNotIn(bad, imports, "%s imports %s" % (path.name, bad))


class TestZeroPrivilegeAstScan(unittest.TestCase):
    def test_runtime_stack_imports_no_network_exec_llm_module(self):
        violations = []
        for path in RUNTIME_MODULES:
            for module in module_imports(path):
                root_module = module.split(".")[0]
                if module in FORBIDDEN_IMPORTS or root_module in FORBIDDEN_IMPORTS:
                    violations.append("%s imports %s" % (path.name, module))
        self.assertEqual(violations, [])

    def test_runtime_stack_has_no_dunder_dunder_eval_or_exec_calls(self):
        forbidden_calls = {"eval", "exec", "compile", "__import__", "system",
                           "popen", "run", "check_output", "Popen"}
        violations = []
        for path in RUNTIME_MODULES:
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    if node.func.id in forbidden_calls:
                        violations.append("%s calls %s()" % (path.name, node.func.id))
        self.assertEqual(violations, [])


if __name__ == "__main__":
    unittest.main()
