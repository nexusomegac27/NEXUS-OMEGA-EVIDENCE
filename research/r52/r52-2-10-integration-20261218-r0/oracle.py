"""Synthetic T18 format and replay controls. No production input."""
import struct,hashlib,math,json
fmt=struct.Struct('>Bqqq4s4si3fB')
def record(s,t,q,x=1.0):
 return fmt.pack(s,t,t+1,t+2,b'ABCD',b'EFGH',q,x,-2.,3.,0)
def decode(b):
 if len(b)!=50:raise ValueError('size')
 s,t,u,v,_,_,q,x,y,z,_=fmt.unpack(b)
 if s not in (0,1) or not 0<=t<=u<=v or q<=0 or not all(map(math.isfinite,(x,y,z))):raise ValueError('syntax')
 return t,s,q
def verify(expected,rows,acks,required=(0,1)):
 # One already bound scope. Rows carry actual persisted time, stream, seq and bytes.
 ledger={}
 for b in expected:
  t,s,q=decode(b)
  if ledger.setdefault((s,q),b)!=b:raise ValueError('conflict')
 if set(s for s,q in ledger)!=set(required) or not ledger:raise ValueError('streams')
 if sorted(acks)!=sorted(required):raise ValueError('ack')
 ordered=sorted((decode(b),b) for b in ledger.values())
 if ordered!=rows:raise ValueError('identity/content/order')
 return hashlib.sha256(b''.join(b for k,b in ordered)).hexdigest()
def fixture(late):
 return [record(i%2,10000+i*1000-(1500 if late and i%7==3 else 0),i//2+1) for i in range(1100)]
def main():
 out=[]
 for late in [False,True]:
  a=fixture(late);rows=sorted((decode(b),b) for b in a)
  digest=verify(a,rows,[0,1]); high=-1; dropped=[]
  for b in a:
   t=decode(b)[0];high=max(high,t)
   if t<high-100:dropped.append(t)
  out.append(dict(n=len(a),W_ns=2000 if late else 1,late_at_W100=len(dropped),canonical_sha256=digest,input_sha256=hashlib.sha256(b''.join(a)).hexdigest()))
  wrong=[((t,s,int.from_bytes(b[33:41],'big')),b) for (t,s,q),b in rows]
  for inputs,actual,ack in [(a,wrong,[0,1]),(a,rows[:-1],[0,1]),(a,rows,[]),(a,rows,[0]),(a,rows,[0,0]),(a+[record(0,10000,1,1.5)],rows,[0,1]),(a[::2],rows[::2],[0,1]),(a,[],[0,1])]:
   try:verify(inputs,actual,ack)
   except ValueError:continue
   raise RuntimeError('negative control escaped')
  if verify(a+[a[0]],rows,[0,1])!=digest:raise RuntimeError('retry')
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
