"""Additive CP79 read-only VIGIL extension. No execution/cryptographic authority."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy

BASE = "experiments/learning/validate_order_five_lanes.py"
EXT = "experiments/learning/R53_VIGIL_SIXTH_LANE_CONTRACT_V1.json"
SCOPE = "checkpoints/CP79_OPPO_SCOPED_OPERATOR_AUTHORITY.json"
SELF = "experiments/learning/validate_order_six_lanes.py"

def validate(root, anchor, anchor_sha, parent, manifest, manifest_sha):
    root = Path(root).resolve(strict=True)
    raw = (root / anchor).read_bytes()
    if hashlib.sha256(raw).hexdigest() != anchor_sha:
        raise ValueError("anchor hash")
    a = json.loads(raw)
    refs = a["oracle"]["additional_refs"]
    for p in (BASE, EXT, SCOPE, SELF):
        f = root / p
        r = refs[p]
        data = f.read_bytes()
        if f.is_symlink() or r["path"] != p or len(data) != r["bytes"] or hashlib.sha256(data).hexdigest() != r["sha256"]:
            raise ValueError("extension ref mismatch " + p)
    old = runpy.run_path(str(root / BASE))["validate"](root, anchor, anchor_sha, parent, manifest, manifest_sha)
    contract = json.loads((root / EXT).read_bytes())
    scope = json.loads((root / SCOPE).read_bytes())
    modes = a["oracle"]["six_lane_dispositions"]
    if {k:v for k,v in modes.items() if k != "VIGIL"} != a["oracle"]["five_lane_dispositions"] or set(modes) != set(old["lanes"]) | {"VIGIL"} or modes["VIGIL"] != contract["mode"]:
        raise ValueError("six lanes mismatch")
    if contract["authority"] != "NONE_FROM_FRAMEWORKS" or contract["primary_app_dependency"] is not False or scope["target"]["lab_package"] != "com.nexusomega.maps.oppoqualr2" or scope["target"]["historical_package_mutation"] is not False:
        raise ValueError("scope/contract mismatch")
    if a["authority"]["physical"] is not False or a["authority"]["live_app"] is not False:
        raise ValueError("blanket authority violation")
    return {**old, "state":"ORDER_ANCHOR_VALID_SIX_LANES","lanes":sorted(modes),"operator_scope_metadata_bound":True,"authority":"NONE_FROM_VALIDATOR","identity_authenticated":False}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ["root","anchor","expected-sha256","expected-parent","manifest","manifest-sha256"]:
        p.add_argument("--"+k,required=True)
    x=p.parse_args()
    try:
        print(json.dumps(validate(x.root,x.anchor,x.expected_sha256,x.expected_parent,x.manifest,x.manifest_sha256),sort_keys=True))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(json.dumps({"state":"REFUSED","reason":str(exc),"authority":"NONE_FROM_VALIDATOR"}))
        raise SystemExit(1)
