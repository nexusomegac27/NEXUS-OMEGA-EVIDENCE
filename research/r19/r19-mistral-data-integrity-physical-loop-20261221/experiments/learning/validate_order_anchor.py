"""Read-only CP60 order anchor validator. Does not grant authority."""
import argparse, hashlib, json
from pathlib import Path
import re

HEX64 = re.compile(r"[0-9a-f]{64}")
HEX40 = re.compile(r"[0-9a-f]{40}")
REQUIRED = set("schema id revision project lineage declared_date_local clock_quality roles goal scope authority claim_ceiling refs input_artifacts preconditions oracle budget stop_resume subresearch return_contract".split())
LANES = {"GEEP", "ANAGNORISIS", "KAIROS"}

def check(condition, message):
    if not condition:
        raise ValueError(message)

def pairs(items):
    result = {}
    for k, v in items:
        check(k not in result, "duplicate JSON key: " + k)
        result[k] = v
    return result

def digest(raw): return hashlib.sha256(raw).hexdigest()

def validate(root, anchor_path, expected_sha, expected_parent):
    root = Path(root).resolve()
    check(bool(HEX64.fullmatch(expected_sha)), "expected anchor hash required")
    check(bool(HEX40.fullmatch(expected_parent)), "expected immutable parent required")
    raw = Path(anchor_path).read_bytes()
    check(digest(raw) == expected_sha, "anchor hash")
    a = json.loads(raw, object_pairs_hook=pairs)
    check(set(a) == REQUIRED, "missing or unknown mandatory fields")
    check(a["schema"] == "nexus.order.anchor.v1" and a["project"] == "NEXUS_OMEGA", "schema/project")
    check(a["claim_ceiling"] == "C1_DESCRIPTIVE_ONLY" and a["clock_quality"] == "DECLARED_NOT_ATTESTED", "claim/clock")
    check(a["lineage"]["evidence_parent_commit"] == expected_parent and a["lineage"]["parent_anchor_ids"], "parent")
    check(a["roles"]["primary"] == "MISTRAL" and a["roles"]["integrator"] == "CURSOR", "roles")
    for field in ("physical","live_app","release","merge","source_push","claim_promotion","calibration_adopt"):
        check(a["authority"][field] is False, "unauthorized scope: " + field)
    check(set(a["subresearch"]) == LANES, "subresearch dispositions")
    check(set(a["refs"]) == {"order","adjudication","contract","validator","prior_learning"}, "required refs")
    for label, item in a["refs"].items():
        path = Path(item["path"])
        check(not path.is_absolute() and ".." not in path.parts, "unsafe ref")
        candidate = root / path
        check(not any((root.joinpath(*path.parts[:i])).is_symlink() for i in range(1,len(path.parts)+1)), "symlink")
        check(candidate.resolve().is_relative_to(root), "escaped ref")
        body = candidate.read_bytes()
        check(type(item["bytes"]) is int and len(body) == item["bytes"] and digest(body) == item["sha256"], "ref mismatch: "+label)
    for artifact in a["input_artifacts"]:
        check(bool(HEX64.fullmatch(artifact["sha256"])) and type(artifact["bytes"]) is int and artifact["bytes"] > 0, "input identity")
    return {"state":"ORDER_ANCHOR_VALID","id":a["id"],"refs":len(a["refs"]),"authority":"NONE_FROM_VALIDATOR","identity_authenticated":False}

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root", required=True); p.add_argument("--anchor", required=True)
    p.add_argument("--expected-sha256", required=True); p.add_argument("--expected-parent", required=True)
    a=p.parse_args()
    try:
        print(json.dumps(validate(a.root,a.anchor,a.expected_sha256,a.expected_parent)))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(json.dumps({"state":"REFUSED","reason":str(exc)}))
        raise SystemExit(1)
