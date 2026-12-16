"""Exact native first-order TT pairing on the predeclared six connection directions."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
from shiab_graded_derivation_probe import prod,add,scale,wedge
ROOT=Path(__file__).resolve().parents[2];FULL=(1<<14)-1;checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
a=json.loads((ROOT/'lab/process/d2-null-mixed-certificates.json').read_text());d=json.loads((ROOT/'lab/process/d2-weighted-saddle-certificates.json').read_text());m=[Q(z)for z in a['frame_metric']];P=s.Matrix([[s.Rational(v)for v in r]for r in a['frame']]);xx=P.T*s.Matrix([1]+[0]*13);xi={(1<<i,0):Q(xx[i])for i in range(14)if xx[i]}
H={}
for inds in combinations(range(14),3):
 mask=sum(1<<i for i in inds);comp=FULL^mask;co,_=wedge(mask,comp)
 for i in inds:co=Q(co)/m[i]
 H[(comp,mask)]=co
T=[{tuple(k):Q(1)}for k in d['dual_tests']]
def kinetic(t,xx=xi):
 dt=prod(xx,t,m)
 return scale(add(prod(H,dt,m),prod(dt,H,m)),-1)
def pair(u,v):return prod(u,kinetic(v),m).get((FULL,0),Q())
outputs=[kinetic(t)for t in T];keys=sorted(set().union(*(set(z)for z in outputs)));M=s.Matrix([[z.get(k,0)for z in outputs]for k in keys]);rank=M.rank();pivotrows=list(M.T.rref()[1]);ck('all six tests real grade1',all(next(iter(t))[1].bit_count()==1 for t in T));ck('first-order output grade2',all(c.bit_count()==2 for f,c in keys));ck('same-grade1 restriction zero',all(pair(t,u)==0 for t in T for u in T))
U=[{(FULL^keys[i][0],keys[i][1]):Q(1)}for i in pivotrows];B=s.Matrix([[s.Rational(pair(u,t))for t in T]for u in U]);ck('selected grade2 duals real primary-minus',all(next(iter(u))[1].bit_count()==2 for u in U));ck('actual trace dual retains rank',B.rank()==rank)
V=T+U;J=s.Matrix([[s.Rational(pair(u,v))for v in V]for u in V]);ck('actual first-order variational skew transpose',J.T==-J);ck('grade2 same-sector isotropy',all(pair(u,v)==0 for u in U for v in U));ck('paired restriction rank twice mixed rank',J.rank()==2*rank)
for i,t in enumerate(T):
 ck('linear xi scaling '+str(i),kinetic(t,scale(xi,2))==scale(outputs[i],2))
 ck('zero xi '+str(i),not kinetic(t,{}))
# Independent normal-flux check from the owned primitive potential at fixed g/B.
# omega(u,v)=delta_u theta(v)-delta_v theta(u); theta(v)=tr[v(H T-T H)]/2.
def curl(u,v):
 hu=add(prod(H,u,m),scale(prod(u,H,m),-1));hv=add(prod(H,v,m),scale(prod(v,H,m),-1))
 return scale(add(prod(v,hu,m),scale(prod(u,hv,m),-1)),Q(1,2))
Flux=s.Matrix([[s.Rational(prod(xi,curl(u,v),m).get((FULL,0),Q()))for v in V]for u in V])
print('flux agrees',Flux==J,Flux==-J)
ck('owned primitive flux agrees with declared orientation',Flux==J)
# Wrong graded sign would use Hdt-dtH, generally a different operator.
wrong=[scale(add(prod(H,prod(xi,t,m),m),scale(prod(prod(xi,t,m),H,m),-1)),-1)for t in T]
ck('commutator is not native TT row',wrong!=outputs)
if rank==6:
 ck('nonzero actual dual determinant',B.det()!=0)
 ck('declared exact determinant64',B.det()==64)
 ck('declared permutation-times2 pairing',B==2*s.Matrix([[0,0,0,0,0,1],[0,0,0,1,0,0],[1,0,0,0,0,0],[0,0,1,0,0,0],[0,0,0,0,1,0],[0,1,0,0,0,0]]))
 ck('nondegenerate12 determinant',J.det()==B.det()**2)
 W=s.diag(s.eye(6),B.T.inv());J0=s.zeros(6).row_join(-s.eye(6)).col_join(s.eye(6).row_join(s.zeros(6)))
 ck('real congruence to alternating normal form',W.T*J*W==J0)
files=['lab/process/d2-connection-kinetic-preregistration-2026-12-16.json','lab/process/d2-null-mixed-certificates.json','lab/process/d2-weighted-saddle-certificates.json','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/d2_connection_kinetic_probe.py']
out={'status':'ESTABLISHED'if rank==6 else'RULED OUT','restricted_rank':rank,'six_tests':d['dual_tests'],'dual_tests':[list(next(iter(u)))for u in U],'symbol_output_keys':[list(k)for k in keys],'symbol_matrix':[[str(v)for v in r]for r in M.tolist()],'paired_matrix':[[str(v)for v in r]for r in B.tolist()],'paired_minor':str(B.det())if B.rows==B.cols else None,'alternating_rank':J.rank(),'normal_flux_sign':1 if Flux==J else -1,'alternating_matrix':[[str(v)for v in r]for r in J.tolist()],'nullspace':[[str(v)for v in z]for z in M.nullspace()],'checks':checks,'check_count':len(checks),'scope':'Fixed-metric local connection derivative coefficient; not full canonical constraints or integrated phase-space form.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files}}
p=ROOT/'lab/process/d2-connection-kinetic-certificates.json'
if '--verify' in sys.argv:assert json.loads(p.read_text())==out
else:p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'rank',rank,'paired minor',out['paired_minor'],'alternating rank',J.rank())
