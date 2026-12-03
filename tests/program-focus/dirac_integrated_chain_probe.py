#!/usr/bin/env python3
"""Finite exact certificates; native identities are distinguished from controls.
No global domain, physical energy or complete Dirac-chain theorem is tested.
"""
from pathlib import Path
import hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def check(name, value, scope):
    assert bool(value), name
    checks.append({'name':name,'pass':True,'scope':scope})
def zero(m): return all(s.simplify(x)==0 for x in m)
# Abstract all-lower canonical identity. This fixture is not native geometry.
P=s.diag(s.Matrix([[0,-2],[2,0]]),s.Matrix([[0,-2],[2,0]]))
M=s.Matrix([[1,0,0],[0,0,0],[0,1,0],[0,0,0]])
R=P.inv()*M
check('P skew',P.T==-P,'canonical control')
check('source isotropy',zero(M.T*R),'canonical control')
w=s.Matrix(s.symbols('w:4')); wd=s.Matrix(s.symbols('wd:4'))
q=s.Matrix(s.symbols('q:3')); qd=s.Matrix(s.symbols('qd:3'))
v=w-R*q; vd=wd-R*qd
lhs=(v.T*P*vd)[0]/2+(v.T*M*qd)[0]
rhs=(w.T*P*wd)[0]/2+((wd.T*M*q)[0]+(w.T*M*qd)[0])/2
check('canonical shift with exact boundary derivative',s.expand(lhs-rhs)==0,'canonical control')
# Nonzero couplings, kernel and direct Hessian; every term in D participates.
k=s.symbols('k', nonzero=True)
Crr=s.Matrix([[k+2,1,2,3],[1,k+4,5,6],[2,5,k+6,7],[3,6,7,k+8]])
Ckr=s.Matrix([[1,2,3,4],[2,3,5,7]])
Ckk=s.Matrix([[k+1,2],[2,k+3]])
Br=s.Matrix([[1,2,3],[4,5,6],[7,8,10],[11,13,17]])
Bk=s.Matrix([[2,3,5],[7,11,13]])
A=s.Matrix([[2,1,3],[1,5,4],[3,4,7]])
n=s.Matrix(s.symbols('n:2'))
V=((v.T*Crr*v)[0]+(n.T*Ckk*n)[0]+2*(n.T*Ckr*v)[0])/2+(v.T*Br*q)[0]+(n.T*Bk*q)[0]+(q.T*A*q)[0]/2
D2=Bk-Ckr*R; d=Ckr*w+D2*q
ns=-Ckk.inv()*d
check('kernel equation reconstruction',zero(s.Matrix([s.diff(V,x) for x in n]).subs(dict(zip(n,ns)), simultaneous=True)),'all-lower control')
Veff=s.expand(V.subs(dict(zip(n,ns)), simultaneous=True))
D=A+R.T*Crr*R-R.T*Br-Br.T*R-D2.T*Ckk.inv()*D2
check('full secondary Hessian formula',zero(s.hessian(Veff,q)-D),'all-lower control')
check('omitting kernel subtraction is detected',not zero(s.hessian(Veff,q)-(D+D2.T*Ckk.inv()*D2)),'planted omission control')
check('omitting mixed lower terms is detected',not zero(s.hessian(Veff,q)-(D+R.T*Br+Br.T*R)),'planted omission control')
# Actual native BH3 formula, derived from mixed-Ricci components and fibre metric.
native=[]
for spatial in (2,3):
    coords=[(i,j) for i in range(spatial) for j in range(i,spatial)]
    h=s.symbols('h:'+str(len(coords)))
    H=s.zeros(spatial)
    for (i,j),x in zip(coords,h): H[i,j]=x; H[j,i]=x
    b=s.Rational(2); cs=[s.Rational(1)]*spatial; clock=-1/b
    Ds=[[(b-cs[j])*H[a,j]/(2*b) for j in range(spatial)] for a in range(spatial)]
    ricci_norm=-sum(Ds[a][j]**2/(b*cs[a]*cs[j]) for a in range(spatial) for j in range(spatial))
    source_norm=-ricci_norm
    rnorm=-source_norm/(4*clock)
    W=s.hessian(rnorm,h)/2
    expected=s.diag(*[s.Rational(1 if i==j else 2,64) for i,j in coords])
    check(f'{spatial} spatial native Gram',W==expected,'native mixed-Ricci and retained-symbol identities')
    check(f'{spatial} spatial full rank',W.rank()==len(coords),'native point witness')
    trace={x:1 if i==j else 0 for (i,j),x in zip(coords,h)}
    check(f'{spatial} spatial trace norm',rnorm.subs(trace)==s.Rational(spatial,64),'native point witness')
    b0=s.Rational(1)
    source0=sum(((b0-cs[j])*H[a,j]/(2*b0))**2/(b0*cs[a]*cs[j]) for a in range(spatial) for j in range(spatial))
    rnorm0=-source0/(4*(-1/b0))
    check(f'{spatial} spatial conformal-support zero',source0==0 and zero(s.hessian(rnorm0,h)),'rank-loss control at y=g')
    native.append({'base_dimension':spatial+1,'spatial_rank':W.rank(),'Gram_diagonal':[str(x) for x in W.diagonal()],'trace_value':str(rnorm.subs(trace))})
# Integrated momentum: same Q at both fibre nodes, independent v.
M2=2*M; v2=s.Matrix(s.symbols('z:4'))
alpha,beta=s.symbols('alpha beta',positive=True)
kin=alpha*(v.T*M*qd)[0]+beta*(v2.T*M2*qd)[0]
check('one shared integrated metric momentum',zero(s.Matrix([s.diff(kin,x) for x in qd])-(alpha*M.T*v+beta*M2.T*v2)),'integration control')
W1=R.T*R; W2=(2*R).T*(2*R)
check('positive finite quadrature preserves spatial rank',(2*W1+3*W2)[:2,:2].det()!=0,'integration control')
check('signed cancellation can erase rank',zero(4*W1-W2),'outside-positive-class control')
check('zero boundary must be transported',not zero(R*s.Matrix([1,0,0])),'boundary control')
# Any E: no assumption of commuting secondary constraints.
Ds=s.Matrix([[2,1],[1,3]]); E=s.Matrix([[0,7],[-7,0]]); Z=s.zeros(2)
block=Ds.row_join(Z) # overwritten explicitly
block=Z.row_join(Ds).col_join((-Ds).row_join(E))
inv=(Ds.inv()*E*Ds.inv()).row_join(-Ds.inv()).col_join(Ds.inv().row_join(Z))
check('second-class subblock inverse',block*inv==s.eye(4),'abstract block lemma')
# Residual acceleration equation, with all cross blocks nonzero.
Dnum=D.subs(k,11); Dss=Dnum[:2,:2]; Dst=Dnum[:2,2:]; Dts=Dnum[2:,:2]; Dtt=Dnum[2:,2:]
p=s.Matrix(s.symbols('p:3')); ell=s.Matrix(s.symbols('ell:3')); theta=s.Matrix([s.symbols('theta')])
qs=Dss.inv()*(p[:2,0]-ell[:2,0]-Dst*theta)
Xi=Dtt-Dts*Dss.inv()*Dst
res=p[2:,0]-ell[2:,0]-Dts*qs-Dtt*theta
expected=p[2:,0]-ell[2:,0]-Dts*Dss.inv()*(p[:2,0]-ell[:2,0])-Xi*theta
check('four-row successor Schur pattern',zero(res-expected),'finite smaller residual control')
paths=['explorations/conditional-build/wedge-retained-symbol-2026-11-28.md','explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md','explorations/conditional-build/wedge-mixed-symbol-2026-11-28.md']
out={'status':'PASS','checks':checks,'check_count':len(checks),'native_point_results':native,'ceiling':'Finite algebra and native point identities only; no boundary-value phase space, complete Dirac classification or positivity theorem.','dependency_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(ROOT/'lab/process/dirac-integrated-chain-certificates.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS {len(checks)} exact checks')
