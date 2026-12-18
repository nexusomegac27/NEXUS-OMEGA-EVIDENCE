from pathlib import Path
import hashlib,json,zipfile
p=Path(__file__).resolve().parent
def check(ok,msg):
 if not ok: raise SystemExit('FAIL '+msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def manifest(files):
 lines=files['SHA256SUMS.txt'].decode().splitlines()
 d={n:h for h,n in (s.split('  ',1) for s in lines)}
 check(len(d)==len(lines) and set(d)==set(files)-{'SHA256SUMS.txt'},'members')
 for n,h in d.items():check(sha(files[n])==h,n)
if __name__=='__main__':
 f={x.relative_to(p).as_posix():x.read_bytes() for x in p.rglob('*') if x.is_file() and '__pycache__' not in x.parts}
 manifest(f)
 parent=next(x for x in f if x.startswith('parent/'))
 check(sha(f[parent])==json.loads(f['lineage.json'])['order_sha256'],'parent')
 with zipfile.ZipFile(p/parent) as z:
  check(z.testzip() is None and len(z.namelist())==len(set(z.namelist())),'zip')
  manifest({n:z.read(n) for n in z.namelist() if not n.endswith('/')})
 ids=[t['id'] for t in json.loads(f['RETURN.json'])['tests']]
 check(len(set(ids))==len(ids)==156 and ids[-16:]==[t['id'] for t in json.loads(f['G_CASES.json'])],'IDs')
 print('PACKAGE OK | 140 inherited + 16 additional | no candidate tests executed')
 import subprocess,sys
 check(json.loads(subprocess.check_output([sys.executable,str(p/'oracle.py')]))==json.loads(f['EXPECTED.json']),'oracle')
 print('Synthetic reference controls OK')
