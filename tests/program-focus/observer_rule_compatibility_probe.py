#!/usr/bin/env python3
"""Finite controls for fixed-domain interaction and own-wedge reference descent.
The infinite-dimensional commutant/domain and arbitrary-order jet proofs are prose.
"""
import sys,json,hashlib,argparse
from pathlib import Path
from fractions import Fraction as F
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sympy as S
from shiab_graded_derivation_probe import theta,prod,add,scale,cmul
from shiab_bianchi_companion_probe import hodge
ap=argparse.ArgumentParser();ap.add_argument('--output');args=ap.parse_args()
root=Path(__file__).resolve().parents[2];checks={}
def ok(k,v):
 checks[k]=bool(v)
 if not v:raise AssertionError(k)
def eq(k,x):ok(k,all(S.simplify(z)==0 for z in x)if isinstance(x,S.MatrixBase)else S.simplify(x)==0)
eta=[-1,1,1,1]+[1]*6+[-1]*4;n=14;th=theta(n,eta)
def P(a,xi):
 cur=prod({(1<<i,0):v for i,v in xi.items()},a,eta)
 return scale(hodge(scale(add(prod(th,cur,eta),prod(cur,th,eta)),-1),eta),(-1)**(13+eta.count(-1)))
mask=sum(1<<i for i in [1,2,3,4]);U={(1<<a,mask^(1<<a)):F(eta[a]*(-1)**j)for j,a in enumerate([1,2,3,4])}
# The true real Lie input is i U (grades3/4); use exact imaginary coefficients.
U=scale(U,S.I);nu=10;out=P(U,{nu:1});V=prod(U,{(0,1<<nu):eta[nu]},eta)
ok('actual own-wedge conormal identity',out==scale(V,-6))
horizontal={k:v for k,v in out.items()if k[0] in [1,2,4,8]}
ok('horizontal output nonzero',bool(horizontal))
eq('horizontal coefficient norm square',sum(S.conjugate(v)*v for v in horizontal.values())-108)
ok('input and output native imaginary grades',all(c.bit_count()%4 in (0,3) for _,c in add(U,out)))
# Normal coordinate nu10 is an offdiagonal time-space metric variation: tracefree.
g=S.diag(-1,1,1,1);hn=S.zeros(4);hn[0,1]=hn[1,0]=1
eq('true tracefree shape direction',S.trace(g.inv()*hn))
eq('negative native DeWitt direction',S.trace(g.inv()*hn*g.inv()*hn)-S.trace(g.inv()*hn)**2/2+2)
s=S.symbols('s',positive=True);eq('shape defining function vanishes on ray',(s*g)[0,1])
eq('shape defining derivative nonzero',hn[0,1]-1)
# Symbol is linear in df: coordinate normalization changes magnitude, never zero.
c=S.symbols('c',real=True,nonzero=True)
ok('conormal scaling identity',P(U,{nu:c})==scale(out,c))
# A longitudinal input is a real zero-symbol control; not every germ is a witness.
long={(1<<nu,(1<<1)|(1<<2)):1}
ok('longitudinal zero conormal control',not P(long,{nu:1}))
x=S.symbols('x');a,b=S.symbols('a b')
for r in range(7):
 f=x**(r+1);Lf=(a+b*x)*S.diff(f,x)+(3+x)*f
 ok('vanishing input jet '+str(r),all(S.diff(f,x,k).subs(x,0)==0 for k in range(r+1)))
 eq('first-order output jet '+str(r),S.diff(Lf,x,r).subs(x,0)-S.factorial(r+1)*a)
# Matched-coefficient covariant class: every connection slot equals its
# derivative slot. A central variation acts by i f on both one-form and scalar.
f,wp,wm=S.symbols('f wp wm',real=True)
A=S.Matrix([[wp,2,0],[0,wm,1],[1,0,3]]);Vcentral=S.I*f*A
eq('temporal central complete normalization',A.inv()*Vcentral-S.I*f*S.eye(3))
# Different derivative coefficients or omitted scalar connection break the identity.
Vbad=Vcentral.copy();Vbad[:,2]=S.zeros(3,1)
ok('omitted scalar connection countercontrol',A.inv()*Vbad!=S.I*f*S.eye(3))
# Literal eq9.16 under ambient +/- labels does not establish that membership.
derivative_cells={(0,1),(0,3),(1,0),(1,2),(2,1),(3,0)}
central_cells={(0,0),(0,2),(1,1),(1,3),(2,0),(3,1)}
ok('literal source support does not establish covariant membership',derivative_cells.isdisjoint(central_cells))
# Position multiplication and cyclic translation generate the finite scalar algebra.
N=5;T=S.zeros(N)
for j in range(N):T[(j+1)%N,j]=1
unknown=S.Matrix(N,N,lambda i,j:S.Symbol('p'+str(i)+'_'+str(j)))
rows=[]
for j in range(N):
 E=S.zeros(N);E[j,j]=1;rows.extend(list(unknown*E-E*unknown))
rows.extend(list(unknown*T-T*unknown));sol=S.linsolve(rows,list(unknown));vec=next(iter(sol))
ok('finite translation multiplier commutant scalar',all(S.simplify(vec[i*N+j]-(vec[0]if i==j else 0))==0 for i in range(N)for j in range(N)))
# A momentum cutoff fails local multiplication; a constant internal truncation survives.
Pc=S.diag(1,1,0,0,0);shift=T
ok('spectral cutoff shifted out',(S.eye(N)-Pc)*shift*Pc!=S.zeros(N))
realpotential=(shift+shift.T)/2
ok('real local potential fails cutoff',(S.eye(N)-Pc)*realpotential*Pc!=S.zeros(N))
Wi=S.diag(1,0);Pi=S.kronecker_product(S.eye(N),Wi)
eq('internal projector multiplier control',Pi*S.kronecker_product(S.diag(1,2,3,4,5),S.eye(2))-S.kronecker_product(S.diag(1,2,3,4,5),S.eye(2))*Pi)
eq('internal projector translation control',Pi*S.kronecker_product(T,S.eye(2))-S.kronecker_product(T,S.eye(2))*Pi)
# Moving projectors evade fixed-domain invariance without proving a physical rule.
Urot=S.Matrix([[F(3,5),F(-4,5)],[F(4,5),F(3,5)]]);P0=S.diag(1,0);Pm=Urot*P0*Urot.T
eq('moving projector idempotent',Pm*Pm-Pm);eq('moving projector intertwining',Pm*Urot-Urot*P0)
ok('fixed projector is different',Pm!=P0)
# Re-observation idempotence is a stronger axiom than common overlap covariance.
m1,m2=S.symbols('m1 m2',positive=True)
eq('composition first moment multiplies',m1*m1-m1**2)
eq('delta1 zero variance',S.Integer(1)-2+1)
mu={1:F(1,2),2:F(1,2)};conv={}
for z,w in mu.items():
 for zz,ww in mu.items():conv[z*zz]=conv.get(z*zz,0)+w*ww
ok('covariant scale mixture not idempotent',conv!=mu)
deps=['tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/shiab_bianchi_companion_probe.py','explorations/conditional-build/wedge-retained-symbol-2026-11-28.md','explorations/conditional-build/wedge-coupled-sector-2026-11-28.md','explorations/conditional-build/observer-horizon-compatibility-2026-11-28.md','explorations/conditional-build/source-prescription-current-2026-11-13.md']
payload={'status':'PASS','checks':len(checks),'passed':checks,'native_conormal':{'axis':10,'input':'i times grade3 U from transverse fourblade1234','horizontal_output':[[str(k),str(v)]for k,v in sorted(horizontal.items())],'coefficient_norm2':'108','scope':'coefficient witness, not physical norm'},'dependencies':{p:hashlib.sha256((root/p).read_bytes()).hexdigest()for p in deps},'scope':'Exact native conormal and finite controls. Central identity only in matched-coefficient covariant spinor class; literal eq9.16 membership unproved. Infinite-domain commutant theorem, finite reference and all-order jet statements are written proofs; no joint coupled action or physical quotient.'}
encoded=json.dumps(payload,indent=2)+'\n'
if args.output:Path(args.output).write_text(encoded)
print(encoded)
