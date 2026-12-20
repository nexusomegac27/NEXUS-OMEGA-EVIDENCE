#!/usr/bin/env python3
import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from scripts import nexus_agent_contract as C


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class AgentContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "orders").mkdir()
        (self.root / "app/src/main").mkdir(parents=True)
        (self.root / "app/src/main/X.kt").write_text("package test\nval before = 1\n", encoding="utf-8")
        self.order = b"canonical order\n"
        (self.root / "orders/order.md").write_bytes(self.order)
        self.contract = {
            "schema_version": "1.0.0",
            "contract_id": "NEXUS_OMEGA_AGENT_CONTRACT_R15_BLUEPRINT_20261220_R1",
            "repository": "nexusomegac27/NEXUS-OMEGA-EVIDENCE",
            "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
            "identity": {"profile": "NEXUS_OMEGA_DOCUMENT_IDENTITY_AND_SEAL_V1", "display_mark": "NEXUS Ω", "document_class": "RUN_CONTRACT", "object_id": "NEXUS_OMEGA_AGENT_CONTRACT_R15_BLUEPRINT_20261220_R1", "lineage_id": "NEXUS_OMEGA_R15_AGENT_CONTRACT_LINEAGE", "revision": "R1", "sequence": 1, "parent_object_id": "NEXUS_OMEGA_R15_ORDER_20261220_R0", "naming_profile": "ASCII_CANONICAL_UTF8_DISPLAY", "detached_seal_required": True},
            "execution_policy": {"provider_retry": {"transient_http_statuses": [429, 500, 502, 503, 504], "max_attempts": 3, "backoff_seconds": [20, 60], "capacity_exhausted_state": "BLOCKED_PROVIDER_CAPACITY", "fallback_independence": "SAME_PROVIDER_NOT_INDEPENDENT"}, "workspace_isolation": {"gradle_user_home": "RUNNER_TEMP", "gh_config_dir": "RUNNER_TEMP", "xdg_config_home": "RUNNER_TEMP", "reuse_global_user_profile": False}, "preflight_required": ["ASSETS_REHASHED", "WORKSPACE_WRITABLE", "TOOLCHAIN_DISCOVERED", "PROVIDER_AUTH_PRESENT", "DISK_CAPACITY_RECORDED"]},
            "order": {"object": "ORDER_R15", "path": "orders/order.md", "bytes": len(self.order), "sha256": sha(self.order)},
            "assets": [{"asset_id": "ORDER_COPY", "transport": "GITHUB_REPOSITORY_FILE", "uri": "orders/order.md", "filename": "ORDER_COPY.md", "bytes": len(self.order), "sha256": sha(self.order), "required": True}],
            "stages": [
                {"sequence": 1, "stage_id": "AI1_AI7_EXPERT", "role": "AI-1_TO_AI-7", "provider_adapter": "GEMINI_CLI", "provider_family": "GOOGLE_GEMINI", "provider_instance": "gemini-r15-1", "depends_on": [], "objective": "Inspect real subjects", "required_outputs": ["expert return"]},
                {"sequence": 2, "stage_id": "AI8_SYNTHESIS", "role": "AI-8_SYNTHESIS", "provider_adapter": "CODEX_ACTION", "provider_family": "OPENAI_CODEX", "provider_instance": "codex-r15-1", "depends_on": ["AI1_AI7_EXPERT"], "objective": "Independent synthesis", "required_outputs": ["terminal adjudication"]},
            ],
            "return_contract": {"directory": "provider-return", "completion_file": "RETURN.json", "manifest_file": "SHA256SUMS.txt", "required_files": ["RETURN.json", "SHA256SUMS.txt", "fix.patch", "build.log", "tests.log", "golden.txt", "evidence.sqlite"], "source_closure_requires": ["SOURCE_PATCH", "BUILD_LOG", "TEST_LOG"]},
        }
        self.contract_path = self.root / "contract.json"
        self.contract_path.write_text(json.dumps(self.contract), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_prepare_compiles_strict_causal_plan(self):
        out = self.root / "out"
        r = C.prepare(self.contract_path, self.root, out)
        self.assertEqual(r["status"], "PASS")
        self.assertTrue((out / "00_NEXUS_OMEGA_ORDER.md").is_file())
        self.assertTrue((out / "01_NEXUS_OMEGA_RUN_CONTRACT.json").is_file())
        self.assertEqual(json.loads((out / "03_NEXUS_OMEGA_EXECUTION_PLAN.json").read_text())["stages"][1]["depends_on"], ["AI1_AI7_EXPERT"])

    def test_repository_asset_is_fetched_and_rehashed(self):
        out = self.root / "assets"
        r = C.fetch_assets(self.contract_path, self.root, out, None)
        self.assertEqual(r["status"], "PASS")
        self.assertEqual((out / "ORDER_COPY.md").read_bytes(), self.order)

    def test_duplicate_json_keys_are_rejected(self):
        p = self.root / "bad.json"
        p.write_text('{"a":1,"a":2}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "DUPLICATE_JSON_KEY"):
            C.load_json(p)

    def test_ai8_same_provider_is_rejected(self):
        self.contract["stages"][1]["provider_instance"] = "gemini-r15-1"
        self.assertIn("AI8_NOT_INDEPENDENT:AI8_SYNTHESIS", C.validate_contract(self.contract, self.root))

    def test_ai8_same_provider_family_is_rejected(self):
        self.contract["stages"][1]["provider_family"] = "GOOGLE_GEMINI"
        self.assertIn("AI8_PROVIDER_FAMILY_NOT_INDEPENDENT:AI8_SYNTHESIS", C.validate_contract(self.contract, self.root))

    def test_provider_503_is_retryable_not_scientific_evidence(self):
        result = C.classify_provider_error("HTTP 503 UNAVAILABLE: No capacity available")
        self.assertTrue(result["retry"])
        self.assertEqual(result["classification"], "RETRY_TRANSIENT_PROVIDER_CAPACITY")
        self.assertFalse(result["scientific_counterevidence"])

    def test_access_denied_is_environment_block_not_retryable_capacity(self):
        result = C.classify_provider_error("AccessDeniedException: .gradle wrapper dists")
        self.assertFalse(result["retry"])
        self.assertEqual(result["classification"], "BLOCKED_EXECUTION_ENVIRONMENT")

    def make_return(self, *, bad_golden=False, placeholder_sqlite=False):
        rd = self.root / "provider-return"; rd.mkdir()
        (rd / "fix.patch").write_text("diff --git a/app/src/main/X.kt b/app/src/main/X.kt\n--- a/app/src/main/X.kt\n+++ b/app/src/main/X.kt\n@@ -1,2 +1,2 @@\n package test\n-val before = 1\n+val before = 2\n", encoding="utf-8")
        (rd / "build.log").write_text("command=./gradlew testDebugUnitTest\nexit_code=0\nsubject=app/src/main/X.kt\nresult=PASS\n", encoding="utf-8")
        (rd / "tests.log").write_text("suite=R52MeasurementContractTest\ntests=10\nfailures=0\nerrors=0\nsubject=app/src/main/X.kt\n", encoding="utf-8")
        (rd / "golden.txt").write_text("S1:0:1\n", encoding="utf-8")
        db = rd / "evidence.sqlite"
        if placeholder_sqlite:
            db.write_bytes(b"SQLITE_SNAPSHOT_PLACEHOLDER_BYTES")
        else:
            con = sqlite3.connect(db); con.execute("create table evidence(id integer primary key, value text)"); con.execute("insert into evidence(value) values ('real')"); con.commit(); con.close()
        golden = hashlib.sha256(b"").hexdigest() if bad_golden else hashlib.sha256(b"S1:0:1").hexdigest()
        result = {
            "schema_version": "1.0.0", "contract_id": self.contract["contract_id"], "order_sha256": self.contract["order"]["sha256"],
            "provider_instances": ["gemini-r15-1", "codex-r15-1"], "completed_stages": ["AI1_AI7_EXPERT", "AI8_SYNTHESIS"],
            "proofs": [
                {"proof_id": "PATCH", "kind": "SOURCE_PATCH", "path": "fix.patch", "subject_paths": ["app/src/main/X.kt"]},
                {"proof_id": "BUILD", "kind": "BUILD_LOG", "path": "build.log", "subject_paths": ["app/src/main/X.kt"]},
                {"proof_id": "TEST", "kind": "TEST_LOG", "path": "tests.log", "subject_paths": ["app/src/main/X.kt"]},
                {"proof_id": "GOLDEN", "kind": "SHA256_GOLDEN", "path": "golden.txt", "subject_paths": ["S1:0:1"], "input_utf8": "S1:0:1", "claimed_sha256": golden},
                {"proof_id": "DB", "kind": "SQLITE_DATABASE", "path": "evidence.sqlite", "subject_paths": ["packager export"]},
            ],
            "closure_claims": [{"defect_id": "R15-C01", "subject_kind": "SOURCE_IMPLEMENTATION", "disposition": "CLOSED", "proof_refs": ["PATCH", "BUILD", "TEST", "GOLDEN", "DB"]}],
            "terminal_state": "PASS_WITH_CAVEATS_C1", "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
        }
        (rd / "RETURN.json").write_text(json.dumps(result), encoding="utf-8")
        files = sorted(p for p in rd.iterdir() if p.name != "SHA256SUMS.txt")
        (rd / "SHA256SUMS.txt").write_text("".join(f"{C.sha256_file(p)}  {p.name}\n" for p in files), encoding="utf-8")
        return rd

    def test_real_patch_build_test_golden_and_sqlite_pass(self):
        rd = self.make_return()
        receipt = C.validate_return(self.contract_path, self.root, rd, self.root / "gate")
        self.assertEqual(receipt["status"], "PASS_EVIDENCE_GATES_C1")

    def test_antigravity_false_golden_and_placeholder_sqlite_fail(self):
        rd = self.make_return(bad_golden=True, placeholder_sqlite=True)
        receipt = C.validate_return(self.contract_path, self.root, rd, self.root / "gate")
        self.assertEqual(receipt["status"], "FAIL_CLOSED")
        self.assertIn("FALSE_GOLDEN_HASH:GOLDEN", receipt["errors"])
        self.assertIn("PLACEHOLDER_EVIDENCE:DB", receipt["errors"])
        self.assertIn("NOT_SQLITE_DATABASE:DB", receipt["errors"])
        self.assertIn("PROVIDER_PASS_CONTRADICTS_GATE_FAILURE", receipt["errors"])

    def test_source_closure_without_build_chain_fails(self):
        rd = self.make_return()
        result = json.loads((rd / "RETURN.json").read_text())
        result["closure_claims"][0]["proof_refs"] = ["PATCH"]
        (rd / "RETURN.json").write_text(json.dumps(result), encoding="utf-8")
        files = sorted(p for p in rd.iterdir() if p.name != "SHA256SUMS.txt")
        (rd / "SHA256SUMS.txt").write_text("".join(f"{C.sha256_file(p)}  {p.name}\n" for p in files), encoding="utf-8")
        receipt = C.validate_return(self.contract_path, self.root, rd, self.root / "gate")
        self.assertIn("SOURCE_CLOSURE_WITHOUT_REAL_BUILD_CHAIN:R15-C01", receipt["errors"])

    def rewrite_return(self, rd, mutate):
        result = json.loads((rd / "RETURN.json").read_text())
        mutate(result)
        (rd / "RETURN.json").write_text(json.dumps(result), encoding="utf-8")
        files = sorted(p for p in rd.iterdir() if p.name != "SHA256SUMS.txt")
        (rd / "SHA256SUMS.txt").write_text("".join(f"{C.sha256_file(p)}  {p.name}\n" for p in files), encoding="utf-8")
        return C.validate_return(self.contract_path, self.root, rd, self.root / "gate")

    def test_patch_header_without_hunk_fails(self):
        rd = self.make_return()
        (rd / "fix.patch").write_text("diff --git a/x b/x\n--- a/x\n+++ b/x\n", encoding="utf-8")
        receipt = self.rewrite_return(rd, lambda result: None)
        self.assertIn("PATCH_NOT_APPLICABLE_DIFF:PATCH", receipt["errors"])

    def test_empty_closure_claims_fail(self):
        rd = self.make_return()
        receipt = self.rewrite_return(rd, lambda result: result.update(closure_claims=[]))
        self.assertIn("CLOSURE_CLAIMS_EMPTY", receipt["errors"])

    def test_unknown_claim_kind_and_disposition_fail(self):
        rd = self.make_return()
        def mutate(result):
            result["closure_claims"][0]["subject_kind"] = "UNKNOWN_KIND"
            result["closure_claims"][0]["disposition"] = "MAGIC_PASS"
        receipt = self.rewrite_return(rd, mutate)
        self.assertIn("CLAIM_SUBJECT_KIND:R15-C01", receipt["errors"])
        self.assertIn("CLAIM_DISPOSITION:R15-C01", receipt["errors"])

    def test_duplicate_provider_instances_fail(self):
        rd = self.make_return()
        receipt = self.rewrite_return(rd, lambda result: result.update(provider_instances=["gemini-r15-1", "gemini-r15-1"]))
        self.assertIn("PROVIDER_INSTANCE_BINDING", receipt["errors"])

    def test_short_execution_log_fails(self):
        rd = self.make_return()
        (rd / "build.log").write_text("x", encoding="utf-8")
        receipt = self.rewrite_return(rd, lambda result: None)
        self.assertIn("EXECUTION_LOG_TOO_SHORT:BUILD", receipt["errors"])

    def test_unbound_subject_path_fails(self):
        rd = self.make_return()
        def mutate(result):
            result["proofs"][0]["subject_paths"] = ["../../etc/passwd"]
        receipt = self.rewrite_return(rd, mutate)
        self.assertTrue(any(x.startswith("PROOF_SUBJECT_UNBOUND:PATCH:") for x in receipt["errors"]))

    def test_hold_terminal_state_cannot_pass_gate(self):
        rd = self.make_return()
        receipt = self.rewrite_return(rd, lambda result: result.update(terminal_state="HOLD_WITH_CAVEATS_C1"))
        self.assertIn("TERMINAL_STATE_NOT_PASS", receipt["errors"])


class WorkflowRegressionTests(unittest.TestCase):
    def setUp(self):
        self.workflow = (Path(__file__).parents[1] / ".github/workflows/nexus-agent-contract-run.yml").read_text(encoding="utf-8")

    def test_runner_context_is_not_used_in_job_level_env(self):
        job_env = self.workflow.split("    env:\n", 1)[1].split("    steps:\n", 1)[0]
        self.assertNotIn("${{ runner.", job_env)
        self.assertIn("GRADLE_USER_HOME=$RUNNER_TEMP/nexus-gradle-home", self.workflow)

    def test_bundle_manifest_excludes_itself(self):
        self.assertIn("find . -type f ! -name SHA256SUMS.txt", self.workflow)
        self.assertIn("xargs -0 -r sha256sum", self.workflow)

    def test_all_actions_are_pinned_to_full_commit_sha(self):
        for line in self.workflow.splitlines():
            if "uses:" not in line:
                continue
            ref = line.split("uses:", 1)[1].strip().split()[0]
            self.assertRegex(ref, r"^[^@]+@[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
