"""AXIOM CP87: isolated control-flow counterexamples, no app code executed."""
import argparse, ast, hashlib, json, sqlite3, tempfile, threading, time
from pathlib import Path
from types import SimpleNamespace

def extract(path, names, methods=()):
    tree = ast.parse(path.read_text())
    defs = [n for n in tree.body if isinstance(n, (ast.ClassDef, ast.FunctionDef)) and n.name in names]
    for cls, methods_wanted in methods:
        node = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == cls)
        defs += [n for n in node.body if isinstance(n,ast.FunctionDef) and n.name in methods_wanted]
    ns = dict(threading=threading, time=time, sqlite3=sqlite3, hashlib=hashlib, Path=Path)
    exec(compile(ast.Module(body=defs,type_ignores=[]), path.name, 'exec'),ns)
    return ns

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('model_a', type=Path, help='Original admission.py from the WAL demonstrator')
parser.add_argument('model_b', type=Path, help='Original coherent_admission.py from the offline demonstrator')
args = parser.parse_args()
a, b = args.model_a, args.model_b
assert hashlib.sha256(a.read_bytes()).hexdigest() == '0263933703b6bae951a45193f5461dff20c6a1a4243c369c467cd5c214244d60'
assert hashlib.sha256(b.read_bytes()).hexdigest() == '890c03c6cebeccf386d66f4ad9543460289a3d3e1de85a7e55d1aa6272ff56ca'
na = extract(a, {'OwnerRegistry', 'rw_connect', 'ro_connect', 'file_census', 'page1_sha', 'view_fresh'}, [('AdmissionContext',{'writer_first_write'})])
nb = extract(b, set(), [('CoherentAdmission', {'register','release'})])
owner = na['OwnerRegistry']()
old = owner.try_bind('same-holder', 1)
assert owner.release(old)
new = owner.try_bind('same-holder', 2)
accepted_stale_release = owner.release(old)
assert accepted_stale_release and owner.bound() is None

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    con = sqlite3.connect(root / 'app.sqlite3', isolation_level=None)
    con.execute('PRAGMA journal_mode=WAL')
    con.execute('CREATE TABLE history_index(idx INTEGER PRIMARY KEY, label TEXT, commit_state TEXT, commitment TEXT, generation INTEGER)')
    con.execute("INSERT INTO history_index VALUES(1,'old','SEALED','x',1)")
    sen = na['ro_connect'](root)
    epoch = (sen.execute('PRAGMA data_version').fetchone()[0],sen.execute('PRAGMA schema_version').fetchone()[0],na['file_census'](root),sen)
    owner = na['OwnerRegistry']()
    token = owner.try_bind('holder', epoch)
    real_connect = na['rw_connect']
    def interleaved_connect(*args, **kwargs):
        assert owner.release(token)
        return real_connect(*args, **kwargs)
    na['rw_connect'] = interleaved_connect
    result = na['writer_first_write'](SimpleNamespace(owner=owner, root=root, sentinel=sen), token, epoch)
    rows = con.execute("SELECT COUNT(*) FROM history_index WHERE commit_state='IN_PROGRESS'").fetchone()[0]
    assert result == 'VERIFIED_FIRST_WRITE' and rows == 1 and owner.bound() is None
    sen.close()
    con.close()

with sqlite3.connect(':memory:', isolation_level=None) as conn:
    conn.execute('CREATE TABLE owner(owner_id INTEGER PRIMARY KEY)')
    conn.execute('INSERT INTO owner VALUES(1)')
    ctx = SimpleNamespace(conn=conn, owner_bound=True, cancelled=False, queue=None)
    assert nb['release'](ctx)
    reg = nb['register'](ctx, ('BOUND', 'LINEARIZED_AT_OWNER_ACQUISITION'))
    assert reg[0] and conn.execute('SELECT COUNT(*) FROM owner').fetchone()[0] == 0

print(json.dumps({
 'scope':'ISOLATED_HOST_MODEL_METHODS_ONLY_NOT_ANDROID_NOT_APP',
 'probes':[
 {'id':'M1','source_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'case':'old token release after same-holder new epoch','observed':accepted_stale_release,'expected':False},
 {'id':'M2','source_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'case':'owner revoked between preliminary owner check and BEGIN IMMEDIATE; actual SQLite freshness check unchanged','observed':result,'durable_rows':rows,'owner_present':False,'expected':'REFUSED'},
 {'id':'M3','source_sha256':hashlib.sha256(b.read_bytes()).hexdigest(),'case':'release after bind before registration; reuse returned BOUND tuple','observed':list(reg),'owner_present':False,'expected':'REFUSED'}
 ]}, indent=2))
