"""Read-only, hash-pinned knowledge resolver. Never authorizes or executes actions."""
import argparse, hashlib, json
from pathlib import Path, PurePosixPath
LANES={"GEEP","ANAGNORISIS","KAIROS","GNOMON","BTRF","VIGIL"}
def require(x,msg):
    if not x: raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def decode(b):
    def pairs(xs):
        d={}
        for k,v in xs:
            require(k not in d,"duplicate JSON key")
            d[k]=v
        return d
    def reject(s):raise ValueError("nonfinite JSON")
    return json.loads(b,object_pairs_hook=pairs,parse_constant=reject)
def read(root, rel):
    require(isinstance(rel,str) and not rel.startswith("/") and "\\" not in rel and ":" not in rel and all(x not in ("",".","..") for x in rel.split("/")),"unsafe path")
    path=root
    for part in PurePosixPath(rel).parts:
        path=path/part;require(not path.is_symlink(),"symlink refused")
    return path.read_bytes()
def bound(root,r):
    b=read(root,r["path"]);require(len(b)==r["bytes"] and sha(b)==r["sha256"],"reference mismatch "+r["path"])
    return b
def resolve(root, path, digest, task):
    root=Path(root).resolve(strict=True)
    b=read(root,path);require(sha(b)==digest,"catalog hash")
    h=decode(b);require(h["schema"]=="nexus.knowledge.hive.v1" and h["authority"]=="NONE" and h["claim_ceiling"]=="C1_DESCRIPTIVE_ONLY","header")
    by={}; tokens={}
    for n in h["nodes"]:
        i=n["id"];require(i not in by,"duplicate id")
        by[i]=n
        require(n["activation"] in ("READ_ONLY","SHADOW_ONLY","REFERENCE_ONLY") and n["authority"]=="NONE","scope promotion")
        require(n["layer"] in range(5) and n["maturity"] in ("CONTRACT","RECEIPT_ONLY","SHADOW_REPRODUCED","RESEARCH_OPEN","REFERENCE_ONLY"),"evidence class")
        require(bool(n["limits"]) and bool(n["refs"]),"missing evidential bounds")
        for r in n["refs"]:bound(root,r)
        for t in [i]+n.get("aliases",[]):
            require(t not in tokens,"duplicate alias");tokens[t]=i
    require({n["id"] for n in by.values() if n["kind"]=="lane"}==LANES,"lanes")
    require("AUTHORITY" in by and "APP" in by,"foundations")
    visiting=set();done=set();order=[]
    def visit(i):
        require(i in by,"unknown dependency "+i);require(i not in visiting,"cycle")
        if i in done:return
        visiting.add(i)
        for dep in by[i]["depends"]:
            require(dep in by and by[dep]["layer"]<=by[i]["layer"],"invalid dependency")
            visit(dep)
        visiting.remove(i);done.add(i);order.append(i)
    for i in by:visit(i)
    require(task in h["routes"],"unknown route")
    for route in h["routes"].values():
        require(bool(route) and all(t in tokens for t in route),"invalid route")
    done.clear();order.clear()
    for x in h["routes"][task]:visit(tokens[x])
    return {"state":"KNOWLEDGE_RESOLVED_READ_ONLY","authority":"NONE","claim_ceiling":h["claim_ceiling"],"task":task,"catalog_sha256":digest,"nodes":[by[i] for i in order],"validated_nodes":len(by),"actions_executed":0}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("root","catalog","sha256","task"):p.add_argument("--"+k,required=True)
    x=p.parse_args()
    try: print(json.dumps(resolve(x.root,x.catalog,x.sha256,x.task),ensure_ascii=False,indent=2))
    except (ValueError,TypeError,KeyError,OSError) as e:
        print(json.dumps({"state":"REFUSED","authority":"NONE","reason":str(e)}));raise SystemExit(1)
