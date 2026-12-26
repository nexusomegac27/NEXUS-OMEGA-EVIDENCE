"""Read-only workspace reorientation; no authorization, writes or network."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

MAX_BYTES = 512 * 1024
HEX = re.compile(r"[0-9a-f]{64}")
ROLES = {"AXIOM", "MISTRAL", "CURSOR", "GLM", "TRAE", "ABACUS", "QWEN", "MANUS"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_bound(root, name):
    require(isinstance(name, str) and name and "\\" not in name
            and ":" not in name, "INVALID_PATH")
    parts = PurePosixPath(name).parts
    require(parts and not name.startswith("/") and
            all(p not in ("..", ".") for p in name.split("/")) and
            "/".join(parts) == name, "INVALID_PATH")
    at = root
    for part in parts:
        at = at / part
        require(not at.is_symlink(), "SYMLINK_REFUSED")
    require(at.is_file(), "ARTIFACT_MISSING")
    with at.open("rb") as f:
        data = f.read(MAX_BYTES + 1)
    require(len(data) <= MAX_BYTES, "ARTIFACT_TOO_LARGE")
    return data


def unique_object(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, "DUPLICATE_JSON_KEY")
        out[key] = value
    return out


def wake(root, manifest, expected, role):
    require(role in ROLES, "UNKNOWN_ROLE")
    require(isinstance(expected, str) and HEX.fullmatch(expected), "PIN_REQUIRED")
    root = Path(root).resolve(strict=True)
    data = read_bound(root, manifest)
    require(digest(data) == expected, "MANIFEST_MISMATCH")
    m = json.loads(data, object_pairs_hook=unique_object,
                   parse_constant=lambda _: require(False, "NONFINITE_JSON"))
    require(isinstance(m, dict) and set(m) == {"schema", "project",
            "checkpoint", "parent", "claim", "refs", "roles", "lessons",
            "status"}, "MANIFEST_FIELDS")
    require(m["schema"] == "nexus.wake.irp.v0.1" and m["project"] == "NEXUS_OMEGA"
            and m["claim"] == "C1_DESCRIPTIVE_ONLY", "MANIFEST_DOMAIN")
    require(isinstance(m["checkpoint"], str) and m["checkpoint"]
            and isinstance(m["parent"], str) and
            re.fullmatch(r"[0-9a-f]{40}", m["parent"]), "CHECKPOINT_INVALID")
    require(isinstance(m["roles"], dict) and set(m["roles"]) == ROLES
            and all(isinstance(v, str) and v for v in m["roles"].values()),
            "ROLE_CONTEXT_INVALID")
    require(isinstance(m["lessons"], list) and len(m["lessons"]) <= 4
            and all(isinstance(x, str) for x in m["lessons"]), "LESSONS_INVALID")
    require(isinstance(m["status"], dict) and str(m["status"].get("physical"))
            == "NOT_AUTHORIZED", "STATUS_INVALID")
    refs = m["refs"]
    require(isinstance(refs, dict) and set(refs) ==
            {"charter", "order", "adjudication", "index"}, "REFERENCE_SET")
    for label, ref in refs.items():
        require(isinstance(ref, dict) and set(ref) == {"path", "sha256", "bytes"}
                and type(ref["bytes"]) is int and ref["bytes"] >= 0
                and isinstance(ref["sha256"], str)
                and HEX.fullmatch(ref["sha256"]), "REFERENCE_RECORD_INVALID")
        payload = read_bound(root, ref["path"])
        require(len(payload) == ref["bytes"] and digest(payload) == ref["sha256"],
                "REFERENCE_MISMATCH:" + label)
    return {"state": "CONTEXT_REHYDRATED", "project": m["project"],
            "requested_role": role, "role_context": m["roles"][role],
            "checkpoint": m["checkpoint"], "parent_commit": m["parent"],
            "claim": m["claim"], "status": m["status"], "refs": refs,
            "lessons": m["lessons"], "manifest_sha256": expected,
            "authority": "NONE_FROM_WAKE", "identity_authenticated": False,
            "checkout_and_capabilities": "RECHECK_REQUIRED",
            "clock_trust": "NOT_ESTABLISHED"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--expected-sha256", required=True)
    parser.add_argument("--node", required=True)
    args = parser.parse_args()
    try:
        result = wake(args.root, args.manifest, args.expected_sha256, args.node)
    except (OSError, ValueError, TypeError) as exc:
        print(json.dumps({"state": "REFUSE_WAKEUP", "reason": str(exc),
                          "authority": "NONE_FROM_WAKE"}, ensure_ascii=False))
        return 2
    print(json.dumps(result, sort_keys=True, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
