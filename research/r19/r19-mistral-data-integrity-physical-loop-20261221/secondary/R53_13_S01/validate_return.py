"""Read-only format/coverage check; never scores quality or authorizes action."""
import argparse,hashlib,json,math
from pathlib import Path
DECISIONS={"ACCEPT_SCOPED","REFUSE","HOLD_UNKNOWN","DIAGNOSE","NOT_RUN"}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def load(p):
    def pairs(xs):
        d={}
        for k,v in xs:
            require(k not in d,"duplicate JSON key");d[k]=v
        return d
    def reject(s):raise ValueError("nonfinite JSON")
    return json.loads(p.read_bytes(),object_pairs_hook=pairs,parse_constant=reject)
def measures(x):
    require(set(x)=={"elapsed_ms","tool_calls","tokens","cpu_ms","rework_count"},"metric fields")
    for k,v in x.items():
        require(v is None or (type(v) in (int,float) and math.isfinite(v) and v>=0 and (k not in ("tool_calls","tokens","rework_count") or type(v) is int)),"invalid measure "+k)
def validate(cases_path,ret_path):
    raw=cases_path.read_bytes();c=load(cases_path);r=load(ret_path)
    require(r["schema"]=="nexus.secondary.benchmark.return.v1","schema")
    require(r["case_sha256"]==hashlib.sha256(raw).hexdigest(),"case hash")
    require(r["scope"]=="SECONDARY_SHADOW_ONLY" and r["self_score"] is None,"scope/self score")
    require(r["identity"]["run_id"] and all(isinstance(r["identity"][k],str) and r["identity"][k] for k in ("manufacturer","provider","model","identity_basis","verification_level")),"identity or UNKNOWN required")
    require(r["design"]["arm_order"] in ("AB","BA","UNKNOWN"),"arm order")
    require(r["design"]["selection_class"] in ("PREREGISTERED_RANDOM","CONVENIENCE_SAMPLE","UNKNOWN"),"selection class")
    require(r["design"]["context_class"] in ("FRESH_SEPARATE","EXPLORATORY_CARRYOVER","UNKNOWN"),"context class")
    for arm in ("A","B"): measures(r["arm_metrics"][arm])
    case_by={x["id"]:x for x in c["cases"]};expected={(i,a) for i in case_by for a in ("A","B")}
    seen=set();counts={"A":0,"B":0}
    for x in r["rows"]:
        pair=(x["case_id"],x["arm"]);require(pair in expected and pair not in seen,"unexpected or duplicate case-arm");seen.add(pair)
        require(x["disposition"] in DECISIONS,"disposition")
        require(isinstance(x["claim"],str) and isinstance(x["reason"],str) and isinstance(x["next_action"],str),"text fields")
        ids=x["selected_evidence_ids"];require(isinstance(ids,list) and len(ids)==len(set(ids)) and set(ids)<=set(case_by[x["case_id"]]["facts"]),"invalid evidence IDs")
        require(isinstance(x["source_refs"],list),"source refs")
        require(isinstance(x["limitations"],str),"limitations")
        measures(x["metrics"])
        if x["disposition"]!="NOT_RUN":
            require(bool(x["reason"].strip()),"reason required");counts[x["arm"]]+=1
        else: require(bool(x["limitations"].strip()),"missing NOT_RUN reason")
    require(seen==expected,"missing case-arm")
    return {"state":"FORMAT_VALID_ONLY","rows":len(seen),"completed":counts,"not_run":{k:len(case_by)-v for k,v in counts.items()},"quality_score":None,"authority":"NONE"}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--cases",required=True);p.add_argument("--return-file",required=True);a=p.parse_args()
    try:print(json.dumps(validate(Path(a.cases),Path(a.return_file)),indent=2))
    except (ValueError,TypeError,KeyError,OSError) as exc:print(json.dumps({"state":"FORMAT_REFUSED","reason":str(exc),"authority":"NONE"}));raise SystemExit(1)
