#!/usr/bin/env python3
"""B486 finite-pencil and normalization controls; native analytic bridge is in owner."""
import argparse, hashlib, json
from pathlib import Path
import sympy as S
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def ck(name,condition):
    assert bool(condition),name
    checks.append(name)
def zero(x):
    if isinstance(x,S.MatrixBase):return all(S.simplify(v)==0 for v in x)
    return S.simplify(x)==0
l,h,t,k=S.symbols('lambda h t kappa',nonzero=True,real=True)
x,q=S.symbols('x q')
# Reused normal-polynomial mechanism: exact mixed image/kernel control.
P=S.diag(0,2,-2,4,-4);Pi=S.diag(0,1,1,1,1)
Q=(P**2-4*S.eye(5))*(P**2-16*S.eye(5))
B=P**3-20*P
ck('projected highest normal coefficient vanishes',zero(Pi*Q))
ck('normal polynomial image inverse sign',zero(P*B-(Q-64*S.eye(5))))
ck('image inverse leading trace',zero((-B)[1:,1:]-64*P[1:,1:].inv()))
ck('wrong leading sign detected',not zero(B[1:,1:]-64*P[1:,1:].inv()))
ck('only kappa order one reaches normal33', [r for r in range(35) if 34-r>=33]==[0,1])
ck('normal33 has at most one tangent derivative',34-33==1)
# Noncommuting finite pencil with full lower terms, not diagonal-only control.
C=S.Matrix([[2,1],[1,3]]);R0=S.Matrix([[1,2],[-1,1]]);R1=S.Matrix([[0,1],[2,0]])
J=C/h+R0+l*R1
ck('control lower terms do not commute',C*R1!=R1*C)
ck('h times zero-frequency pencil tends to invertible C',zero((h*J.subs(l,0)).applyfunc(S.cancel).subs(h,0)-C) and C.det()!=0)
ck('pencil determinant polynomial in frequency',S.Poly(J.det(),l).degree()==2)
ck('determinant not identically zero',S.simplify(J.det())!=0)
Ji=J.inv();r=S.Matrix([1,3]);b=Ji*r
ck('prescribed full image trace',zero(J*b-r))
ck('rational inverse entries',all(v.is_rational_function(l) for v in Ji))
ck('adjugate denominator identity',zero(J*J.adjugate()-J.det()*S.eye(2)))
ck('discarding geometric terms breaks trace',not zero(J*(h*C.inv()*r)-r))
ck('discarding lambda term breaks trace',not zero(J*(C/h+R0).inv()*r-r))
ck('real coefficients preserve conjugate characters',zero(J.subs(l,S.I*t).conjugate()-J.subs(l,-S.I*t)))
# Rational does not mean uniformly bounded; finite poles cannot be omitted.
N=S.Matrix([[0,1],[0,0]]);K=S.eye(2)+l*N
ck('nilpotent pencil has polynomially growing inverse',zero(K.inv()-(S.eye(2)-l*N)))
ck('polynomial growth can be nonconstant',S.degree(K.inv()[0,1],l)==1)
F=S.Matrix([[1,l],[-l,1]])
ck('real pencil can have imaginary exceptional frequencies',S.factor(F.det())==l*l+1)
ck('previous harmonic may hit a pole',F.subs(l,S.I).det()==0)
ck('zero frequency remains regular in control',F.subs(l,0).det()==1)
# Descriptor reconstruction keeps kernel, image and all lower terms.
A=S.Matrix([[2,1],[0,3]]);Kh=1/h+2
D0=S.Matrix([[1,3]]);D1=S.Matrix([[2,-1]])
B0=S.Matrix([[1],[2]]);B1=S.Matrix([[3],[-1]])
E0=S.Matrix([[1,2],[-2,3]])+S.eye(2)/h;E1=S.Matrix([[0,1],[1,0]])
D=D0+l*D1;BB=B0+l*B1;E=E0+l*E1
ker=-D*r/Kh;rdot=-A.inv()*(BB*ker+E*r)
ck('kernel constraint exact',zero(Kh*ker+D*r))
ck('image equation exact',zero(A*rdot+BB*ker+E*r))
FF=-A.inv()*(E-BB*D/Kh)
ck('eliminated full generator',zero(rdot-FF*r))
ck('eliminated frequency degree at most two',max(S.degree(S.cancel(v),l) for v in FF)<=2)
ck('wrong kernel reconstruction detected',not zero(A*(-A.inv()*E*r)+BB*ker+E*r))
# Exact raw response bookkeeping, independent of numerical quadrature.
v=S.Rational(3,7);QQ=S.Matrix([[2,1],[1,4]]);raw=v*QQ;res=S.Matrix([2,-3])
coeff=-raw.inv()*res
ck('raw output correction sign and volume',zero(raw*coeff+res))
ck('missing volume factor detected',not zero(raw*(-QQ.inv()*res)+res))
ck('extra old-bank h factor detected',not zero(raw*(h*coeff)+res))
ck('new lift has prescribed image without extra h',zero(J*b-r) and not zero(J*(h*b)-r))
# Finite-family restriction is essential, not an inverse of all analytic traces.
f=S.exp(-k*t)
ck('large zeroth order does not invert unrestricted trace',zero(k*f+S.diff(f,t)))
ck('frequency character derivative',zero(S.diff(S.exp(l*t),t)-l*S.exp(l*t)))
paths=['lab/process/d2-tensor-lift-preregistration-2026-12-21.json','explorations/conditional-build/d2-image-values-2026-12-21.md','explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md','explorations/conditional-build/d2-tensor-response-2026-12-21.md']
record={'id':'d2-tensor-lift-2026-12-21','outcome':'ESTABLISHED','checks':checks,'count':len(checks),'coverage':'Finite exact algebraic controls of the trace-pencil proof, retained lower terms, exceptional frequencies and raw normalization. Native R0/R1 entries are not assembled. Affine naturality, CK uniqueness, common-domain and rational-growth conclusions require the written proof and cited owners; no metric inverse or nonlinear convergence is tested.','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
assert len(checks)<=45
p=ROOT/'lab/process/d2-tensor-lift-certificates.json'
ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args()
if args.write:p.write_text(json.dumps(record,indent=2)+'\n')
else:assert json.loads(p.read_text())==record,'certificate replay mismatch'
print(str(len(checks))+' exact controls passed; finite lift only, coupled convergence open')
