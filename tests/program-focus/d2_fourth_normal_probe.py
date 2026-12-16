"""Formal normal coefficient and native projected grade-two mass controls.
No actual resolvent or admitted domain is constructed.
"""
import sys,json,hashlib
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import sympy as s
import d2_principal_order_probe as n
from d2_schur_leading_probe import inverse_star
from d2_metric_fourth_probe import inertia
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,ok):
 assert ok,name
 checks.append(name)
def clean(z):return {k:s.simplify(v) for k,v in z.items()if v}
@lru_cache(None)
def block(metric,tau,S):
 # Diagonal-frame generalization of the owned orthonormal P_n graph.
 # Independent authentication below uses the full Hodge/Theta source.
 trans=[a for a in range(14)if a!=tau];keys=[(a,S^(1<<a)^(eps<<tau))for eps in (0,1)for a in trans];idx={k:i for i,k in enumerate(keys)};P=s.zeros(26)
 for j,(b,M)in enumerate(keys):
  for a in trans:
   if a==b:continue
   c,t=cmul(1<<a,1<<tau,metric);d,t=cmul(t,1<<b,metric)
   v,z=cmul(t,M,metric);w,zz=cmul(M,t,metric);assert z==zz
   coeff=-s.Rational(c*d*(v+w))/(metric[tau]*metric[b])
   if coeff:P[idx[a,z],j]+=coeff
 W=s.diag(*[s.Rational(cmul(M,M,metric)[0])/metric[a]for a,M in keys])
 nul=P.nullspace();ran=P.columnspace();U=s.Matrix.hstack(*(nul+ran));Pi=U*s.diag(*([1]*len(nul)+[0]*len(ran)))*U.inv();Q=s.eye(26)-Pi
 ck('native skew '+str((metric,tau,S)),P.T*W+W*P==s.zeros(26))
 ck('orthogonal projector '+str((metric,tau,S)),Pi.T*W==W*Pi and Pi*P==P*Pi==s.zeros(26) and Pi*Pi==Pi)
 return P,W,keys,idx,Q

def project_and_act(b,metric,tau):
 groups={}
 for (a,M),v in b.items():
  if a==tau:continue
  S=(M^(1<<a))&~(1<<tau);P,W,keys,idx,Q=block(metric,tau,S)
  groups.setdefault(S,s.zeros(26,1))[idx[a,M]]+=v
 qb={};pb={}
 for S,col in groups.items():
  P,W,keys,idx,Q=block(metric,tau,S);q=Q*col;p=P*col
  qb.update({keys[i]:q[i]for i in range(26)if q[i]});pb.update({keys[i]:p[i]for i in range(26)if p[i]})
 return qb,pb

def pair(a,b,metric):return sum(v*b.get((i,M),0)*s.Rational(cmul(M,M,metric)[0])/metric[i]for(i,M),v in a.items())
rows=[]
for label,y in [('section',n.ETA),('off1',s.diag(-2,3,5,7)),('off2',s.diag(-3,2,4,9))]:
 for tau in (0,1):
  xi=tuple(int(i==tau)for i in range(4));bs=[];qs=[]
  for i,p in enumerate(n.BASIS):
   raw,metric,b,*_=n.mixed_native_symbol(p,xi,y);metric=tuple(map(s.Rational,metric));b={(a.bit_length()-1,M):s.Rational(v)for(a,M),v in b.items()}
   qb,pb=project_and_act(b,metric,tau)
   actual={(a.bit_length()-1,M):s.Rational(v)for(a,M),v in inverse_star(raw,metric).items()}
   ck(f'{label}/{tau}/{i} independent native P b source',clean(pb)==clean(actual))
   ck(f'{label}/{tau}/{i} even projected source',all(M.bit_count()%2==0 for a,M in qb))
   bs.append(b);qs.append(qb)
  H=s.Matrix(10,10,lambda i,j:pair(bs[i],qs[j],metric));HH=s.Matrix(10,10,lambda i,j:pair(qs[i],qs[j],metric))
  ck(f'{label}/{tau} projected Gram equality',H==HH and H==H.T)
  gauge=s.Matrix.hstack(*[s.Matrix([xi[i]*int(j==a)+xi[j]*int(i==a)for i,j in n.PAIRS])for a in range(4)])
  ck(f'{label}/{tau} algebraic gauge-symbol kernel',H*gauge==s.zeros(10,4))
  if label=='section':ck(f'section/{tau} zero control',H==s.zeros(10))
  rows.append({'point':label,'normal':tau,'matrix':[[str(v)for v in H.row(i)]for i in range(10)],'rank':H.rank(),'inertia_plus_minus_zero':inertia(H)})
# Variable coefficient exact differential composition, normal symbol D, no i.
x,k=s.symbols('x k',real=True);P=(1+x*x)*s.Matrix([[0,1],[-1,0]]);G=P.inv();B=s.Matrix([[1+x*x,x],[0,0]]);M3=P*B;M2=s.Matrix([[x,1],[2,x*x]])
E0=k*s.eye(2)+P.diff(x)/2+s.Matrix([[x,1],[1,2*x]])
N3=-M3.T;N2=M2.T-3*M3.diff(x).T;A4=s.Matrix([[x*x,1],[1,x]])
T2=s.simplify(G*M3);T1=G*(M2-E0*T2)-T2.diff(x)
ck('normal solve leading degree3',P*T2==M3)
ck('normal solve subleading degree2',s.simplify(P*(T2.diff(x)+T1)+E0*T2-M2)==s.zeros(2))
def compose(a,b):
 out={}
 for i,A in a.items():
  for j,B0 in b.items():
   for r in range(i+1):out[i+j-r]=out.get(i+j-r,s.zeros(A.rows,B0.cols))+s.binomial(i,r)*A*B0.diff(x,r)
 return {i:s.simplify(z)for i,z in out.items()}
product=compose({3:N3,2:N2},{2:T2,1:T1});formula=A4-N3*(2*T2.diff(x)+G*M2-G*E0*T2)-N2*T2
ck('full degree5 cancels',product[5]==s.zeros(2))
ck('fourth coefficient with derivative terms',s.simplify(A4-product[4]-formula)==s.zeros(2))
wrong=A4-N3*(G*M2-G*E0*T2)-N2*T2
ck('fixed parity suppresses explicit derivative contribution',s.simplify(wrong-formula)==s.zeros(2))
ck('inverse reconstruction still needs coefficient derivatives',s.simplify(P*T2.diff(x))!=s.zeros(2))
Bm=s.Matrix([[1,x],[x,x*x]]);Nm=-(P*Bm).T
ck('moving grading derivative contribution need not vanish',s.simplify(Nm*Bm)==s.zeros(2) and s.simplify(Nm*Bm.diff(x))!=s.zeros(2))
ck('leading large coupling Gram',s.simplify(formula.applyfunc(lambda z:s.limit(z/k,k,s.oo))-B.T*B)==s.zeros(2))
# Kernel-projected mass is not the full b mass.
Bfull=s.Matrix([[1,0],[0,0],[0,2]]);Q=s.diag(1,1,0)
ck('kernel projection cannot be omitted',Bfull.T*Q*Bfull!=Bfull.T*Bfull)
# Exact control distinguishes two limits, already motivated by predecessor.
l,h=s.symbols('l h',positive=True);eff=(1/h)*l**6/((1/h)**2+l*l)
ck('small h first has degree6',s.limit(eff/h,h,0)==l**6)
ck('normal frequency first has degree4',s.limit(eff/l**4,l,s.oo)==1/h)
ck('limits not uniform',s.limit(eff/(h*l**6),h,0)==1 and s.limit(eff/(h*l**6),l,s.oo)==0)
deps=['lab/process/d2-fourth-normal-preregistration-2026-12-16.json','explorations/conditional-build/d2-normal-pencil-2026-12-16.md','explorations/conditional-build/d2-reduced-symbol-2026-12-16.md','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','explorations/conditional-build/d2-metric-fourth-2026-12-13.md','tests/program-focus/d2_principal_order_probe.py','tests/program-focus/d2_schur_leading_probe.py','tests/program-focus/d2_metric_fourth_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/d2_fourth_normal_probe.py']
nonzero=any(r['rank']for r in rows)
out={'outcome':'ESTABLISHED'if nonzero else'RULED OUT','check_count':len(checks),'checks':checks,'native_controls':rows,'full_formula':'S4=A4-N3(2 d_t T2+G M2-G E0 T2)-N2 T2, T2=G M3','large_coupling':'S4=kappa b2^t W Q b2+O(1), local coefficient at fixed tangential jets; no integrated nonzero claim','sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
path=ROOT/'lab/process/d2-fourth-normal-certificates.json'
if '--verify' in sys.argv:assert json.loads(path.read_text())==out
else:path.write_text(json.dumps(out,indent=2)+'\n')
print(out['outcome'],len(checks),'checks');print([(r['point'],r['normal'],r['rank'],r['inertia_plus_minus_zero'])for r in rows]);print('off1 e0 p11',rows[2]['matrix'][4][4])
