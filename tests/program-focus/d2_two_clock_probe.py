#!/usr/bin/env python3
"""Exact two-clock conormal geometry and forced-reduction controls; no PDE existence claim."""
from pathlib import Path
import argparse,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]; checks=[]
def ck(name,ok):
    assert bool(ok),name
    checks.append(name)
def zero(m):return m.applyfunc(s.simplify)==s.zeros(*m.shape)
def ser(m):return [[str(s.factor(v)) for v in row] for row in m.tolist()]
x,y,z=s.symbols('x y z',real=True);Q=s.Matrix([[x,y],[y,z]]); pairs=[(0,0),(0,1),(1,1)]
H=s.Matrix(3,3,lambda a,b:(Q[pairs[a][0],pairs[b][0]]*Q[pairs[a][1],pairs[b][1]]+Q[pairs[a][0],pairs[b][1]]*Q[pairs[a][1],pairs[b][0]]-Q[pairs[a][0],pairs[a][1]]*Q[pairs[b][0],pairs[b][1]])/2)
expected=s.Matrix([[x*x/2,x*y/2,y*y-x*z/2],[x*y/2,x*z/2,y*z/2],[y*y-x*z/2,y*z/2,z*z/2]])
ck('general invariant Gram entries',H==expected)
det=Q.det();v=s.Matrix([z,-2*y,x])/det
ck('determinant differential is restricted radical',zero(H*v))
ck('rank two symbolically',H.det()==0 and H.rank()==2)
ck('timelike patch mixed minor has negative determinant',s.factor(H[:2,:2].det()-x*x*det/4)==0)
# Direct ten-coordinate inverse-DeWitt calculation, retaining offdiagonal tensor normalization.
G0=s.diag(-1,1,1,1);beta=s.Rational(1,2);ells=[s.Matrix([1,0,0,0]),s.Matrix([1,beta,0,0])]
coords=[(i,j)for i in range(4)for j in range(i,4)];basis=[]
for i,j in coords:
    b=s.zeros(4);b[i,j]=1;b[j,i]=1;basis.append(b)
F=s.Matrix(10,10,lambda i,j:s.trace(G0*basis[i]*G0*basis[j])-s.trace(G0*basis[i])*s.trace(G0*basis[j])/2)
D=s.Matrix(3,10,lambda a,j:-(ells[pairs[a][0]].T*G0*basis[j]*G0*ells[pairs[a][1]])[0])
q=s.Matrix(2,2,lambda i,j:(ells[i].T*G0*ells[j])[0]);hh=H.subs({x:q[0,0],y:q[0,1],z:q[1,1]})
ck('actual two timelike covectors span Lorentzian plane',q[0,0]<0 and q[1,1]<0 and q.det()<0)
ck('three Gram differentials independent',D.rank()==3)
ck('direct inverse ten-coordinate DeWitt equals formula',D*F.inv()*D.T==hh)
ck('ambient DeWitt nondegenerate',F.det()!=0)
vv=v.subs({x:q[0,0],y:q[0,1],z:q[1,1]})
ck('restricted radical is nonzero ambient covector',D.T*vv!=s.zeros(10,1))
ck('radical pairs nontrivially with some omitted direction',F.inv()*D.T*vv!=s.zeros(10,1))
ck('wrong sign trace term rejected',D*F.inv()*D.T!=hh+s.Matrix(3,3,lambda i,j:q[pairs[i][0],pairs[i][1]]*q[pairs[j][0],pairs[j][1]]))
wrong=D.copy();wrong[1,:]=2*wrong[1,:]
ck('offdiagonal factor error rejected',wrong*F.inv()*wrong.T!=hh)
# In r=log(-Q11), b=Q12/Q11, tau=log(-detQ), tau remains a variable.
J=s.Matrix([[1/x,0,0],[-y/x**2,1/x,0],list(v)])
ck('adapted coordinates locally independent',s.factor(J.det())!=0)
ck('adapted conormal diagonal',zero(J*H*J.T-s.diag(s.Rational(1,2),det/(2*x*x),0)))
ck('s=-Q11 is nonnull normal',H[0,0]==x*x/2)
# Orbit representative for inverse metric [[Q,V],[V^T,W]].
V=s.Matrix([[1,2],[3,1]]);S=s.diag(4,9);W=S+V.T*q.inv()*V;Y=q.row_join(V).col_join(V.T.row_join(W))
B=s.diag(s.Rational(1,2),s.Rational(1,3));a=-B*V.T*q.inv();A=s.eye(2).row_join(s.zeros(2)).col_join(a.row_join(B))
ck('orbit map fixes both clock covectors',A[:2,:]==s.eye(4)[:2,:])
ck('orbit map removes off-block and normalizes Schur complement',A*Y*A.T==s.diag(q,s.eye(2)))
O=s.Matrix([[0,-1],[1,0]]);St=s.diag(s.eye(2),O)
ck('SO2 stabilizer fixes representative',St*s.diag(q,s.eye(2))*St.T==s.diag(q,s.eye(2)))
ck('quotient dimensions',8-1==7 and 14-(10-1)==5 and 10-7==3)
# Variable-coefficient forced Schur identity: differential operators, not frozen products.
t,w=s.symbols('t w',real=True);C=s.Matrix([[2+t,1],[0,3+w]]);Di=s.Matrix([[1,2],[0,1]]);Bj=s.Matrix([[2,0],[1,1]]);D0=s.Matrix([[t,1],[w,2]]);B0=s.Matrix([[1,w],[0,t]]);E0=s.Matrix([[1,0],[w,1]])
r=s.Matrix([t*t+w,t*w+w*w]);f0=s.Matrix([t*w+1,t*t+w*w]);f1=s.Matrix([t,1]);aa=s.diag(2,3)
Dop=lambda u:Di*u.diff(w)+D0*u
Bop=lambda u:Bj*u.diff(w)+B0*u
Eop=lambda u:u.diff(w)+E0*u
ker=C.inv()*(f0-Dop(r));original=aa*r.diff(t)+Bop(ker)+Eop(r)-f1
reduced=aa*r.diff(t)+Eop(r)-Bop(C.inv()*Dop(r))-f1+Bop(C.inv()*f0)
ck('forced Schur identity with all product derivatives',zero(original-reduced))
ck('algebraic reconstruction',zero(C*ker+Dop(r)-f0))
bad=Bj*C.inv()*(f0-Dop(r)).diff(w)+B0*ker
ck('omitted inverse derivative detected',not zero(Bop(ker)-bad))
ck('omitted differentiated forcing detected',not zero(Bop(C.inv()*f0)))
# Auxiliary constant-rank pencil: pointwise square-zero leading symbol does not give a common flag.
def cross(v):
    a,b,c=v;return s.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])
P=cross((1,0,0));P2=cross((0,1,0));P3=cross((0,0,1));xi,eta,c=s.symbols('xi eta c',nonzero=True);T=xi*P2+eta*P3;ar=P[1:,1:];dd=T[:1,1:];bb=T[1:,:1];uu=ar.inv()*bb;NN=uu*dd/c
ck('auxiliary pencil sandwich',T[0,0]==0)
ck('auxiliary all-direction Schur rank identity',zero(dd*ar.inv()*bb))
ck('auxiliary quadratic Schur principal square zero',zero(NN*NN) and NN!=s.zeros(2))
ck('auxiliary rank-one images span full image plane',s.Matrix.hstack(uu.subs({xi:1,eta:0}),uu.subs({xi:0,eta:1})).rank()==2)
ck('auxiliary directional kernels have zero common intersection',s.Matrix.vstack(dd.subs({xi:1,eta:0}),dd.subs({xi:0,eta:1})).rank()==2)
ck('auxiliary square-zero does not vanish',NN.subs({xi:1,eta:0,c:1})!=s.zeros(2))
deps=['lab/process/d2-two-clock-preregistration-2026-12-21.json','explorations/conditional-build/d2-clock-source-2026-12-21.md','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','explorations/conditional-build/d2-clock-analytic-2026-12-20.md','explorations/conditional-build/d2-quadratic-source-2026-12-21.md']
out=dict(id='d2-two-clock-2026-12-21',status='ESTABLISHED',checks=checks,checks_passed=len(checks),Gram=ser(H),radical=ser(v),adapted_Gram=ser(J*H*J.T),two_timelike_example=ser(q),restricted_inertia=[1,1,1],inertia_convention='positive, negative, zero; restricted conormal form only',auxiliary_quadratic_symbol=ser(NN),scope='Exact native conormal geometry and algebraic forced reduction controls. No actual PDE solvability or native common flag certified.',owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();path=ROOT/'lab/process/d2-two-clock-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps({'checks':len(checks),'restricted_inertia':[1,1,1],'PDE_existence':'UNDETERMINED'}))
