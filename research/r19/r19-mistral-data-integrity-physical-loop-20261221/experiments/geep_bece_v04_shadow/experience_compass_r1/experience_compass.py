"""GEEP 0.4 research extension: replay-only empirical probe compass.

No network, shell, permits, device access, or writes. External adjudication
and custody are required; hashes are identifiers, not truth guarantees.
"""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

SHA = re.compile(r"[0-9a-f]{64}")
LABELS = {"GAIN", "NO_GAIN", "INVALID_ORACLE", "ABORTED", "INCONCLUSIVE"}
MODES = {"RETROSPECTIVE", "PROSPECTIVE", "SYNTHETIC"}
TERMINALS = {"PASS", "FAIL", "PARTIAL", "NOT_RUN"}
TEXT = ("episode", "unit", "node", "context", "strategy", "candidate",
        "question", "falsifier", "oracle")
PLAN_KEYS = set(TEXT) | {"kind", "mode", "schema"}
REVIEW_KEYS = {"kind", "schema", "episode", "plan_sha256", "evidence_sha256",
               "evidence_ref", "reviewer", "review_status", "outcome", "terminal",
               "elapsed_ms", "lesson", "next_probe"}

def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=True,
                      separators=(",", ":"), allow_nan=False).encode()

def digest(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()

def validate_text(row, keys):
    for k in keys:
        v = row[k]
        if not isinstance(v, str) or not v.strip() or len(v) > 2000:
            raise ValueError(f"invalid {k}")

def unique_pairs(items):
    result = {}
    for k, v in items:
        if k in result:
            raise ValueError("duplicate JSON key")
        result[k] = v
    return result

def read_rows(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line, object_pairs_hook=unique_pairs)
                for line in f if line.strip()]

def replay(rows):
    plans, reviews, units, evidence = {}, {}, {}, set()
    for row in rows:
        if not isinstance(row, dict) or type(row.get("schema")) is not int or row["schema"] != 1:
            raise ValueError("schema")
        if row.get("kind") == "PLAN":
            if set(row) != PLAN_KEYS or row["mode"] not in MODES:
                raise ValueError("plan fields")
            validate_text(row, TEXT)
            if row["episode"] in plans or row["unit"] in units:
                raise ValueError("duplicate episode or dependence unit")
            plans[row["episode"]] = row
            units[row["unit"]] = row["episode"]
        elif row.get("kind") == "REVIEW":
            if set(row) != REVIEW_KEYS:
                raise ValueError("review fields")
            validate_text(row, ("episode", "evidence_ref", "reviewer", "lesson", "next_probe"))
            p = plans.get(row["episode"])
            if not p or row["episode"] in reviews or row["plan_sha256"] != digest(p):
                raise ValueError("missing plan, repeated review, or plan drift")
            if not isinstance(row["evidence_sha256"], str) or not SHA.fullmatch(row["evidence_sha256"]):
                raise ValueError("evidence binding")
            if (row["outcome"] not in LABELS or row["terminal"] not in TERMINALS
                    or row["review_status"] not in {"REPORTED", "ADJUDICATED", "FIXTURE"}
                    or (row["elapsed_ms"] is not None and
                        (type(row["elapsed_ms"]) is not int or row["elapsed_ms"] <= 0))):
                raise ValueError("review semantics")
            if row["terminal"] == "NOT_RUN" and row["outcome"] in {"GAIN", "NO_GAIN"}:
                raise ValueError("unexecuted trial")
            if row["review_status"] == "FIXTURE" and p["mode"] != "SYNTHETIC":
                raise ValueError("fixture cannot be field evidence")
            if row["review_status"] == "ADJUDICATED" and row["reviewer"] == p["node"]:
                raise ValueError("self adjudication")
            # A single per-episode receipt may not become several measurements.
            # Distinct but correlated receipts still require external review.
            if row["evidence_sha256"] in evidence:
                raise ValueError("duplicate evidence receipt")
            evidence.add(row["evidence_sha256"])
            reviews[row["episode"]] = row
        else:
            raise ValueError("event kind")
    return plans, reviews

def eligible(p, r, synthetic):
    # Retrospective data are never treated as prospective calibration.
    return (p["mode"] == ("SYNTHETIC" if synthetic else "PROSPECTIVE")
            and r["review_status"] == ("FIXTURE" if synthetic else "ADJUDICATED"))

def summarize(rows, context, candidate, node, synthetic=False):
    plans, reviews = replay(rows)
    groups = defaultdict(list)
    memory = []
    for eid, p in plans.items():
        if (p["context"] != context or p["candidate"] != candidate
                or (p["mode"] == "SYNTHETIC") != synthetic):
            continue
        r = reviews.get(eid)
        if r is None:
            continue
        memory.append({"episode": eid, "node": p["node"], "strategy": p["strategy"],
                       "mode": p["mode"], "outcome": r["outcome"],
                       "terminal": r["terminal"], "lesson": r["lesson"],
                       "next_probe": r["next_probe"], "evidence_ref": r["evidence_ref"], "evidence_sha256": r["evidence_sha256"]})
        if eligible(p, r, synthetic):
            groups[("GLOBAL_MATCHED", p["strategy"])].append(r)
            if p["node"] == node:
                groups[("LOCAL", p["strategy"])].append(r)
    results = []
    for (scope, strategy), rr in sorted(groups.items()):
        counts = {k: sum(r["outcome"] == k for r in rr) for k in sorted(LABELS)}
        n = counts["GAIN"] + counts["NO_GAIN"]
        costs = [r["elapsed_ms"] for r in rr]
        total_ms = sum(costs) if all(c is not None for c in costs) else None
        # Beta(1,1) smoothing is an explicit heuristic for the gain rate
        # conditional on a valid resolved trial, not hypothesis truth.
        a, b = 1 + counts["GAIN"], 1 + counts["NO_GAIN"]
        results.append({"scope": scope, "strategy": strategy, "counts": counts,
                        "eligible_episodes": len(rr), "resolved_n": n,
                        "smoothed_gain_rate": a/(a+b) if n else None,
                        "beta_sd": (a*b/((a+b)**2*(a+b+1)))**0.5 if n else None,
                        "total_elapsed_ms": total_ms,
                        "gains_per_minute": 60000*counts["GAIN"]/total_ms if total_ms else None})
    # Do not silently substitute global for local. Cost ranking is descriptive,
    # and incomplete-cost strategies stay visible but unranked.
    orientation = {}
    for scope in ("LOCAL", "GLOBAL_MATCHED"):
        ranked = sorted((x for x in results if x["scope"] == scope
                         and x["gains_per_minute"] is not None
                         and x["resolved_n"] > 0),
                        key=lambda x: (-x["gains_per_minute"], x["strategy"]))
        orientation[scope] = [x["strategy"] for x in ranked]
    return {"scope": "SYNTHETIC_ONLY" if synthetic else "FIELD_DESCRIPTIVE_ONLY",
            "context": context, "candidate": candidate, "node": node,
            "input_sha256": digest(rows), "statistics": results,
            "cost_rank_advisory": orientation, "experience_memory": memory,
            "open_plans": [eid for eid,p in plans.items() if eid not in reviews
                           and p["context"] == context and p["candidate"] == candidate
                           and (p["mode"] == "SYNTHETIC") == synthetic]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--context", required=True)
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--node", required=True)
    parser.add_argument("--synthetic", action="store_true")
    args = parser.parse_args()
    print(json.dumps(summarize(read_rows(args.ledger), args.context, args.candidate,
                               args.node, args.synthetic), indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
