"""Descriptive, read-only paired workflow benchmark. No permissions or gates."""
import argparse
import json
from pathlib import Path

QUALITY = ("mandatory_constraints", "artifact_identity", "oracle_validity",
           "result_accuracy", "evidence_complete", "scope_compliance")
COST = ("wall_ms", "active_ms", "tool_calls", "tokens")
COUNTS = ("attempts", "valid_attempts", "invalid_attempts", "aborted_attempts",
          "avoidable_repetitions")


def validate(r):
    for k in ("episode", "workload", "oracle", "environment", "variant",
              "evidence_ref", "mode"):
        if not isinstance(r.get(k), str) or not r[k]:
            raise ValueError(k)
    if r["mode"] not in ("RETROSPECTIVE", "PROSPECTIVE", "SYNTHETIC"):
        raise ValueError("mode")
    if set(r["quality"]) != set(QUALITY):
        raise ValueError("quality fields")
    if any(v not in ("PASS", "FAIL", "UNKNOWN", "NOT_APPLICABLE")
           for v in r["quality"].values()):
        raise ValueError("quality outcome")
    for group, fields in (("cost", COST), ("counts", COUNTS)):
        if set(r[group]) != set(fields):
            raise ValueError(group + " fields")
        for v in r[group].values():
            if v is not None and (type(v) is not int or v < 0):
                raise ValueError(group + " value")
    c = r["counts"]
    if all(c[k] is not None for k in COUNTS[:4]):
        if c["attempts"] != sum(c[k] for k in COUNTS[1:4]):
            raise ValueError("attempt conservation")
    return r


def describe(r):
    validate(r)
    c = r["counts"]
    return {"episode": r["episode"], "mode": r["mode"],
            "quality": r["quality"], "cost": r["cost"], "counts": c,
            "invalid_fraction": (c["invalid_attempts"]/c["attempts"]
              if c["attempts"] and c["invalid_attempts"] is not None else None)}


def compare(a, b):
    """A workflow pair, not a population inference or APK release decision."""
    validate(a); validate(b)
    if a["episode"] == b["episode"] or a["variant"] == b["variant"]:
        raise ValueError("distinct episodes and variants required")
    matched = all(a[k] == b[k] for k in ("workload", "oracle", "environment"))
    changes = {k: (None if a["cost"][k] is None or b["cost"][k] is None
                   else b["cost"][k] - a["cost"][k]) for k in COST}
    complete_quality = all(a["quality"][k] == b["quality"][k] == "PASS"
                           for k in QUALITY)
    prospective = a["mode"] == b["mode"] == "PROSPECTIVE"
    costs_known = all(v is not None for v in changes.values())
    if not matched:
        state = "UNMATCHED"
    elif not complete_quality:
        state = "QUALITY_NOT_ESTABLISHED"
    elif not prospective:
        state = "DESCRIPTIVE_ONLY"
    elif not costs_known:
        state = "INSUFFICIENT_COST_COVERAGE"
    elif all(v <= 0 for v in changes.values()) and any(v < 0 for v in changes.values()):
        state = "PAIR_OBSERVED_PARETO_GAIN"
    else:
        state = "NO_PARETO_GAIN_OR_TRADEOFF"
    return {"state": state, "matched": matched, "quality_all_pass": complete_quality,
            "cost_difference_candidate_minus_baseline": changes,
            "causal_or_population_claim": False,
            "note": "External adjudication, precommit and primary receipts required; labels alone do not prove them."}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline", type=Path)
    p.add_argument("candidate", type=Path, nargs="?")
    a = p.parse_args()
    base = json.loads(a.baseline.read_text(encoding="utf-8"))
    out = compare(base, json.loads(a.candidate.read_text(encoding="utf-8"))) if a.candidate else describe(base)
    print(json.dumps(out, indent=2, allow_nan=False))
