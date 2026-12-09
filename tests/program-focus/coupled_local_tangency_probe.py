#!/usr/bin/env python3
"""Native principal tangency and leading flux controls; no full coupled solution."""
from pathlib import Path
from fractions import Fraction as F
import argparse,hashlib,json,sys
sys.dont_write_bytecode=True
import sympy as s
from positivity_defect_harness import algebra
from native_graph_preservation_probe import fixture
from physical_state_constraints_probe import toy_data
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/coupled-local-tangency-certificates.json'
def run():
 checks=[]
 def ck(k,b):assert bool(b),k;checks.append(k)
 def zero(a):return all(s.simplify(v)==0 for v in a)
 n,ops,*_=fixture();full=algebra(n['signs']);eta,ds,_=toy_data();toy=algebra(eta+ds);squares={}
 for name,a in [('full',full),('toy',toy)]:
  I={(j,j):a['I']for j in range(a['d']+1)}
  ck(name+' time inverse',a['inv'](a['raw'](0))==I)
  if name=='full':
   for j in range(14):ck('D2 full principal authentication '+str(j),a['raw'](j)==n['qraw'](j))
  for j in range(1,a['d']):
   N=a['opscale'](a['inv'](a['raw'](j)),-1)
   ck(name+' normalized square '+str(j),a['comp'](N,N)==a['opscale'](I,F(1,a['signs'][j])))
   if a['signs'][j]<0:squares[name+':'+str(j)]=str(F(1,a['signs'][j]))
 x=s.Matrix(s.symbols('x0:2',real=True));z=s.Matrix(s.symbols('z0:2',real=True));N=s.Matrix(2,2,s.symbols('n0:4',real=True));Nz=s.Matrix(2,2,s.symbols('nz0:4',real=True));L=s.Matrix(2,2,s.symbols('l0:4',real=True));B=s.Matrix(2,2,s.symbols('b0:4',real=True));Bt=s.Matrix(2,2,s.symbols('bt0:4',real=True));Bz=s.Matrix(2,2,s.symbols('bz0:4',real=True));H=(B+B.T)/2;K=(B-B.T)/2
 # Independent chain/product-rule expansion of y_t - partial_z(N^T y)+L^T y.
 lhs=Bt*x+B*(N*z+L*x)-(Nz.T*B*x+N.T*Bz*x+N.T*B*z)+L.T*B*x
 P=B*N-N.T*B;R=Bt+B*L+L.T*B-Nz.T*B-N.T*Bz
 ck('general PDE tangency',zero(lhs-P*z-R*x))
 ck('symmetric principal condition',zero((P-P.T)/2-(H*N-N.T*H)))
 ck('skew principal condition',zero((P+P.T)/2-(K*N-N.T*K)))
 y=s.Matrix(s.symbols('y0:2',real=True));yz=s.Matrix(s.symbols('yz0:2',real=True));yt=Nz.T*y+N.T*yz-L.T*y;xt=N*z+L*x
 ck('normalized Green divergence',s.expand((yt.T*x+y.T*xt)[0]-(yz.T*N*x+y.T*Nz*x+y.T*N*z)[0])==0)
 # Leading spatial potential, fixed q: theta_z=-y^T N dx.
 th=-N.T*B*x;W=th.jacobian(x).T-th.jacobian(x)
 ck('spatial graph boundary curl',zero(W-(N.T*B-B.T*N)))
 # Negative and positive principal controls, no fitted state.
 J=s.Matrix([[0,-1],[1,0]]);h00,h01,h11=s.symbols('h00 h01 h11',real=True);HH=s.Matrix([[h00,h01],[h01,h11]])
 ck('negative square control',J*J==-s.eye(2))
 defect=HH*J-J.T*HH
 ck('negative principal forces zero trace H',defect==s.Matrix([[0,-h00-h11],[h00+h11,0]]))
 Np=s.diag(1,-1)
 ck('symmetric hyperbolic positive control',s.eye(2)*Np-Np.T*s.eye(2)==s.zeros(2))
 ck('homogeneous escape removes principal residue', (J-J.T)*s.zeros(2,1)==s.zeros(2,1))
 # Smooth nonlinear graph/feedback order with generic Taylor jets.
 eps=s.symbols('eps',real=True);q,q2,u,u_t,u_z=s.symbols('q q2 u u_t u_z',real=True);b0,bq,b2,n0,nq,l0,lq=s.symbols('b0 bq b2 n0 nq l0 lq',real=True)
 graph=(b0+bq*eps**2*q2)*eps*u+b2*(eps*u)**2
 ck('nonlinear graph first derivative unchanged',s.expand(graph).coeff(eps,1)==b0*u)
 ck('feedback changes linear operator at cubic order',s.expand((n0+nq*eps**2*q2)*eps*u_z+(l0+lq*eps**2*q2)*eps*u).coeff(eps,1)==n0*u_z+l0*u)
 ck('bilinear source starts quadratic',s.expand(graph*eps*u).coeff(eps,1)==0)
 ck('connection and metric response order2',s.expand(graph*eps*u).coeff(eps,2)==b0*u**2)
 # Explicit q-dependent spatial flux keeps the mixed curl; no shift adoption.
 xx=s.Matrix(s.symbols('r0:2',real=True));Bq=s.diag(1+q,2);Nq=s.diag(1+q,-1);coords=s.Matrix([q,*xx]);theta=s.Matrix([0,*(-Nq.T*Bq*xx)])
 Wq=theta.jacobian(coords).T-theta.jacobian(coords)
 ck('mixed boundary curl retained',s.simplify(Wq[0,1]+2*(1+q)*xx[0])==0)
 ck('fixed q spatial curl control',Wq[1:3,1:3]==s.zeros(2))
 ck('pure fermion linearization at zero has no mixed term',Wq.subs({xx[0]:0,xx[1]:0})==s.zeros(3))
 deps=['tests/program-focus/coupled_local_tangency_probe.py','tests/program-focus/positivity_defect_harness.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/d2_common_functional_probe.py','lab/process/d2-common-functional-preregistration.json','Lean/GUFormalization/CoupledLocalTangency.lean','lab/process/coupled-local-tangency-preregistration.json']
 return {'status':'RULED OUT','scope':'Smooth local positive-current graphs with unrestricted interior tangent first jets on unchanged completed K95 grammar; not all admitted-state constructions','checks':len(checks),'check_names':checks,'negative_squares':squares,'tangency_principal':'B N^a - (N^a)^T B=0','tangency_lower':'B_t+B L+L^T B-sum_a partial_a((N^a)^T B)=0','flux':'j^0=y^T x; j^a=-y^T N^a x','native_model':'UNDETERMINED outside excluded local full-jet graph class','coupled_stability':'UNDETERMINED','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert d==json.loads(OUT.read_text()),'certificate drift'
 print(json.dumps({k:d[k]for k in ['status','checks','negative_squares','coupled_stability']}))
