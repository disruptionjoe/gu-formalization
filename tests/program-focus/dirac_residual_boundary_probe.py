#!/usr/bin/env python3
"""Exact native lift/jet and finite Ward/constraint controls.
Native functional Ward/boundary-order proof is written, not certified by fixtures.
"""
from pathlib import Path
import json,hashlib
import sympy as s
ROOT=Path(__file__).resolve().parents[2];checks=[]
def check(name,value,scope):
 assert bool(value),name
 checks.append({'name':name,'pass':True,'scope':scope})
def zero(x): return all(s.simplify(z)==0 for z in x)
native=[]
for n in (3,4):
 g=s.diag(-1,*([1]*(n-1))); y=s.diag(-2,*([1]*(n-1))); yi=y.inv()
 pairs=[(i,j) for i in range(n) for j in range(i,n)];basis=[]
 for i,j in pairs:
  h=s.zeros(n);h[i,j]=h[j,i]=1;basis.append(h)
 def K(a,b):return s.trace(yi*a*yi*b)-s.trace(yi*a)*s.trace(yi*b)/2
 def metricjet(h):
  C=[]
  for mu in range(n):
   gam=s.Matrix(n,n,lambda a,b:sum(g[a,c]*((1 if mu==0 else 0)*h[c,b]+(1 if b==0 else 0)*h[c,mu]-(1 if c==0 else 0)*h[mu,b])/2 for c in range(n)))
   C.append(gam.T*y+y*gam)
  hh=s.zeros(n+len(basis))
  for mu in range(n):
   for A,e in enumerate(basis):hh[mu,n+A]=hh[n+A,mu]=-K(C[mu],e)
  # Covariant antisymmetric spin-connection coefficients at top temporal order.
  beta={}
  for i in range(hh.rows):
   for a in range(hh.rows):
    for b in range(a+1,hh.rows):
     z=((1 if b==0 else 0)*hh[i,a]-(1 if a==0 else 0)*hh[i,b])/4
     if z:beta[(i,a,b)]=z
  return C,hh,beta
 for mu in range(n):
  xi=s.zeros(n);xi[mu,0]=1 # Jacobian partial_0 xi^mu
  L1=xi.T*g+g*xi
  C,hh,beta=metricjet(L1)
  check(f'n{n} temporal lift{mu} C0',C[0]==xi.T*y+y*xi,'native Christoffel/congruence')
  check(f'n{n} temporal lift{mu} spatial C zero',all(z==s.zeros(n) for z in C[1:]),'native Christoffel/congruence')
  check(f'n{n} temporal lift{mu} beta longitudinal',bool(beta) and all(i==0 for i,a,b in beta),'native temporal spin connection')
  Z=-(xi.T*y+y*xi)
  component=Z[0,0] if mu==0 else Z[0,mu]
  check(f'n{n} temporal lift{mu} boundary displacement',component!=0,'fixed fibre boundary face witness')
 h=s.zeros(n);h[1,1]=1;_,_,beta=metricjet(h)
 check(f'n{n} spatial control nonlongitudinal',any(i!=0 for i,a,b in beta),'native off-conformal control')
 native.append({'base_dimension':n,'ambient_dimension':n+len(basis),'temporal_metric_columns':n,'beta_temporal_columns':'longitudinal nonzero','spatial_control':'nonlongitudinal'})
# Full lower-block algebra with two regular rows, one temporal column, two K slots.
P=s.diag(s.Matrix([[0,-2],[2,0]]),s.Matrix([[0,-2],[2,0]]));M=s.Matrix([[1,0,0],[0,0,0],[0,1,0],[0,0,0]]);R=P.inv()*M
L1=s.Matrix([0,0,1]);L0=s.Matrix([2,3,0]);V2=s.Matrix([3,5,7,11])
B=s.Matrix([[1,2,0],[3,4,0],[5,6,0],[7,8,0]]);B[:,2]=-P*V2-M*L0
A=s.Matrix([[2,1,3],[1,4,7],[3,7,0]])
Bk=s.Matrix([[2,3,0],[5,7,0]]);Ckr=s.Matrix([[1,2,3,4],[5,6,7,8]]);Ckk=s.Matrix([[13,2],[2,17]]);Crr=s.Matrix([[23,1,2,3],[1,29,4,5],[2,4,31,6],[3,5,6,37]])
D2=Bk-Ckr*R
D=A+R.T*Crr*R-R.T*B-B.T*R-D2.T*Ckk.inv()*D2
check('connection Ward highest',zero(M*L1),'finite Ward control')
check('connection Ward next',zero(P*V2+M*L0+B*L1),'finite Ward control')
check('metric Ward highest',zero(A*L1-M.T*V2),'finite Ward control')
check('kernel forcing zero',zero(D2*L1),'finite Ward control')
check('all-lower D temporal zero',zero(D*L1),'finite Ward control')
check('regular spatial block',D[:2,:2].det()!=0,'finite Ward control')
Xi=D[2:,2:]-D[2:,:2]*D[:2,:2].inv()*D[:2,2:]
check('residual Xi exactly zero',Xi==s.zeros(1),'finite Ward control')
mut=A.copy();mut[2,2]=1
Dm=D+mut-A
check('metric Ward mutation rejects cancellation',not zero(Dm*L1),'planted missing-metric-identity control')
# Exact preservation controls: Xi=0 does not determine the lower chain.
q0=s.Matrix(s.symbols('q00 q01'));q1=s.Matrix(s.symbols('q10 q11'));th=s.Matrix(s.symbols('th0 th1'))
p0=s.Matrix(s.symbols('p00 p01'));p1=s.Matrix(s.symbols('p10 p11'));pi=s.Matrix(s.symbols('pi0 pi1'))
qs=list(q0)+list(q1)+list(th);ps=list(p0)+list(p1)+list(pi)
def pb(f,h):return s.expand(sum(s.diff(f,q)*s.diff(h,p)-s.diff(f,p)*s.diff(h,q) for q,p in zip(qs,ps)))
outcomes=[]
for name,Aq in [('zero',s.zeros(2)),('antisymmetric',s.Matrix([[0,1],[-1,0]]))]:
 ell=Aq*q1;psi=p1-ell;H0=(p0.T*q1)[0];H=H0+(th.T*psi)[0]
 Omega=s.Matrix(2,2,lambda a,b:pb(psi[a],psi[b]));chi=s.Matrix([pb(x,H0) for x in psi]);ter=s.Matrix([pb(x,H) for x in psi])
 check(name+' preservation identity',zero(ter-chi-Omega*th),'constraint-chain control')
 check(name+' Omega formula',Omega==Aq.T-Aq,'constraint-chain control')
 constraints=list(pi)+list(psi)+list(ter)
 C=s.Matrix(len(constraints),len(constraints),lambda i,j:pb(constraints[i],constraints[j]))
 expected=0 if name=='zero' else 6
 check(name+' constraint bracket rank',C.rank()==expected,'same Xi different chain control')
 outcomes.append({'control':name,'Xi_rank':0,'Omega_rank':Omega.rank(),'combined_constraint_rank':C.rank()})
check('null compatibility can be identity',all(pb(x,s.Integer(0))==0 for x in p1),'no automatic new constraint control')
# Explicit degree bookkeeping; verifies arithmetic, NOT completeness of boundary list.
boundary=[('transport metric variation',3,1),('beta gauge times deltaTheta',3,1),('beta metric times gauge displacement',2,2),('metric beta variation',2,2),('displacement cross',0,2)]
for name,a,b in boundary:check(name+' degree bound',a+b<=4,'written-proof degree arithmetic only')
paths=['explorations/conditional-build/dirac-integrated-chain-2026-12-03.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md']
out={'status':'PASS','check_count':len(checks),'checks':checks,'native_lift_results':native,'constraint_controls':outcomes,'ceiling':'Finite native lift/jet controls and algebra only; naturality and complete boundary degree audit are reviewed written proofs. Native Omega/chi and physical domain not evaluated.','dependency_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(ROOT/'lab/process/dirac-residual-boundary-certificates.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'exact checks')
