"""Optional reproducible operator-side randomization using opaque eligible run IDs only.
Declare pool and n before drawing, record fresh unpredictable seed once. No external dispatch.
"""
import argparse,hashlib,json,re
from pathlib import Path
def draw(ids,n,seed):
    if not isinstance(ids,list) or not ids or len(ids)!=len(set(ids)) or not all(isinstance(s,str) and re.fullmatch(r"[A-Za-z0-9_-]{1,64}",s) for s in ids):
        raise ValueError("unique opaque eligible IDs required")
    if type(n)!=int or not 1<=n<=len(ids):raise ValueError("n outside pool")
    if len(seed)<16:raise ValueError("use an independently generated seed of at least 16 characters, record once")
    pool=sorted(ids)
    rank=lambda x: hashlib.sha256(json.dumps([seed,x],separators=(",",":")).encode()).hexdigest()
    chosen=sorted(pool,key=lambda x:(rank(x),x))[:n]
    first=int(hashlib.sha256((seed+"|ORDER").encode()).hexdigest(),16)%2
    return {"schema":"nexus.secondary.enrollment.v1","eligible_pool":pool,"pool_n":len(pool),"selected_n":n,"seed":seed,"selection":"HASH_RANK_PREDECLARED_POOL","selected":[{"run_id":x,"arm_order":("AB" if (i+first)%2==0 else "BA")} for i,x in enumerate(chosen)],"scope":"SELECTION_ONLY_NO_DISPATCH"}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--pool",required=True);p.add_argument("--n",required=True,type=int);p.add_argument("--seed",required=True);a=p.parse_args()
    print(json.dumps(draw(json.loads(Path(a.pool).read_text()),a.n,a.seed),indent=2))
