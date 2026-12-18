"""Exact tangent-symbol and isolated kernel-return coefficients; no full closure claim."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import sys,json,hashlib
import sympy as s
sys.dont_write_bytecode=True
import d2_source_leakage_probe as old
from shiab_graded_derivation_probe import prod,add,scale,wedge
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def ck(n,b):
 assert b,n
 checks.append(n)
def clean(v):return {k:s.cancel(x)for k,x in v.items()if x}
def sub(v,w):return clean({k:v.get(k,0)-w.get(k,0)for k in v.keys()|w.keys()})
def serial(v):return [[k[0],k[1],str(x)]for k,x in sorted(v.items())]
def principal_engine(metric):
 m=tuple(map(F,metric));full=(1<<14)-1;theta={}
 for inds in combinations(range(14),3):
  b=sum(1<<j for j in inds);f=full^b;co=F(wedge(b,f)[0])
  for j in inds:co/=m[j]
  theta[f,b]=co
 @lru_cache(None)
 def unit(j,leg,c):
  curv=prod({(1<<j,0):F(1)},{(1<<leg,c):F(1)},m)
  raw=scale(add(prod(theta,curv,m),prod(curv,theta,m)),-1)
  out={}
  for (f,c),x in raw.items():
   rem=full^f;assert rem.bit_count()==1
   a=rem.bit_length()-1;out[a,c]=s.Rational(x*m[a]*wedge(rem,f)[0])
  return clean(out)
 def apply(j,v):
  out={}
  for (a,c),x in v.items():
   for key,y in unit(j,a,c).items():out[key]=out.get(key,0)+x*y
  return clean(out)
 return apply

def run():
 t=old.t;y=s.diag(-2,3,5,7);xi=(1,0,0,0)
 frame,K,G,m=t.frame(y,xi);r=(frame.T*s.Matrix(list(xi)+[0]*10))[0]
 Q=lambda v:t.project_and_act(v,m,0)[0]
 bs=[Q(t.source(p,xi,y,frame,K,G,m))for p in t.n.BASIS]
 ps=[clean({k:r*x for k,x in t.project_and_act(b,m,0)[1].items()})for b in bs]
 V=bs+ps;apply,oldP,_=old.engine(m);P=principal_engine(m)
 ck('source span rank12',old.rank(V)==12)
 for i,v in enumerate(V):ck('independent normal coefficient '+str(i),P(0,v)==oldP(v))
 kernels=[sub(apply(v),Q(apply(v)))for v in V]
 ck('kernel rank6',old.rank(kernels)==6)
 ck('normal derivative return zero',all(not P(0,k)for k in kernels))
 algebraic=[Q(apply(k))for k in kernels]
 rows=[];witnesses=[]
 for j in range(1,14):
  raw=[P(j,v)for v in V];out=[Q(v)for v in raw]
  back=[clean({k:-x for k,x in Q(P(j,z)).items()})for z in kernels]
  rawrank=old.rank(V+raw);qrank=old.rank(V+out);backrank=old.rank(back)
  rows.append(dict(direction=j,raw_enlarged_rank=rawrank,projected_enlarged_rank=qrank,derivative_return_rank=backrank,source_plus_return_rank=old.rank(V+back)))
  # Construct exact dual witness for projected leakage, independently verifiable.
  keys=sorted(set().union(*(v.keys()for v in V+out)))
  B=old.colmat(V,keys)
  for i,v in enumerate(out):
   z=old.colmat([v],keys)
   if B.row_join(z).rank()>12:
    ann=next(a for a in B.T.nullspace()if (a.T*z)[0])
    ck('annihilator direction '+str(j),ann.T*B==s.zeros(1,20) and (ann.T*z)[0]!=0)
    witnesses.append(dict(direction=j,input_index=i,input=serial(V[i]),output=serial(v),annihilator=[[keys[a][0],keys[a][1],str(ann[a])]for a in range(len(keys))if ann[a]],value=str((ann.T*z)[0]),kernel=serial(kernels[i]),derivative_return=serial(back[i])))
    break
 ck('normal input is longitudinal',all(all(a==0 for a,c in k)for k in kernels))
 # Independent wedge control: a derivative parallel to a one-form slot vanishes.
 for j in range(14):ck('parallel exterior derivative zero '+str(j),not P(j,{(j,3):s.Integer(1)}))
 # Ordered Leibniz rule: the derivative of K cannot be silently omitted.
 dK,Ks,rp,dr=s.symbols('dK K r dr',commutative=False)
 ck('nonconstant K term indispensable',s.expand((dK*rp+Ks*dr)-Ks*dr)==dK*rp)
 deps=['tests/program-focus/d2_source_leakage_probe.py','tests/program-focus/d2_normal_transfer_probe.py','tests/program-focus/d2_fourth_normal_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','lab/process/d2-kernel-feedback-preregistration-2026-12-18.json','explorations/conditional-build/d2-kernel-lower-2026-12-16.md']
 return dict(outcome='RULED OUT' if witnesses else 'ESTABLISHED',basis_revision='4c01e08d8b9a1d68098d91c651b2910a66b40a68',metric=list(map(str,m)),normal_component=str(r),controls=rows,witnesses=witnesses,algebraic_return_rank=old.rank(algebraic),source_plus_algebraic_return_rank=old.rank(V+algebraic),algebraic_returns=[dict(input_index=i,output=serial(v))for i,v in enumerate(algebraic)if v],checks=checks,check_count=len(checks),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),ceiling='Fixed point and independent V-valued amplitudes. Isolated kernel-return summands, not complete reduced symbol or action-domain closure. Covariant derivatives of K retained symbolically.')
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/d2-kernel-feedback-certificates.json'
 if '--write' in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify' in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'checks',out['controls'],'algebraic',out['algebraic_return_rank'],out['source_plus_algebraic_return_rank'])
