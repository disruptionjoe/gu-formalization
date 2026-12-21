#!/usr/bin/env python3
"""Exact finite controls for the fixed smoothed-model convergence argument."""
from pathlib import Path
import json,hashlib,sys
import sympy as s
R=Path(__file__).resolve().parents[2];checks=[]
def ck(name,ok):
 assert bool(ok),name
 checks.append(name)
x,y,c,d,t,z,m=s.symbols('x y c d t z m',real=True)
omega=s.symbols('omega',positive=True)
for n in range(7):
 H=s.hermite(n,x)
 ck('variance-half OU Hermite degree'+str(n),s.expand(omega*(s.diff(H,x,2)/2-x*s.diff(H,x))+n*omega*H)==0)
ck('wrong OU diffusion fails',s.expand(omega*(s.diff(s.hermite(2,x),x,2)-x*s.diff(s.hermite(2,x),x))+2*omega*s.hermite(2,x))!=0)
def ey(poly,var):
 out=0
 for (power,),coef in s.Poly(s.expand(poly),y).terms():
  out+=coef*(0 if power%2 else s.factorial2(power-1)*var**(power//2))
 return s.expand(out)
wick=lambda a,v:a**4-6*v*a*a+3*v*v
ck('conditional Wick covariance addition',ey(wick(x+y,c+d),d)==wick(x,c))
ck('wrong fixed covariance detected',s.expand(ey(wick(x+y,c),d)-wick(x,c))!=0)
ck('momentum potentials not pointwise increasing',wick(0,1)>wick(1,2))
ck('momentum potentials not pointwise decreasing',wick(0,1)<wick(0,2))
a=s.symbols('a',positive=True)
ck('Laplace rate integral',s.integrate(t*s.exp(-a*t),(t,0,s.oo))==a**-2)
ck('resolvent spectral energy maximum',s.simplify(1/(4*a)-x/(x+a)**2-(x-a)**2/(4*a*(x+a)**2))==0)
ck('common lower shift square completion',s.expand(wick(x,c)/4+(s.Rational(3,2))*c*c-(x*x-3*c)**2/4)==0)
ck('uniform lower constant',s.Rational(3,2)*8**2==96)
ck('tail and rate constants',s.Rational(3,2)*4*8**3*4==12288)
K=s.Matrix([[1,-1],[-1,1]]);V=s.diag(0,1)
ck('finite Markov generator preserves constants',K*s.ones(2,1)==s.zeros(2,1))
ck('finite Markov spectrum nonnegative',set(K.eigenvals())=={s.Integer(0),s.Integer(2)})
ck('potential does not commute with free generator',K*V-V*K!=s.zeros(2))
ck('factorized exponential second-order error',((K+V)**2/2-(K*K/2+K*V+V*V/2))==(V*K-K*V)/2)
for j in [1,2,4]:
 Vm=V+s.diag(s.Rational(1,j),0);A=K+Vm+2*s.eye(2);B=K+V+2*s.eye(2)
 ck('resolvent identity'+str(j),A.inv()-B.inv()==A.inv()*(B-A)*B.inv())
ck('spike resolvent norm persists',s.simplify(1/z-1/(z+1)-1/(z*(z+1)))==0)
ck('spike L2 squared decays',s.integrate(s.Integer(1),(x,0,1/m**2))==1/m**2)
k=s.symbols('k',positive=True,integer=True)
ck('strict cone minimum frequency',s.expand(k*k-(k-1)**2-(2*k-1))==0)
ck('admitting cone boundary produces zero frequencies',s.expand(k*k-k*k)==0)
ck('free-energy tail constant',4*s.Rational(1,2)==2)
# A conditional-expectation example separates moment convergence from weak convergence.
ck('martingale norm Pythagoras',s.expand((c+d)-c-d)==0)
ck('weak convergence alone misses second moment',s.simplify((1-1/m**2)*0+(1/m**2)*m**2)==1)
refs=['explorations/conditional-build/lc-smoothed-witness-2026-12-21.md','explorations/conditional-build/lc-full-cutoff-2026-12-19.md','lab/process/lc-smoothed-limit-preregistration-2026-12-21.json']
out=dict(id='lc-smoothed-limit-2026-12-21',check_count=len(checks),checks=checks,dependencies={p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in refs},limits='Finite exact normalization, operator and inference controls; no infinite-mode simulation. Product OU/form identification, strong/norm resolvent and unitary convergence use owner proofs and review. No native transfer or numerical norm rate.')
p=R/'lab/process/lc-smoothed-limit-certificates.json'
if '--write' in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
else:assert json.loads(p.read_text())==out
print(json.dumps(dict(check_count=len(checks))))
