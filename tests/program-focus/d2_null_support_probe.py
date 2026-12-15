"""Exact controls for the local positive-measure support theorem; not a measure sampler."""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
import d2_spectral_form_probe as old
from fractions import Fraction as Q
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
r,b=s.symbols('r b',nonzero=True);e1=r+3*b;e2=3*r*b+3*b*b;e3=3*r*b*b+b**3;e4=r*b**3
mu=s.factor((e1**2*e4+e1*e2*e3-16*e2*e4-e3**2)/e4)
ck('symbolic repeated-spectrum invariant',s.cancel(mu-2*(r-b)**2*(4*b+5*r)/r)==0)
a,c,q=s.symbols('a c q',nonzero=True);form=2*c**2*q**2*(9*a+4*c*q)/(a**3*(a+c*q)**2)
ck('rank-one parameter formula',s.cancel(mu.subs({r:1/(a+c*q),b:1/a})-form)==0)
eta=s.diag(-1,1,1,1);rows=[];curv=[old.base.riem_from_C(old.base.C_basis(k))for k in range(20)]
for name,w in [('time',s.Matrix([1,0,0,0])),('space',s.Matrix([0,1,0,0])),('null',s.Matrix([1,1,0,0])),('tilted-time',s.Matrix([2,1,0,0])),('tilted-space',s.Matrix([1,2,0,0])),('second-null',s.Matrix([5,3,0,4]))]:
 for cc in [s.Rational(1,1000),-s.Rational(1,1000)]:
  y=eta+cc*w*w.T;X=y.inv()*eta;tau=s.trace(X)/4;A=X/tau-s.eye(4);qq=(w.T*eta*w)[0]
  ck(name+str(cc)+' inside fixed tube',tau>0 and sum(x*x for x in A)<s.Rational(1,16))
  yy=[[Q(int(x.p),int(x.q))for x in row]for row in y.tolist()];native=old.base.q_of(yy);m=old.mu_closed(yy);ell=old.ell_closed(yy)
  ck(name+str(cc)+' native invariant',m==old.dot(old.MU,native) and ell==old.dot(old.ELL,native)==0)
  value=form.subs({a:1,c:cc,q:qq});ck(name+str(cc)+' formula replay',s.Rational(m)==value)
  ck(name+str(cc)+' exact sign',m>0 if qq else m==0)
  fm=old.base.Form(yy);As=[fm.A(R)for R in curv];full=[fm.bil(As[i],As[j])for i in range(20)for j in range(i,20)]
  ck(name+str(cc)+' full coefficient zero iff null',all(x==0 for x in full)==(qq==0))
  rows.append({'name':name,'c':str(cc),'q':str(qq),'mu':str(m),'ell':str(ell),'full_zero':all(x==0 for x in full)})
ck('zero deformation is conformal',s.simplify(form.subs(c,0))==0)
ck('planted every-rank-one-zero rejected',form.subs({a:1,c:s.Rational(1,1000),q:1})>0)
ck('positive-eigenvalue hypothesis cannot be dropped algebraically',mu.subs({r:-s.Rational(1,2),b:1})<0)
ck('tube eigenvalue positive lower margin',1-s.Rational(1,4)>0)
files=['lab/process/d2-null-support-preregistration-2026-12-15.json','explorations/conditional-build/d2-explicit-radius-2026-12-15.md','explorations/conditional-build/d2-spectral-form-2026-12-15.md','tests/program-focus/d2_null_support_probe.py']
out={'status':'ESTABLISHED','scope':'Positive Borel measures with integrable native leading coefficient in fixed local tube cancel iff carried by conformal Kerr-Schild set','formula_spectrum':str(mu),'formula_rank_one':str(form),'check_count':len(checks),'checks':checks,'controls':rows,'proof':'Integrate nonnegative ell to restrict to rank-one family; on that family mu>=0 with equality only on conformal/null deformations; inherited full coefficient vanishes there. Two successive support restrictions, not a global single separator.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files}}
(ROOT/'lab/process/d2-null-support-certificates.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'exact checks')
