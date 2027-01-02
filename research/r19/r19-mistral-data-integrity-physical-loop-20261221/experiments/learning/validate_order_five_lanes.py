"""Read-only extension for the existing WAKE and v1 anchor. No authority granted."""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import json
import runpy

LANES = {"GEEP", "ANAGNORISIS", "KAIROS", "GNOMON", "BTRF"}
BASE = "experiments/learning/validate_order_anchor.py"
WAKE = "experiments/wake_irp_v01_3/wake.py"
EXT = "experiments/learning/R53_FIVE_LANE_BTRF_EVOLUTION_CONTRACT_V1.json"
SELF = "experiments/learning/validate_order_five_lanes.py"

def require(ok, label):
    if not ok:
        raise ValueError(label)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def unique(items):
    result = {}
    for key, value in items:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result

def load(b):
    return json.loads(b, object_pairs_hook=unique,
                      parse_constant=lambda x: require(False, "nonfinite JSON"))

def read(root, rel):
    require(isinstance(rel, str) and rel and not rel.startswith("/") and "\\" not in rel and ":" not in rel, "unsafe path")
    path = PurePosixPath(rel)
    require(str(path) == rel and all(x not in ("", ".", "..") for x in rel.split("/")), "unsafe component")
    p = root
    for part in path.parts:
        p = p / part
        require(not p.is_symlink(), "symlink refused")
    return p.read_bytes()

def bound(root, ref):
    raw = read(root, ref["path"])
    require(type(ref["bytes"]) is int and len(raw) == ref["bytes"] and sha(raw) == ref["sha256"], "ref mismatch: " + ref["path"])
    return raw

def validate(root, anchor, anchor_sha, parent, manifest, manifest_sha):
    root = Path(root).resolve(strict=True)
    raw = read(root, anchor)
    require(sha(raw) == anchor_sha, "anchor hash")
    a = load(raw)
    require(a["lineage"]["evidence_parent_commit"] == parent, "parent")
    require(a["authority"]["physical"] is False and a["authority"]["live_app"] is False, "authority")
    # Verify both inherited executables before importing their existing functions.
    require(a["refs"]["validator"]["path"] == BASE, "base validator path")
    bound(root, a["refs"]["validator"])
    refs = a["oracle"]["additional_refs"]
    for k, v in refs.items():
        require(k == v["path"], "ref key mismatch")
        bound(root, v)
    require(all(x in refs for x in (WAKE, EXT, SELF)), "required extension")
    v1 = runpy.run_path(str(root / BASE))["validate"](root, root / anchor, anchor_sha, parent)
    require(v1["state"] == "ORDER_ANCHOR_VALID", "v1")
    m = load(read(root, manifest))
    require(m["parent"] == parent and m["refs"]["order"] == a["refs"]["order"] and m["refs"]["adjudication"] == a["refs"]["adjudication"], "manifest/anchor divergence")
    wake = runpy.run_path(str(root / WAKE))["wake"](root, manifest, manifest_sha, "MISTRAL")
    contract = load(bound(root, refs[EXT]))
    require(set(contract["lanes"]) == LANES == set(contract["required_terminal_lanes"]), "contract lanes")
    require(set(a["oracle"]["five_lane_dispositions"]) == LANES, "anchor five lanes")
    require(all(a["oracle"]["five_lane_dispositions"][k] == contract["lanes"][k]["mode"] for k in LANES), "lane disposition mismatch")
    require(set(a["subresearch"]) == {"GEEP", "ANAGNORISIS", "KAIROS"}, "historical v1 lanes")
    require(contract["authority"] == "NONE_FROM_FRAMEWORKS" and contract["claim_ceiling"] == a["claim_ceiling"] == "C1_DESCRIPTIVE_ONLY", "contract authority")
    idx = bound(root, m["refs"]["index"])
    lines = idx.splitlines(keepends=True)
    prev = a["oracle"]["prior_index"]
    n = prev["rows"]
    prefix = b"".join(lines[:n])
    require(len(lines) == n + 1 and len(prefix) == prev["bytes"] and sha(prefix) == prev["sha256"], "index prefix")
    rows = [load(x) for x in lines]
    row = rows[-1]
    require(row["parents"] == a["lineage"]["parent_anchor_ids"] and all(p in {x.get("id") for x in rows[:-1]} for p in row["parents"]), "index parent")
    require(row["verification"]["order_anchor"]["sha256"] == anchor_sha and row["sha256"] == a["refs"]["order"]["sha256"], "index order binding")
    require(row["source_commit"] == parent and row["role"] == "AXIOM_CANONICAL_MISTRAL_ORDER", "index lineage")
    gate_ref = a["oracle"]["gate_names_ref"]
    names = load(bound(root, gate_ref))["original_26_names"]
    require(len(names) == len(set(names)) == 26 and sha(json.dumps(names, separators=(",", ":"), ensure_ascii=False).encode()) == a["oracle"]["original_26_names_sha256"], "gate names")
    return {"state":"ORDER_ANCHOR_VALID_FIVE_LANES","wake":wake["state"],"v1":v1["state"],
            "additional_refs":len(refs),"index_rows":len(rows),"prefix":"MATCH","gate_names":"26/26_MATCH",
            "lanes":sorted(LANES),"authority":"NONE_FROM_VALIDATOR","identity_authenticated":False}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", required=True)
    p.add_argument("--anchor", required=True)
    p.add_argument("--expected-sha256", required=True)
    p.add_argument("--expected-parent", required=True)
    p.add_argument("--manifest", required=True)
    p.add_argument("--manifest-sha256", required=True)
    a = p.parse_args()
    try:
        print(json.dumps(validate(a.root, a.anchor, a.expected_sha256, a.expected_parent,
                                  a.manifest, a.manifest_sha256), sort_keys=True))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(json.dumps({"state":"REFUSED","reason":str(exc),"authority":"NONE_FROM_VALIDATOR"}))
        raise SystemExit(1)

if __name__ == "__main__":
    main()
