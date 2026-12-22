#!/usr/bin/env python3
"""B485 exact algebraic controls; analytic and minimality arguments are in owner."""
import argparse, hashlib, json
from pathlib import Path
import sympy as S
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def ck(name,condition):
    assert bool(condition), name
    checks.append(name)
def zero(x):
    if isinstance(x,S.MatrixBase): return all(S.simplify(v)==0 for v in x)
    return S.simplify(x)==0
s,z,a,b,c,l=S.symbols('s z a b c l', nonzero=True)
# Mixed metric, including off-diagonal spatial entries, not just diagonal chart.
C=S.Matrix([[4,1,0],[1,5,1],[0,1,7]])
v=S.Matrix(S.symbols('b1:4'))
alpha=(v.T*C.inv()*v)[0]-s**-2
y=S.BlockMatrix([[S.Matrix([[alpha]]),v.T],[v,C]]).as_explicit()
ck('Schur radial coordinate on mixed metric',zero(y.inv()[0,0]+s**2))
ck('radial Jacobian is positive 2/s^3',zero(S.diff(alpha,s)-2/s**3))
ck('determinant Schur factor',zero(y.det()+C.det()/s**2))
ck('inverse radial derivative normalization',zero((s**3/2)*(2/s**3)-1))
ck('missing factor two detected',not zero(S.diff(alpha,s)-s**-3))
# The ordinary ball remains its transformed inequality, not a radial product.
beta,d=S.symbols('beta d',real=True)
ball=(alpha+1)**2+sum(vv**2 for vv in v)+d
ck('ball has radial-transverse coupling',not zero(S.diff(ball,s,v[0])))
ck('no section substitution',not zero(alpha.subs({v[0]:1,v[1]:0,v[2]:0})+s**-2))
# One-dimensional change-of-variables control for original coordinate density.
lo,hi=S.Rational(1,2),S.Rational(3,2)
ck('Jacobian integral preserves interval length',zero(S.integrate(2/s**3,(s,lo,hi))-((-hi**-2)-(-lo**-2))))
ck('density first moment preserves substitution',zero(S.integrate((-s**-2)*2/s**3,(s,lo,hi))-((hi**-4-lo**-4)/2)))
# Noncommuting rational connection. Derivative in lambda at fixed radial s.
K0=S.Matrix([[1,2],[3,-1]]);K1=S.Matrix([[0,1],[-2,1]]);K2=S.Matrix([[0,2],[0,0]])
R=lambda x: K0+K1/x+K2/x**2
ck('scaled left connection retains both lower poles',zero(s*R(l*s)-(s*K0+K1/l+K2/(l*l*s))))
ck('radial chain rule',zero(l*(s*R(l*s))-s*(l*R(l*s))))
ck('noncommuting control is genuine',K0*K1!=K1*K0)
# Test fundamental matrix for a rational bounded connection and moving endpoints.
P=lambda x:S.Matrix([[S.exp(x),S.exp(-x)/x],[0,S.exp(-x)]])
Rtest=S.simplify(S.diff(P(z),z)*P(z).inv())
ck('control rational connection',all(q.is_rational_function(z) for q in Rtest))
ck('control connection bounded at infinity',all(S.limit(q,z,S.oo).is_finite for q in Rtest))
U=P(l*s)*P(l).inv()
expected=s*Rtest.subs(z,l*s)*U-U*Rtest.subs(z,l)
ck('both moving endpoints derivative',zero(S.diff(U,l)-expected))
ck('dropping right endpoint detected',not zero(S.diff(U,l)-s*Rtest.subs(z,l*s)*U))
# Distributional Euler integration by parts; endpoint terms explicit on interval.
a,b=S.Rational(1),S.Rational(2)
for k in (0,1,2):
    phi=s**k;Y=s**3+l*s**2
    lhs=S.integrate(phi*s*S.diff(Y,s),(s,a,b))
    rhs=(s*phi*Y).subs(s,b)-(s*phi*Y).subs(s,a)-S.integrate(S.diff(s*phi,s)*Y,(s,a,b))
    ck('Euler weight transfer k='+str(k),zero(lhs-rhs))
ck('endpoint omission detected',not zero((s*S.exp(l*s)).subs(s,b)-(s*S.exp(l*s)).subs(s,a)))
# Gaussian-weight countercontrol, without numerical quadrature.
H=S.exp(l*s-s**2)
ck('Gaussian integrand bounded frequency coefficient',zero(S.diff(H,l)-s*H))
ck('Gaussian exact inhomogeneous relation integrand',zero((2*s-l)*H+S.diff(H,s)))
F=S.sqrt(S.pi)*S.exp(l**2/4)*(S.erf(1-l/2)+S.erf(l/2))/2
ck('Gaussian exact endpoint equation',zero(2*S.diff(F,l)-l*F-(1-S.exp(l-1))))
L=lambda f:2*S.diff(f,l,3)-(l+2)*S.diff(f,l,2)+(l-2)*S.diff(f,l)+f
ck('Gaussian order-three annihilator',zero(L(F)))
ck('hidden superexponential solution',zero(L(S.exp(l*l/4))))
J=S.Matrix([[1,0,0],[l/2,S.Rational(1,2),-S.Rational(1,2)],[S.Rational(1,2)+l*l/4,l/4,-l/4-S.Rational(1,2)]])
ck('cyclic derivative basis determinant',zero(J.det()+S.Rational(1,4)))
# Minimality uses rational pole/degree argument in prose; these are finite controls only.
for n in (0,1,3,7):
    p=l**n
    ck('polynomial degree obstruction n='+str(n),S.degree(2*S.diff(p,l)-l*p,l)==n+1)
for m in (1,2,4):
    q=(l-2)**(-m)
    ck('finite pole cannot cancel m='+str(m),S.limit((l-2)**(m+1)*(2*S.diff(q,l)-l*q),l,2)==-m*2)
ck('Gaussian logarithmic derivative grows in radial variable',S.diff(-s*s,s)==-2*s)
# Algebraic-weight positive control: retained endpoints yield bounded coefficients.
G=(S.exp(l)-1)/l
ck('constant weight compact period',zero(l*S.diff(G,l)+(1-l)*G-1))
ck('algebraic-weight control normalized coefficient bounded',S.limit((1-l)/l,l,S.oo)==-1)
ck('Gaussian normalized coefficient grows',S.limit(l/2,l,S.oo)==S.oo)
paths=['lab/process/d2-radial-period-preregistration-2026-12-21.json','explorations/conditional-build/d2-frequency-connection-2026-12-21.md','explorations/conditional-build/d2-tensor-response-2026-12-21.md']
record={'id':'d2-radial-period-2026-12-21','outcome':'UNDETERMINED','checks':checks,'count':len(checks),'coverage':'Exact coordinate, endpoint, matrix and countercontrol algebra. Native radial disintegration and minimality/growth arguments are written proofs, not formalized by these finite checks. No assembled native period annihilator or lower singular-value estimate.','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
assert len(checks)<=40
p=ROOT/'lab/process/d2-radial-period-certificates.json'
arg=argparse.ArgumentParser();arg.add_argument('--write',action='store_true');args=arg.parse_args()
if args.write:p.write_text(json.dumps(record,indent=2)+'\n')
else:assert json.loads(p.read_text())==record,'certificate replay mismatch'
print(str(len(checks))+' exact controls passed; native inverse UNDETERMINED')
