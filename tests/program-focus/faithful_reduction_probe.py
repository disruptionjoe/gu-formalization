#!/usr/bin/env python3
"""Exact finite real-linear graph controls; analytic all-m proof in owner note."""
from pathlib import Path
import argparse,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/faithful-reduction-certificates.json'
def run():
 checks=[]
 def ck(name,b):
  assert bool(b),name
  checks.append(name)
 def z(m):return all(s.simplify(e)==0 for e in m)
 m=2;x=s.Matrix(s.symbols('x0:2',real=True));v=s.Matrix(s.symbols('v0:2',real=True));A=s.Matrix(2,2,s.symbols('a0:4',real=True));B=s.Matrix(2,2,s.symbols('b0:4',real=True));Bd=s.Matrix(2,2,s.symbols('d0:4',real=True));H=(B+B.T)/2;K=(B-B.T)/2
 ell=(x.T*B.T*(v-A*x))[0]
 # Euler d/dt(partial_v)-partial_x directly, no use of proposed formula.
 momentum=s.Matrix([s.diff(ell,vi) for vi in v]);Dt=momentum.jacobian(x)*v+Bd*x
 el=Dt-s.Matrix([s.diff(ell,xi)for xi in x]);T=Bd+A.T*B+B*A
 ck('general Euler identity',z(el-(2*K*(v-A*x)+T*x)))
 theta=B*x; W=theta.jacobian(x).T-theta.jacobian(x)
 ck('canonical dtheta pullback',z(W+2*K))
 ck('Euler velocity coefficient',z(el.jacobian(v)-2*K))
 ck('symmetric transport split',z((T+T.T)/2-((Bd+Bd.T)/2+A.T*H+H*A)))
 ck('skew transport split',z((T-T.T)/2-((Bd-Bd.T)/2+A.T*K+K*A)))
 current=(x.T*H*x)[0];dc=(s.Matrix([s.diff(current,xi)for xi in x]).T*A*x)[0]+(x.T*(Bd+Bd.T)*x)[0]/2
 ck('current derivative identity',s.expand(dc-(x.T*((Bd+Bd.T)/2+A.T*H+H*A)*x)[0])==0)
 # Independently differentiated scalar real m2 Lagrangian, and full-rank controls.
 t=s.symbols('t',real=True);J=s.Matrix([[0,-1],[1,0]]);I=s.eye(2);Ar=J;Br=I+J
 ck('stable witness positive H', (Br+Br.T)/2==I)
 ck('stable witness transport',Ar.T*Br+Br*Ar==s.zeros(2))
 ck('stable witness symplectic', (Br-Br.T).det()==4)
 ck('stable witness not boundary Lagrangian',Br-Br.T!=s.zeros(2))
 Ag=s.diag(1,-1);U=s.diag(s.exp(t),s.exp(-t));Bg=U.inv().T*(I+J)*U.inv();Hg=(Bg+Bg.T)/2
 ck('hyperbolic transport',z(Bg.diff(t)+Ag.T*Bg+Bg*Ag))
 ck('hyperbolic skew nondegenerate',s.simplify((Bg-Bg.T).det())==4)
 ck('hyperbolic H positive',all(Hg[i,i].is_positive for i in range(2)))
 ck('hyperbolic growing solution constant pairing',s.simplify((U[:,0].T*Hg*U[:,0])[0])==1)
 ck('hyperbolic metric loses uniform lower bound',s.limit(Hg[0,0],t,s.oo)==0)
 ck('hyperbolic coordinate grows',s.limit(U[0,0],t,s.oo)==s.oo)
 h00,h01,h11=s.symbols('h00 h01 h11',real=True);Hs=s.Matrix([[h00,h01],[h01,h11]])
 ck('hyperbolic stationary H forces diagonal zero',Ag.T*Hs+Hs*Ag==s.diag(2*h00,-2*h11))
 Aj=s.Matrix([[0,1],[0,0]])
 ck('Jordan stationary H forces h00 zero',(Aj.T*Hs+Hs*Aj)[0,1]==h00)
 # Singular K controls: lost directions even though invariant graph exists.
 K4=s.diag(J,s.zeros(2));B4=s.eye(4)+K4
 ck('partial skew rank2',K4.rank()==2)
 ck('singular invariant graph admits extra velocities',K4*s.Matrix([0,0,1,0])==s.zeros(4,1))
 ck('Hermitian-real special case rank0',s.eye(4).T-s.eye(4)==s.zeros(4))
 # q-dependent H compensation leaves K, not a fully isotropic fermion graph.
 q,pi=s.symbols('q pi',real=True);coords=s.Matrix([q,pi,*x]);Hq=s.diag(1+q,2);Bq=Hq+J;Q=(x.T*Hq*x)[0]/2
 # pi_old=pi_new+Q_q; theta_old=dQ+pi_new dq-x^T K dx.
 th=s.Matrix([pi+s.diff(Q,q),0,*(Bq*x)]);Wq=th.jacobian(coords).T-th.jacobian(coords)
 expected=s.diag(s.Matrix([[0,-1],[1,0]]),-2*J)
 ck('mixed symmetric compensation retains skew form',z(Wq-expected))
 ck('mixed control rank4',Wq.rank()==4)
 # Exact initial-data transport at a rational nonsingular U; congruence invariants.
 V=s.Matrix([[2,1],[1,1]]);BV=V.inv().T*Br*V.inv()
 ck('transport reconstructs initial B',V.T*BV*V==Br)
 ck('transport preserves skew rank',(BV-BV.T).rank()==2)
 ck('transport preserves positive symmetric minors',((BV+BV.T)/2)[0,0]>0 and ((BV+BV.T)/2).det()>0)
 # Direct Lagrangian Euler independently for hyperbolic moving graph.
 lg=(x.T*Bg.T*(v-Ag*x))[0];mom=s.Matrix([s.diff(lg,vi)for vi in v]);eg=mom.diff(t)+mom.jacobian(x)*v-s.Matrix([s.diff(lg,xi)for xi in x])
 ck('moving witness Euler retains prescribed equation',z(eg-2*J*(v-Ag*x)))
 deps=['tests/program-focus/faithful_reduction_probe.py','Lean/GUFormalization/FaithfulReduction.lean','lab/process/faithful-reduction-preregistration.json']
 return {'status':'ESTABLISHED','scope':'Exact finite controls and supporting identities, not native physical realization','checks':len(checks),'check_names':checks,'Euler':'2K(xdot-Ax)+(Bdot+A^T B+B A)x=0','pullback':'dtheta(v,w)=-2v^T K w','free_initial_data_dimension':'m^2 real entries before equivalences/symmetries; not minimum physical cost','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert d==json.loads(OUT.read_text()),'certificate drift'
 print(json.dumps({'status':d['status'],'checks':d['checks']}))
