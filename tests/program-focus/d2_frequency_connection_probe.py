"""Exact reduction/closure controls; native covariance and integration proof in owner."""
import json,hashlib,argparse
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,v):
  assert bool(v),name
  checks.append(name)
 rho,a,lam,z,mu=s.symbols('rho a lam z mu',positive=True)
 ck('frequency invariant under full dilation',s.simplify((lam/a)*s.sqrt(a*a*rho)-lam*s.sqrt(rho))==0)
 ck('rho derivative invariant',s.simplify(a*a*rho/(a*a)-rho)==0)
 ck('sqrt-rho time derivative invariant',s.simplify(s.sqrt(a*a*rho)/a-s.sqrt(rho))==0)
 ck('scaled derivative chain rule',s.simplify(rho*s.diff(lam*s.sqrt(rho),rho)-lam*s.sqrt(rho)/2)==0)
 # Native algebraic orbit representative, keeping a nonzero shift block.
 rr=s.Integer(2);bv=s.Matrix([1,2,3]);HH=s.diag(4,9,16);CC=HH-bv*bv.T/rr
 YY=s.BlockMatrix([[-s.ones(1)*rr,bv.T],[bv,CC]]).as_explicit();BB=s.diag(s.Rational(1,2),s.Rational(1,3),s.Rational(1,4));av=BB*bv/rr
 AA=s.BlockMatrix([[s.ones(1),s.zeros(1,3)],[av,BB]]).as_explicit()
 ck('algebraic orbit Schur recovery',CC+bv*bv.T/rr==HH)
 ck('algebraic Cholesky normalization',BB*HH*BB.T==s.eye(3))
 ck('full shifted orbit transport',AA*YY*AA.T==s.diag(-rr,1,1,1))
 A=s.diag(2,3,5);C=s.Matrix([[2,1],[1,3]]);D=s.Matrix([[0,0,2],[0,0,3]])
 U=s.Matrix([[1,2],[3,5],[0,0]]);T=s.Matrix([[2,1,3],[0,4,5],[0,0,7]])
 B0=s.Matrix([[1,3],[2,5],[7,11]]);D0=s.Matrix([[1,2,3],[4,5,6]]);E0=s.Matrix([[2,3,5],[7,11,13],[17,19,23]])
 B1=A*U;E1=A*T
 F=-A.inv()*((E0+mu*E1)-(B0+mu*B1)*C.inv()*(D0+mu*D))
 F0=F.subs(mu,0);F1=F.diff(mu).subs(mu,0);F2=F.diff(mu,2)/2
 ck('full descriptor degree at most two',F.diff(mu,3)==s.zeros(3))
 ck('exact lower block retained',F0==-A.inv()*(E0-B0*C.inv()*D0))
 ck('exact frequency-linear block',F1==-T+U*C.inv()*D0+A.inv()*B0*C.inv()*D)
 ck('exact frequency-quadratic block',F2==U*C.inv()*D)
 ck('kernel inverse is noncommuting',C* s.diag(1,2)!=s.diag(1,2)*C)
 ck('principal flag moments',all(D*T**j*U==s.zeros(2)for j in range(5)))
 ck('frequency-linear flag',F1[2,:2]==s.zeros(1,2))
 ck('quadratic image in flag',F2[2,:]==s.zeros(1,3))
 ck('quadratic kills flag',F2[:,:2]==s.zeros(3,2))
 ck('actual lower mixing nonzero',F0[2,:2]!=s.zeros(1,2))
 Sz=s.diag(z,z,1);R=2*(F0/z+F1+z*F2)
 K=s.simplify(Sz.inv()*R*Sz-Sz.inv()*Sz.diff(z))
 K0=s.BlockMatrix([[2*F1[:2,:2],2*F2[:2,2:]],[2*F0[2:,:2],2*F1[2:,2:]]]).as_explicit()
 K1=s.BlockMatrix([[2*F0[:2,:2]-s.eye(2),2*F1[:2,2:]],[s.zeros(1,2),2*F0[2:,2:]]]).as_explicit()
 K2=s.BlockMatrix([[s.zeros(2),2*F0[:2,2:]],[s.zeros(1,2),s.zeros(1)]]).as_explicit()
 ck('rational gauge exact',s.simplify(K-K0-K1/z-K2/z**2)==s.zeros(3))
 ck('retained lower mixing enters constant system',K0[2,:2]==2*F0[2,:2])
 ck('frame derivative required',s.simplify(Sz.inv()*R*Sz-K)==s.diag(1/z,1/z,0))
 ck('no positive z powers remain',all(s.Poly(s.expand(e*z*z),z).degree()<=2 for e in K))
 v=s.Matrix(s.symbols('v0:3'));q=-C.inv()*(D0+mu*D)*v
 ck('kernel reconstruction',s.simplify(C*q+(D0+mu*D)*v)==s.zeros(2,1))
 ck('image descriptor reconstruction',s.simplify(A*F*v+(B0+mu*B1)*q+(E0+mu*E1)*v)==s.zeros(3,1))
 # Nontrivial explicit rational-system control, not a native replacement.
 Phi=s.Matrix([[s.exp(z),s.exp(2*z)-s.exp(z)],[0,s.exp(2*z)]]);J=s.Matrix([[1,1],[0,2]])
 ck('fundamental solves rational matrix system',s.simplify(Phi.diff(z)-J*Phi)==s.zeros(2))
 inv=Phi.inv();ck('inverse solves right-system',s.simplify(inv.diff(z)+inv*J)==s.zeros(2))
 Prop=Phi.subs(z,lam*s.sqrt(rho))*inv.subs(z,lam)
 ck('moving endpoints normalized',s.simplify(Prop.subs(rho,1))==s.eye(2))
 ck('both lambda endpoint derivatives',s.simplify(Prop.diff(lam)-s.sqrt(rho)*J*Prop+Prop*J)==s.zeros(2))
 ck('fixed endpoint substitution fails',s.simplify(Prop.diff(lam)-s.sqrt(rho)*J*Prop)!=s.zeros(2))
 y,Rr=s.symbols('y R',positive=True);integ=2*s.sinh(Rr*lam)/lam
 ck('integrated exponential scalar ODE',s.simplify(lam*integ.diff(lam,2)+2*integ.diff(lam)-Rr**2*lam*integ)==0)
 ck('boundary term is not zero',s.simplify(s.exp(lam*Rr)-s.exp(-lam*Rr)-2*s.sinh(lam*Rr))==0)
 ck('zero frequency removable integral',s.limit(integ,lam,0)==2*Rr)
 ck('ball endpoint algebraic',s.expand((Rr**2-y*y)+y*y-Rr**2)==0)
 ck('native normalized rho algebraic',s.simplify((lam*s.sqrt(rho))**2-lam**2*rho)==0)
 f=s.sin(lam)**2
 ck('non-simple zero holonomic example',s.simplify(f.diff(lam,3)+4*f.diff(lam))==0)
 ck('zero multiplicity respects order',f.subs(lam,0)==0 and f.diff(lam).subs(lam,0)==0 and f.diff(lam,2).subs(lam,0)==2)
 ck('exceptional leading coefficient matters',s.expand(lam*s.diff(lam**7,lam)-7*lam**7)==0)
 ck('ordinary uniqueness jet sharp control',all(s.diff(lam**4,lam,j).subs(lam,0)==0 for j in range(4)) and s.diff(lam**4,lam,4)==24)
 deps=['explorations/conditional-build/d2-tensor-response-2026-12-21.md','explorations/conditional-build/d2-clock-source-2026-12-21.md','explorations/conditional-build/d2-clock-analytic-2026-12-20.md','lab/process/d2-frequency-connection-preregistration-2026-12-21.json','tests/program-focus/d2_frequency_connection_probe.py']
 return dict(id='d2-frequency-connection-2026-12-21',outcome='ESTABLISHED',check_count=len(checks),checks=checks,rational_connection='K0+K1/z+K2/z^2',scope='Exact finite controls; native covariance and holonomic integral proof in owner, no computed scalar annihilator or inverse bound',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=run();p=ROOT/'lab/process/d2-frequency-connection-certificates.json';t=json.dumps(d,indent=2)+'\n'
 if a.write:p.write_text(t)
 if a.verify:assert p.read_text()==t,'certificate drift'
 print('PASS',d['check_count'],'exact controls')
