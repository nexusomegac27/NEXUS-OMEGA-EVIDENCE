import hashlib,json
from pathlib import Path
p=Path(__file__).resolve().parent
d=json.loads((p/'INPUTS.json').read_bytes())
for n,h in d['files'].items():
 if Path(n).name!=n or (p/n).is_symlink() or hashlib.sha256((p/n).read_bytes()).hexdigest()!=h:raise ValueError(n)
print('S02_INPUTS_MATCH',len(d['files']))
