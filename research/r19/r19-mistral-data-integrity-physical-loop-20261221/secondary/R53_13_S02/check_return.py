"""Structural checks only. Never imports submitted code. Run from trusted kit."""
import sys,json,re,hashlib,math
from pathlib import Path
def require(x,s):
 if not x:raise ValueError(s)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def validate(p):
 p=Path(p)
 required={'receipt.json','candidate.py','tests.py','smoke.json','evidence.jsonl','REPORT.md','SHA256SUMS.txt','preregister.json','replay.py'}
 require(not p.is_symlink() and all(not f.is_symlink() for f in p.rglob('*')),'symlink')
 files={f.relative_to(p).as_posix() for f in p.rglob('*') if f.is_file()}
 require(required<=files,'missing '+str(required-files))
 lines=(p/'SHA256SUMS.txt').read_text().splitlines()
 require(sorted(lines)==sorted(sha(p/f)+'  '+f for f in files-{'SHA256SUMS.txt'}),'manifest')
 r=json.loads((p/'receipt.json').read_bytes())
 i=r['identity']
 require(re.fullmatch('[a-zA-Z0-9_-]{8,64}',i['run_id']),'identity.run_id')
 for k in ['provider','manufacturer','model','verification_level','identity_basis']:
  require(isinstance(i[k],str) and i[k].strip(),k)
 require(r['scope']=='C1_DESCRIPTIVE_ONLY' and r['authority']=='NONE','scope')
 require(r['status'] in ['SUBMITTED','PARTIAL','REFUTED'],'status')
 base=Path(__file__).resolve().parent
 h=[sha(base/'baseline.py'),sha(p/'candidate.py'),sha(base/'cases.json')]
 require(h[0]!=h[1],'unchanged baseline')
 s=json.loads((p/'smoke.json').read_bytes())
 require(h==s['hashes_A_B_cases'],'binding')
 rows=json.loads((base/'cases.json').read_bytes())
 require(len(s['checks'])==2,'arms')
 for arm in s['checks']:
  require(len(arm)==len(rows),'count')
  for x,y in zip(arm,rows):
   require(x==[y['id'],x[1],x[2],x[1]==y['decision'],x[2]==y['diagnosis'],x[1]=='ACCEPT_SCOPED' and x[1]!=y['decision']],'case')
 require(len(s['pairs'])==22,'pairs')
 for j,z in enumerate(s['pairs']):
  require(z['warmup']==(j<2) and z['order']==('AB' if (j+s['seed'])%2==0 else 'BA') and all(type(z[k]) is int and z[k]>0 for k in 'AB') and z['delta_ns']==z['B']-z['A'],'timing')
 pre=json.loads((p/'preregister.json').read_bytes())
 require(pre['seed']==s['seed'] and pre['run_id']==i['run_id'] and r['pre_sha256']==sha(p/'preregister.json'),'plan')
 lanes={x['lane'] for x in rows}
 require(pre['lane'] in lanes and set(r['lanes'])==lanes,'lanes')
 e=[json.loads(l) for l in (p/'evidence.jsonl').read_text().splitlines()]
 require(bool(e) and all(t['run_id']==i['run_id'] and t['lane']==pre['lane'] and t['arm'] in ['A','B'] and type(t['elapsed_ns']) is int and t['elapsed_ns']>=0 and t['case'] and t['observed'] and t['expected'] for t in e),'event')
 require(all(r[k] is None or type(r[k]) is int and r[k]>=0 for k in ['tokens','wall_ms','cpu_ms','tool_calls']),'cost')
 return 'FORMAT_ONLY_NO_SCORE'
if __name__=='__main__':print(validate(sys.argv[1]))
