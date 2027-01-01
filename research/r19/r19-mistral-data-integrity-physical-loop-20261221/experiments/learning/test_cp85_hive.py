"""Reproduce the local hive receipt on the exact CP85 checkout."""
from pathlib import Path
import json,hashlib,copy,runpy,sys
r=Path(sys.argv[1]).resolve();p='memory/NEXUS_KNOWLEDGE_HIVE_V1.json';raw=(r/p).read_bytes();h=json.loads(raw);resolve=runpy.run_path(str(r/'experiments/learning/nexus_knowledge_hive.py'))['resolve'];sha=lambda x:hashlib.sha256(x).hexdigest()
out={}
for route in h['routes']:
 x=resolve(r,p,sha(raw),route);out[route]=[n['id'] for n in x['nodes']]
checks={}
def refuse(name,mut):
 import tempfile
 d=copy.deepcopy(h);mut(d); b=json.dumps(d).encode()
 with tempfile.NamedTemporaryFile(dir=r/'memory',prefix='.hive-test-',suffix='.json',delete=False) as f:
  f.write(b);q=Path(f.name)
 try:
  try:resolve(r,q.relative_to(r).as_posix(),sha(b),'orientation')
  except ValueError:checks[name]=True
  else:checks[name]=False
 finally:q.unlink()
refuse('duplicate_id',lambda d:d['nodes'].append(d['nodes'][0]))
refuse('wrong_hash',lambda d:d['nodes'][0]['refs'][0].update(sha256='0'*64))
refuse('scope_promotion',lambda d:d['nodes'][-1].update(activation='EXECUTION'))
refuse('missing_dependency',lambda d:d['nodes'][-1]['depends'].append('ABSENT'))
refuse('cycle',lambda d:d['nodes'][-1]['depends'].append('WAKE'))
refuse('alias_collision',lambda d:d['nodes'][1].update(aliases=['AUTHORITY']))
refuse('path_escape',lambda d:d['nodes'][0]['refs'][0].update(path='../x'))
assert all(checks.values())
print(json.dumps({"scope":"LOCAL_READONLY_ONLY","catalog_sha256":sha(raw),"nodes":len(h['nodes']),"lanes":6,"routes":out,"negative_controls":checks,"actions_executed":0,"authority":"NONE","tests_passed":len(out)+len(checks)},indent=2))
