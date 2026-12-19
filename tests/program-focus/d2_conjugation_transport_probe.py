"""Exact controls for D2 reference conjugation transport; no global domain claim."""
from pathlib import Path
from itertools import combinations
import json,sys,hashlib
sys.dont_write_bytecode=True
import sympy as s
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2]
def sign(k):return (-1)**(k.bit_count()*(k.bit_count()+1)//2)
def clean(v):return {k:s.cancel(x)for k,x in v.items()if s.cancel(x)!=0}
def add(a,b):return clean({k:a.get(k,0)+b.get(k,0)for k in a.keys()|b.keys()})
def neg(a):return {k:-v for k,v in a.items()}
def c(a):return {k:sign(k)*v for k,v in a.items()}
def sharp(a):return {k:sign(k)*s.conjugate(v)for k,v in a.items()}
def mul(a,b,m):
 out={}
 for k,x in a.items():
  for l,y in b.items():
   z,n=cmul(k,l,m);out[n]=out.get(n,0)+x*y*z
 return clean(out)
def comm(a,b,m):return add(mul(a,b,m),neg(mul(b,a,m)))
def spin_action(v,i,j,m):
 out={};gen=(1<<i)|(1<<j)
 for (f,k),x in v.items():
  a,l=cmul(gen,k,m);b,_=cmul(k,gen,m)
  out[f,l]=out.get((f,l),0)+x*s.Rational(a-b,2)
  if f==1<<i:out[1<<j,k]=out.get((1<<j,k),0)-x*m[j]
  if f==1<<j:out[1<<i,k]=out.get((1<<i,k),0)+x*m[i]
 return clean(out)
def matzero(a):return all(s.cancel(x)==0 for x in a)
def run():
 checks=[]
 def ck(n,b):
  assert b,n
  checks.append(n)
 cert=json.loads((ROOT/'lab/process/d2-background-conjugation-certificates.json').read_text());m=tuple(s.Rational(x)for x in cert['controls'][0]['metric'])
 ck('native K95 inertia',sum(bool(x>0) for x in m)==9 and sum(bool(x<0) for x in m)==5)
 # All spin bivector generators; one representative of each Clifford grade.
 inputs=0
 for a,b in combinations(range(14),2):
  B={(1<<a)|(1<<b):s.Rational(1,4)}
  ck(f'bivector conjugation {a},{b}',c(B)==neg(B))
  for grade in range(15):
   v={(1<<grade)-1:s.Integer(1)};inputs+=1
   ck(f'native commutator {a},{b}:{grade}',c(comm(B,v,m))==comm(B,c(v),m))
   # Include the covector-index part of the induced connection independently.
   tensor={(1<<(grade%14),(1<<grade)-1):1}
   cc=lambda z:{(f,k):sign(k)*x for(f,k),x in z.items()}
   ck(f'induced form index {a},{b}:{grade}',cc(spin_action(tensor,a,b,m))==spin_action(cc(tensor),a,b,m))
 v={8:s.Integer(1)}
 for grade in range(15):
  A={(1<<grade)-1:s.I};inputs+=1
  defect=add(comm(A,c(v),m),neg(c(comm(A,v,m))))
  ck(f'defect formula grade{grade}',defect==comm(add(A,c(A)),c(v),m))
 A={7:s.I};out=comm(A,v,m)
 ck('primary-minus countercontrol',sharp(A)==neg(A) and sharp(v)==neg(v))
 ck('adjoint condition alone insufficient',bool(out) and c(v)==neg(v) and c(out)==out)
 central={0:s.I}
 ck('central exception retained',c(central)==central and not comm(central,v,m))
 # A genuine varying Lorentz metric, Levi-Civita and its moving orthonormal frame.
 t,x=s.symbols('t x',real=True);coords=[t,x];a=1+t*t;b=1+2*t*t
 g=s.diag(-a*a,b*b);gi=g.inv();e=s.diag(a,b);E=e.inv();eta=s.diag(-1,1)
 frame_rows=[]
 for i in range(2):
  L=s.Matrix(2,2,lambda j,k:sum(gi[j,l]*(s.diff(g[l,k],coords[i])+s.diff(g[l,i],coords[k])-s.diff(g[i,k],coords[l]))/2 for l in range(2)))
  omega=(e*L*E+e*E.diff(coords[i])).applyfunc(s.cancel)
  wrong=(e*L*E).applyfunc(s.cancel)
  ck('LC metric compatibility '+str(i),matzero(g.diff(coords[i])-L.T*g-g*L))
  ck('frame Lorentz compatibility '+str(i),matzero(omega.T*eta+eta*omega))
  # Spin lift is a bivector because eta*omega is alternating.
  ck('spin lift bivector typing '+str(i),matzero(eta*omega+(eta*omega).T))
  frame_rows.append(dict(direction=i,omega=[[str(z)for z in row]for row in omega.tolist()]))
  if i==0:ck('omitted frame derivative rejected',not matzero(wrong.T*eta+eta*wrong))
 # Moving normal-projector identities: proof controls, not a sampled native normal.
 c0=s.diag(-1,-1,1,1);S=s.eye(4);S[1,0]=t;S[3,2]=2*t
 pi0=s.diag(1,0,1,0);pi=S*pi0*S.inv();P=s.diag(s.Matrix([[0,1],[1,0]]),s.Matrix([[0,1],[1,0]]));Gamma=s.diag(s.Matrix([[0,-1],[1,0]]),s.Matrix([[0,-2],[2,0]]))
 dp=pi.diff(t)+Gamma*pi-pi*Gamma;G=pi*P*dp*pi
 ck('moving projector nonconstant',pi.diff(t)!=s.zeros(4))
 ck('projector compatible',matzero(pi*pi-pi) and matzero(c0*pi-pi*c0))
 ck('projector covariant derivative compatible',matzero(c0*dp-dp*c0))
 ck('moving kernel transport compatible nonzero',matzero(c0*G-G*c0) and not matzero(G))
 # An arbitrary changing module trivialization must transport c as well.
 U=s.eye(4);U[0,2]=t;ct=U*c0*U.inv();connection=-U.diff(t)*U.inv()
 ck('moving c with induced connection',matzero(ct.diff(t)+connection*ct-ct*connection))
 ck('freezing c misses connection term',not matzero(connection*ct-ct*connection))
 ck('bounded native input count',inputs==1380 and inputs<=1600)
 deps=['lab/process/d2-conjugation-transport-preregistration-2026-12-19.json','lab/process/d2-background-conjugation-certificates.json','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','explorations/conditional-build/d2-symbol-closure-2026-12-19.md']
 return dict(outcome='ESTABLISHED',claim='Actual D2 reference nabla commutes with linear Clifford conjugation; moving projector transport preserves its sectors.',ceiling='Reference derivative exactly; combine with V1 only at owned leading background order. Higher background, metric row, matter and physical domain not certified.',native_inputs=inputs,check_count=len(checks),checks=checks,metric=list(map(str,m)),frame_controls=frame_rows,adjoint_countercontrol=dict(A='i gamma_0 gamma_1 gamma_2',v='gamma_3',output={str(k):str(z)for k,z in out.items()},c_A='A',sharp_A='-A',c_output='output'),central_criterion='For nabla=d+[A,.] in a Clifford-adapted frame, [nabla,c](v)=[A+c(A),c(v)]; all-coefficient compatibility iff A+c(A) is central.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/d2-conjugation-transport-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'checks;',out['native_inputs'],'native inputs')
