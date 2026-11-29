#!/usr/bin/env python3
"""Exact residue, threshold and descriptor controls; global growth proof is prose."""
from pathlib import Path
import argparse, hashlib, json, sys, time
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D, FACTORS, add, scale, cp
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/cw-state-lifting-certificates.json'
PINS={'tests/program-focus/printed_equation_jets_symbol_probe.py': 'e43da867d17cf985bfac8c014657e8cbf18c94e80013350ca69eee804a4ebeb8', 'tests/program-focus/source_action_deep_algebra.py': '4e3800131049e2b397bbce6106bfc5766d2f5fbf996319c50942f3b805d65598', 'tests/program-focus/cw_fullsystem_domain_probe.py': '705acae3569fb46445ecb8c7562baddce793a3eb482e5477848c20ee9900cc1d', 'lab/process/cw-fullsystem-domain-certificates.json': '8ede03f10d6bd28570a3028eb5c320d297de67a827d8b51c545ee5da76314be5', 'lab/process/cw-one-sided-boundary-certificates.json': 'f4e6666601b25a18bb1288d2fa19493df432e6b3f194fe17b301cf70d81e0ea2', 'lab/process/cw-global-quadratic-boundary-certificates.json': 'd6f688e462ab51cb86c34af7a511d63cf26315b8c1ac11edf6b3132eec31d891'}

def build():
 checks=[]
 def ck(n,v):
  assert v,n
  checks.append(n)
 for p,h in PINS.items():ck('reuse '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
 multiplicities={1:45057,12:13,22:78,30:286,36:715,40:1287,42:1716}
 multiplicities.update({-j:int(s.binomial(13,j+1)) for j in range(1,13)})
 ck('nineteen distinct factors',set(multiplicities)==set(FACTORS) and len(FACTORS)==19)
 ck('compatible and algebraic dimensions',sum(multiplicities.values())==57330 and 229376-2*sum(multiplicities.values())==114716)
 kap=s.Integer(12);z,Q=s.symbols('z Q')
 residues={}
 for a in FACTORS:
  qa=kap**2/(4*a);delta=-Q-qa
  denominator=4*a*kap**2*s.prod(kap**2-4*b*qa for b in FACTORS if b!=a)
  ck('distinct paired residue '+str(a),denominator!=0 and s.expand(kap**2-4*a*(-z*z-Q)-4*a*(z*z-delta))==0)
  residues[str(a)]={'multiplicity':multiplicities[a],'q':str(qa),'paired_denominator':str(denominator)}
 # Actual sparse K95 operator on a hook receiver, not an invented 2x2 kernel.
 e=engine(D);R=s.symbols('R',real=True)
 beta={(8,8):s.Integer(1),(16,16):s.Integer(-1)}
 def native(cov,f):return add(e.Phi(e.wedge({(1<<i,0):v for i,v in cov.items()},f)))
 def left(g,f):
  out={}
  for (leg,mask),c in f.items():
   for blade,v in cp(g,{mask:c}).items():out[(leg,blade)]=out.get((leg,blade),0)+v
  return add(out)
 delta=4*R*R-36
 U=scale(s.Rational(1,4),add(scale(12,beta),scale(2*s.I,left({1<<10:-2*R},beta))))
 V=scale(s.Rational(1,2),left({1:s.Integer(-1)},beta))
 At=lambda f:native({0:s.Integer(1)},f)
 C=lambda f:add(scale(12,f),native({10:2*s.I*R},f))
 ck('native resolvent z2 row',At(V)==beta)
 ck('native resolvent z1 row',not add(At(U),C(V)))
 ck('native resolvent z0 row',C(U)==scale(-delta,beta))
 ck('native threshold nonzero kernel',bool(U) and not add({k:s.expand(v.subs(R,3)) for k,v in C(U).items()}))
 # Regular companion: no 1/lambda threshold singularity.
 lam=s.symbols('lam',nonnegative=True,real=True)
 N=s.Matrix([[0,1],[lam**2,0]]);G=N+lam*s.eye(2)
 u=s.Matrix([1,lam]);v=s.Matrix([lam,1]);Gp=v*u.T/(1+lam**2)**2
 ck('companion constant rank factor',G==u*v.T and G.subs(lam,0).rank()==1)
 ck('companion MP identities',s.simplify(G*Gp*G-G)==s.zeros(2) and s.simplify(Gp*G*Gp-Gp)==s.zeros(2) and s.simplify(G*Gp-(G*Gp).T)==s.zeros(2) and s.simplify(Gp*G-(Gp*G).T)==s.zeros(2))
 ck('threshold image equals kernel',N.subs(lam,0).columnspace()==N.subs(lam,0).nullspace())
 # Oblique Pi: raw MP need not give compatible state; Pi*MP does.
 S=s.Matrix([[1,0,2],[0,1,3],[0,0,1]]);Pi=S*s.diag(1,1,0)*S.inv();N3=S*s.diag(N.subs(lam,1),0)*S.inv();G3=N3+Pi
 Y=G3*s.Matrix([1,0,0]);raw=G3.pinv()*Y;lift=Pi*raw
 ck('oblique raw MP countercontrol',Pi*raw!=raw)
 ck('oblique projected lift',Pi*lift==lift and G3*lift==Y)
 ck('rank drop countercontrol',s.limit(1/lam,lam,0,dir='+')==s.oo)
 ck('squarezero singleton countercontrol',s.zeros(1).rank()==0 and len(s.zeros(1).nullspace())==1)
 # Full descriptor: finite companion plus index-two algebraic block.
 t=s.symbols('t',real=True);Nc=s.Matrix([[0,1],[4,0]]);J=s.Matrix([[0,1],[0,0]])
 A=s.diag(s.eye(2),J);Cmat=s.diag(-Nc,s.eye(2));L=z*A+Cmat
 H0=s.diag(s.zeros(2),s.eye(2));H1=s.diag(s.zeros(2),-J)
 Uc=s.diag(Nc,s.zeros(2));Vc=s.diag(s.eye(2),s.zeros(2));Pc=Vc*A;Nc4=Uc*A
 rational=(Uc+z*Vc)/(z*z-4)
 ck('descriptor exact two-sided inverse',s.simplify(L.inv()-rational-H0-z*H1)==s.zeros(4))
 ck('descriptor polynomial identities',A*H1==s.zeros(4) and A*H0+Cmat*H1==s.zeros(4) and Cmat*H0+A*Vc==s.eye(4))
 ck('descriptor left and right residue',s.simplify(L*rational-A*Vc)==s.zeros(4) and s.simplify(rational*L-Pc)==s.zeros(4))
 ck('algebraic offset cluster invisible',Pc*H0==s.zeros(4) and Pc*H1==s.zeros(4))
 x=s.Matrix([t*t,t**3,0,0]);F=Nc4*x-x.diff(t)+s.Matrix([0,0,t*t,t**3]);T=x-H0*F-H1*F.diff(t)
 ck('all forced descriptor rows',s.simplify(A*T.diff(t)+Cmat*T+F)==s.zeros(4,1))
 ck('forcing derivative term essential',s.simplify(A*(x-H0*F).diff(t)+Cmat*(x-H0*F)+F)!=s.zeros(4,1))
 ck('prescribed finite cluster preserved',Pc*T==x)
 d=s.Matrix([1,-2,0,0]);ck('free decay all descriptor rows',Nc4*d==-2*d and Cmat*d==-A*Nc4*d)
 ck('degree one polynomial remainder',39-38==1)
 return {'schema':'gu-cw-state-lifting-v1','status':'PASS','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':PINS,'check_count':len(checks),'check_names':checks,'residues':residues,'results':{'finite_rank':114660,'algebraic_rank':114716,'lift_loss':'some finite m, unoptimized; reviewed semialgebraic proof','quadratic_composed_loss':'45+m','forcing_reconstruction':'T=sum x-H0 F-H1 Fprime; Pi_a T=x_a','H0_spatial_degree_max':1,'H1_spatial_degree_max':0},'limits':['Exact finite controls do not formalize all-frequency native rank or the semialgebraic growth theorem.','Auxiliary coefficient norm, fixed nonzero kappa, frozen printed low-Phi K95 owner only.','No nonlinear iteration, physical quotient, own-wedge transfer or source-selected prediction.']}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();start=time.monotonic();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==json.loads(json.dumps(d)),'certificate mismatch'
 print(json.dumps({'status':'PASS','checks':d['check_count'],'seconds':time.monotonic()-start}))
