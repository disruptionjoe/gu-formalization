#!/usr/bin/env python3
"""Exact canonical/Clifford controls; analytic and source bridges are reviewed prose."""
from pathlib import Path
import argparse, hashlib, json, sys
import sympy as s
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'lab/process/observer-polarization-certificates.json'

def build():
    checks=[]
    def ck(name, test):
        assert test, name
        checks.append(name)
    def zero(A): return A.applyfunc(lambda x:s.trigsimp(s.expand(x)))==s.zeros(*A.shape)
    # Actual Ostrogradsky variables for L=k/2(q''+w²q)², not an imposed norm.
    w,k=s.symbols('w k', nonzero=True, real=True)
    Om=s.zeros(4); Om[:2,2:]=s.eye(2); Om[2:,:2]=-s.eye(2)
    q,v,p0,p1=s.symbols('q v p0 p1', real=True)
    coords=s.Matrix([q,v,p0,p1]); H=p0*v+p1*p1/(2*k)-w*w*p1*q
    M=s.Matrix([[0,1,0,0],[-w*w,0,0,1/k],[0,0,0,w*w],[0,0,-1,0]])
    ck('action Hamilton equations', Om*s.Matrix([s.diff(H,x) for x in coords])==M*coords)
    ck('Hamiltonian form conserved',zero(M.T*Om+Om*M))
    L=s.eye(4)[:,:2]; V=s.eye(4)[:,2:]
    ck('first shell maximal isotropic',L.rank()==2 and zero(L.T*Om*L))
    ck('first shell invariant',zero((M*L)[2:,:]))
    ck('first shell pairs with generalized directions',L.T*Om*V==s.eye(2))
    ck('configuration-view kernel is Lagrangian',zero(V.T*Om*V))
    ck('configuration-view not autonomously closed',M[:2,2:]!=s.zeros(2))
    B=s.simplify(M*M+w*w*s.eye(4))
    ck('nontrivial Jordan defect',B!=s.zeros(4) and zero(B*B))
    # Ordinary harmonic oscillator calibrates the positive stationary case.
    O2=s.Matrix([[0,1],[-1,0]]); A=s.Matrix([[0,1],[-w*w,0]])
    Gh=s.diag(w*w,1)
    ck('ordinary oscillator positive conserved form',zero(A.T*Gh+Gh*A))
    Josc=-A/s.Abs(w)
    ck('ordinary oscillator positive compatible normalization',zero(Josc*Josc+s.eye(2)) and zero(s.simplify(O2*Josc-s.diag(s.Abs(w),1/s.Abs(w)))))
    ck('ordinary oscillator no repeated-root defect',zero(A*A+w*w*s.eye(2)))
    # Full canonical symplectic evolution of the repeated-root model at w=k=1.
    t=s.symbols('t',real=True); M1=M.subs({w:1,k:1})
    defect=M1*M1+s.eye(4); sem=M1+M1*defect/2; nil=-M1*defect/2
    U=(s.cos(t)*s.eye(4)+s.sin(t)*sem)*(s.eye(4)+t*nil)
    Ui=(s.eye(4)-t*nil)*(s.cos(t)*s.eye(4)-s.sin(t)*sem)
    J0=-Om; Jt=U*J0*Ui; Gt=Om*Jt
    ck('transport solves actual generator',zero(s.diff(U,t)-M1*U))
    ck('transport symplectic',zero(U.T*Om*U-Om))
    ck('moving compatible complex square',zero(Jt*Jt+s.eye(4)))
    ck('moving compatible complex symplectic',zero(Jt.T*Om*Jt-Om))
    ck('transport inverse',zero(U*Ui-s.eye(4)))
    ck('moving positive form is pullback',zero(Gt-Ui.T*Ui))
    ck('moving form conservation',zero(s.diff(Gt,t)+M1.T*Gt+Gt*M1))
    ck('fixed positive complex choice not invariant',M1*J0-J0*M1!=s.zeros(4))
    a,b=s.symbols('a b',positive=True)
    Ga=s.diag(a,b,1/a,1/b); Ja=-Om*Ga
    ck('unselected positive complex family',zero(Ja*Ja+s.eye(4)) and zero(Ja.T*Om*Ja-Om))
    # Stationary positivity obstruction on the exact nonzero nilpotent chain.
    x,y,z=s.symbols('x y z',real=True); N=s.Matrix([[0,1],[0,0]])
    GN=s.Matrix([[x,z],[z,y]])
    ck('Jordan stationary metric forces null first vector',N.T*GN+GN*N==s.Matrix([[0,x],[x,2*z]]))
    # Actual 128-spinor Jordan-Wigner K95 convention from the owned J/H result.
    X=s.SparseMatrix([[0,1],[1,0]]); Y=s.SparseMatrix([[0,-s.I],[s.I,0]]); Z=s.diag(1,-1)
    gam=[]
    for j in range(7):
        for pa in (X,Y):
            gam.append(s.SparseMatrix(s.kronecker_product(*([Z]*j+[pa]+[s.eye(2)]*(6-j)))))
    for j in range(9,14): gam[j]=s.I*gam[j]
    E=s.SparseMatrix(s.eye(128)); C=E
    for j in [1,3,5,7,10,12]: C=C*gam[j]
    K=s.I*E
    for j in range(9,14): K=K*gam[j]
    ck('native quaternionic square',C*C.conjugate()==-E)
    ck('native auxiliary antiunitary',C.H*C==E)
    ck('native H Hermitian involution',K.H==K and K*K==E)
    ck('native J reverses H',C*K.conjugate()==-K*C)
    for j,g in enumerate(gam): ck('native real Clifford intertwiner '+str(j),C*g.conjugate()==g*C)
    ck('native beta symmetric not alternating',(C.H*K).T==C.H*K and C.H*K!=s.zeros(128))
    sample=gam[2]+s.I*gam[3]*gam[10]
    tau=lambda T:C*T.conjugate()*C.inv()
    ck('native End spinor induced map squares plus one',tau(tau(sample))==sample)
    def realify(T):
        return s.BlockMatrix([[s.re(T),-s.im(T)],[s.im(T),s.re(T)]]).as_explicit().as_immutable()
    # Im(v†Hw) in real coordinates; J is real-linear, not complex-linear.
    HR=realify(K); I0=s.BlockMatrix([[s.zeros(128),-s.eye(128)],[s.eye(128),s.zeros(128)]]).as_explicit()
    conj=s.diag(*([1]*128+[-1]*128)); JR=realify(C)*conj; Omega=-HR*I0
    ck('native ImH symplectic',Omega.T==-Omega and Omega*Omega==-s.eye(256))
    ck('native J symplectic on realification',JR.T*Omega*JR==Omega)
    gJ=Omega*JR
    ck('native OmegaJ symmetric involution',gJ.T==gJ and gJ*gJ==s.eye(256))
    ck('native OmegaJ balanced inertia',s.trace(gJ)==0 and I0.T*gJ*I0==-gJ)
    ck('native I and J anticommute',I0*JR+JR*I0==s.zeros(256))
    # Positive C-type control exists, but fails an admitted noncompact generator.
    ck('native C0 H gives positive auxiliary norm',K*K==E)
    boost=gam[4]*gam[10]
    ck('native mixed boost H-skew',boost.H*K+K*boost==s.zeros(128))
    ck('native mixed boost real plusminus eigenvalues',boost.H==boost and boost*boost==E and s.trace(boost)==0)
    ck('native C0 not mixed-boost invariant',K*boost-boost*K!=s.zeros(128))
    # Exact two-dimensional H-unitary transport control; no rule is adopted.
    h=s.diag(1,-1); B2=s.Matrix([[0,1],[1,0]])
    U2=s.cosh(t)*s.eye(2)+s.sinh(t)*B2
    Ct=s.simplify(U2*h*U2.inv()); G=s.simplify(h*Ct)
    ck('moving C involution',zero(Ct*Ct-s.eye(2)))
    ck('moving C H selfadjoint',zero(Ct.T*h-h*Ct))
    ck('moving C positive pullback',zero(G-U2.inv().T*U2.inv()))
    ck('moving C transports with generator',zero(s.diff(Ct,t)-B2*Ct+Ct*B2))
    deps=['explorations/conditional-build/source-layer-state-closure-2026-11-28.md',
          'explorations/conditional-build/source-action-dynamics-and-continuation-2026-11-25.md',
          'explorations/conditional-build/joint-view-cover-2026-11-29.md',
          'explorations/conditional-build/k2124-moving-positive-polarization-2026-10-27.md']
    return {'status':'PASS','checks':len(checks),'check_names':checks,
            'native_OmegaJ_inertia':[128,128], 'residual_phase_dimension':4,'first_shell_dimension':2,
            'claim_ceiling':'Exact action/finite Clifford controls; source observer selection, PDE domains and interacting quantum theory not certified.',
            'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build()
    if a.write: OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify: assert d==json.loads(OUT.read_text())
    print(json.dumps({'status':d['status'],'checks':d['checks']}))
