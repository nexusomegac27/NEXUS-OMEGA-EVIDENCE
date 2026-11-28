import hashlib,json,math,sqlite3,tempfile
from pathlib import Path

def wire(v):
    return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def parse(b):
    def pairs(xs):
        d={}
        for k,v in xs:
            if k in d: raise ValueError('duplicate')
            d[k]=v
        return d
    def reject(s): raise ValueError('nonfinite')
    return json.loads(b.decode('utf-8'),object_pairs_hook=pairs,parse_constant=reject)
def check(b):
    v=parse(b)
    if set(v)!={'seq','kind','capture','value','private_note'}: raise ValueError('schema')
    if type(v['seq']) is not int or not 1<=v['seq']<=100: raise ValueError('seq')
    if v['kind']!='SYNTHETIC' or type(v['capture']) is not int or v['capture']!=100: raise ValueError('source/time')
    if type(v['value']) not in (int,float) or not math.isfinite(v['value']): raise ValueError('value')
    if type(v['private_note']) is not str: raise ValueError('private')
    return v

def run():
    with tempfile.TemporaryDirectory() as d:
        sender=Path(d)/'outbox.db'; receiver=Path(d)/'receiver.db'
        s=sqlite3.connect(sender); r=sqlite3.connect(receiver)
        for c in (s,r): c.execute('PRAGMA journal_mode=WAL'); c.execute('PRAGMA synchronous=FULL')
        s.execute('CREATE TABLE outbox(seq INTEGER PRIMARY KEY, body BLOB, ack INTEGER DEFAULT 0)')
        r.executescript('CREATE TABLE intake(seq INTEGER PRIMARY KEY, digest TEXT, body BLOB); CREATE TABLE snapshot(seq INTEGER PRIMARY KEY, body BLOB, digest TEXT); CREATE TABLE pointer(id INTEGER PRIMARY KEY CHECK(id=1), seq INTEGER); INSERT INTO pointer VALUES(1,0);')
        def make(n,value=1): return wire(dict(seq=n,kind='SYNTHETIC',capture=100,value=value,private_note='mock-private'))
        def send(b,expected,fail=False):
            try: v=check(b)
            except (ValueError,TypeError,AttributeError,OverflowError): return 'DENIED'
            n=v['seq']; h=sha(b); r.execute('BEGIN IMMEDIATE')
            old=r.execute('SELECT digest FROM intake WHERE seq=?',(n,)).fetchone()
            if old:
                r.rollback(); return 'DUPLICATE' if old[0]==h else 'CONFLICT'
            current=r.execute('SELECT seq FROM pointer WHERE id=1').fetchone()[0]
            if current!=expected or n!=current+1: r.rollback(); return 'HOLD_ORDER'
            public=wire(dict(seq=n,kind='SYNTHETIC',capture=100,value=v['value']))
            r.execute('INSERT INTO intake VALUES(?,?,?)',(n,h,b)); r.execute('INSERT INTO snapshot VALUES(?,?,?)',(n,public,sha(public)))
            if fail: r.rollback(); return 'ROLLED_BACK'
            r.execute('UPDATE pointer SET seq=? WHERE id=1',(n,)); r.commit(); return 'COMMITTED_LOCAL'
        def observe(now):
            with sqlite3.connect(receiver) as o:
                row=o.execute('SELECT s.seq,s.body,s.digest FROM pointer p JOIN snapshot s ON p.seq=s.seq WHERE p.id=1').fetchone()
                if not row:return None
                n,b,h=row; v=parse(b)
                if sha(b)!=h or n!=v['seq']: return {'status':'HOLD_MISMATCH'}
                return {'seq':n,'digest':h,'kind':v['kind'],'freshness':'STALE' if now-v['capture']>15 else 'FRESH','private_absent':'private_note' not in v}
        b1=make(1);b2=make(2)
        s.executemany('INSERT INTO outbox(seq,body) VALUES(?,?)',[(1,b1),(2,b2)]);s.commit()
        checks={}
        checks['reorder_denied']=send(b2,0)=='HOLD_ORDER'
        checks['rollback_before_pointer']=send(b1,0,True)=='ROLLED_BACK' and observe(110) is None
        checks['commit']=send(b1,0)=='COMMITTED_LOCAL'
        r.close(); r=sqlite3.connect(receiver)
        checks['lost_ack_sender_pending']=s.execute('SELECT ack FROM outbox WHERE seq=1').fetchone()==(0,)
        checks['independent_readback']=observe(110)['seq']==1
        checks['retry_no_new_effect']=send(b1,0)=='DUPLICATE' and observe(110)['seq']==1
        checks['conflict']=send(make(1,2),1)=='CONFLICT'
        checks['validate_before_duplicate']=send(b'{"seq":1,"seq":1}',1)=='DENIED'
        s.execute('UPDATE outbox SET ack=1 WHERE seq=1');s.commit()
        checks['new_generation']=send(b2,1)=='COMMITTED_LOCAL'
        first=observe(110);later=observe(120)
        checks['fetch_not_source_refresh']=first['digest']==later['digest'] and first['freshness']=='FRESH' and later['freshness']=='STALE'
        checks['projection']=later['private_absent'] and later['kind']=='SYNTHETIC'
        checks['old_retry_no_rollback']=send(b1,0)=='DUPLICATE' and observe(120)['seq']==2
        r.execute('UPDATE snapshot SET body=? WHERE seq=2',(b'{}',));r.commit()
        checks['tamper_readback']=observe(120)=={'status':'HOLD_MISMATCH'}
        checks['local_integrity']=r.execute('PRAGMA integrity_check').fetchone()==('ok',)
        s.close();r.close()
        assert all(checks.values()),checks
        return {'checks':checks,'count':len(checks),'before':first,'after':later,'scope':'two local SQLite files, separate readback connection, explicit rollback and simulated lost ACK; no real HTTP, process crash, power loss, authentication, physical data or production proof'}
if __name__=='__main__': print(json.dumps(run(),sort_keys=True,indent=2))
