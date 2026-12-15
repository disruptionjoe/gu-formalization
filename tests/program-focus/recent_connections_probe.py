#!/usr/bin/env python3
"""Three fixed exact controls. No native state, representation or domain selected."""
from pathlib import Path
import sympy as s
import json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/recent-connections-certificates.json'
def run():
 checks=[];mutations=[]
 def ck(n,b):
  assert b,n
  checks.append(n)
 def bad(n,b):
  assert not b,n
  mutations.append(n)
 K=s.diag(1,-1,1);D=s.diag(0,0,1);B=s.Matrix([[s.Rational(5,3),s.Rational(4,3),0],[s.Rational(4,3),s.Rational(5,3),0],[0,0,1]])
 J0=K;J1=B*K*B.inv();H0=K*J0;H1=K*J1;A0=J0*D;A1=J1*D;P=s.diag(1,1,0)
 ck('Krein isometry B',B.T*K*B==K);ck('D Krein symmetric',D.T*K==K*D)
 for i,J,H,A in [(0,J0,H0,A0),(1,J1,H1,A1)]:
  ck('J involution '+str(i),J*J==s.eye(3));ck('J Krein selfadjoint '+str(i),J.T*K==K*J)
  ck('H positive '+str(i),all(H[:j,:j].det()>0 for j in range(1,4)))
  ck('A Hilbert symmetric '+str(i),A.T*H==H*A)
  ck('zero projector '+str(i),P*P==P and A*P==s.zeros(3) and P.T*H==H*P and A.rank()==1)
 ck('same A',A0==A1);ck('different kernel forms',P.T*H0*P!=P.T*H1*P)
 ck('fixed e1 norm41/9',H1[0,0]==s.Rational(41,9));ck('transport restores pairing',B.T*H1*B==H0 and B*D==D*B)
 bad('kernel determines norm',P.T*H0*P==P.T*H1*P)
 # General JD translation of adjoint condition in this finite carrier, including a defect control.
 E=s.Matrix([[0,0,1],[0,0,0],[0,0,0]])
 for J,H in [(J0,H0),(J1,H1)]:
  ck('JD defect equals original', (J*E).T*H-H*J*E==E.T*K-K*E)
 bad('multiplication repairs defect',(J1*E).T*H1==H1*J1*E)
 t=s.symbols('t',positive=True);z=s.symbols('z',real=True);N=s.Matrix([[0,1],[0,0]]);g=s.diag(t,1/t);L=g*N*g.inv();Lp=(L+L.T)/2;Lk=(L-L.T)/2
 norm=s.trace(Lp.T*Lp)
 ck('Lp orbit norm',s.simplify(norm-t**4/2)==0);ck('no diagonal-orbit minimum',norm.is_positive and s.limit(norm,t,0,dir='+')==0)
 ck('nilpotent all eigenvalues0',N.charpoly().as_expr()==N.charpoly().gen**2)
 ck('exact polynomial flow',s.exp(z*N)==s.eye(2)+z*N)
 ck('compact and noncompact pieces do not commute',Lp*Lk!=Lk*Lp)
 # A real symmetric nilpotent is zero; skew symmetric nilpotent is also zero.
 # In particular no conjugate of nonzero N can have Lp=0; norm infimum0 cannot be attained on full orbit.
 ck('nilpotent nonzero',N*N==s.zeros(2) and N.rank()==1)
 bad('Lp alone predicts full spectrum',Lp.subs(t,1).charpoly().as_expr()==N.charpoly().as_expr())
 H=s.diag(1,-1);ck('hyperbolic diagonal conjugacy fixed',g*H*g.inv()==H)
 ck('hyperbolic exponential flow',s.exp(z*H)==s.diag(s.exp(z),s.exp(-z)))
 # For any real2 traceless matrix with eigenvalues +/-1: symmetric part [[a,b],[b,-a]], skew [[0,c],[-c,0]], a²+b²-c²=1.
 a,b,c=s.symbols('a b c',real=True);M=s.Matrix([[a,b+c],[b-c,-a]])
 ck('hyperbolic norm lower identity',s.trace(((M+M.T)/2)**2)-2*(a*a+b*b-c*c)==2*c*c)
 r,x=s.symbols('r x',real=True);f=s.Function('f')(r,x)
 # One nonzero horizontal diagonal component suffices. Signature minus chosen for base time.
 Pfull=lambda f:-s.exp(-r)*s.diff(f,x,2)-s.diff(f,r,2)/4
 Dr=lambda f:s.diff(f,r);V=lambda f:s.diff(f,r)-x*s.diff(f,x)/2
 comm=s.simplify(Dr(Pfull(f))-Pfull(Dr(f)))
 ck('pure scale principal commutator',comm==s.exp(-r)*s.diff(f,x,2))
 ck('joint scaling control',s.simplify(V(Pfull(f))-Pfull(V(f)))==0)
 bad('pure scale symmetry',comm==0)
 ck('base independent control',s.simplify(comm.subs(f,s.Function('v')(r)).doit())==0)
 lam=s.symbols('lam');ck('Mellin weight shift',s.simplify(s.exp(-r)*s.exp(lam*r)-s.exp((lam-1)*r))==0)
 # Inherited vertical trace metric coefficient, with shape tangent tracefree.
 gbar=s.diag(-1,1,1,1);dr=s.symbols('dr');trace=s.trace(gbar*(dr*gbar));G=s.trace(gbar*(dr*gbar)*gbar*(dr*gbar))-trace**2/2
 ck('scale metric -4',s.expand(G)==-4*dr**2)
 deps=['explorations/conditional-build/metric-bundle-general-statement-2026-12-03.md','explorations/conditional-build/fibre-mirror-2026-12-14.md','explorations/conditional-build/metric-bundle-prior-art-2026-12-03.md','explorations/conditional-build/temporal-dilation-quotient-2026-12-03.md','lab/process/five-proposals-assessment-2026-12-14.md']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'planted_errors_detected':mutations,'kernel':{'H1':[[str(v)for v in row]for row in H1.tolist()],'fixed_e1_norms':['1','41/9'],'transport':'B.T H1 B = H0; no inequivalence theorem'},'minimization':{'nilpotent_norm':'t^4/2','flow':'I+zN','hyperbolic_minimum':'2, attained by diag(1,-1), still exponential'},'scale':{'vertical_metric':'-4 dr^2','principal_commutator':'exp(-r) d_x^2 on base-time slice','joint_generator':'d_r - (x/2)d_x','scope':'Local scalar principal metric diagnostic, not full D2 or global dilation symmetry'},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d,indent=2))
