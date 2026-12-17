"""AXIOM R7 independent host oracles, not candidate code or Android tests.
Run: python axiom_r7_reference.py 
Requires numpy; standard sqlite3. Synthetic fixtures only.
"""
import hashlib, heapq, json, sqlite3, struct, tempfile, pathlib, sys, itertools
import numpy as np
H=lambda x: hashlib.sha256(x).hexdigest()
FMT=struct.Struct('>Bqqq4s4si3fB')
def key(raw):
    v=FMT.unpack(raw); return v[1],v[0],v[6]
def reorder(arr,w,chunk):
    q=[]; high=None; last=None; out=[]; rejected=[]
    for i in range(0,len(arr),chunk):
        for raw in arr[i:i+chunk]:
            k=key(raw)
            if last is not None and k<=last: rejected.append(raw); continue
            high=k[0] if high is None else max(high,k[0]); heapq.heappush(q,(k,raw))
            while q and q[0][0][0]<=high-w:
                last,r=heapq.heappop(q); out.append(r)
    while q:
        last,r=heapq.heappop(q); out.append(r)
    return out,rejected

def row(t,stream,seq,x=1.): return FMT.pack(stream,t,t+1,t+2,b'BOOT',b'SESS',seq,x,0.,0.,0)
def busy_probe(d):
    p=str(d/'busy.db'); w=sqlite3.connect(p,timeout=0,isolation_level=None);r=sqlite3.connect(p,timeout=0,isolation_level=None)
    w.execute('PRAGMA journal_mode=DELETE');w.execute('PRAGMA synchronous=EXTRA');w.execute('CREATE TABLE t(x INTEGER)');r.execute('BEGIN');r.execute('SELECT * FROM t').fetchall();w.execute('BEGIN IMMEDIATE');w.execute('INSERT INTO t VALUES (1)')
    try: w.execute('COMMIT'); raise AssertionError('expected busy')
    except sqlite3.OperationalError as e: err=e.sqlite_errorname; active=w.in_transaction
    assert err=='SQLITE_BUSY' and active
    r.execute('ROLLBACK');w.execute('COMMIT');n=r.execute('SELECT count(*) FROM t').fetchone()[0];assert n==1
    r.close();w.close();return dict(error=err,transaction_active_after_busy=active,commit_retry_rows=n)
def persist_probe(d,name,raws,w):
    expected=sorted(raws,key=key);chunks=[1,7,128,len(raws)]; outputs=[]
    for c in chunks:
        out,rej=reorder(raws,w,c);assert not rej and out==expected;outputs.append(dict(chunk=c,records=len(out),sha256=H(b''.join(out))))
    p=str(d/(name+'.db'));db=sqlite3.connect(p,isolation_level=None)
    journal=db.execute('PRAGMA journal_mode=DELETE').fetchone()[0];db.execute('PRAGMA synchronous=EXTRA');sync=db.execute('PRAGMA synchronous').fetchone()[0]
    db.execute('CREATE TABLE r(stream INTEGER,seq INTEGER,t0 INTEGER,raw BLOB,digest TEXT,PRIMARY KEY(stream,seq))')
    db.execute('BEGIN IMMEDIATE');db.executemany('INSERT INTO r VALUES (?,?,?,?,?)',[(key(x)[1],key(x)[2],key(x)[0],x,H(x)) for x in out]);db.execute('COMMIT');db.close()
    r=sqlite3.connect(f'file:{p}?mode=ro',uri=True); got=r.execute('SELECT t0,stream,seq,raw,digest FROM r ORDER BY t0,stream,seq').fetchall();assert all((t,s,q)==key(b) and H(b)==h for t,s,q,b,h in got);joined=b''.join(z[3] for z in got); assert joined==b''.join(expected); integrity=r.execute('PRAGMA integrity_check').fetchone()[0];r.close()
    # Mutant on disposable DB copy only: same length payload, stale digest, valid DB.
    db=sqlite3.connect(p);t,s,q,b,h=got[0];bad=bytearray(b);bad[37]^=1;db.execute('UPDATE r SET raw=? WHERE stream=? AND seq=?',(bytes(bad),s,q));db.commit();mut_integrity=db.execute('PRAGMA integrity_check').fetchone()[0];mut_bad=sum(H(x)!=y for x,y in db.execute('SELECT raw,digest FROM r'));db.close();assert mut_bad==1 and mut_integrity=='ok'
    return dict(records=len(raws),input_sha256=H(b''.join(raws)),canonical_payload_sha256=H(joined),full_bytes_match=True,chunk_replays=outputs,sqlite=dict(journal=journal,synchronous=sync,independent_readback=True,integrity=integrity,stale_digest_mutant_detected=mut_bad,mutant_integrity=mut_integrity))
def calib():
    X=np.array([[10.,0],[0,2],[10,0],[0,2]]);y=np.array([10.,4,10,4]);s=np.linalg.norm(X,axis=0);Xs=X/s;Q,R=np.linalg.qr(Xs,mode='reduced');ts=np.linalg.solve(R,Q.T@y);ri=np.linalg.solve(R,np.eye(2));Cs=ri@ri.T;D=np.diag(1/s);C=D@Cs@D.T;ref=np.linalg.inv(X.T@X);assert np.allclose(C,ref,rtol=1e-14,atol=1e-14);assert not np.allclose(Cs,ref)
    # scaling metamorphism on correlated full-rank matrix, known sigma=1.
    X2=np.array([[1.,2.,0.],[2.,-1.,1.],[0.,3.,1.],[2.,1.,-2.],[3.,1.,4.]]);d=np.diag([1e-3,10.,2.]);A=X2@d;Q,R=np.linalg.qr(A,mode='reduced');ri=np.linalg.solve(R,np.eye(3));Cscaled=ri@ri.T;Cback=d@Cscaled@d.T;Cref=np.linalg.inv(X2.T@X2);assert np.allclose(Cback,Cref,rtol=1e-12,atol=1e-12)
    return dict(theta=(D@ts).tolist(),scaled_covariance=Cs.tolist(),physical_covariance=C.tolist(),max_abs_error=float(np.max(abs(C-ref))),scaled_covariance_mutant_detected=True,correlated_scaling_max_error=float(np.max(abs(Cback-Cref))))
def main():
    import zipfile
    result=dict(scope='HOST_REFERENCE_ONLY_NOT_CANDIDATE_OR_ANDROID',python=sys.version.split()[0],sqlite=sqlite3.sqlite_version,numpy=np.__version__)
    with tempfile.TemporaryDirectory() as tmp:
        d=pathlib.Path(tmp);result['busy']=busy_probe(d);result['calib']=calib()
        seq=[row(100,0,1),row(300,0,2),row(50,1,1)]
        traces=[reorder(seq,100,c) for c in (1,2,3)];assert all([key(x) for x in a]==[(100,0,1),(300,0,2)] and [key(x) for x in b]==[(50,1,1)] for a,b in traces)
        seq2=[row(100,1,1),row(100,0,1),row(140,0,2),row(120,1,2),row(160,1,3)]
        # large window permits all permutations; no universal permutation-invariance claim
        n=0
        for p in itertools.permutations(seq2):
            for c in (1,2,5):
                out,rej=reorder(p,1000,c);assert not rej and out==sorted(seq2,key=key);n+=1
        result['synthetic']={'fixed_arrival_partition_checks':3,'large_window_permutation_partition_checks':n,'full_payload':persist_probe(d,'synthetic',seq2,1000)}
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
