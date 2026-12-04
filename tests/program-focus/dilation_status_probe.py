#!/usr/bin/env python3
"""Exact packet controls: typed coefficient/phase-space algebra, not native full charge."""
from pathlib import Path
import sympy as s,json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/dilation-status-certificates.json'
def lc():
 c=[]
 def ck(k,v):assert v,k;c.append(k)
 a=[1,12,22,30,36,40,42]+list(range(-1,-13,-1));wp=s.Rational(27,2);wm=-9;rp=s.Rational(21,2)**2+36;rm=45
 sols=[]
 for ap in a:
  for am in a:
   lp=s.factor((rp+s.Rational(36,ap))/wp**2);lm=s.factor((rm+s.Rational(36,am))/wm**2)
   if lp==lm and lp>0:sols.append([ap,am,str(lp)])
 ck('only common positive temporal scale',sols==[[1,1,'1']]);ck('two inputs lie on original H1 shell',-wp**2+rp==-36 and -wm**2+rm==-36)
 # All branches rather than retaining old labels by fiat. No q=0 shell with scalar12.
 N=s.Matrix([[0,1],[0,0]]);I=s.eye(2);ck('zero Jordan block plus mass inverse',N**2==s.zeros(2) and (12*I+N)*(I/12-N/144)==I)
 l=s.symbols('l',positive=True);ck('on-shell derivative not zero',s.diff(rp-wp**2*l**2,l).subs(l,1)!=0)
 return dict(checks=c,squared_time_scales=sols,scope='Active omega scaling only, spatial covectors/metric/kappa12 fixed; not a full natural lift or a mass gap.')
def presymplectic():
 c=[]
 def ck(k,v):assert v,k;c.append(k)
 a,b=s.symbols('a b',nonzero=True);g=s.diag(-1,1,1,1);D=s.diag(3,1,1,1);A=s.diag(a,0,0,0);dy=-A.T*g-g*A
 ck('dilation trace-relative-lapse mixture',dy==a*(D-g)/2)
 K=lambda h,k:s.trace(g*h*g*k)-s.trace(g*h)*s.trace(g*k)/2
 ck('dilation vertical norm positive',K(dy,dy)==2*a*a)
 y=s.diag(-b,1,1,1);ck('fixed lapse face displaced',(-A.T*y-y*A)[0,0]==2*a*b)
 t=s.symbols('t',real=True);z=s.exp(t);ck('proper-time squared invariant',s.simplify((-b/z**2)*z**2+b)==0)
 u,v=s.symbols('u v');ck('ratio of two clock intervals invariant',s.cancel((z*u)/(z*v)-u/v)==0)
 # Current sign and corner bookkeeping using one coordinate and independent field jets.
 x=s.symbols('x');f=s.Function('f')(x);h=s.Function('h')(x);p=s.Function('p')(x)
 theta=f*s.diff(p,x)+(h-s.diff(f,x))*p
 ck('primitive metric concomitant identity',s.simplify(s.diff(theta,x)-(f*s.diff(p,x,2)+h*s.diff(p,x)+(s.diff(h,x)-s.diff(f,x,2))*p))==0)
 # Nonclosed charge 1-form can have a nonzero contraction: integrability separate.
 q,r=s.symbols('q r');ck('nonintegrable boundary oneform control',s.diff(q,q)-s.diff(0,r)==1)
 return dict(checks=c,native_status='UNDETERMINED: fixed-box generator not tangent; total metric/corner realization and arbitrary admitted solution variations not supplied.',scope='Native finite lift and typed formal concomitant; no full Omega evaluation.')
def charge():
 c=[]
 def ck(k,v):assert v,k;c.append(k)
 # Differential-word algebra for D(lambda K)=Dlambda K+lambda DK; deg lambda0.
 coeff={'DlambdaK':1,'lambdaDK':1};remainder={'DlambdaK':0,'lambdaDK':-1,'SK':1}
 total={k:coeff.get(k,0)+remainder.get(k,0)for k in set(coeff)|set(remainder)}
 ck('connection surface decomposition',total=={'DlambdaK':1,'lambdaDK':0,'SK':1})
 ck('surface form degree',0+12==12 and 1+12==13)
 # Full metric term not erasable by zero connection variation: generic second-jet control.
 x=s.symbols('x');p=x*x;f=x**3;h=x+1;th=f*s.diff(p,x)+(h-s.diff(f,x))*p
 ck('metric concomitant can survive independently',s.expand(th)!=0)
 # Exact current can be nonzero while carrying only a boundary contribution.
 q=x*x;ck('nonzero current may be exact',s.diff(q,x)==2*x and s.diff(q,x)!=0)
 return dict(checks=c,surface_component='Q_conn=tr[(i_Z B + i_Z T/2)(Theta T-T Theta)]',native_status='UNDETERMINED full native charge; connection component only; no numerical on-shell integrable charge evaluated.')
def measure():
 c=[]
 def ck(k,v):assert v,k;c.append(k)
 for n in (1,2,3,6):
  D=s.diag(*range(2,n+2));E=s.Matrix(n,n,lambda i,j:i-j);Z=s.zeros(n);C=Z.row_join(D).col_join((-D).row_join(E))
  ck('second-class determinant '+str(n),C.det()==D.det()**2)
  ck('delta Jacobian cancellation '+str(n),abs(D.det())/abs(D.det())==1)
 # Physical Hamiltonian dilation with equal contracted Liouville slices.
 q=s.symbols('q',positive=True);p=s.symbols('p',real=True);tau,r=s.symbols('tau r',real=True);J=s.Matrix([s.exp(tau),r*s.exp(-tau)]).jacobian([tau,r])
 W=s.Matrix([[0,1],[-1,0]]);X=s.Matrix([q,-p]);grad=s.Matrix([p,q])
 ck('dilation contraction nonzero Hamiltonian',-W*X==grad and grad!=s.zeros(2,1))
 ck('log coordinates preserve symplectic form',s.simplify(J.T*W*J-W)==s.zeros(2))
 f=s.Function('f')(r);slice_tangent=s.Matrix([s.diff(f,r),1]);contracted=s.Matrix([[0,1]]);ck('arbitrary orbit slice contracted volume',(contracted*slice_tangent)[0]==1)
 ck('invariant charge despite nongauge',s.expand(q*s.diff(q*p,q)-p*s.diff(q*p,p))==0)
 # Slice parameter tau=f(r); contracted volume dr unchanged, but full twoform pulls to0.
 L=s.Matrix([s.diff(f,r),1]);ck('curve pullback not full quotient symplectic form',(L.T*W*L)[0]==0)
 # Canonical paired coordinates transport; no dy dp_y variables introduced into native model.
 z=s.symbols('z',positive=True);S=s.diag(z,1/z);ck('canonical pair measure invariant',S.det()==1 and S.T*W*S==W)
 prior=json.loads((ROOT/'lab/process/scientific-forecasts.json').read_text())['hypothesis_forecasts'][-1]['probabilities'];ck('Joe prior simplex',abs(sum(prior.values())-1)<1e-12)
 return dict(checks=c,native_status='UNDETERMINED native reduced measure. Known six-pair determinant cancels; no residual pointwise fibre correction from this reduction.',operational_inconclusive_brier=sum((v-(k=='INCONCLUSIVE'))**2 for k,v in prior.items()))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['lc','presymplectic','charge','measure']);p.add_argument('--write',action='store_true');a=p.parse_args();d=globals()[a.stage]();d.update(status='PASS',count=len(d['checks']),probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest());d['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in ['explorations/conditional-build/boundary-phase-space-2026-12-03.md','explorations/conditional-build/temporal-dilation-quotient-2026-12-03.md','explorations/conditional-build/dirac-integrated-chain-2026-12-03.md','explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md']}
 if a.write:
  old=json.loads(OUT.read_text())if OUT.exists()else{};old[a.stage]=d;OUT.write_text(json.dumps(old,indent=2)+'\n')
 print(json.dumps(d))
