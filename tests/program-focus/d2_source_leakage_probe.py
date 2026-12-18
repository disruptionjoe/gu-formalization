"""Exact V1 source-span test; no full covariant D2 closure claim."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import sys,json,hashlib
import sympy as s
sys.dont_write_bytecode=True
import d2_normal_transfer_probe as t
from shiab_graded_derivation_probe import prod,add,scale,wedge
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
def colmat(vs,keys):return s.Matrix([[v.get(k,0)for v in vs]for k in keys])
def rank(vs):
 keys=sorted(set().union(*(v.keys()for v in vs)))
 return colmat(vs,keys).rank() if keys else 0

def engine(metric):
 m=tuple(map(F,metric));full=(1<<14)-1;th={}
 for inds in combinations(range(14),3):
  b=sum(1<<j for j in inds);f=full^b;co=F(wedge(b,f)[0])
  for j in inds:co/=m[j]
  th[f,b]=co
 T={(1<<j,1<<j):F(21 if j<4 or j==7 else 15,4)for j in range(14)}
 def raise13(raw):
  out={}
  for (f,c),v in raw.items():
   rem=full^f;assert rem.bit_count()==1
   j=rem.bit_length()-1;out[j,c]=v*m[j]*wedge(rem,f)[0]
  return {k:s.Rational(v)for k,v in out.items()if v}
 @lru_cache(None)
 def unit(j,c):
  v={(1<<j,c):F(1)}
  tv=add(prod(T,v,m),prod(v,T,m))
  raw=add(prod(th,tv,m),prod(tv,th,m),scale(prod(prod(v,th,m),T,m),-1),scale(prod(prod(T,th,m),v,m),-1))
  return raise13(scale(raw,F(-2,3)))
 def act(v):
  out={}
  for (j,c),co in v.items():
   for key,x in unit(j,c).items():out[key]=out.get(key,0)+co*x
  return {k:s.cancel(v)for k,v in out.items()if v}
 def principal(v):
  rawv={(1<<j,c):F(co)for (j,c),co in v.items()}
  curv=prod({(1,0):F(1)},rawv,m)
  return raise13(scale(add(prod(th,curv,m),prod(curv,th,m)),-1))
 return act,principal,unit

def run():
 y=s.diag(-2,3,5,7);rows=[]
 for label,xi in [('timelike',(1,0,0,0)),('spacelike',(0,1,0,0))]:
  frame,K,G,m=t.frame(y,xi);r=(frame.T*s.Matrix(list(xi)+[0]*10))[0]
  rawbs=[t.source(p,xi,y,frame,K,G,m)for p in t.n.BASIS]
  bs=[{key:v for key,v in b.items()if key[0]}for b in rawbs]
  ck(label+' actual projector equals transverse source',all(t.project_and_act(b,m,0)[0]==q for b,q in zip(rawbs,bs)))
  ps=[{key:s.cancel(r*v)for key,v in t.project_and_act(b,m,0)[1].items()}for b in bs]
  apply,principal,unit=engine(m)
  for i,b in enumerate(bs):ck(label+' independent Hodge normal '+str(i),{k:s.cancel(r*v)for k,v in principal(b).items()}==ps[i])
  vectors=bs+ps;out=[apply(v)for v in vectors];keys=sorted(set().union(*(v.keys()for v in vectors+out)))
  B=colmat(vectors,keys);C=colmat(out,keys);br=B.rank();cr=B.row_join(C).rank()
  witnesses=[]
  for i,v in enumerate(out):
   if B.row_join(C[:,i]).rank()>br:
    # Exact annihilator, chosen by deterministic row reduction, authenticates leakage.
    ann=next(w for w in B.T.nullspace()if (w.T*C[:,i])[0]!=0)
    val=(ann.T*C[:,i])[0];ck(label+' annihilator '+str(i),ann.T*B==s.zeros(1,len(vectors)) and val!=0)
    witnesses.append(dict(input_index=i,input_kind='b' if i<10 else 'Pb',metric_amplitude=list(t.n.PAIRS[i%10]),annihilator=[{'leg':keys[j][0],'blade':keys[j][1],'coefficient':str(ann[j])}for j in range(len(keys))if ann[j]],value=str(val),input=[{'leg':k[0],'blade':k[1],'coefficient':str(x)}for k,x in vectors[i].items()],output=[{'leg':k[0],'blade':k[1],'coefficient':str(x)}for k,x in v.items()]))
  ck(label+' nonzero native span',br>0)
  compressed=[t.project_and_act(v,m,0)[0]for v in out]
  kernel=[{key:s.cancel(v.get(key,0)-w.get(key,0))for key in v.keys()|w.keys()if v.get(key,0)!=w.get(key,0)}for v,w in zip(out,compressed)]
  ck(label+' compression preserves source span',rank(vectors+compressed)==br)
  ck(label+' leakage only normal one-form slot',all(all(key[0]==0 for key in v)for v in kernel))
  ck(label+' kernel symbol annihilates leakage',all(not t.project_and_act(v,m,0)[1]for v in kernel))
  ck(label+' even compressed coefficient',all(compressed[i]=={key:-82*v for key,v in bs[i].items()}for i in range(10)))
  ck(label+' odd full coefficient',all(out[10+i]=={key:-204*v for key,v in ps[i].items()}for i in range(10)))
  ck(label+' odd compressed coefficient',all(compressed[10+i]=={key:-204*v for key,v in ps[i].items()}for i in range(10)))
  rows.append(dict(label=label,metric=list(map(str,m)),source_rank=rank(bs),span_rank=br,span_plus_V1_rank=cr,leaking_inputs=len(witnesses),kernel_leakage_rank=rank(kernel),compressed_span_rank=rank(vectors+compressed),compressed_even_multiplier=-82,compressed_odd_multiplier=-204,witnesses=witnesses[:2],all_image=[{'input_index':i,'output':[[k[0],k[1],str(v)]for k,v in sorted(z.items())]}for i,z in enumerate(out)]))
 # Source zero at section is a vacuous control, never evidence of preservation off section.
 frame,K,G,m=t.frame(t.n.ETA,(1,0,0,0))
 ck('section source zero',all(not t.source(p,(1,0,0,0),t.n.ETA,frame,K,G,m)for p in t.n.BASIS))
 # Noncommutative polynomial derivative authenticates all four ordered terms.
 H,T,v=s.symbols('H T v',commutative=False);z=s.symbols('z')
 cubic=lambda a:-s.Rational(2,3)*(H*a*a+a*a*H-a*H*a)
 exact=s.expand(cubic(T+z*v)).coeff(z,1)
 expect=-s.Rational(2,3)*(H*(T*v+v*T)+(T*v+v*T)*H-v*H*T-T*H*v)
 ck('ordered cubic derivative',s.expand(exact-expect)==0)
 ck('omitting middle wedge rejected',s.expand(exact+ s.Rational(2,3)*(H*(T*v+v*T)+(T*v+v*T)*H))!=0)
 outcome='RULED OUT' if any(x['leaking_inputs']for x in rows) else 'ESTABLISHED'
 deps=['tests/program-focus/d2_fourth_normal_probe.py','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','tests/program-focus/d2_normal_transfer_probe.py','tests/program-focus/d2_principal_order_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','lab/process/d2-source-leakage-preregistration-2026-12-17.json']
 return dict(outcome=outcome,basis_revision='1d8decf3b633c1f80f0f1aa94c7d2d44c2b8eed1',claim='V1 preservation on the two declared native source spans',controls=rows,checks=checks,check_count=len(checks),inherited_projector_checks=len(t.checks),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),ceiling='Leading algebraic background multiplication only. Covariant transport, tangential symbol, higher h orders, finite kappa12 and full coupled domain remain separate.')
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/d2-source-leakage-certificates.json'
 if '--write' in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify' in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'checks',[(r['label'],r['span_rank'],r['span_plus_V1_rank'],r['leaking_inputs'])for r in out['controls']])
