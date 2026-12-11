#!/usr/bin/env python3
"""Exact controls for a conditional normal-feedback bound, not a native PDE test."""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lc-feedback-certificates.json'
def build():
 checks=[]
 def ck(n,b):
  assert b,n
  checks.append(n)
 a,z,k,c,lam,eps,delta,t,z0=s.symbols('a z k c lam eps delta t z0',positive=True)
 # Chain rule and integral divided difference, tested on independent polynomial fields.
 controls=[]
 for degree in range(1,5):
  u=s.Symbol('u');h=a*a+a;f=a+u**degree;g=a*u+u**(degree+1);b=a**3
  d=lam*h+b+g.subs(u,h)-s.diff(h,a)*f.subs(u,h)
  theta=s.Symbol('theta');C=s.diff(g,u)-s.diff(h,a)*s.diff(f,u)
  averaged=s.integrate(C.subs(u,h+theta*z),(theta,0,1))
  zdot=(lam*u+b+g-s.diff(h,a)*f).subs(u,h+z)
  ck('exact normal identity degree '+str(degree),s.expand(zdot-d-(lam+averaged)*z)==0)
  ck('normal linearization degree '+str(degree),s.expand(s.diff(zdot,z).subs(z,0)-lam-C.subs(u,h))==0)
  controls.append({'degree':degree,'defect':str(s.expand(d)),'normal_correction':str(C.subs(u,h))})
 # Scalar sharpness, including equality (no strict expansion) and reversal.
 for factor,expected in [(s.Rational(1,2),lam/2),(s.Integer(1),s.Integer(0)),(s.Integer(2),-lam)]:
  zz=z0*s.exp((lam-factor*lam)*t)
  ck('sharp threshold '+str(factor),s.simplify(s.diff(zz,t)-expected*zz)==0)
 # Sloped invariant graph: u=ka; f=c(u-ka), u_dot=lambda(u-ka).
 u=s.Symbol('u');h=k*a;f=c*(u-h);up=lam*(u-h)
 ck('sloped graph invariant',(up-k*f).subs(u,h)==0)
 ck('sloped graph effective normal',s.expand((up-k*f).subs(u,h+z)-(lam-k*c)*z)==0)
 J=s.Matrix([[-c*k,c],[-lam*k,lam]])
 ck('sloped graph determinant',J.det()==0)
 ck('sloped graph transverse eigenvalue',J.trace()==lam-c*k)
 ck('ignoring graph slope gives wrong sign',(lam-c*k).subs({lam:1,k:2,c:2})==-3)
 # Small values do not bound derivatives; |g|<=2lambda delta is elementary sine bound.
 gg=-2*lam*delta*s.sin(z/delta)
 ck('small value feedback derivative',s.diff(gg,z).subs(z,0)==-2*lam)
 ck('small value feedback reverses local rate',lam+s.diff(gg,z).subs(z,0)==-lam)
 ck('feedback vanishes on graph',gg.subs(z,0)==0)
 d=s.Symbol('d',real=True)
 ck('small residual has stationary offset',(lam*z+d).subs(z,-d/lam)==0)
 # Differential inequality comparison solution, not a numerical stability estimate.
 alpha,D,r0=s.symbols('alpha D r0',positive=True)
 r=s.exp(alpha*t)*(r0-D/alpha)+D/alpha
 ck('forced lower comparison ode',s.simplify(s.diff(r,t)-alpha*r+D)==0)
 ck('forced lower comparison initial',s.simplify(r.subs(t,0)-r0)==0)
 H,F,G=s.symbols('H F G',positive=True)
 ck('sufficient epsilon budget algebra',s.expand(eps*G+H*eps*F-eps*(G+H*F))==0)
 prior=json.loads((ROOT/'lab/process/lc-mean-graph-certificates.json').read_text())
 rates=[6/s.sqrt(j) for j in range(1,13)]
 ck('rate list inherited exactly',prior['normal_rates']==['6/sqrt('+str(j)+')'for j in range(1,13)])
 for j,rate in enumerate(rates,1):ck('rate lower bound '+str(j),s.simplify(rate**2-3)>=0)
 ck('minimum achieved at twelfth',rates[-1]==s.sqrt(3))
 deps=['lab/process/lc-mean-graph-certificates.json','lab/process/secular-modulation-certificates.json','explorations/conditional-build/mean-residual-2026-12-09.md','explorations/conditional-build/lc-mean-graph-2026-12-11.md']
 return {'id':'lc-feedback-2026-12-11','basis_commit':'e0a19f3f0b329f364e7672aef5ec23f84e31b8e1','preregistration_commit':'cf99b725a','outcome':'ESTABLISHED','native_coupled_stability':'UNDETERMINED','class':'Conditional C1 coupled finite-normal graph system; chosen auxiliary product Euclidean normal coordinates, no native domain or physical norm adopted.','normal_identity':'z_dot=d(a)+[Lambda+integral_0^1 (partial_u g-Dh partial_u f)(a,h+theta z)dtheta]z','sufficient_bound':'sup ||partial_u g-Dh partial_u f|| <= eta < sqrt(3) implies ||z(t)|| >= exp((sqrt(3)-eta)t)||z(0)|| while the invariant tube contains the solution','controls':controls,'normal_rates':[str(v) for v in rates],'sharp_countercontrols':['Scalar correction crosses zero at c=lambda','Sloped invariant graph can be attracting with partial_u g=0','Arbitrarily small feedback values can reverse the local normal rate','Small graph residual admits a stationary offset'], 'missing_object':'Same-domain coupled amplitude/mean evolution and invariant graph with an effective normal derivative bound and controlled residency/remainder','checks':checks,'exact_assertions':len(checks),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 d=build()
 if '--verify' in sys.argv:assert json.loads(OUT.read_text())==d
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',d['exact_assertions'],d['native_coupled_stability'])
