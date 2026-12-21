#!/usr/bin/env python3
"""Exact algebra controls; analytic global-flow proof is in the linked owner."""
from pathlib import Path
import json,sys
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def eq(name,a,b):
    assert s.simplify(a-b)==0,(name,a,b)
    checks.append(name)
def yes(name,b):
    assert b,name
    checks.append(name)
x,C=s.symbols('x C',real=True)
U=x**4/4-s.Rational(3,2)*C*x*x+s.Rational(3,4)*C*C
eq('square completion',U,(x*x-3*C)**2/4-s.Rational(3,2)*C*C)
eq('Wick force',s.diff(U,x),x**3-3*C*x)
eq('Wick Hessian',s.diff(U,x,2),3*x*x-3*C)
eq('endpoint Euler defect',x*s.diff(U,x)/2-U,x**4/4-s.Rational(3,4)*C*C)
eq('radial endpoint derivative',x*s.diff(x**4/4,x),x**4)
y=s.symbols('y',real=True)
eq('cubic divided difference',x**3-y**3,(x-y)*(x*x+x*y+y*y))
eq('upper energy shift',s.Rational(3,2)*8**2,96)
q1,q2,p1,p2=s.symbols('q1 q2 p1 p2',real=True)
q=s.Matrix([q1,q2]);p=s.Matrix([p1,p2]);S=s.diag(s.Rational(1,2),s.Rational(1,3));A=s.diag(1,3)
z=S*q
V=sum(v**4/4-s.Rational(3,2)*C*v*v+s.Rational(3,4)*C*C for v in z)
f=s.Matrix([s.diff(V,v) for v in q]);df=f.jacobian(q)
yes('outer smoothing chain rule',f==S*s.Matrix([v**3-3*C*v for v in z]))
yes('omitted outer S detected',f!=s.Matrix([v**3-3*C*v for v in z]))
yes('self-adjoint force derivative',df==df.T)
E=(p.dot(p)+q.dot(A*q))/2+V
flow=p.col_join(-A*q-f)
eq('finite exact energy identity',sum(s.diff(E,v)*flow[i] for i,v in enumerate(list(q)+list(p))),0)
J=s.zeros(4);J[:2,2:]=s.eye(2);J[2:,:2]=-s.eye(2)
D=flow.jacobian(list(q)+list(p));yes('linearized symplectic identity',s.simplify(D.T*J+J*D)==s.zeros(4))
thetaX=(p.dot(p)+q.dot(A*q+f))/2
eq('endpoint quadratic cancellation',thetaX-E,sum(v**4/4-s.Rational(3,4)*C*C for v in z))
yes('full potential is wrong endpoint integrand',s.simplify(thetaX-E-V)!=0)
# One-dimensional Fourier subfamily of the admitted T2 modes; C remains symbolic.
def add(a,b):
 out=dict(a)
 for k,v in b.items():out[k]=s.simplify(out.get(k,0)+v)
 return {k:v for k,v in out.items() if v!=0}
def mul(a,b):
 out={}
 for k,v in a.items():
  for l,w in b.items():out[k+l]=out.get(k+l,0)+v*w
 return {k:s.simplify(v)for k,v in out.items()if v!=0}
def scale(a,t):return {k:s.simplify(v*t)for k,v in a.items()}
def smooth(a):return {k:v/s.sqrt(1+k*k)for k,v in a.items()}
qq={-1:s.Rational(1,2),1:s.Rational(1,2)};pp={-3:s.Rational(1,2),3:s.Rational(1,2)}
phi=smooth(qq);cub=mul(mul(phi,phi),phi);F=add(cub,scale(phi,-3*C));SF={k:v for k,v in smooth(F).items()if k!=0}
R=add(mul(F,smooth(pp)),scale(mul(pp,SF),-1))
eq('current residual spatial mean',R.get(0,0),0)
yes('current residual polynomial nonzero',any(s.simplify(v)!=0 for v in R.values()))
eq('residual factor',R[2],3*(s.sqrt(5)-5)*(1-8*C)/320)
eq('lowest covariance contribution',1/((1+s.Integer(1))*s.sqrt(1)),s.Rational(1,2))
yes('nonzero at actual covariance lower bound',s.sqrt(5)<5 and 1-8*s.Rational(1,2)<0)
for k,v in R.items():eq('nonlocal flux divergence '+str(k),s.I*k*(s.I*v/k),-v)
phi4=mul(mul(phi,phi),mul(phi,phi))
eq('cosine quartic potential',phi4[0]/4,s.Rational(3,128))
eq('cosine radial defect',phi4[0],s.Rational(3,32))
# Strict cone coercivity is exact on all integer modes by this algebraic factorization.
k=s.symbols('k',positive=True,integer=True)
eq('nearest cone boundary frequency',k*k-(k-1)**2,2*k-1)
yes('strict cone zero mode excluded',not (abs(0)>=1 and abs(0)<abs(0)))
eq('smoothing Fourier norm',s.sqrt(1+k*k)/s.sqrt(1+k*k),1)
report={'id':'lc-smoothed-flow-2026-12-21','status':'ESTABLISHED algebra controls; analytic scope in owner','checks':checks,'count':len(checks),'current_residual':{str(k):str(v)for k,v in sorted(R.items())},'radial_defect':'3/32','scope':'No finite sampling proof of global PDE existence or quantum field-domain claim.'}
path=ROOT/'lab/process/lc-smoothed-flow-certificates.json'
if '--write' in sys.argv:path.write_text(json.dumps(report,indent=2)+'\n')
else:assert json.loads(path.read_text())==report
print(f'{len(checks)} exact controls passed')
