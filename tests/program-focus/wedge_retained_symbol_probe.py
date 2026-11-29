"""Exact own-wedge source closure and finite frozen compression controls.
No global inverse, native physical pole, or new action is asserted.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as F
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shiab_graded_derivation_probe import theta,prod,add,scale,cmul
from shiab_bianchi_companion_probe import hodge
import sympy as S
checks=[]
def ok(n,x):
 assert bool(x),n
 checks.append(n)
def eq(n,x):
 vals=list(x) if isinstance(x,S.MatrixBase) else [x]
 ok(n,all(S.simplify(v)==0 for v in vals))
def normpair(a,b,eta):
 out=F(0)
 for (fa,ca),va in a.items():
  for (fb,cb),vb in b.items():
   if fa!=fb:continue
   sign,blade=cmul(ca,cb,eta)
   if blade==0:out-=eta[fa.bit_length()-1]*va*vb*sign
 return out
for n,eta,tau in [(4,[-1,1,1,1],0),(6,[1,1,1,1,1,1],0),(14,[-1,1,1,1]+[1]*6+[-1]*4,0),(14,[-1,1,1,1]+[1]*6+[-1]*4,1)]:
 th=theta(n,eta);q=eta[tau];form={(1<<tau,0):F(1)};ct={(0,1<<tau):F(q)}
 def P(t,form=form):
  cur=prod(form,t,eta);rsp=scale(add(prod(th,cur,eta),prod(cur,th,eta)),-1)
  return scale(hodge(rsp,eta),(-1)**(n-1+eta.count(-1)))
 slots=[a for a in range(n)if a!=tau];a,b=slots[:2]
 js=[('STFdiag',{(1<<a,1<<a):F(1),(1<<b,1<<b):F(-1)},2),('STFoff',{(1<<a,1<<b):F(eta[b]),(1<<b,1<<a):F(eta[a])},2),('trace',{(1<<a,1<<a):F(1)for a in slots},-2*(n-2))]
 for label,J,factor in js:
  key=f'n{n}/tau{tau}/{label}';V=prod(J,ct,eta);PJ=P(J);PV=P(V)
  ok(key+' P J',PJ==scale(V,factor));ok(key+' P V',PV==scale(J,factor*q));ok(key+' square',P(PJ)==scale(J,factor*factor*q))
  ok(key+' longitudinal zero',all(f!=1<<tau for f,c in PJ))
  ok(key+' grade1 to2',all(c.bit_count()==2 for f,c in PJ))
  ok(key+' cross grade orthogonal',normpair(J,PJ,eta)==0)
  ok(key+' bilinear skew',normpair(J,PV,eta)+normpair(PJ,V,eta)==0)
  ok(key+' norm transport',normpair(V,V,eta)==-q*normpair(J,J,eta))
 # Full-grade native formula versus Hodge implementation on representative blades.
 for grade in range(n+1):
  a=slots[0];cliff=(1<<grade)-1;t={(1<<a,cliff):F(1)}
  out={}
  for target in range(n):
   if len({target,tau,a})<3:continue
   # Lower Clifford gamma_target gamma_tau gamma_a, contracted eta_tau eta_a.
   sg,bl=cmul(1<<target,1<<tau,eta);sg2,bl=cmul(bl,1<<a,eta);triple={(0,bl):F(sg*sg2)}
   matrix={(0,cliff):F(1)}
   anti=add(prod(triple,matrix,eta),prod(matrix,triple,eta))
   for (_,c),v in anti.items():out[(1<<target,c)]=out.get((1<<target,c),F(0))-eta[tau]*eta[a]*v
  out={k:v for k,v in out.items()if v}
  ok(f'n{n}/tau{tau}/grade{grade} Hodge formula',P(t)==out)
# Null tracefree Bianchi source: nonsemisimple behaviour, not a physical instability.
n=14;eta=[-1,1,1,1]+[1]*6+[-1]*4;th=theta(n,eta);xi=[1,1]+[0]*12;v=[0,0,1]+[0]*11
J={(1<<a,1<<b):F(eta[b]*(xi[a]*v[b]+v[a]*xi[b]))for a in range(n)for b in range(n)if xi[a]*v[b]+v[a]*xi[b]}
form={(1<<a,0):F(z)for a,z in enumerate(xi)if z}
def pn(t):
 cur=prod(form,t,eta);rsp=scale(add(prod(th,cur,eta),prod(cur,th,eta)),-1)
 return scale(hodge(rsp,eta),(-1)**(n-1+eta.count(-1)))
ok('null source nonzero',bool(J));ok('null PJ nonzero',bool(pn(J)));ok('null P2J zero',not pn(pn(J)));ok('null J selfnorm zero',normpair(J,J,eta)==0)
# Universal two-state resolvent and true Fourier convention.
k,r,q,a=S.symbols('k r q a',nonzero=True,real=True)
P=S.Matrix([[0,a*q],[a,0]]);C=k*S.eye(2)+S.I*r*P
inv=(k*S.eye(2)-S.I*r*P)/(k*k+a*a*r*r*q)
eq('exact two-state inverse',C*inv-S.eye(2));eq('TT denominator',C.det().subs(a,2)-k*k-4*r*r*q)
eq('trace denominator',C.det().subs(a,-24)-k*k-576*r*r*q)
eq('large kappa leading',S.limit(inv[0,0]*k,k,S.oo)-1)
eq('fixed kappa nonnull highfreq',S.limit(inv[0,0]*r*r,r,S.oo)-k/(a*a*q))
eq('order limits differ low first',S.limit(S.limit(k*inv[0,0],k,S.oo),r,S.oo)-1)
eq('order limits differ high first',S.limit(S.limit(k*inv[0,0],r,S.oo),k,S.oo))
eq('TT time pole', (k*k+4*r*r*q).subs({q:-1,r:k/2}))
eq('source dimensions n14',2*((13*14)//2)-182)
# Finite kernel compression diagnostic. Not the computed native N(Tw).
P3=S.Matrix([[0,0,0],[0,0,-2],[0,2,0]])
E=S.Matrix([[1,1,2],[1,3,1],[2,1,4]])
C3=k*S.eye(3)+E/k+S.I*r*P3
M3=S.Matrix([0,1,0]);M2=S.Matrix([1,2,0]);B=-S.I*r**3*M3-r**2*M2
Schur=-(B.conjugate().T*C3.inv()*B)[0]
L4=S.factor(S.limit(Schur/r**4,r,S.oo))
eq('finite compressed degree6 absent',S.limit(Schur/r**6,r,S.oo))
eq('finite compressed degree5 absent',S.limit(Schur/r**5,r,S.oo))
eq('native scaling leading fourth',S.limit(L4/k,k,S.oo)-S.Rational(1,4))
ok('finite fourth coefficient nonzero at k10',L4.subs(k,10)!=0)
# Singular kernel compression is not silently pseudoinverted.
Bad=S.Matrix([[0,1,0],[1,k,-2*S.I*r],[0,2*S.I*r,k]])
BadS=-(B.conjugate().T*Bad.inv()*B)[0]
ok('singular kernel control can retain degree6',S.limit(BadS/r**6,r,S.oo)!=0)
# Formal gauge/descent algebra, not a substitute for full Noether analysis.
h=S.symbols('h');j,p,n0=S.symbols('j p n0');Tin=-h*j+h*h*p*j-h**3*(p*p*j-n0*j)
eq('formal inverse residual through h2',S.series((1/h+p+h*n0)*Tin+j,h,0,3).removeO())
E1,E2,R0,R1=S.symbols('E1 E2 R0 R1');expr=(h*E1+h*h*E2)*(R0+h*R1)
eq('gauge leading obstruction',S.expand(expr).coeff(h,1)-E1*R0)
print(json.dumps({'schema_version':'1.0','checks':len(checks),'passed':checks,'finite_compression_fourth':str(L4),'source_blocks':{'STF':'P²=4q','trace':'P²=576q','Fourier_denominators':['kappa²+4rho²q','kappa²+576rho²q']},'ceiling':'Exact own-wedge source blocks and finite diagnostic compression; general semisimplicity/native asymptotics/formal Noether are reviewed prose. No PDE inverse or physical pole.'},indent=2))
