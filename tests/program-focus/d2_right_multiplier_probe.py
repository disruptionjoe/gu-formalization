#!/usr/bin/env python3
"""Native annihilator and ordered differential right-multiplier controls; CK proof in owner."""
from pathlib import Path
import argparse,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(n,v):assert bool(v),n;checks.append(n)
def zero(M):return M.applyfunc(s.simplify)==s.zeros(*M.shape)
def mat(M):return [[str(s.factor(v))for v in row]for row in M.tolist()]
C=sorted({4*j*j for j in range(1,13)}|{4*p*(13-p)for p in range(1,13)})
ck('distinct positive native constants',len(C)==17 and all(c>0 for c in C))
# Owned full normal graph, all subset sizes; sign extension follows F²=eta diag(A²,A²).
graphs=[]
for p in range(14):
 A=s.Matrix(13,13,lambda a,b:0 if a==b else -((-1)**p+(-1)**(int(bool(a<p))+int(bool(b<p)))))
 ck('native graph polynomial p'+str(p),A==A.T)
 H=A.copy();A2=A*A
 for c in C:H=H*(A2-c*s.eye(13))
 ck('native annihilator p'+str(p),H==s.zeros(13))
 graphs.append(dict(p=p,rank=A.rank()))
# Normal one-form slot has P=0. For either normal sign all factors scale by that sign.
for sign in (-1,1):
 for p in range(14):
  A=s.Matrix(13,13,lambda a,b:0 if a==b else -((-1)**p+(-1)**(int(bool(a<p))+int(bool(b<p)))))
  H=A.copy();A2=A*A
  for c in C:H=H*(sign*A2-c*sign*s.eye(13))
  ck('signed normal block annihilator '+str((sign,p)),H==s.zeros(13))
X,Q,k=s.symbols('X Q kappa');poly=s.Poly(s.prod(X*X-c*Q for c in C),X,Q);coeff=[int(poly.coeff_monomial(X**(34-2*j)*Q**j))for j in range(18)]
F=X*poly.as_expr();M=s.Add(*[coeff[j]*Q**j*sum(X**(34-2*j-r)*(-k)**r for r in range(35-2*j))for j in range(18)])
ck('exact formal right quotient',s.Poly(s.expand((X+k)*M-F-k*s.prod(k*k-c*Q for c in C)),X,Q,k).is_zero)
ck('weighted differential order34',max(ex[0]+2*ex[1]for ex,c in s.Poly(M,X,Q,k).terms())==34)
top=s.Add(*[c*X**ex[0]*Q**ex[1]*k**ex[2]for ex,c in s.Poly(M,X,Q,k).terms()if ex[0]+2*ex[1]==34])
ck('top multiplier independent of kappa',s.expand(top-poly.as_expr())==0)
ck('top scalar coefficient nonzero',coeff[-1]==(-1)**17*s.prod(C)and coeff[-1]!=0)
ck('zero normal slot included',F.subs(X,0)==0)
ck('factor sign error rejected',s.expand((X+k)*M-F+k*s.prod(k*k-c*Q for c in C))!=0)
# Matrix-valued differential-operator algebra in one variable, retaining coefficient derivatives.
x,h=s.symbols('x h',nonzero=True);I=s.eye(2)
def clean(A):return {i:B.applyfunc(s.expand)for i,B in A.items()if not zero(B)}
def add(*ops):
 out={}
 for A in ops:
  for i,B in A.items():out[i]=out.get(i,s.zeros(2))+B
 return clean(out)
def scale(A,c):return clean({i:c*B for i,B in A.items()})
def comp(A,B):
 out={}
 for i,U in A.items():
  for j,V in B.items():
   for r in range(i+1):
    n=i-r+j;out[n]=out.get(n,s.zeros(2))+s.binomial(i,r)*U*V.diff(x,r)
 return clean(out)
D={1:s.diag(0,x),0:s.Matrix([[0,1],[-1,0]])};Box={2:x*x*I,1:2*x*I,0:s.Matrix([[x,1],[0,0]])};V={0:h*s.Matrix([[x,1],[2,x*x]])}
Fop=add(comp(comp(D,D),D),scale(comp(D,Box),-1));Mop=add(comp(D,D),scale(D,-k),{0:k*k*I},scale(Box,-1));L=add(D,{0:k*I},V);LM=comp(L,Mop)
ck('variable polynomial cancels only top order',max(Fop)==2)
right=add(Fop,{0:k**3*I},scale(Box,-k),comp(V,Mop))
ck('noncommuting ordered identity exact',not add(LM,scale(right,-1)))
ck('D and Box do not commute',bool(add(comp(D,Box),scale(comp(Box,D),-1))))
ck('actual geometry remainder nonzero',not zero(Fop[2]))
ck('actual normal coefficient formula',zero(LM[2]-(-k*x*x*I+Fop[2]+V[0]*Mop[2])))
ck('small h normalized normal limit',LM[2].subs(k,1/h).applyfunc(lambda a:s.limit(h*a,h,0))==-x*x*I)
ck('dropping geometric remainder changes principal coefficient',not zero(LM[2]-(-k*x*x*I+V[0]*Mop[2])))
ck('reversing Box order changes exact operator',bool(add(Fop,scale(add(comp(comp(D,D),D),scale(comp(Box,D),-1)),-1))))
# Right reconstruction is an exact identity on a test auxiliary section.
a=s.Matrix([x**4,x**3+x]);apply=lambda O,u:sum((B*u.diff(x,i)for i,B in O.items()),s.zeros(2,1))
ck('right reconstructed residual identical',zero(apply(L,apply(Mop,a))-apply(LM,a)))
La=s.diag(1,0);Ma=s.diag(0,1);u=s.Matrix([1,0])
ck('left multiplied residual can vanish falsely',Ma*La*u==s.zeros(2,1)and La*u!=s.zeros(2,1))
# Nonlinear highest-jet Jacobian: arbitrary quadratic pointwise term has zero differential at zero.
e,j1,j2=s.symbols('epsilon j1 j2');jet=s.Matrix([j1,j2]);v=s.Matrix([2,3]);w=e*v+Mop[2]*jet;nonlin=s.Matrix([w[0]*w[1],w[0]**2+w[1]**2]);res=LM[2]*jet+nonlin
ck('nonlinear highest jet Jacobian at zero',res.jacobian(jet).subs({e:0,j1:0,j2:0})==LM[2])
ck('parameter first derivative zero forcing',res.diff(e).subs({e:0,j1:0,j2:0})==s.zeros(2,1))
ck('parameter second derivative matches quadratic source',res.diff(e,2).subs({e:0,j1:0,j2:0})==2*s.Matrix([v[0]*v[1],v[0]**2+v[1]**2]))
deps=['explorations/conditional-build/d2-normal-kernel-2026-12-16.md','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','explorations/conditional-build/d2-quadratic-source-2026-12-21.md','lab/process/d2-right-multiplier-preregistration-2026-12-21.json']
out=dict(id='d2-right-multiplier-2026-12-21',checks=checks,checks_passed=len(checks),constants=C,factor_count=len(C),annihilator_order=35,multiplier_order=34,polynomial_coefficients=coeff,graph_checks=graphs,auxiliary_geometry_remainder=mat(Fop[2]),auxiliary_multiplier_top=mat(Mop[2]),auxiliary_composed_top=mat(LM[2]),scope='Full native polynomial via owned graph theorem; exact auxiliary noncommuting differential controls. Actual analytic solution theorem is reviewed proof, not numerical integration.',owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();path=ROOT/'lab/process/d2-right-multiplier-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps({'checks':len(checks),'constants':C,'multiplier_order':34}))
