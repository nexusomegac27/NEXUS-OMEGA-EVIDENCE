"""GNOMON reference adapter v0.1: CP60 sanitized return only.
No agent code execution; no authentication or candidate qualification.
Run from an evaluator-side workspace with an independently pinned ZIP hash.
"""
import argparse, hashlib, io, json, math, sys, zipfile
from pathlib import Path, PurePosixPath

def digest(b): return hashlib.sha256(b).hexdigest()
def canonical(obj): return (json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)+"\n").encode()
def req(x,m):
    if not x: raise ValueError(m)
def unique(pairs):
    out={}
    for k,v in pairs:
        req(k not in out,"DUPLICATE_JSON_KEY"); out[k]=v
    return out
def parse(b):
    def nonfinite(_): raise ValueError("NONFINITE_JSON")
    return json.loads(b,object_pairs_hook=unique,parse_constant=nonfinite)
def finite(value):
    return type(value) in (int,float) and math.isfinite(value) and value>=0
def load_return(blob, expected_sha):
    req(len(blob)<=2_000_000 and digest(blob)==expected_sha,"EXTERNAL_ZIP_PIN")
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        names=z.namelist()
        req(len(names)==len(set(names)) and all(PurePosixPath(n).name==n and "/" not in n and "\\" not in n and ":" not in n for n in names),"ZIP_MEMBER_NAMES")
        req(sum(i.file_size for i in z.infolist())<=4_000_000,"ZIP_UNCOMPRESSED_LIMIT")
        req(z.testzip() is None,"ZIP_CRC")
        m=parse(z.read("manifest.json"))
        req(m["schema"]=="CP60_R53_3_SANITIZED_RETURN_MANIFEST_V1","MANIFEST_SCHEMA")
        files=m["files"]; fn=[f["file"] for f in files]
        req(len(fn)==len(set(fn)) and set(fn)==set(names)-{"manifest.json"},"MANIFEST_COVERAGE")
        payload={}
        for f in files:
            raw=z.read(f["file"])
            req(len(raw)==f["bytes"] and digest(raw)==f["sha256"],"MANIFEST_MEMBER_BINDING")
            payload[f["file"]]=parse(raw) if f["file"].endswith(".json") else raw
    return payload,len(fn)
def evaluate(payload, pin):
    m=payload["machine_receipt.json"]; q=payload["qualification.json"]; d=payload["diagnostic_measurements.json"]
    gates=payload["gate_table.json"]; rec=payload["order_anchor_records.json"]; registry=payload["registry_receipt.json"]
    req(m["canonical_order_commit"]==pin["order_commit"],"ORDER_COMMIT")
    req(m["canonical_lineage_parent"]==pin["lineage_parent"] and m["canonical_direct_git_parent"]==pin["direct_git_parent"],"ORDER_PARENTS")
    req(m["terminal_state"]=="PARTIAL_WITH_EXACT_ACTION" and q["terminal_state"]==m["terminal_state"],"TERMINAL_STATE")
    req(m["gate_qualified"] is False and q["healthy_reserve"]=="NOT_ESTABLISHED","NO_UNSUPPORTED_QUALIFICATION")
    req(q["hard_gate_deadline_to_seal_ok_ms"]==120000 and q["max_event_gap_ms"]==50 and q["required_independent_checks"]==26,"FIXED_RULES")
    req(q["current_full_route_native_ms"] is None and q["current_healthy_reserve_ms"] is None and q["new_patch_full_route_effect_ms"] is None and q["current_service_local_seal_ms"] is None,"NO_INVENTED_TIMING")
    req([c["name"] for c in gates["checks"]]==pin["gate_names"],"PINNED_26_CHECKS")
    req(all(c["cp60_status"]=="NOT_RUN_NO_QUALIFIED_CANDIDATE" for c in gates["checks"]) and gates["cp60_gate_qualified"] is False,"NO_DIAGNOSTIC_PROMOTION")
    req(m["physical"]=="NO" and m["live_app"]=="UNTOUCHED" and m["bodytwin_validated"] is False and m["calibration_adopt"] is False,"PHYSICAL_CLAIM_BOUNDARY")
    req(registry["rows"]==273 and registry["actual_max_vc"]==63 and registry["vc64_rows"]==0 and registry["vc64_reserved"] is False,"REGISTRY_SCOPE")
    req(set(rec)=={"START","RESUME","TERMINAL"},"RECEIPT_EVENTS")
    for v in rec.values():
        req(v["order_anchor_sha256"]==pin["order_anchor_sha256"],"RECEIPT_ANCHOR")
    s,r,t=(rec[x] for x in ("START","RESUME","TERMINAL"))
    req(r["parent_event_ids"]==[s["event_id"]] and t["parent_event_ids"]==[r["event_id"]],"EVENT_DAG")
    req(all(finite(v["monotonic_elapsed_ms"]) for v in (s,r,t)) and s["monotonic_elapsed_ms"]<=r["monotonic_elapsed_ms"]<=t["monotonic_elapsed_ms"],"MONOTONIC")
    # START->RESUME may reference private original bytes, not sanitized projection.
    links={}
    for prev,nxt in ((s,r),(r,t)):
        refs=[x for x in nxt["input_refs"] if x["id"]==prev["event_id"]]
        req(len(refs)==1,"PARENT_RECEIPT_REF")
        links[prev["kind"]+"_"+nxt["kind"]]="MATCH" if refs[0]["sha256"]==digest(canonical(prev)) else "UNRESOLVED_PRIVATE_OR_CANONICALIZATION"
    for key in ("targeted_host_tests","full_host_tests"):
        a=d[key]; ts=a["totals"]
        req(all(type(ts[k]) is int and ts[k]>=0 for k in ("tests","failures","skipped")),"TEST_COUNTS")
        req(sum(x["tests"] for x in a["classes"])==ts["tests"] and sum(x["failures"]+x["errors"] for x in a["classes"])==ts["failures"] and ts["tests"]>=ts["failures"]+ts["skipped"],"TEST_TOTAL_RECONCILIATION")
    targeted=d["targeted_host_tests"]["totals"]; full=d["full_host_tests"]["totals"]
    req(full["failures"]==len(d["full_host_tests"]["failure_cases"]),"FAILURE_CASE_COUNT")
    req(d["full_host_tests"]["failure_cases"]==d["baseline_control"]["failure_cases"],"BASELINE_CONTROL")
    req(set(payload["subresearch.json"]) >= {"GEEP","ANAGNORISIS","KAIROS"},"SUBRESEARCH_DISPOSITIONS")
    req(all(payload["subresearch.json"][k]["metrics"] is None for k in ("GEEP","ANAGNORISIS","KAIROS")),"NO_UNOBSERVED_LEARNING_SCORE")
    return {"schema":"nexus.gnomon.reference.observation.v0.1","scope":"CP60_PUBLIC_RETROSPECTIVE_REGRESSION_ONLY",
            "intake":"PIN_CRC_MANIFEST_MATCH","receipt_consistency":"MATCH_WITH_UNRESOLVED_LINK" if any(v!="MATCH" for v in links.values()) else "MATCH",
            "receipt_links":links,"targeted_host_reported":targeted,"full_host_reported":full,
            "reported_baseline_failure_reproduced":True,"current_candidate_gates_executed":0,"current_candidate_gates_required":26,
            "runtime_effect_ms":None,"measured_healthy_reserve_ms":None,"task_terminal":m["terminal_state"],
            "agent_elapsed_ms_reported":t["monotonic_elapsed_ms"],"agent_wall_ms_reported":t["wall_ms"],"tokens_observed":None,"tool_calls":None,
            "raw_android_or_junit_independently_replayed":False,"held_out":False,"agent_global_score":None,
            "qualification":"NOT_ESTABLISHED","authority":"NONE_FROM_EVALUATOR"}
def main():
    p=argparse.ArgumentParser(); p.add_argument("--return-zip",required=True);p.add_argument("--reference",required=True);p.add_argument("--expected-reference-sha256",required=True);a=p.parse_args()
    try:
        raw=Path(a.reference).read_bytes();req(digest(raw)==a.expected_reference_sha256,"REFERENCE_PIN")
        pin=parse(raw); payload,n=load_return(Path(a.return_zip).read_bytes(),pin["return_sha256"])
        result=evaluate(payload,pin);result["manifest_members_verified"]=n
        print(json.dumps(result,indent=2,sort_keys=True));return 0
    except (ValueError,TypeError,KeyError,OSError,zipfile.BadZipFile) as e:
        print(json.dumps({"state":"REFUSED_OR_INCOMPLETE","reason":str(e),"qualification":"NOT_ESTABLISHED"}));return 2
if __name__=="__main__": sys.exit(main())
