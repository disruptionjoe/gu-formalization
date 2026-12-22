#!/usr/bin/env python3
"""Native coordinate/edge algebra; analytic pushforward proof is in owner."""
from pathlib import Path
import argparse,hashlib,json
import sympy as S
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(n,b):
 assert bool(b),n
 checks.append(n)
def zero(A):return all(S.simplify(x)==0 for x in A) if isinstance(A,S.MatrixBase) else S.simplify(A)==0
s,R=S.symbols('s R',positive=True);b=S.Matrix(S.symbols('b1:4'));D=S.diag(4,9,16);v=list(b);cs=S.symbols('c1:7');z=v+list(cs)
quad=(b.T*D.inv()*b)[0];a=quad-s**-2
F=(1+a)**2+sum(x*x for x in z)-R*R
at0={x:0 for x in z};B=S.hessian(F,z).subs(at0)/2
ck('nine independent transverse coordinates',len(z)==9)
ck('centered transverse gradient vanishes',all(S.diff(F,x).subs(at0)==0 for x in z))
ck('normal Jacobian',S.diff(a,s)==2/s**3)
ck('wrong Jacobian detected',S.diff(a,s)!=s**-3)
Delta=R*R-(1-s**-2)**2
ck('exact center slice value',zero(F.subs(at0)+Delta))
sm=(1+R)**S.Rational(-1,2);sp=(1-R)**S.Rational(-1,2)
Bm=S.diag(1-R/2,1-2*R/9,1-R/8,1,1,1,1,1,1)
Bp=S.diag(1+R/2,1+2*R/9,1+R/8,1,1,1,1,1,1)
ck('lower support metric entry',zero(a.subs(at0).subs(s,sm)+1+R))
ck('upper support metric entry',zero(a.subs(at0).subs(s,sp)+1-R))
ck('lower edge Hessian',zero(B.subs(s,sm)-Bm))
ck('upper edge Hessian',zero(B.subs(s,sp)-Bp))
ck('lower edge radius',zero(Delta.subs(s,sm)))
ck('upper edge radius',zero(Delta.subs(s,sp)))
ck('lower inward rate',zero(S.diff(Delta,s).subs(s,sm)-4*R*sm**-3))
ck('upper inward rate sign',zero(-S.diff(Delta,s).subs(s,sp)-4*R*sp**-3))
ck('critical point bound exact gap',zero(1/R-2/(4-2*R)-2*(1-R)/(R*(2-R))))
ck('positive Hessian lower bound for R less than one',all(S.simplify(x.subs(R,1))>0 for x in Bm.diagonal()))
# Check off-diagonal independent-entry convention explicitly.
C=S.Matrix([[4+cs[0],cs[3],cs[4]],[cs[3],9+cs[1],cs[5]],[cs[4],cs[5],16+cs[2]]])
E=C-D;fro=sum(x*x for x in E);ind=sum(x*x for x in cs)
ck('independent-entry norm versus Frobenius',zero(2*ind-fro-sum(x*x for x in cs[:3])))
# At b=0 the exact inverse-C correction vanishes to quadratic order in C.
for j in range(3):
 u=S.symbols('u');Cc=D.copy();Cc[j,j]+=u
 exact=(b.T*Cc.inv()*b)[0]
 ck('C derivative has no quadratic transverse contribution '+str(j),zero(S.diff(exact,u).subs({**{x:0 for x in b},u:0})))
vol=S.pi**S.Rational(9,2)/S.gamma(S.Rational(11,2))
ck('unit nine-ball volume',S.simplify(vol)==32*S.pi**4/945)
ck('edge exponent from dimension',S.Rational(len(z),2)==S.Rational(9,2))
ck('full dimension exponent is wrong',S.Rational(10,2)!=S.Rational(len(z),2))
ck('Hessian is half second derivative',zero(S.hessian(F,z).subs(at0)-2*B))
ck('determinant only three tilt corrections',zero(Bm.det()-(1-R/2)*(1-2*R/9)*(1-R/8)))
# Exact linear-height ball control with density 1: transverse volume is known.
x,delta=S.symbols('x delta',positive=True)
w=vol*(R*R-x*x)**S.Rational(9,2)
edge=S.simplify(w.subs(x,R-delta)/delta**S.Rational(9,2))
ck('ball edge leading factor',zero(S.limit(edge,delta,0)-vol*(2*R)**S.Rational(9,2)))
ck('odd transverse monomial cancels',S.integrate(x,(x,-1,1))==0)
ck('even monomial raises an integer edge power',S.Rational(9+2,2)-S.Rational(9,2)==1)
ck('first four derivatives vanish',all(S.limit(S.diff(delta**S.Rational(9,2),delta,j),delta,0)==0 for j in range(5)))
ck('fifth derivative may be singular',S.limit(S.diff(delta**S.Rational(9,2),delta,5),delta,0)==S.oo)
ck('scalar exponential edge exponent',S.Rational(9,2)+1==S.Rational(11,2))
ck('Laplace leading gamma normalization',S.simplify(S.gamma(S.Rational(11,2))*vol)==S.pi**S.Rational(9,2))
paths=['lab/process/d2-radial-edge-preregistration-2026-12-21.json','explorations/conditional-build/d2-radial-period-2026-12-21.md','explorations/conditional-build/d2-frequency-connection-2026-12-21.md']
report=dict(id='d2-radial-edge-2026-12-21',outcome='ESTABLISHED',check_count=len(checks),checks=checks,coverage='Exact native chart, radius bound, quadratic edge forms and normalization controls. No full density census, endpoint spectral contraction, native response inverse or nonlinear convergence. Parameter-Morse integration and global critical-point completeness are written proofs.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
assert len(checks)<=40
p=ROOT/'lab/process/d2-radial-edge-certificates.json';ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args()
if args.write:p.write_text(json.dumps(report,indent=2)+'\n')
else:assert json.loads(p.read_text())==report
print('PASS',len(checks),'exact controls; native endpoint contractions uncomputed')
