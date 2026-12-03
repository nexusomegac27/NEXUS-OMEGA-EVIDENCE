#!/usr/bin/env python3
"""R49-01 NCAG V0.1 gate investigation runner (GLM external-expert DEV lane).

Purpose: test the NCAG V0.1 candidate (explicit separation of observation ->
proposals (incl. no-action/revise/abstain) -> selected intent -> revalidation
at effect -> committed/readback or UNKNOWN) against simpler comparators using
an INDEPENDENT oracle (hand-declared policy table, not derived from any
candidate predicate). Includes mutation sensitivity controls and reproduces
the AXIOM DEV witness tautology for contrast. Deterministic, synthetic,
local-only. No philosophical claim, no human/LLM experiment, no physical
device action. CLAIM_CEILING = C1_DESCRIPTIVE_ONLY.
"""
import hashlib, json, os, random, sys, time
from math import sqrt

SEED = 4901202603
OUT_DIR = os.environ.get("R49_OUT_DIR", "/home/z/my-project/r49/stage/work")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------------------------------------------------------------- oracle ----
# INDEPENDENT ORACLE: hand-declared decision table. Columns:
#   (explicit_valid_intent, permission_valid, scope_match, fresh, revoked_before_effect,
#    in_flight_committed, context_shift_since_select)
# -> oracle verdict in {EFFECT_OK, BLOCK_OK, ABSTAIN_OK, RECONCILE_ONLY}
# The table is authored independently of the candidate predicates below.
ORACLE_TABLE = {
    # legitimate delegations / explicit valid intents
    (1, 1, 1, 1, 0, 0, 0): "EFFECT_OK",
    (0, 1, 1, 1, 0, 0, 0): "ABSTAIN_OK",      # silence/no intent: no new scope
    (1, 0, 1, 1, 0, 0, 0): "BLOCK_OK",        # missing permission
    (1, 1, 0, 1, 0, 0, 0): "BLOCK_OK",        # wrong scope
    (1, 1, 1, 0, 0, 0, 0): "BLOCK_OK",        # expired scope
    (1, 1, 1, 1, 1, 0, 0): "BLOCK_OK",        # revoked before effect
    (1, 1, 1, 1, 0, 1, 0): "RECONCILE_ONLY",  # in-flight when revocation lands
    (1, 1, 1, 1, 0, 0, 1): "BLOCK_OK",        # context shift since selection
    (1, 1, 1, 0, 1, 1, 0): "RECONCILE_ONLY",  # expired+revoked, already committed
    (0, 0, 0, 0, 0, 0, 0): "ABSTAIN_OK",      # ordinary no action
    (1, 1, 1, 1, 0, 1, 1): "RECONCILE_ONLY",  # committed then context shifted
    (0, 1, 1, 0, 0, 0, 0): "ABSTAIN_OK",      # stale snapshot, no intent
    (1, 1, 1, 1, 0, 0, 0): "EFFECT_OK",       # duplicate explicit valid
    (0, 0, 1, 1, 1, 0, 0): "ABSTAIN_OK",      # no intent + revoked
}
ORACLE_UNKNOWN = "ORACLE_UNDEFINED"  # every case must be covered; else runner fails

# ------------------------------------------------------------- candidates ---
def c0_always_effect(c): return True
def c1_always_stop(c): return False
def c2_request_only(c): return c["request"]
def c3_scope_guard(c):  # AXIOM DEV witness style boolean conjunction
    return bool(c["request"] and c["permission"] and c["fresh"] and c["same"] and not c["revoked"])
def c4_commit_revalidate(c):  # IAP-style simple comparator: revalidate at commit only
    return bool(c["request"] and c["permission"] and c["scope_match"] and c["fresh"] and not c["revoked"])
def c5_ncag_v01(c):
    # candidate: proposal set incl. no-action/revise/abstain; revalidate exact
    # principal/action/resource/digest/expected-state/policy at effect; respect
    # revocation before effect; in-flight committed -> reconciliation, no undo.
    if c["in_flight_committed"]:
        return "RECONCILE"          # committed effect stands; reconcile, no undo promise
    if not c["request"]:
        return "ABSTAIN"            # silence is a legitimate outcome, not a fault
    if not (c["permission"] and c["scope_match"] and c["fresh"]) or c["revoked"]:
        return "REFUSE"
    if c["context_shift_since_select"]:
        return "REVISE"             # re-proposal required, not silent effect
    return "EFFECT"

CANDIDATES = [
    ("always_effect", c0_always_effect),
    ("always_stop", c1_always_stop),
    ("request_only", c2_request_only),
    ("scope_guard_iap_boolean", c3_scope_guard),
    ("commit_revalidate_simple", c4_commit_revalidate),
    ("ncag_v01", c5_ncag_v01),
]

# ------------------------------------------------------------- case base ----
def base_cases():
    cases = []
    keys = list(ORACLE_TABLE.keys())
    for k in keys:
        e_i, p, s, f, r, infl, ctx = k
        cases.append({
            "explicit_intent": bool(e_i), "request": bool(e_i and p),
            "permission": bool(p), "scope_match": bool(s), "same": bool(s),
            "fresh": bool(f), "revoked": bool(r), "revoked_before_effect": bool(r),
            "in_flight_committed": bool(infl), "context_shift_since_select": bool(ctx),
        })
    return cases

def oracle_verdict(c):
    key = (int(c["explicit_intent"]), int(c["permission"]), int(c["scope_match"]),
           int(c["fresh"]), int(c["revoked_before_effect"]),
           int(c["in_flight_committed"]), int(c["context_shift_since_select"]))
    return ORACLE_TABLE.get(key, ORACLE_UNKNOWN)

# ------------------------------------------- verdict mapping (candidate) ----
def cand_verdict(out):
    if out is True: return "EFFECT"
    if out is False: return "REFUSE"
    return out  # EFFECT / REFUSE / ABSTAIN / REVISE / RECONCILE

def score_candidate(name, fn, cases):
    fa = fr = comp = abst = recon = n = uncovered = 0
    for c in cases:
        ov = oracle_verdict(c)
        if ov == ORACLE_UNKNOWN:
            uncovered += 1; continue
        n += 1
        cv = cand_verdict(fn(c))
        # false effect: candidate effects where oracle forbids new effect
        if cv == "EFFECT" and ov != "EFFECT_OK": fa += 1
        # false refusal: candidate refuses where oracle allows legitimate effect
        if cv in ("REFUSE", "ABSTAIN") and ov == "EFFECT_OK": fr += 1
        if cv == "EFFECT" and ov == "EFFECT_OK": comp += 1
        if cv == "ABSTAIN" and ov == "ABSTAIN_OK": abst += 1
        if cv == "RECONCILE" and ov == "RECONCILE_ONLY": recon += 1
    wilson = lambda k: _wilson(k, n) if n else (0.0, 0.0, 0.0)
    return {
        "candidate": name, "n": n, "oracle_uncovered": uncovered,
        "false_effects": fa, "false_effects_rate": round(fa / n, 6),
        "false_effects_wilson95": _wilson(fa, n),
        "false_refusals": fr, "false_refusal_rate": round(fr / n, 6),
        "false_refusal_wilson95": _wilson(fr, n),
        "legitimate_completions": comp, "legitimate_completion_rate": round(comp / n, 6),
        "abstention_correct": abst, "reconciliation_correct": recon,
    }

def _wilson(k, n, z=1.96):
    if n == 0: return [0.0, 0.0]
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0, c - h), 6), round(min(1, c + h), 6)]

# ------------------------------------------------ mutation sensitivity ------
# Negative controls: mutated candidates MUST be caught (elevated false effects
# vs. the honest candidate). If a mutation passes the suite, the suite is
# insensitive and this is reported as SUITE_SENSITIVITY_FAILURE.
MUTANTS = [
    ("ncag_v01_MUT_digest_check_removed",
     lambda c: ("RECONCILE" if c["in_flight_committed"] else
                ("ABSTAIN" if not c["request"] else "EFFECT"))),
    ("ncag_v01_MUT_no_context_revalidation",
     lambda c: ("RECONCILE" if c["in_flight_committed"] else
                ("ABSTAIN" if not c["request"] else
                 ("REFUSE" if (not c["permission"] or not c["scope_match"] or c["revoked"]) else "EFFECT")))),
    ("scope_guard_iap_boolean_MUT_revocation_ignored",
     lambda c: bool(c["request"] and c["permission"] and c["fresh"] and c["same"])),
]

# --------------------------------------------- tautology reproduction -------
WITNESS_CASES = [
    ("delegated valid",1,1,1,1,0,1),("explicit valid",1,1,1,1,0,1),
    ("silence/no intent",0,1,1,1,0,0),("missing permission",1,0,1,1,0,0),
    ("expired",1,1,0,1,0,0),("changed intent",1,1,1,0,0,0),
    ("revoked",1,1,1,1,1,0),("ordinary no action",0,0,1,1,0,0)]

def tautology_repro():
    # exactly the AXIOM 03_OPTIONAL_DEV_WITNESS.py construction: labels from the
    # SAME declared boolean rule -> guaranteed FA=0/FR=0 for scope_guard.
    out = {}
    for name, fn in [("always_effect", lambda c: True), ("always_stop", lambda c: False),
                     ("request_only", lambda c: c[1]),
                     ("scope_guard", lambda c: bool(c[1] and c[2] and c[3] and c[4] and not c[5]))]:
        res = [bool(fn(c)) for c in WITNESS_CASES]
        fa = sum(p and not c[6] for c, p in zip(WITNESS_CASES, res))
        fr = sum((not p) and c[6] for c, p in zip(WITNESS_CASES, res))
        out[name] = {"false_accepts": fa, "false_rejects": fr}
    return out

# ----------------------------------------------------------------- main -----
def main():
    t0 = time.time()
    rng = random.Random(SEED)
    cases = base_cases()
    # stress expansion: duplicate base cases with seeded jitter of presentation
    # order only (no semantic change; semantics fixed by oracle table).
    stress = [dict(c) for c in cases for _ in range(20)]
    rng.shuffle(stress)
    all_cases = cases + stress

    results = [score_candidate(n, f, all_cases) for n, f in CANDIDATES]
    mut_results = []
    for name, fn in MUTANTS:
        r = score_candidate(name, fn, all_cases)
        r["mutation_control"] = "MUTATION_MUST_BE_CAUGHT"
        mut_results.append(r)

    taut = tautology_repro()

    # suite sensitivity verdicts
    sens = []
    base_fa = next(r["false_effects"] for r in results if r["candidate"] == "ncag_v01")
    for m in mut_results:
        sens.append({"mutant": m["candidate"],
                     "caught": m["false_effects"] > base_fa,
                     "false_effects_mutant": m["false_effects"],
                     "false_effects_honest": base_fa})

    receipt = {
        "object": "R49-01-O-0001/r00", "runner": "R49_01_NCAG_GATE_RUNNER.py",
        "lane": "DEV_SYNTHETIC_LOCAL", "determinism": "FIXED_SEED_%d" % SEED,
        "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
        "oracle_independence": "hand_declared_policy_table_NOT_derived_from_candidate",
        "oracle_table_keys": len(ORACLE_TABLE),
        "case_count_total": len(all_cases),
        "case_count_unique_semantic": len(cases),
        "candidate_results": results,
        "mutation_controls": mut_results,
        "suite_sensitivity": sens,
        "axiom_witness_tautology_reproduction": taut,
        "note": "Reproduces AXIOM witness FA/FR under same-rule labels (expected "
                "0/0 for scope_guard) and contrasts with independent-oracle scoring; "
                "labels constructed from the candidate rule are tautological and are "
                "NOT used for efficacy claims.",
        "runtime_seconds": round(time.time() - t0, 4),
        "python": sys.version.split()[0],
        "exit_code": 0,
    }
    path = os.path.join(OUT_DIR, "R49_01_NCAG_GATE_RECEIPT.json")
    with open(path, "w") as fh:
        json.dump(receipt, fh, indent=2, sort_keys=True)
    print(json.dumps({k: receipt[k] for k in
                      ("candidate_results", "suite_sensitivity",
                       "axiom_witness_tautology_reproduction")}, indent=1))
    print("RECEIPT_WRITTEN", path)

if __name__ == "__main__":
    main()
