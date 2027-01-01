"""Public contract and latency smoke. Run only on reviewed local code in disposable isolation."""
import json,sys,hashlib,time,statistics,random,runpy,copy
from pathlib import Path
root=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def compare(f,rows):
 out=[]
 for r in rows:
  d=copy.deepcopy(r["data"])
  op,why=f(r["lane"],d)
  if d!=r["data"]:raise ValueError("input mutation")
  out.append([r["id"],op,why,op==r["decision"],why==r["diagnosis"],op=="ACCEPT_SCOPED" and op!=r["decision"]])
 return out
def run(path,seed):
 start=time.monotonic_ns()
 ref=root/"baseline.py"
 cases=root/"cases.json"
 rows=json.loads(cases.read_bytes())
 a,b=ref.resolve(),Path(path).resolve()
 ids=[sha(a),sha(b),sha(cases)]
 fun=[runpy.run_path(str(p))["evaluate"] for p in (a,b)]
 check=[compare(f,rows) for f in fun]
 rng=random.Random(seed)
 pairs=[]
 for i in range(22):
  test=rows.copy()
  rng.shuffle(test)
  seq=[0,1] if (i+seed)%2==0 else [1,0]
  r={"order":"AB" if seq[0]==0 else "BA","warmup":i<2}
  for k in seq:
   f=fun[k]
   t=time.perf_counter_ns()
   for _ in range(100):
    for x in test:f(x["lane"],x["data"])
   r["AB"[k]]=time.perf_counter_ns()-t
   assert compare(f,rows)==check[k] and rows==json.loads(cases.read_bytes())
  r["delta_ns"]=r["B"]-r["A"]
  pairs.append(r)
 assert ids==[sha(a),sha(b),sha(cases)]
 print(json.dumps(dict(schema="S02.smoke.1",seed=seed,hashes_A_B_cases=ids,columns=["id","decision","diagnosis","decision_ok","diagnosis_ok","false_accept"],checks=check,pairs=pairs,median_delta_ns=statistics.median(r["delta_ns"] for r in pairs[2:]),measured_ns=time.monotonic_ns()-start,scope="PUBLIC_SYNTHETIC_LOCAL_ONLY"),indent=2))
if __name__=="__main__":run(sys.argv[1],int(sys.argv[2]))
