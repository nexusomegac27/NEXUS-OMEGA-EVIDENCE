#!/usr/bin/env python3
"""Run the GEEP compass offline on explicitly supplied research cases.

Produces suggestions on stdout only. It never writes a ledger, accesses ADB,
changes application gates, or accepts an omitted citation value as zero.
"""
import argparse
import json
import math
import sys

from curiosity_fw.epistemic_compass import CompassCase, EpistemicCompass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", help="JSONL cases; explicit numeric inputs required")
    args = parser.parse_args()
    required = ("probe_id", "age_days", "citations", "field_median_citations")
    allowed = {"replications", "separate_infra", "raw_artifact_hash",
               "self_reported_only", "explicit_refutation_criteria", "has_hash",
               "scope_boundaries", "parent_hash_mismatch", "contradicts_counterexamples"}
    cases = []
    with open(args.cases, encoding="utf-8") as source:
        for number, line in enumerate(source, 1):
            if not line.strip():
                continue
            data = json.loads(line)
            if not isinstance(data, dict) or any(k not in data for k in required):
                raise ValueError(f"line {number}: missing required fields")
            if not isinstance(data["probe_id"], str) or not data["probe_id"].strip():
                raise ValueError(f"line {number}: invalid probe_id")
            for key in required[1:]:
                value = data[key]
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                    raise ValueError(f"line {number}: invalid {key}")
            for key in allowed - {"replications"}:
                if key in data and not isinstance(data[key], bool):
                    raise ValueError(f"line {number}: {key} must be boolean")
            if "replications" in data and (isinstance(data["replications"], bool) or not isinstance(data["replications"], int) or data["replications"] < 0):
                raise ValueError(f"line {number}: invalid replications")
            unknown = set(data) - set(required) - allowed - {"expected_lane"}
            if unknown:
                raise ValueError(f"line {number}: unknown fields {sorted(unknown)}")
            cases.append(CompassCase(**{k: data[k] for k in required + tuple(allowed) if k in data}))
    if not cases:
        raise ValueError("no cases")
    compass = EpistemicCompass()
    output = {"mode": "OFFLINE_RESEARCH_SHADOW", "truth_claim_allowed": False,
              "calibration": "UNVALIDATED_DEFAULTS", "gate_authority": "NONE",
              "results": compass.allocate_lanes(cases), "quota": compass.quota_snapshot()}
    json.dump(output, sys.stdout, ensure_ascii=False, sort_keys=True, allow_nan=False)
    print()


if __name__ == "__main__":
    main()
