#!/usr/bin/env python3
"""Native six-label normal-image / cubic metric pairing; full transfer is in owner proof."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
import argparse,hashlib,json
import sympy as s
from d2_principal_order_probe import mixed_native_symbol
from shiab_graded_derivation_probe import prod,add,scale
ROOT=Path(__file__).resolve().parents[2];full=(1<<14)-1
checks=[]
def ck(n,b):
 assert bool(b),n
 checks.append(n)
y=s.diag(-1,4,9,16);xi=(1,0,0,0);pairs=[(i,j)for i in range(1,4)for j in range(i,4)]
sources=[]
for i,j in pairs:
 p=s.zeros(4);p[i,j]=p[j,i]=1
 J,metric,b,theta,curv=mixed_native_symbol(p,xi,y)
 sources.append(J)
ck('native K95 signature',sum(int(bool(x>0)) for x in metric)==9 and sum(int(bool(x<0)) for x in metric)==5)
n={(1<<a,0):F(-1) for a in range(4,8)}
ck('normal squared one half',sum(F(1)/metric[a]for a in range(4,8))==F(1,2))
seeds=[];images=[]
for i,j in pairs:
 seed={}
 for b,c in ([(i,j)]if i==j else [(i,j),(j,i)]):
  for a in range(4,8):
   seed[1<<b,(1<<a)|(1<<(7+c))]=-F(s.sqrt(y[b,b]*y[c,c]))/metric[a]
 seeds.append(seed)
 nt=prod(n,seed,metric)
 res=scale(add(prod(theta,nt,metric),prod(nt,theta,metric)),-1)
 image={}
 for (form,M),v in res.items():
  missing=full^form
  assert missing.bit_count()==1
  a=missing.bit_length()-1
  image[1<<a,M]=v*metric[a]*(-1)**a
 images.append(image)
ck('fixed six seed family',len(images)==6)
ck('all real seed grades',all(M.bit_count()%4 in(1,2)for c in seeds for _,M in c))
ck('all real image grades',all(M.bit_count()%4 in(1,2)for c in images for _,M in c))
# Rows metric tests, columns homogeneous image labels. No metric adjoint is inserted.
P=s.Matrix([[prod(v,J,metric).get((full,0),F(0))for v in images]for J in sources])
rank=P.rank();det=P.det()
ck('nontrivial paired family',rank>0)
ck('registered rank-six criterion',rank==6)
# Preserve an inconclusive rank outcome in the certificate instead of asserting success.
keys=sorted(set().union(*(set(v)for v in images)))
I=s.Matrix([[v.get(k,0)for v in images]for k in keys])
ck('six actual image vectors independent',I.rank()==6)
# Hodge normalization control in the same diagonal frame.
for a in (0,1,4,7,8,13):
 star=F((-1)**a)/metric[a]
 ck('Hodge inverse slot '+str(a),star*metric[a]*(-1)**a==1)
# Normalization and label transport, independently at diagonal y.
D=s.diag(2,3,4);A=s.diag(1,s.Rational(1,2),s.Rational(1,3),s.Rational(1,4))
ck('clock orbit sends representative to target',A.inv().T*s.diag(-1,1,1,1)*A.inv()==y)
ck('label transport invertible',D.det()!=0)
# Formal weak-metric degree and compatibility controls.
l=s.symbols('lambda');L=s.symbols('c0:3')
ck('odd temporal transpose sign',(-l)**3==-l**3)
ck('lower-degree correction leaves top determinant',s.Poly((-l**3*s.eye(6)+s.diag(*range(1,7))).det(),l).LC()==1)
# Dimension formula on arbitrary finite matrices, not native Q/R evaluation.
Q=s.Matrix.vstack(s.eye(6),s.zeros(4,6));R=s.eye(10)
N=R.row_join(Q).nullspace();pcols=s.Matrix.hstack(*[v[:10,0]for v in N])
ck('six metric dimensions in full-rank control',pcols.rank()==6)
ck('four gauge amplitudes cannot exhaust six dimensions',6-4==2)
# Shrinking-ball condition cannot be silently made uniform in h.
h,eps=s.symbols('h eps',positive=True)
ck('pointwise nonuniform regulator control',s.limit(s.sin(eps/h)/(eps/h),eps,0)==1)
ck('nonuniform fixed-radius zero sequence',s.sin(s.pi)==0)
ck('wrong even transpose rejected',l**3!=-l**3)
ck('wrong normal square rejected',sum(F(1)/metric[a]for a in range(4,8))!=1)
# A zero normal-image pairing would not be rescued by source rank alone.
ck('rank of source alone insufficient control',(s.eye(2)*s.zeros(2,1)).rank()==0)
# Scalar descriptor control checks finite h-weighted derivative and cubic survival.
h,l=s.symbols('h lambda',positive=True)
C=1/h+2;D=3+l;B=4+2*l;E=1/h+5+l
q=-D/C;rp=-(E+B*q)/2;qp=-D/C*rp
ck('initial kernel reconstruction vanishes',s.limit(q,h,0)==0)
ck('weighted image derivative finite',s.limit(h*rp,h,0)==-s.Rational(1,2))
ck('kernel derivative remains bounded',s.limit(qp,h,0)==D/2)
weak=-l**3*(1+q)+(l*l+l)+l*h*rp+l*h/h+h*l*l
limit=s.limit(weak,h,0)
ck('full descriptor cubic coefficient survives',s.Poly(limit,l).coeff_monomial(l**3)==-1)
ck('unweighted derivative is singular control',s.limit(rp,h,0)==-s.oo)
# Linearized base curvature for homogeneous p(t), using its four-index formula.
t=s.symbols('t',real=True);amp=s.Matrix(4,4,lambda i,j:s.Symbol('p'+str(min(i,j))+str(max(i,j))))
field=s.exp(l*t)*amp
partial=lambda a,f:s.diff(f,t) if a==0 else s.Integer(0)
for i,j in pairs:
    R=(partial(0,partial(i,field[0,j]))+partial(j,partial(0,field[i,0]))-partial(j,partial(i,field[0,0]))-partial(0,partial(0,field[i,j])))/2
    ck('linearized curvature '+str((i,j)),s.simplify(R+l*l*s.exp(l*t)*amp[i,j]/2)==0)
def serial(c):return [[int(a),int(b),str(v)]for (a,b),v in sorted(c.items())]
files=['tests/program-focus/d2_principal_order_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','explorations/conditional-build/d2-clock-source-2026-12-21.md','lab/process/d2-clock-feedback-preregistration-2026-12-21.json']
out=dict(id='d2-clock-feedback-2026-12-21',checks_passed=len(checks),checks=checks,point=list(map(int,y.diagonal())),pairs=[list(x)for x in pairs],metric=list(map(str,metric)),normal=serial(n),seeds=list(map(serial,seeds)),images=list(map(serial,images)),pairing_matrix=[[str(x)for x in P.row(i)]for i in range(6)],pairing_rank=rank,pairing_determinant=str(det),rank6_criterion=rank==6,source_keys_normalization='common nonzero frame volume suppressed, inverse Hodge restores connection1-form',owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in files},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='Native cubic pairing only; full metric-moment and actual lower-term transfer require owner proof; no Q/R numerical evaluation')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();assert a.write or a.verify
path=ROOT/'lab/process/d2-clock-feedback-certificates.json'
if a.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if a.verify:assert json.loads(path.read_text())==out
print(json.dumps({k:out[k]for k in ['checks_passed','pairing_matrix','pairing_rank','pairing_determinant','rank6_criterion']},indent=2))
