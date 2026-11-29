"""Exact controls for reused kernel geometry and native frozen growth theorem.
The determinant robustness, native transfer and packet proof remain reviewed prose.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as F
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sympy as S
from shiab_graded_derivation_probe import theta,prod,add,scale
from shiab_bianchi_companion_probe import hodge
checks=[]
def ok(n,b):
    assert bool(b),n
    checks.append(n)
def eq(n,v):
    xs=list(v) if isinstance(v,S.MatrixBase) else [v]
    ok(n,all(S.simplify(x)==0 for x in xs))
def cross(v):
    a,b,c=v
    return S.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])
# Constant-rank skew pencil control, not native Clifford carrier.
a=S.Matrix([1,2,3]);q=(a.T*a)[0];P=cross(a);Pi=a*a.T/q;G=-P/q;R=S.eye(3)-Pi
eq('projector',Pi*Pi-Pi);eq('kernel',P*Pi);eq('group inverse',P*G-R)
es=[S.eye(3)[:,i] for i in range(3)]
for i in range(3):
    E=cross(es[i]);eq(f'compression {i}',Pi*E*Pi)
    for j in range(3):
        H=cross(es[j]);eq(f'polarization {i}{j}',Pi*E*G*H*Pi+Pi*H*G*E*Pi)
eq('zero Schur principal quadratic',Pi*cross(S.Matrix([2,3,5]))*G*cross(S.Matrix([2,3,5]))*Pi)
x,y,z=S.symbols('x y z',real=True);coords=[x,y,z]
def curl(v):return S.Matrix([S.diff(v[2],y)-S.diff(v[1],z),S.diff(v[0],z)-S.diff(v[2],x),S.diff(v[1],x)-S.diff(v[0],y)])
tau=S.Matrix([y,x,1]);f=1+x*x+y*z;pro=tau*tau.T/(tau.T*tau)[0]
eq('moving closed-time cancellation',pro*curl(f*tau))
tw=S.Matrix([-y,x,1]);pt=tw*tw.T/(tw.T*tw)[0]
eq('twisting nonzero multiplier',pt*curl(tw)-2*tw/(1+x*x+y*y))
ok('twist really nonzero',pt*curl(tw)!=S.zeros(3,1))
# Algebraic constraint elimination on a finite polynomial matrix.
k,w,h=S.symbols('k w h',nonzero=True,real=True)
A=S.Matrix([[1,0],[0,-1]]);B=S.Matrix([[w,1],[2,-w]])
E=S.Matrix([[w],[1]]);D=S.Matrix([[2*w,3]]);M=k
v=S.Matrix(S.symbols('v0:2'));j=S.symbols('j');n=(j-(D*v)[0])/M
eq('constraint reconstruction',(D*v)[0]+M*n-j)
Schur=B-E*D/M
eq('range reconstruction',B*v+E*n-Schur*v-E*j/M)
eq('second transverse order retained',S.expand(Schur[0,0]).coeff(w,2)+2/k)
# Exact own-wedge growing mass-plus-principal solution. Actual lower-matrix
# robustness is a separate determinant theorem, not inferred from this control.
eta=[-1,1,1,1]+[1]*6+[-1]*4;n14=14;th=theta(n14,eta)
J={(1<<1,1<<1):F(1),(1<<2,1<<2):F(-1)}
xi={0:S.Integer(4),10:5*S.I};form={(1<<i,0):v for i,v in xi.items()}
def pw(t):
    cur=prod(form,t,eta)
    out=scale(add(prod(th,cur,eta),prod(cur,th,eta)),-1)
    return scale(hodge(out,eta),(-1)**(n14-1+eta.count(-1)))
V=pw(J);U=add(scale(J,6),scale(V,-1))
ok('native complex-clock source nonzero',bool(U))
ok('native mass-pencil all rows vanish',not add(scale(U,6),pw(U)))
eq('native growing shell',-S.Integer(4)**2-(5*S.I)**2-9)
# Rouché stability control: 3D Krein cross pencil, not native N(Tw).
s,zz,eps=S.symbols('s zz eps',real=True)
metric=S.diag(-1,-1,1);cov=S.Matrix([s,S.I,0]);Q=metric*cross(cov)
eq('Krein pencil skew',metric*Q+Q.T*metric)
eq('nonnull rank2 determinant',Q.det())
eq('unit determinant top',S.expand((S.eye(3)+zz*Q).det()).coeff(zz,2)-(1-s*s))
pert=S.Matrix([[1,2,0],[0,-1,1],[1,0,2]])
det=S.expand((S.eye(3)+eps*pert+zz*Q).det())
top=S.expand(det).coeff(zz,2)
eq('top tends to null cone',top.subs(eps,0)-(1-s*s))
eq('no higher z terms',S.diff(det,zz,3))
# Exact rational real-root witnesses for a small diagonal perturbation.
d1,d2,d3=S.Rational(101,100),S.Rational(99,100),S.Rational(102,100)
det2=S.expand((S.diag(d1,d2,d3)+zz*Q).det())
eq('diagonal perturbed determinant',det2-(d1*d2*d3+zz*zz*(d2-d1*s*s)))
for freq in [4,10,100]:
    rootsq=(d2+d1*d2*d3/S.Integer(freq)**2)/d1
    ok(f'perturbed positive growth {freq}',rootsq>S.Rational(9,16))
# Known-answer stable/unstable normal-sign pair, with the same time constraint.
lam,rho,aa,bb,cc=S.symbols('lam rho aa bb cc',nonzero=True,real=True)
Ct=S.Matrix([[aa,-lam,0],[lam,bb,-S.I*rho],[0,S.I*rho,cc]])
Cs=S.Matrix([[aa,-lam,0],[lam,bb,S.I*rho],[0,S.I*rho,cc]])
eq('timelike-normal determinant',Ct.det()-(aa*bb*cc-aa*rho*rho+cc*lam*lam))
eq('spacelike-normal determinant',Cs.det()-(aa*bb*cc+aa*rho*rho+cc*lam*lam))
eq('normal constraint exact',Ct[2,1]+cc*(-S.I*rho/cc))
eq('growth despite constraint',Ct.det().subs(lam*lam,aa*rho*rho/cc-aa*bb))
ok('timelike high-frequency grows', (aa*rho*rho/cc-aa*bb).subs({aa:2,bb:3,cc:4,rho:10})>0)
ok('spacelike control oscillates',(-aa*rho*rho/cc-aa*bb).subs({aa:2,bb:3,cc:4,rho:10})<0)
# Full metric fibre contains null values for any fixed base clock.
b=S.symbols('b',real=True);Y=S.Matrix([[b,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]])
eq('Lorentz block determinant',Y.det()+1);eq('base clock becomes null',Y.inv()[0,0])
eq('Rouche circle factor lower bound',S.Rational(1,4)*S.Rational(7,4)-S.Rational(7,16))
print(json.dumps({'schema_version':'1.0','checks':len(checks),'passed':checks,'perturbed_top_polynomial':str(top),'native_mass_control':'kappa6, growth4, negative-normal Fourier5; full sparse wedge rows zero','ceiling':'Finite exact controls. General constant-rank transfer, determinant robustness and finite-loss packet theorem are reviewed prose; no full coupled or physical result.'},indent=2))
