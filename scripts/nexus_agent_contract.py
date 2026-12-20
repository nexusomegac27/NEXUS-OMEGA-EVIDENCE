#!/usr/bin/env python3
"""Deterministic NEXUS GitHub agent-contract compiler and evidence gate.

This module deliberately separates transport/provenance checks from scientific
truth.  It never treats a provider's own replacement model as proof that the
repository implementation was repaired.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import sys
import os
import shutil
import urllib.request
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

HEX64 = re.compile(r"^[0-9a-f]{64}$")
CONTRACT_ID = re.compile(r"^NEXUS_OMEGA_AGENT_CONTRACT_[A-Z0-9][A-Z0-9_-]{7,127}$")
ALLOWED_ADAPTERS = {"GEMINI_CLI", "CODEX_ACTION", "EXTERNAL_GITHUB_AGENT"}
ALLOWED_PROVIDER_FAMILIES = {"GOOGLE_GEMINI", "OPENAI_CODEX", "EXTERNAL_PROVIDER"}
PROOF_KINDS = {"SHA256_GOLDEN", "SQLITE_DATABASE", "SOURCE_PATCH", "BUILD_LOG", "TEST_LOG", "SOURCE_FILE"}
PLACEHOLDER_PATTERNS = (
    re.compile(rb"(?:^|[^A-Z0-9])PLACEHOLDER(?:[^A-Z0-9]|$)", re.IGNORECASE),
    re.compile(rb"\bSIMULATED(?:_EVIDENCE|\s+(?:BUILD|TEST)\s+LOG)?\b", re.IGNORECASE),
    re.compile(rb"\bFAKE(?:_SQLITE|\s+EVIDENCE)?\b", re.IGNORECASE),
    re.compile(rb"\bDUMMY(?:_BYTES|\s+EVIDENCE)?\b", re.IGNORECASE),
)
MIN_EXECUTION_LOG_BYTES = 64
CLAIM_SUBJECT_KINDS = {"SOURCE_IMPLEMENTATION", "DATA_EVIDENCE", "DOCUMENTATION", "WORKFLOW"}
CLAIM_DISPOSITIONS = {"CLOSED", "OPEN", "PARTIAL", "NOT_RUN", "SOURCE_GAP", "REJECTED"}
TRANSIENT_HTTP = {429, 500, 502, 503, 504}


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def strict_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("DUPLICATE_JSON_KEY:" + key)
        out[key] = value
    return out


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=strict_object)


def dump_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_rel(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value or "\\" in value or "\x00" in value or ":" in value:
        raise ValueError("UNSAFE_PATH")
    path = PurePosixPath(value)
    if path.is_absolute() or str(path) != value or any(p in ("", ".", "..") for p in value.split("/")):
        raise ValueError("UNSAFE_PATH")
    return path


def under(root: Path, rel: str, *, must_exist: bool = True) -> Path:
    target = root.joinpath(*safe_rel(rel).parts)
    resolved_root = root.resolve()
    resolved = target.resolve(strict=must_exist)
    if resolved != resolved_root and resolved_root not in resolved.parents:
        raise ValueError("PATH_ESCAPE:" + rel)
    return resolved


def exact_keys(obj: dict, required: set[str], optional: set[str] = frozenset(), label: str = "OBJECT") -> None:
    missing = required - set(obj)
    extra = set(obj) - required - optional
    if missing:
        raise ValueError(f"{label}_MISSING:" + ",".join(sorted(missing)))
    if extra:
        raise ValueError(f"{label}_EXTRA:" + ",".join(sorted(extra)))


def validate_contract(contract: dict, root: Path) -> list[str]:
    errors: list[str] = []
    try:
        exact_keys(contract, {"schema_version", "contract_id", "repository", "claim_ceiling", "identity", "execution_policy", "order", "assets", "stages", "return_contract"})
        if contract["schema_version"] != "1.0.0":
            errors.append("SCHEMA_VERSION")
        if not CONTRACT_ID.fullmatch(contract["contract_id"]):
            errors.append("CONTRACT_ID")
        if contract["claim_ceiling"] != "C1_DESCRIPTIVE_ONLY":
            errors.append("CLAIM_CEILING")
        if contract["repository"] != "nexusomegac27/NEXUS-OMEGA-EVIDENCE":
            errors.append("REPOSITORY")

        identity = contract["identity"]
        exact_keys(identity, {"profile", "display_mark", "document_class", "object_id", "lineage_id", "revision", "sequence", "parent_object_id", "naming_profile", "detached_seal_required"}, label="IDENTITY")
        if identity["profile"] != "NEXUS_OMEGA_DOCUMENT_IDENTITY_AND_SEAL_V1": errors.append("IDENTITY_PROFILE")
        if identity["display_mark"] != "NEXUS Ω" or identity["document_class"] != "RUN_CONTRACT": errors.append("IDENTITY_CLASS_OR_MARK")
        if identity["object_id"] != contract["contract_id"] or identity["detached_seal_required"] is not True: errors.append("IDENTITY_OBJECT_BINDING")
        if identity["naming_profile"] != "ASCII_CANONICAL_UTF8_DISPLAY": errors.append("IDENTITY_NAMING_PROFILE")

        policy = contract["execution_policy"]
        exact_keys(policy, {"provider_retry", "workspace_isolation", "preflight_required"}, label="EXECUTION_POLICY")
        retry = policy["provider_retry"]
        exact_keys(retry, {"transient_http_statuses", "max_attempts", "backoff_seconds", "capacity_exhausted_state", "fallback_independence"}, label="PROVIDER_RETRY")
        if set(retry["transient_http_statuses"]) != TRANSIENT_HTTP or retry["max_attempts"] != 3:
            errors.append("PROVIDER_RETRY_POLICY")
        if retry["capacity_exhausted_state"] != "BLOCKED_PROVIDER_CAPACITY": errors.append("PROVIDER_CAPACITY_STATE")
        if retry["fallback_independence"] != "SAME_PROVIDER_NOT_INDEPENDENT": errors.append("FALLBACK_INDEPENDENCE")
        if len(retry["backoff_seconds"]) != retry["max_attempts"] - 1: errors.append("BACKOFF_SHAPE")
        workspace = policy["workspace_isolation"]
        exact_keys(workspace, {"gradle_user_home", "gh_config_dir", "xdg_config_home", "reuse_global_user_profile"}, label="WORKSPACE_ISOLATION")
        if any(workspace[k] != "RUNNER_TEMP" for k in ("gradle_user_home", "gh_config_dir", "xdg_config_home")) or workspace["reuse_global_user_profile"] is not False:
            errors.append("WORKSPACE_NOT_ISOLATED")
        required_preflight = {"ASSETS_REHASHED", "WORKSPACE_WRITABLE", "TOOLCHAIN_DISCOVERED", "PROVIDER_AUTH_PRESENT", "DISK_CAPACITY_RECORDED"}
        if not required_preflight.issubset(set(policy["preflight_required"])): errors.append("PREFLIGHT_INCOMPLETE")

        order = contract["order"]
        exact_keys(order, {"object", "path", "bytes", "sha256"}, label="ORDER")
        order_path = under(root, order["path"])
        raw = order_path.read_bytes()
        if len(raw) != order["bytes"]:
            errors.append("ORDER_BYTES_MISMATCH")
        if not HEX64.fullmatch(str(order["sha256"])) or sha256_bytes(raw) != order["sha256"]:
            errors.append("ORDER_SHA256_MISMATCH")

        asset_ids = set()
        for asset in contract["assets"]:
            exact_keys(asset, {"asset_id", "transport", "uri", "filename", "bytes", "sha256", "required"}, label="ASSET")
            safe_rel(asset["filename"])
            if asset["asset_id"] in asset_ids:
                errors.append("DUPLICATE_ASSET_ID:" + asset["asset_id"])
            asset_ids.add(asset["asset_id"])
            if asset["transport"] not in {"GITHUB_REPOSITORY_FILE", "GITHUB_RELEASE_ASSET", "GITHUB_ACTIONS_ARTIFACT"}:
                errors.append("ASSET_TRANSPORT:" + asset["asset_id"])
            if type(asset["bytes"]) is not int or asset["bytes"] <= 0 or not HEX64.fullmatch(str(asset["sha256"])):
                errors.append("ASSET_BINDING:" + asset["asset_id"])
            if asset["transport"] == "GITHUB_REPOSITORY_FILE":
                asset_path = under(root, asset["uri"])
                data = asset_path.read_bytes()
                if len(data) != asset["bytes"] or sha256_bytes(data) != asset["sha256"]:
                    errors.append("ASSET_FILE_MISMATCH:" + asset["asset_id"])
            elif not str(asset["uri"]).startswith(("https://github.com/", "https://api.github.com/")):
                errors.append("NON_GITHUB_ASSET_URI:" + asset["asset_id"])

        stages = contract["stages"]
        if not isinstance(stages, list) or not stages:
            errors.append("STAGES_EMPTY")
        prior_ids: list[str] = []
        providers: dict[str, str] = {}
        for position, stage in enumerate(stages, 1):
            exact_keys(stage, {"sequence", "stage_id", "role", "provider_adapter", "provider_family", "provider_instance", "depends_on", "objective", "required_outputs"}, label="STAGE")
            if stage["sequence"] != position:
                errors.append("STAGE_SEQUENCE:" + str(stage.get("stage_id")))
            if stage["provider_adapter"] not in ALLOWED_ADAPTERS:
                errors.append("STAGE_ADAPTER:" + stage["stage_id"])
            if stage["provider_family"] not in ALLOWED_PROVIDER_FAMILIES:
                errors.append("STAGE_PROVIDER_FAMILY:" + stage["stage_id"])
            expected_dep = [] if position == 1 else [prior_ids[-1]]
            if stage["depends_on"] != expected_dep:
                errors.append("NON_CAUSAL_STAGE_DEPENDENCY:" + stage["stage_id"])
            if stage["stage_id"] in prior_ids:
                errors.append("DUPLICATE_STAGE_ID:" + stage["stage_id"])
            if stage["role"] == "AI-8_SYNTHESIS" and any(providers[p] == stage["provider_instance"] for p in stage["depends_on"]):
                errors.append("AI8_NOT_INDEPENDENT:" + stage["stage_id"])
            if stage["role"] == "AI-8_SYNTHESIS" and any(
                next(x["provider_family"] for x in stages if x["stage_id"] == p) == stage["provider_family"]
                for p in stage["depends_on"]
            ):
                errors.append("AI8_PROVIDER_FAMILY_NOT_INDEPENDENT:" + stage["stage_id"])
            prior_ids.append(stage["stage_id"])
            providers[stage["stage_id"]] = stage["provider_instance"]

        ret = contract["return_contract"]
        exact_keys(ret, {"directory", "completion_file", "manifest_file", "required_files", "source_closure_requires"}, label="RETURN_CONTRACT")
        safe_rel(ret["directory"]); safe_rel(ret["completion_file"]); safe_rel(ret["manifest_file"])
        if ret["completion_file"] not in ret["required_files"] or ret["manifest_file"] not in ret["required_files"]:
            errors.append("RETURN_CONTROL_FILES_NOT_REQUIRED")
        if sorted(set(ret["source_closure_requires"])) != sorted({"SOURCE_PATCH", "BUILD_LOG", "TEST_LOG"}):
            errors.append("SOURCE_CLOSURE_GATE_WEAKENED")
    except (KeyError, TypeError, ValueError, OSError, json.JSONDecodeError) as exc:
        errors.append(type(exc).__name__ + ":" + str(exc))
    return sorted(set(errors))


def compile_prompt(contract: dict, root: Path) -> str:
    order_text = under(root, contract["order"]["path"]).read_text(encoding="utf-8-sig")
    lines = [
        "# NEXUS OMEGA GitHub-bound agent contract",
        "",
        f"CONTRACT_ID = `{contract['contract_id']}`",
        "CLAIM_CEILING = `C1_DESCRIPTIVE_ONLY`",
        "",
        "Execute the stages below in sequence. Do not invent missing inputs and do not close a source defect with a replacement model. Write only the declared return directory. Every CLOSED source-implementation claim requires an actual patch, a build log, and a test log over the bound source subject.",
        "",
    ]
    for stage in contract["stages"]:
        lines += [f"## {stage['sequence']}. {stage['stage_id']} — {stage['role']}", "", stage["objective"], "", "Required outputs: " + ", ".join(stage["required_outputs"]), ""]
    lines += ["## Canonical order (byte-verified by the runner)", "", order_text, ""]
    return "\n".join(lines)


def prepare(contract_path: Path, root: Path, out: Path) -> dict:
    contract = load_json(contract_path)
    errors = validate_contract(contract, root)
    out.mkdir(parents=True, exist_ok=True)
    receipt = {
        "object": "NEXUS_AGENT_CONTRACT_PREPARE_RECEIPT_V1",
        "contract_id": contract.get("contract_id"),
        "status": "PASS" if not errors else "FAIL_CLOSED",
        "errors": errors,
        "recorded_at_utc": utc_now(),
        "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
        "scientific_truth": "NOT_ESTABLISHED",
    }
    dump_json(out / "06_NEXUS_OMEGA_PREPARE_GATE.json", receipt)
    if errors:
        return receipt
    prompt = compile_prompt(contract, root)
    (out / "00_NEXUS_OMEGA_ORDER.md").write_text(prompt, encoding="utf-8")
    dump_json(out / "01_NEXUS_OMEGA_RUN_CONTRACT.json", contract)
    dump_json(out / "03_NEXUS_OMEGA_EXECUTION_PLAN.json", {
        "contract_id": contract["contract_id"],
        "omega_identity": contract["identity"],
        "order_sha256": contract["order"]["sha256"],
        "stages": contract["stages"],
        "return_directory": contract["return_contract"]["directory"],
        "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
    })
    return receipt


def fetch_assets(contract_path: Path, root: Path, out: Path, token_env: str | None) -> dict:
    contract = load_json(contract_path)
    errors = validate_contract(contract, root)
    out.mkdir(parents=True, exist_ok=True)
    token = os.getenv(token_env, "") if token_env else ""
    fetched = []
    if not errors:
        for asset in contract["assets"]:
            target = out.joinpath(*safe_rel(asset["filename"]).parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            try:
                if asset["transport"] == "GITHUB_REPOSITORY_FILE":
                    shutil.copyfile(under(root, asset["uri"]), target)
                else:
                    headers = {"Accept": "application/octet-stream", "User-Agent": "nexus-agent-contract-v1"}
                    if token: headers["Authorization"] = "Bearer " + token
                    request = urllib.request.Request(asset["uri"], headers=headers)
                    with urllib.request.urlopen(request, timeout=120) as response, target.open("wb") as handle:
                        shutil.copyfileobj(response, handle, length=1024 * 1024)
                actual_bytes = target.stat().st_size
                actual_sha = sha256_file(target)
                if actual_bytes != asset["bytes"] or actual_sha != asset["sha256"]:
                    errors.append("FETCHED_ASSET_MISMATCH:" + asset["asset_id"])
                    target.unlink(missing_ok=True)
                else:
                    fetched.append({"asset_id": asset["asset_id"], "filename": asset["filename"], "bytes": actual_bytes, "sha256": actual_sha})
            except (OSError, ValueError, urllib.error.URLError) as exc:
                if asset["required"]: errors.append("ASSET_FETCH_FAILED:" + asset["asset_id"] + ":" + type(exc).__name__)
    receipt = {"object": "NEXUS_AGENT_CONTRACT_ASSET_RECEIPT_V1", "contract_id": contract.get("contract_id"),
               "status": "PASS" if not errors else "FAIL_CLOSED", "fetched": fetched,
               "errors": sorted(set(errors)), "recorded_at_utc": utc_now(),
               "claim_ceiling": "C1_DESCRIPTIVE_ONLY", "scientific_truth": "NOT_ESTABLISHED"}
    dump_json(out / "02_NEXUS_OMEGA_ASSET_MANIFEST.json", receipt)
    return receipt


def classify_provider_error(text: str) -> dict:
    upper = text.upper()
    statuses = {int(x) for x in re.findall(r"(?:HTTP\s*)?([45][0-9]{2})", upper)}
    transient = bool(statuses & TRANSIENT_HTTP) or "UNAVAILABLE" in upper or "NO CAPACITY" in upper
    if transient:
        state = "RETRY_TRANSIENT_PROVIDER_CAPACITY"
    elif "ACCESSDENIED" in upper or "ACCESS IS DENIED" in upper or "PERMISSION DENIED" in upper:
        state = "BLOCKED_EXECUTION_ENVIRONMENT"
    else:
        state = "BLOCKED_PROVIDER_NONTRANSIENT"
    return {"classification": state, "retry": transient,
            "observed_http_statuses": sorted(statuses),
            "scientific_counterevidence": False,
            "claim_ceiling": "C1_DESCRIPTIVE_ONLY"}


def environment_preflight(out: Path, require_provider_auth: bool) -> dict:
    errors = []
    runner_temp = Path(os.environ.get("RUNNER_TEMP", "")).resolve() if os.environ.get("RUNNER_TEMP") else None
    paths = {}
    for name in ("GRADLE_USER_HOME", "GH_CONFIG_DIR", "XDG_CONFIG_HOME"):
        value = os.environ.get(name)
        if not value:
            errors.append("ENV_PATH_MISSING:" + name); continue
        path = Path(value).resolve(); paths[name] = str(path)
        if runner_temp is None or (path != runner_temp and runner_temp not in path.parents):
            errors.append("ENV_PATH_NOT_RUNNER_TEMP:" + name)
        try:
            path.mkdir(parents=True, exist_ok=True)
            probe = path / ".nexus-write-probe"; probe.write_bytes(b"NEXUS_OMEGA\n"); probe.unlink()
        except OSError:
            errors.append("ENV_PATH_NOT_WRITABLE:" + name)
    tools = {name: shutil.which(name) for name in ("python", "git", "java")}
    errors += ["TOOL_NOT_FOUND:" + name for name, value in tools.items() if not value]
    auth = {"GEMINI_API_KEY": bool(os.environ.get("GEMINI_API_KEY")),
            "OPENAI_API_KEY": bool(os.environ.get("OPENAI_API_KEY"))}
    if require_provider_auth:
        errors += ["PROVIDER_AUTH_MISSING:" + name for name, present in auth.items() if not present]
    disk = shutil.disk_usage(out.parent if out.parent.exists() else Path.cwd())
    receipt = {"object": "NEXUS_OMEGA_EXECUTION_ENVIRONMENT_PREFLIGHT_V1",
               "status": "PASS" if not errors else "FAIL_CLOSED",
               "workspace_paths": paths, "tools": tools, "provider_auth_present": auth,
               "disk_free_bytes": disk.free, "errors": sorted(set(errors)),
               "recorded_at_utc": utc_now(), "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
               "scientific_counterevidence": False}
    dump_json(out, receipt)
    return receipt


def parse_sums(path: Path) -> tuple[dict[str, str], list[str]]:
    entries: dict[str, str] = {}
    errors = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            errors.append("INVALID_SHA256SUMS_LINE")
            continue
        digest, name = match.groups()
        try: safe_rel(name)
        except ValueError: errors.append("UNSAFE_MANIFEST_PATH:" + name); continue
        if name in entries: errors.append("DUPLICATE_MANIFEST_PATH:" + name)
        entries[name] = digest
    return entries, errors


def inspect_proof(proof: dict, return_dir: Path, root: Path) -> list[str]:
    errors = []
    try:
        exact_keys(proof, {"proof_id", "kind", "path", "subject_paths"}, {"input_utf8", "claimed_sha256"}, "PROOF")
        kind = proof["kind"]
        if kind not in PROOF_KINDS:
            return ["UNKNOWN_PROOF_KIND:" + str(kind)]
        path = under(return_dir, proof["path"])
        data = path.read_bytes()
        if not data:
            errors.append("EMPTY_PROOF:" + proof["proof_id"])
        if any(pattern.search(data) for pattern in PLACEHOLDER_PATTERNS):
            errors.append("PLACEHOLDER_EVIDENCE:" + proof["proof_id"])
        if not isinstance(proof["subject_paths"], list) or not proof["subject_paths"]:
            errors.append("PROOF_SUBJECT_MISSING:" + proof["proof_id"])
        elif kind in {"SOURCE_PATCH", "BUILD_LOG", "TEST_LOG", "SOURCE_FILE"}:
            for subject_path in proof["subject_paths"]:
                try:
                    subject = under(root, subject_path)
                    if not subject.is_file():
                        errors.append("PROOF_SUBJECT_NOT_FILE:" + proof["proof_id"] + ":" + subject_path)
                except (TypeError, ValueError, OSError):
                    errors.append("PROOF_SUBJECT_UNBOUND:" + proof["proof_id"] + ":" + str(subject_path))
        if kind in {"BUILD_LOG", "TEST_LOG"} and len(data) < MIN_EXECUTION_LOG_BYTES:
            errors.append("EXECUTION_LOG_TOO_SHORT:" + proof["proof_id"])
        if kind == "SHA256_GOLDEN":
            claimed = proof.get("claimed_sha256")
            actual = sha256_bytes(str(proof.get("input_utf8", "")).encode("utf-8"))
            if claimed != actual:
                errors.append("FALSE_GOLDEN_HASH:" + proof["proof_id"])
        elif kind == "SQLITE_DATABASE":
            if not data.startswith(b"SQLite format 3\x00"):
                errors.append("NOT_SQLITE_DATABASE:" + proof["proof_id"])
            else:
                try:
                    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
                    result = con.execute("PRAGMA integrity_check").fetchone()[0]
                    con.close()
                    if result != "ok": errors.append("SQLITE_INTEGRITY:" + proof["proof_id"])
                except sqlite3.Error:
                    errors.append("SQLITE_UNREADABLE:" + proof["proof_id"])
        elif kind == "SOURCE_PATCH":
            has_headers = b"diff --git " in data and b"--- " in data and b"+++ " in data
            has_hunk = re.search(rb"(?m)^@@\s+-.+\s+\+.+\s+@@", data) is not None
            has_change = re.search(rb"(?m)^[+-](?![+-]{2}\s).+", data) is not None
            if not (has_headers and has_hunk and has_change):
                errors.append("PATCH_NOT_APPLICABLE_DIFF:" + proof["proof_id"])
    except (KeyError, TypeError, ValueError, OSError) as exc:
        errors.append("PROOF_ERROR:" + type(exc).__name__ + ":" + str(exc))
    return errors


def validate_return(contract_path: Path, root: Path, return_dir: Path, out: Path) -> dict:
    contract = load_json(contract_path)
    errors = validate_contract(contract, root)
    ret_spec = contract["return_contract"]
    out.mkdir(parents=True, exist_ok=True)
    try:
        return_dir = return_dir.resolve(strict=True)
        required = set(ret_spec["required_files"])
        present = {p.relative_to(return_dir).as_posix() for p in return_dir.rglob("*") if p.is_file()}
        errors += ["RETURN_FILE_MISSING:" + x for x in sorted(required - present)]
        sums_path = return_dir / ret_spec["manifest_file"]
        if sums_path.is_file():
            sums, sum_errors = parse_sums(sums_path); errors += sum_errors
            data_files = present - {ret_spec["manifest_file"]}
            errors += ["MANIFEST_ENTRY_MISSING:" + x for x in sorted(data_files - set(sums))]
            errors += ["MANIFEST_TARGET_MISSING:" + x for x in sorted(set(sums) - data_files)]
            for name, digest in sums.items():
                target = under(return_dir, name)
                if sha256_file(target) != digest: errors.append("MANIFEST_DIGEST_MISMATCH:" + name)

        completion = return_dir / ret_spec["completion_file"]
        if completion.is_file():
            result = load_json(completion)
            exact_keys(result, {"schema_version", "contract_id", "order_sha256", "provider_instances", "completed_stages", "proofs", "closure_claims", "terminal_state", "claim_ceiling"}, label="RETURN")
            if result["schema_version"] != "1.0.0" or result["contract_id"] != contract["contract_id"]:
                errors.append("RETURN_CONTRACT_BINDING")
            if result["order_sha256"] != contract["order"]["sha256"]:
                errors.append("RETURN_ORDER_BINDING")
            if result["claim_ceiling"] != "C1_DESCRIPTIVE_ONLY": errors.append("RETURN_CLAIM_CEILING")
            expected_stages = [x["stage_id"] for x in contract["stages"]]
            if result["completed_stages"] != expected_stages: errors.append("STAGE_COMPLETION_ORDER")
            expected_instances = [x["provider_instance"] for x in contract["stages"]]
            if result["provider_instances"] != expected_instances or len(set(result["provider_instances"])) != len(result["provider_instances"]):
                errors.append("PROVIDER_INSTANCE_BINDING")
            proofs = {p.get("proof_id"): p for p in result["proofs"] if isinstance(p, dict)}
            if None in proofs or len(proofs) != len(result["proofs"]): errors.append("DUPLICATE_OR_MISSING_PROOF_ID")
            for proof in result["proofs"]: errors += inspect_proof(proof, return_dir, root)
            if not isinstance(result["closure_claims"], list) or not result["closure_claims"]:
                errors.append("CLOSURE_CLAIMS_EMPTY")
            for claim in result["closure_claims"]:
                exact_keys(claim, {"defect_id", "subject_kind", "disposition", "proof_refs"}, label="CLAIM")
                if claim["subject_kind"] not in CLAIM_SUBJECT_KINDS:
                    errors.append("CLAIM_SUBJECT_KIND:" + claim["defect_id"])
                if claim["disposition"] not in CLAIM_DISPOSITIONS:
                    errors.append("CLAIM_DISPOSITION:" + claim["defect_id"])
                missing = [p for p in claim["proof_refs"] if p not in proofs]
                if missing: errors.append("CLAIM_PROOF_MISSING:" + claim["defect_id"])
                if claim["disposition"] == "CLOSED" and claim["subject_kind"] == "SOURCE_IMPLEMENTATION":
                    kinds = {proofs[p]["kind"] for p in claim["proof_refs"] if p in proofs}
                    needed = set(ret_spec["source_closure_requires"])
                    if not needed.issubset(kinds): errors.append("SOURCE_CLOSURE_WITHOUT_REAL_BUILD_CHAIN:" + claim["defect_id"])
            if not isinstance(result["terminal_state"], str) or not result["terminal_state"].startswith("PASS"):
                errors.append("TERMINAL_STATE_NOT_PASS")
            if isinstance(result["terminal_state"], str) and result["terminal_state"].startswith("PASS") and errors:
                errors.append("PROVIDER_PASS_CONTRADICTS_GATE_FAILURE")
    except (KeyError, TypeError, ValueError, OSError, json.JSONDecodeError) as exc:
        errors.append(type(exc).__name__ + ":" + str(exc))

    errors = sorted(set(errors))
    receipt = {
        "object": "NEXUS_AGENT_CONTRACT_RETURN_GATE_RECEIPT_V1",
        "contract_id": contract.get("contract_id"),
        "status": "PASS_EVIDENCE_GATES_C1" if not errors else "FAIL_CLOSED",
        "errors": errors,
        "recorded_at_utc": utc_now(),
        "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
        "scientific_truth": "NOT_ESTABLISHED",
        "claim_promotion": False,
    }
    dump_json(out / "06_NEXUS_OMEGA_EVIDENCE_GATE.json", receipt)
    return receipt


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="command", required=True)
    a = sp.add_parser("prepare")
    a.add_argument("--contract", type=Path, required=True); a.add_argument("--root", type=Path, default=Path.cwd()); a.add_argument("--out", type=Path, required=True)
    f = sp.add_parser("fetch-assets")
    f.add_argument("--contract", type=Path, required=True); f.add_argument("--root", type=Path, default=Path.cwd()); f.add_argument("--out", type=Path, required=True); f.add_argument("--token-env")
    b = sp.add_parser("validate-return")
    b.add_argument("--contract", type=Path, required=True); b.add_argument("--root", type=Path, default=Path.cwd()); b.add_argument("--return-dir", type=Path, required=True); b.add_argument("--out", type=Path, required=True)
    c = sp.add_parser("classify-provider-error")
    c.add_argument("--error-file", type=Path, required=True); c.add_argument("--github-output", type=Path)
    e = sp.add_parser("preflight")
    e.add_argument("--out", type=Path, required=True); e.add_argument("--require-provider-auth", action="store_true")
    return p


def main() -> int:
    ns = parser().parse_args()
    if ns.command == "classify-provider-error":
        result = classify_provider_error(ns.error_file.read_text(encoding="utf-8", errors="replace"))
        if ns.github_output:
            with ns.github_output.open("a", encoding="utf-8") as handle:
                handle.write("retry=" + str(result["retry"]).lower() + "\n")
                handle.write("classification=" + result["classification"] + "\n")
        print(json.dumps(result, sort_keys=True)); return 0
    if ns.command == "preflight":
        result = environment_preflight(ns.out, ns.require_provider_auth)
        print(json.dumps(result, sort_keys=True)); return 0 if result["status"] == "PASS" else 1
    if ns.command == "prepare": result = prepare(ns.contract, ns.root.resolve(), ns.out)
    elif ns.command == "fetch-assets": result = fetch_assets(ns.contract, ns.root.resolve(), ns.out, ns.token_env)
    else: result = validate_return(ns.contract, ns.root.resolve(), ns.return_dir, ns.out)
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"].startswith("PASS") else 1


if __name__ == "__main__":
    sys.exit(main())
