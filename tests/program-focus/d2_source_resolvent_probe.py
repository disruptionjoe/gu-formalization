"""Exact native source spectral support and principal-plus-mass diagnostic.
No full D2 inverse, boundary domain or physical positivity is inferred.
"""
from pathlib import Path
import sys,json,hashlib
import sympy as s
sys.dont_write_bytecode=True
import d2_normal_transfer_probe as t
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def ck(name,ok):
 assert ok,name
 checks.append(name)
def scale(x,c):return {k:s.cancel(c*v)for k,v in x.items()if c*v!=0}
def add(x,y):
 z={k:s.cancel(x.get(k,0)+y.get(k,0))for k in x.keys()|y.keys()}
 return {k:v for k,v in z.items()if v!=0}
def act(b,m,r=1):return scale(t.project_and_act(b,m,0)[1],r)
def abstract(j,a,m):return {(j,1|(1<<a)):1/(4*m[0]),(a,1|(1<<j)):m[a]/(4*m[0]*m[j])}
def run():
 k,z,q=s.symbols('k z q',nonzero=True);den=k*k-4*q*z*z
 # The cyclic span ordered (b,Pb) gives P=[[0,4q],[1,0]].
 P=s.Matrix([[0,4*q],[1,0]]);E=k*s.eye(2)+z*P
 inv=(k*s.eye(2)-z*P)/den
 ck('symbolic two-sector inverse',(E*inv).applyfunc(s.cancel)==s.eye(2))
 ck('symbolic source annihilator',P*P==4*q*s.eye(2))
 correction=-4*q*k*z**6/den
 ck('high-normal coefficient',s.limit(correction/z**4,z,s.oo)==k)
 h=s.symbols('h',positive=True);c=s.cancel(correction.subs(k,1/h))
 ck('fixed-frequency small-h coefficient',s.limit(c/h,h,0)==-4*q*z**6)
 ck('scaled limits high-normal then small-h',s.limit(s.limit(h*c/z**4,z,s.oo),h,0)==1)
 ck('scaled limits small-h then high-normal',s.limit(s.limit(h*c/z**4,h,0),z,s.oo)==0)
 ck('timelike Fourier denominator',(den.subs({q:-1,z:s.I*z})).expand()==k*k-4*z*z)
 ck('spacelike Fourier denominator',(den.subs({q:1,z:s.I*z})).expand()==k*k+4*z*z)
 ck('wrong-sign denominator rejected',s.cancel((E*(k*s.eye(2)-z*P)/(k*k+4*q*z*z))[0,0]-1)!=0)
 for sign in [-1,1]:
  m=tuple(map(s.Rational,[sign,-sign,1,1,2,6,12,-4,-2,-2,-2,2,2,2]))
  for j in range(1,4):
   for a in range(4,14):
    b=abstract(j,a,m);pb=act(b,m);ppb=act(pb,m)
    ck('native pair spectral '+str((sign,j,a)),ppb==scale(b,4/m[0]))
    ck('native pair parity '+str((sign,j,a)),t.pair(b,pb,m)==0)
  # Exact rational off-pole response in each sign, using k=3,z=1.
  b=abstract(1,4,m);pb=act(b,m);qn=1/m[0];d=9-4*qn
  response=scale(add(scale(pb,3),scale(b,-4*qn)),1/d)
  ck('native inverse application '+str(sign),add(scale(response,3),act(response,m))==pb)
  ck('native contraction '+str(sign),t.pair(pb,response,m)==-12*qn*t.pair(b,b,m)/d)
  # At a pole, the cyclic matrix is singular and source forcing is not in its image.
  zp=s.Rational(1,2) if sign==1 else s.I/2
  ep=s.eye(2)+zp*s.Matrix([[0,4*sign],[1,0]])
  ck('actual pole incompatible source '+str(sign),ep.det()==0 and ep.row_join(s.Matrix([0,1])).rank()>ep.rank())
 off=s.Matrix([[-2,1,0,0],[1,3,0,0],[0,0,5,0],[0,0,0,7]])
 w=s.Matrix([1,1,0,0]);cases=[('off-axis',off,(1,0,0,0)),('off-oblique',off,(1,1,0,0)),('inherited-null-gram',t.n.ETA+w*w.T/16,(1,0,0,0))];rows=[]
 for name,y,xi in cases:
  frame,K,G,m=t.frame(y,xi);r=(frame.T*s.Matrix(list(xi)+[0]*10))[0];qn=r*r/m[0]
  bs=[t.source(p,xi,y,frame,K,G,m)for p in t.n.BASIS];bs=[{key:v for key,v in b.items()if key[0]}for b in bs]
  ps=[act(b,m,r)for b in bs]
  ck(name+' all amplitudes source support',all(act(pb,m,r)==scale(b,4*qn)for b,pb in zip(bs,ps)))
  H=s.Matrix(10,10,lambda i,j:t.pair(bs[i],bs[j],m))
  responses=[scale(add(scale(pb,3),scale(b,-4*qn)),1/(9-4*qn))for b,pb in zip(bs,ps)]
  ck(name+' all amplitudes inverse',all(add(scale(v,3),act(v,m,r))==pb for v,pb in zip(responses,ps)))
  C=s.Matrix(10,10,lambda i,j:t.pair(ps[i],responses[j],m))
  ck(name+' all bilinear contractions',C==-12*qn*H/(9-4*qn))
  keys=sorted(set().union(*(b.keys()for b in bs)));rank=s.Matrix([[b.get(key,0)for b in bs]for key in keys]).rank()
  if name=='inherited-null-gram':ck('nonzero source invisible in Gram',rank==6 and H==s.zeros(10) and C==s.zeros(10))
  rows.append(dict(name=name,normal_square=str(qn),source_rank=rank,gram_rank=H.rank(),H=[[str(v)for v in row]for row in H.tolist()],contracted_response=[[str(v)for v in row]for row in C.tolist()]))
 deps=['tests/program-focus/d2_normal_transfer_probe.py','tests/program-focus/d2_fourth_normal_probe.py','tests/program-focus/d2_principal_order_probe.py','lab/process/d2-source-resolvent-preregistration-2026-12-17.json']
 return dict(outcome='ESTABLISHED',basis_revision='d70c8a23c0cbb8ec0a11d8cfd6045dda397dfa54',statement='P_n^2 Qb2=4q Qb2; exact source response in principal-plus-mass diagnostic only.',controls=rows,check_count=len(checks),checks=checks,inherited_projector_checks=len(t.checks),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 a=run();p=ROOT/'lab/process/d2-source-resolvent-certificates.json'
 if '--write' in sys.argv:p.write_text(json.dumps(a,indent=2)+'\n')
 if '--verify' in sys.argv:assert json.loads(p.read_text())==a
 print('PASS',a['check_count'],'checks',a['inherited_projector_checks'],'inherited projector checks',[(x['name'],x['source_rank'],x['gram_rank'])for x in a['controls']])
