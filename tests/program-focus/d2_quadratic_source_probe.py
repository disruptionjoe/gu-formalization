#!/usr/bin/env python3
"""Exact polarized native N on frozen B437 image seeds; no metric-kernel substitution."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
import argparse,hashlib,json,itertools
import sympy as s
from shiab_graded_derivation_probe import cmul,wedge,theta,prod,add,scale
ROOT=Path(__file__).resolve().parents[2]
eta=(-1,1,-1,1,1,1,-1,-1,-1,1,1,1,1,1);full=(1<<14)-1
checks=[]
def ck(n,v):
 assert bool(v),n
 checks.append(n)
old=json.loads((ROOT/'lab/process/d2-clock-compatibility-certificates.json').read_text())
cols=[{(a,M):v for a,M,v in old['native_columns'][i]}for i in old['independent_column_indices']]
ck('33 independent owned image labels',len(cols)==33)
th=theta(14,eta)
@lru_cache(None)
def mult(a,b):return cmul(a,b,eta)
@lru_cache(None)
def triple(a,b,c):
 u,m=mult(a,b);v,n=mult(m,c);return u*v,n
# For fixed 1-form legs b,c, the 11-form Theta has complement {a,b,c}.
terms={}
for b in range(14):
 for c in range(14):
  if b==c:continue
  out=[]
  for a in range(14):
   if a in (b,c):continue
   g=(1<<a)|(1<<b)|(1<<c);f=full^g;tv=th[f,g]
   def ws(seq):
    sign=1;fm=0
    for ff in seq:
     z,fm=wedge(fm,ff);sign*=z
    return sign
   inv=eta[a]*(-1)**a
   out.append((a,g,tv*inv*ws((f,1<<b,1<<c)),tv*inv*ws((1<<b,1<<c,f)),tv*inv*ws((1<<b,f,1<<c))))
  terms[b,c]=out

def ordered(U,V):
 out={}
 for (b,M),x in U.items():
  for (c,N),y in V.items():
   if b==c:continue
   for a,g,z1,z2,z3 in terms[b,c]:
    c1,P=triple(g,M,N);c2,P2=triple(M,N,g);c3,P3=triple(M,g,N)
    assert P==P2==P3
    v=-2*x*y*(z1*c1+z2*c2-z3*c3)
    if v:out[a,P]=out.get((a,P),0)+v
 return {k:v for k,v in out.items()if v}
def polar(U,V):return add(ordered(U,V),ordered(V,U))
def direct(U,V):
 U={(1<<a,M):F(v)for (a,M),v in U.items()};V={(1<<a,M):F(v)for (a,M),v in V.items()}
 uv=add(prod(U,V,eta),prod(V,U,eta))
 raw=scale(add(prod(th,uv,eta),prod(uv,th,eta),scale(prod(prod(U,th,eta),V,eta),-1),scale(prod(prod(V,th,eta),U,eta),-1)),-2)
 out={}
 for (form,M),v in raw.items():
  missing=full^form;assert missing.bit_count()==1
  a=missing.bit_length()-1;out[a,M]=v*eta[a]*(-1)**a
 return out

pairs={};components={}
for i in range(33):
 for j in range(i,33):
  d=polar(cols[i],cols[j]);pairs[i,j]=d
  for key,v in d.items():
   if key not in components:components[key]=s.zeros(33)
   components[key][i,j]=v;components[key][j,i]=v
print('native tensor assembled: '+str(len(components))+' coordinates',flush=True)
for i,j in [(0,0),(0,1),(0,32),(1,1),(8,16),(16,16),(16,32),(32,32)]:
 ck('direct exterior Clifford '+str((i,j)),pairs[min(i,j),max(i,j)]==direct(cols[i],cols[j]))
ck('all native outputs primary-minus real',all(M.bit_count()%4 in(1,2)for a,M in components))
ck('all component bilinear matrices symmetric',all(B==B.T for B in components.values()))
ck('diagonal polarization factor',polar(cols[0],cols[0])==scale(ordered(cols[0],cols[0]),2))
ck('bilinear addition control',polar(add(cols[0],cols[1]),cols[16])==add(polar(cols[0],cols[16]),polar(cols[1],cols[16])))
rankrows=[];best=None;bestr=-1
for key,B in sorted(components.items()):
 _,pc=B.rref();rank=len(pc);rankrows.append([*key,rank])
 if rank>bestr:best=key;bestr=rank
if best is not None:
 B=components[best];_,pc=B.rref();_,pr=B[:,list(pc)].T.rref();minor=B.extract(list(pr),list(pc));det=minor.det()
 ck('best component exact nonzero rank minor',det!=0)
else:pc=pr=();det=0
# Rank bound for a bilinear map restricted to two codimension-ten subspaces.
# Sparse extremal and violating controls verify threshold arithmetic, not native Q.
B20=s.diag(*([1]*20+[0]*13));K1=s.eye(33)[:,10:];K2=s.eye(33)[:,list(range(10))+list(range(20,33))]
ck('rank20 vanishes on codimension10 pair',K1.T*B20*K2==s.zeros(23))
B21=s.diag(*([1]*21+[0]*12))
ck('rank21 obstruction control',K1.T*B21*K2!=s.zeros(23))
ck('rank bound exact arithmetic',33-10==23 and 10+10==20)
ck('rank30 needs actual kernel transfer',30-10-10==10)
# Finite spectral geometry, no native interaction inferred from this identity.
w=s.Rational(2);b=s.Rational(1,10)
k1=s.Matrix([w,w*b,0,0]);k2=s.Matrix([-w,w*b,0,0]);q=k1+k2;g=s.diag(-1,1,1,1)
ck('two timelike inputs', (k1.T*g*k1)[0]<0 and (k2.T*g*k2)[0]<0)
ck('spacelike sum',(q.T*g*q)[0]>0 and q[0]==0)
ck('zero-direction sum control',(k1+s.Matrix([-w,-w*b,0,0]))==s.zeros(4,1))
files=['lab/process/d2-clock-compatibility-certificates.json','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','lab/process/d2-quadratic-source-preregistration-2026-12-21.json']
out=dict(id='d2-quadratic-source-2026-12-21',checks=checks,checks_passed=len(checks),seed_count=33,normalization='stored integer tensor is 3 times N(U+V)-N(U)-N(V); common frame volume normalized1',component_count=len(components),component_ranks=rankrows,rank_histogram={str(k):v for k,v in sorted(Counter(r[-1]for r in rankrows).items())},max_coordinate_rank=bestr if components else 0,best_coordinate=list(best)if best else None,best_minor_rows=list(pr),best_minor_columns=list(pc),best_minor_determinant=str(det),rank_gt20=bestr>20,tensor=[dict(i=i,j=j,outputs=[[a,M,int(v)]for (a,M),v in sorted(d.items())])for (i,j),d in pairs.items() if d],owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in files},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='Leading native seed tensor only; actual finite-h metric-compatible kernels and their quadratic source not computed.')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();assert a.write or a.verify
path=ROOT/'lab/process/d2-quadratic-source-certificates.json'
if a.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if a.verify:assert json.loads(path.read_text())==out
print(json.dumps({k:out[k]for k in ['checks_passed','component_count','rank_histogram','max_coordinate_rank','best_coordinate','best_minor_determinant','rank_gt20']},indent=2))
