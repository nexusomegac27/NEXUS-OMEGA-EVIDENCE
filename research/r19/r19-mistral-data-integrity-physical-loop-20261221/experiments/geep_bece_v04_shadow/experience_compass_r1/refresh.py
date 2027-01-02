"""Generate read-only node and Nexus statistics from a sanitized ledger."""
import argparse
import hashlib
import json
from pathlib import Path
from experience_compass import replay, summarize, unique_pairs

def refresh(current, previous=b"", enforce_precommit=False):
    if not current.startswith(previous) or (previous and not previous.endswith(b"\n")):
        raise ValueError("append-only prefix violation or unterminated predecessor")
    if current and not current.endswith(b"\n"):
        raise ValueError("incomplete final record")
    rows = [json.loads(s, object_pairs_hook=unique_pairs) for s in current.decode().splitlines() if s.strip()]
    plans, reviews = replay(rows)
    if enforce_precommit:
        old_rows = [json.loads(s, object_pairs_hook=unique_pairs)
                    for s in previous.decode().splitlines() if s.strip()]
        old_plans, old_reviews = replay(old_rows)
        for eid in reviews.keys() - old_reviews.keys():
            if plans[eid]["mode"] == "PROSPECTIVE" and eid not in old_plans:
                raise ValueError("prospective plan not present in previous published ledger")
    groups = []
    for context,candidate in sorted({(x["context"],x["candidate"]) for x in plans.values()}):
        nodes = sorted({x["node"] for x in plans.values()
                        if x["context"]==context and x["candidate"]==candidate})
        # Identical global scope is emitted once; no pooling across candidates or contexts.
        for synthetic in (False,True):
            views=[summarize(rows,context,candidate,n,synthetic) for n in nodes]
            first=views[0]
            groups.append({"context":context,"candidate":candidate,"scope":first["scope"],
                           "global_statistics":[s for s in first["statistics"] if s["scope"]=="GLOBAL_MATCHED"],
                           "global_cost_rank":first["cost_rank_advisory"]["GLOBAL_MATCHED"],
                           "nodes":{v["node"]:{"statistics":[s for s in v["statistics"] if s["scope"]=="LOCAL"],
                                               "cost_rank":v["cost_rank_advisory"]["LOCAL"]} for v in views},
                           "experience_memory":[m for m in first["experience_memory"]
                                if (m["mode"]=="SYNTHETIC")==synthetic],
                           "open_plans":[eid for eid in first["open_plans"] if
                                (plans[eid]["mode"]=="SYNTHETIC")==synthetic]})
    return {"ledger_sha256":hashlib.sha256(current).hexdigest(),
            "previous_sha256":hashlib.sha256(previous).hexdigest(),
            "events":len(rows),"plans":len(plans),"reviews":len(reviews),
            "claim_ceiling":"C1_DESCRIPTIVE_ONLY","groups":groups}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("ledger",type=Path)
    p.add_argument("--previous",type=Path)
    a=p.parse_args()
    print(json.dumps(refresh(a.ledger.read_bytes(),a.previous.read_bytes() if a.previous else b"",
                             enforce_precommit=a.previous is not None),
                     indent=2,allow_nan=False))
