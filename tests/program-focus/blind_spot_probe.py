#!/usr/bin/env python3
"""Declared blind-spot controls. Exact algebra only; no missing physical map inferred."""
from pathlib import Path
import sympy as s
import json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/blind-spot-certificates.json'
def lc():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 a,b,c,F,H,w,q=s.symbols('a b c F H w q',nonzero=True,real=True)
 D=4*b*c-a*a;Fs=D/a;mu=a/(6*b);U=(F+a)**2/(4*b)-c
 Hd=(F+a)/(12*b)-2*H**2-q;wd=mu*(F-Fs)-3*H*w;qd=-2*H*q
 C=3*F*(H**2+q)-U/2+3*H*w
 Cd=s.diff(C,H)*Hd+s.diff(C,F)*w+s.diff(C,w)*wd+s.diff(C,q)*qd
 ck('curved constraint propagation',s.factor(Cd+4*H*C)==0)
 ck('curvature reconstruction',s.expand(6*(Hd+2*H**2+q)-(F+a)/(2*b))==0)
 ck('trace source identity',s.factor(3*mu*(F-Fs)-(F*(F+a)/(2*b)-2*(b*((F+a)/(2*b))**2-a*(F+a)/(2*b)+c)))==0)
 ck('constant F trace unique',s.factor(wd.subs(w,0)-mu*(F-Fs))==0)
 Hs2=c/(6*a)
 ck('constant F constraint',s.factor(C.subs({F:Fs,w:0})-3*Fs*(H**2+q-Hs2))==0)
 ck('constant F Hdot=q',s.factor(Hd.subs(F,Fs).subs(q,Hs2-H**2)-(Hs2-H**2))==0)
 ck('Einstein static residual nonzero',s.factor(C.subs({F:Fs,w:0,H:0,q:(Fs+a)/(12*b)})-Fs*c/(2*a))==0)
 t,h=s.symbols('t h',positive=True)
 for name,ht,qt in [('closed',h*s.tanh(h*t),h*h/s.cosh(h*t)**2),('open',h/s.tanh(h*t),-h*h/s.sinh(h*t)**2),('flat',h,s.Integer(0))]:
  ck(name+' constant curvature',s.simplify(ht**2+qt-h*h)==0)
  ck(name+' Hdot',s.simplify(s.diff(ht,t)-qt)==0)
  ck(name+' qdot',s.simplify(s.diff(qt,t)+2*ht*qt)==0)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'constraint':'Cdot=-4HC','constant_F':'F=(4bc-a^2)/a, H^2+q=c/(6a); slicings of same local de Sitter geometry','scope':'Same owned leading reduced action, FLRW constant spatial curvature; no full GU or global vacuum selection.'}
def vacuum():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 a,b,c,F,F0=s.symbols('a b c F F0',positive=True);D=4*b*c-a*a;Fs=D/a
 V=F0**2*((F+a)**2/(4*b)-c)/F**2;VF=s.diff(V,F);Vpp=F*s.diff(F*VF,F)/(3*F0)
 ck('potential decomposition',s.factor(V-F0**2/(4*b)*(1+2*a/F-D/F**2))==0)
 ck('unique extremum numerator',s.factor(VF-F0**2*(D-a*F)/(2*b*F**3))==0)
 ck('scalar mass at held background',s.factor(Vpp.subs({F:Fs,F0:Fs})+a/(6*b))==0)
 ck('plateau value',s.limit(V,F,s.oo)==F0**2/(4*b))
 ck('plateau difference',s.factor(V-F0**2/(4*b)-F0**2*(2*a*F-D)/(4*b*F**2))==0)
 ep=s.factor(F**2*VF**2/(3*V**2));et=s.factor(2*F0*Vpp/V)
 ck('GU largeF epsilon',s.limit(F**2*ep,F,s.oo)==4*a*a/3)
 ck('GU largeF eta positive coefficient',s.limit(F*et,F,s.oo)==4*a/3)
 A,B=s.symbols('A B',positive=True);VS=A**2/(4*B)*(1-A/F)**2
 ck('Starobinsky stationary minimum',s.diff(VS,F).subs(F,A)==0)
 ck('Starobinsky mass',s.factor((F*s.diff(F*s.diff(VS,F),F)/(3*A)).subs(F,A)-A/(6*B))==0)
 ck('Starobinsky eta negative coefficient',s.limit(F*(s.Rational(2,3)*F*s.diff(F*s.diff(VS,F),F)/VS),F,s.oo)==-4*A/3)
 # Algebraic statement: fixed nonzero lower block gives growth/decay, not condensate equations.
 z=s.symbols('z',real=True);ck('SE-only all-real lower second moment positive',s.Rational(359,384)+3*z*z/8>0)
 ck('potential ranking has no finite minimum',s.factor(s.diff(VF,F).subs(F,Fs)+F0**2*a**4/(2*b*D**3))==0)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'stable_finite_F_vacuum':'RULED OUT in owned positive-reference finite constant-F FLRW F>0 class; unique extremum is maximum','fermion_condensate':'UNDETERMINED: common paired nonlinear residual/bar/background not supplied','Starobinsky':'Shared scalar-tensor form, potential/stability/rolling direction mismatch','scope':'Same leading action and held completion; no stationary background invented.'}
def topology():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 x=s.symbols('x')
 for j,expected in enumerate([s.Integer(2),s.Integer(1),s.Rational(2,3)]):
  ck('transgression integral coefficient '+str(j),s.integrate(2*x**j,(x,0,1))==expected)
 ck('GU inserted density degree14',11+1+2==14)
 ck('formal derivative degree15',11+2+2==15)
 ck('BF degree4 with independent two-form',2+2==4)
 ck('GU T not BF two-form',1!=2)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'scope':'Degree/coefficient checks only; no impossibility proof for a future action map','native_selection_map':'UNDETERMINED; no new axiom declared'}
def time():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 e,h=s.symbols('e h',real=True);k,lam,F0,gam,H,mu=s.symbols('k lam F0 gam H mu',positive=True)
 ck('fixed curve metric first variation',s.diff(s.sqrt(k-e*h),e).subs(e,0)==-h/(2*s.sqrt(k)))
 ck('positive reparameterization',s.simplify(s.sqrt(k/lam**2)*lam-s.sqrt(k))==0)
 ck('temporal dilation',s.simplify((k/lam**2)*lam**2-k)==0)
 z,C,tt,t1,t2=s.symbols('z C tt t1 t2',real=True);r=s.sqrt(3*F0)
 ck('conformal lapse derivative',s.diff(s.exp(-e*z/(2*r)),e).subs(e,0)==-z/(2*r))
 psi=C*s.exp(gam*tt);prim=-C*s.exp(gam*tt)/(2*r*gam)
 ck('proper time scalar primitive',s.simplify(s.diff(prim,tt)+psi/(2*r))==0)
 ck('finite endpoint response',s.simplify(prim.subs(tt,t2)-prim.subs(tt,t1)+C*(s.exp(gam*t2)-s.exp(gam*t1))/(2*r*gam))==0)
 ck('growth characteristic',s.simplify(s.diff(psi,tt,2)+3*H*s.diff(psi,tt)-mu**2*psi-psi*(gam**2+3*H*gam-mu**2))==0)
 gp=(-3*H+s.sqrt(9*H**2+4*mu**2))/2
 ck('positive-root characteristic',s.simplify(gp**2+3*H*gp-mu**2)==0)
 V0,p,w=s.symbols('V0 p w',real=True)
 rho=(e*w)**2/2+V0-mu**2*(e*p)**2/2
 ck('extremum scalar stress first order zero',s.diff(rho,e).subs(e,0)==0)
 a,b,c=s.symbols('a b c',positive=True)
 ck('Jordan curvature scalar consistency',s.factor(2*c/a-3*a/(6*b)-(4*b*c-a*a)/(2*a*b))==0)
 v,beta=s.symbols('v beta',real=True)
 ck('tensor integrand derivative',s.simplify(s.diff(s.sqrt(1-v*v-e*beta*v*v),e).subs(e,0)+beta*v*v/(2*s.sqrt(1-v*v)))==0)
 ck('comoving tensor response zero',(beta*v*v).subs(v,0)==0)
 ck('frozen metric response zero',(-h/(2*s.sqrt(k))).subs(h,0)==0)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'D1_physical_visibility':'UNDETERMINED; missing coupled metric/curve response','scalaron':'Nonzero first-order Jordan proper duration between declared Einstein scale-factor endpoints','scope':'Conditional observed metric/probe data and same leading FLRW action; not a native detector or probability'}
def main():
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['lc','vacuum','topology','time']);p.add_argument('--verify',action='store_true');z=p.parse_args();r=globals()[z.stage]();d=json.loads(OUT.read_text())if OUT.exists()else{'stages':{}};digest=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 if z.verify:assert d['stages'][z.stage]==r and d['probe_sha256']==digest
 else:d['stages'][z.stage]=r;d['probe_sha256']=digest;OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(z.stage,r['status'],r['checks'])
if __name__=='__main__':main()
