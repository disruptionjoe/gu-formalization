#!/usr/bin/env python3
"""Exact finite controls for three preregistered structural identities.
General shape/IFT and operator theorems are prose, not proved by sampling.
"""
from pathlib import Path
import argparse,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/quick-connections-certificates.json'
def run():
 checks=[]
 def ck(n,p):
  assert p,n
  checks.append(n)
 # Shape derivative, independent endpoint motion and preserved length.
 x,a,b,u,v=s.symbols('x a b u v',real=True)
 for f in [s.Integer(1),x,x*x-1]:
  I=s.integrate(f,(x,a,b));ck('endpoint derivative '+str(f),s.expand(s.diff(I,b)*v+s.diff(I,a)*u-(f.subs(x,b)*v-f.subs(x,a)*u))==0)
 ck('constant integrand volume preservation differs',s.diff(b-a,b)+s.diff(b-a,a)==0)
 ck('constant integrand arbitrary deformation nonzero',s.diff(b-a,b)==1)
 e,c1,c2,c3=s.symbols('e c1 c2 c3',positive=True)
 centers=[-2,0,2];weights=[c1,c2,c3]
 F=s.Matrix([s.expand(sum(s.integrate(f,(x,y-e*w,y+e*w))for y,w in zip(centers,weights))/(2*e))for f in [x,x*x-1]])
 J=F.jacobian(weights);minor=s.factor(J[:,[0,1]].det().subs({c1:1,c2:b,c3:1}))
 ck('normalized two-moment rank minor',s.expand(minor-2*(1-e**2*b**2))==0)
 ck('rank persists over exact prior root bracket',s.Rational(601,100)**2/s.Integer(10000)<1)
 ck('positive epsilon rescales rank, not kernel',s.factor((2*e*J[:,[0,1]]).det()-(2*e)**2*J[:,[0,1]].det())==0)
 old=json.loads((ROOT/'lab/process/d2-moment-realization-certificates.json').read_text())
 ck('predecessor probe hash',hashlib.sha256((ROOT/'tests/program-focus/d2_moment_realization_probe.py').read_bytes()).hexdigest()==old['probe_sha256'])
 for p,h in old['dependencies'].items():ck('predecessor dependency '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
 # Exact noncommuting matrix Schur identity.
 K1=s.Matrix([[2,1],[1,3]]);K2=s.Matrix([[3,-1],[-1,2]])
 L1=s.Matrix([[1,2],[0,1]]);L2=s.Matrix([[2,0],[-1,3]])
 K=K1+K2;L=L1+L2;Xbar=K.inv()*L
 D=L1.T*K1.inv()*L1+L2.T*K2.inv()*L2-L.T*K.inv()*L
 variance=sum(((Ki.inv()*Li-Xbar).T*Ki*(Ki.inv()*Li-Xbar)for Ki,Li in [(K1,L1),(K2,L2)]),s.zeros(2))
 ck('noncommuting block defect identity',D==variance)
 ck('positive block defect is nonzero PSD, rank one in fixed control',D[0,0]>=0 and D[1,1]>0 and D.det()==0 and D.rank()==1)
 ck('independent versus shared scalar difference',3-(1**2+(-1)**2)==1 and 3-(1-1)**2/s.Integer(2)==3)
 X=s.Matrix([[1,2],[3,4]])
 ck('common minimizer gives exact equality',sum((X.T*Ki*X for Ki in [K1,K2]),s.zeros(2))==(K*X).T*K.inv()*(K*X))
 H=s.diag(1,-1);z=s.Matrix([1,1]);ck('indefinite zero defect with distinct responses',(z.T*H*z)[0]==0 and z!=-z)
 n=s.Matrix([0,1]);ck('indefinite defect need not be nonnegative',(2*n.T*H*n)[0]<0)
 # Existing positive-merge family, with two preregistered generators.
 t=s.symbols('t',real=True);G=s.Matrix([[1,0,t],[0,1,0],[t,0,1]])
 R=s.Matrix([[0,0,-1],[0,0,0],[1,0,0]]);A=s.diag(1,0,-1)
 DR=R.T*G+G*R;DA=A.T*G+G*A
 ck('static family eigenvalue polynomial',s.expand(G.charpoly().as_expr()-(s.Symbol('lambda')-1)*((s.Symbol('lambda')-1)**2-t*t))==0)
 ck('rotation conservation equation',DR==s.diag(2*t,0,-2*t))
 ck('unique conserved completion',s.solve(list(DR),[t])=={t:0} and G.subs(t,0)==s.eye(3))
 ck('hyperbolic conservation impossible for all t',DA==s.diag(2,0,-2))
 # Proper subset of radical need not be invariant, despite conservation.
 G0=s.diag(1,0,0);L0=s.Matrix([[0,0,0],[0,0,0],[0,1,0]]);N=s.Matrix([0,1,0])
 ck('conserved semidefinite form',L0.T*G0+G0*L0==s.zeros(3))
 ck('relation inside radical',G0*N==s.zeros(3,1))
 ck('proper radical subset not invariant',s.Matrix.hstack(N,L0*N).rank()==2)
 # Moving positive form survives hyperbolic flow, but changes fixed view lengths.
 time=s.symbols('time',real=True);Gt=s.diag(s.exp(-2*time),1,s.exp(2*time))
 ck('moving positive conserved form',s.diff(Gt,time)+A.T*Gt+Gt*A==s.zeros(3))
 ck('moving form does not preserve fixed local lengths',Gt.subs(time,1)!=s.eye(3))
 deps=['lab/process/quick-connections-preregistration-2026-12-13.json','lab/process/d2-moment-realization-certificates.json','explorations/conditional-build/d2-moment-realization-2026-12-13.md','explorations/conditional-build/d2-field-coordinate-2026-12-13.md','explorations/conditional-build/lc-positive-merge-2026-12-13.md']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'shape_minor':str(minor),'schur_defect':[[str(v)for v in D.row(i)]for i in range(2)],'rotation_defect':str(DR),'hyperbolic_defect':str(DA),'limits':['No native regulator/source/readout or dynamic law selected.','Finite controls do not formalize shape calculus, IFT or the general block theorem.','Positive-block ordering does not transfer to indefinite native mass.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==z,'certificate mismatch'
 print(json.dumps({k:z[k]for k in ['status','checks','shape_minor','schur_defect']}))
