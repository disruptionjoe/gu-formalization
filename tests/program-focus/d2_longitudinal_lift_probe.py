"""Exact geometry and boundary controls; affine-natural branch proof is in the owner."""
from pathlib import Path
import sys,json,hashlib,itertools
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def ck(name,test):
    assert bool(test),name
    checks.append(name)
def zero(M):return all(s.simplify(x)==0 for x in M)
def run():
    t=s.symbols('t',real=True);N=s.Function('N')(t);b=s.Matrix([s.Function('b'+str(i))(t)for i in range(3)])
    J=s.eye(4);J[0,0]=N
    for i in range(3):J[i+1,0]=b[i]
    eta=s.diag(-1,1,1,1);g=J.T*eta*J;gi=J.inv()*eta*J.inv().T
    ck('flat lapse shift metric',g[0,0]==-N**2+(b.T*b)[0] and g[1:,1:]==s.eye(3))
    ck('Lorentz determinant',s.factor(g.det())==-N**2)
    def der(x,k):return s.diff(x,t)if k==0 else 0*x
    Gamma=[]
    for mu in range(4):
        A=s.Matrix(4,4,lambda a,c:s.simplify(sum(gi[a,d]*(der(g[d,c],mu)+der(g[d,mu],c)-der(g[mu,c],d))/2 for d in range(4))))
        Gamma.append(A)
    G=J.inv()*J.diff(t)
    ck('connection is Jacobian transport',zero(Gamma[0]-G))
    ck('only temporal connection matrix',all(zero(A)for A in Gamma[1:]))
    ck('only column zero',zero(G[:,1:]))
    ck('lapse connection entry',s.simplify(G[0,0]-s.diff(N,t)/N)==0)
    ck('shift connection entries',all(s.simplify(G[i+1,0]-s.diff(b[i],t)+b[i]*s.diff(N,t)/N)==0 for i in range(3)))
    ck('curvature zero',all(zero(der(Gamma[j],i)-der(Gamma[i],j)+Gamma[i]*Gamma[j]-Gamma[j]*Gamma[i])for i,j in itertools.combinations(range(4),2)))
    ys=s.symbols('y0:10');pairs=[(i,j)for i in range(4)for j in range(i,4)];y=s.zeros(4)
    for a,(i,j)in enumerate(pairs):y[i,j]=y[j,i]=ys[a]
    C=G.T*y+y*G;yp=J.inv().T*y*J.inv()
    ck('natural fibre derivative sign',zero(yp.diff(t)+J.inv().T*C*J.inv()))
    ck('wrong fibre sign rejected',not zero(yp.diff(t)-J.inv().T*C*J.inv()))
    # Full tangent map factors as frozen affine tangent times Q.
    L=s.Matrix(10,10,lambda a,k:s.diff(yp[pairs[a][0],pairs[a][1]],ys[k]))
    Q=s.eye(14)
    for a,(i,j)in enumerate(pairs):Q[4+a,0]=-C[i,j]
    actual=s.diag(J,L)
    for a,(i,j)in enumerate(pairs):actual[4+a,0]=s.diff(yp[i,j],t)
    ck('full tangent affine shear factorization',zero(actual-s.diag(J,L)*Q))
    ck('unit shear determinant',Q.det()==1)
    # Four independent infinitesimal metric jets, with all form responses dt-legged.
    for a in range(4):
        gam=s.zeros(4);gam[a,0]=-s.Rational(1,2)if a==0 else 1
        c=gam.T*y+y*gam;dq=s.zeros(14)
        for k,(i,j)in enumerate(pairs):dq[4+k,0]=-c[i,j]
        ck('dt-only response '+str(a),zero(dq[:,1:]) and not zero(dq))
        ck('nilpotent coframe shear '+str(a),dq*dq==s.zeros(14))
    # Pure-normal symbol uses dt wedge w, zero for every Clifford coefficient.
    # Exact first-variation boundary control with y in [0,1].
    # I=1/2 integral (T_y+g_t)^2; v=t*y, w=-y*p_t, compact endpoint p.
    z=s.symbols('z');p=t**2*(1-t)**2;v=t*z;w=-z*s.diff(p,t)
    lhs=-s.integrate(p,(t,0,1))
    flux=s.diff(p,t)*v+s.diff(w,z)*v-s.diff(v,z)*w
    rhs=s.integrate(flux.subs(z,1)-flux.subs(z,0),(t,0,1))
    ck('connection homogeneous control',s.diff(v,z,2)==0 and s.diff(w,z,2)==0)
    ck('mixed boundary Green sign',lhs==rhs==-s.Rational(1,30))
    ck('discarded face fails',lhs!=0)
    ck('reversed Green sign fails',lhs!=-rhs)
    deps=['explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/d2-temporal-response-2026-12-21.md','lab/process/d2-longitudinal-lift-preregistration-2026-12-21.json']
    return dict(outcome='ESTABLISHED',basis_revision='5f48b40a92c2300442013a3106ef91c33caaf230',metric_determinant='-N^2',connection_column=['N_prime/N','b1_prime-b1*N_prime/N','b2_prime-b2*N_prime/N','b3_prime-b3*N_prime/N'],boundary_control=str(lhs),checks=checks,check_count=len(checks),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
    r=run();p=ROOT/'lab/process/d2-longitudinal-lift-certificates.json'
    if '--write'in sys.argv:p.write_text(json.dumps(r,indent=2)+'\n')
    if '--verify'in sys.argv:assert json.loads(p.read_text())==r
    print(json.dumps(r,indent=2))
