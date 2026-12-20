#!/usr/bin/env python3
"""Algebra controls for the native proof; this descriptor is not a native assembly."""
from pathlib import Path
import json,argparse
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-clock-trace-certificates.json'
def compute():
    checks={}
    def ck(n,v):
        assert bool(v),n
        checks[n]=True
    z=s.zeros(3);i=s.eye(3);C=s.Matrix([[0,1,0],[0,0,1],[1,0,0]])
    W=s.BlockMatrix([[i,z,z],[z,z,i],[z,i,z]]).as_explicit();P=s.diag(z,i,-i);G=s.diag(C,C,C);J=W*P;H=(s.eye(9)+G+G**2)/3
    ck('compact_group_invariance',G.T*W*G==W and G**3==s.eye(9))
    ck('average_projection',H**2==H and H.rank()==3)
    ck('average_selfadjoint_W',H.T*W==W*H)
    e=s.ones(3,1);U=s.diag(e,e,e);We=U.T*W*U;Je=U.T*J*U
    ck('fixed_pairing_nondegenerate',We.det()!=0)
    ck('normal_equivariance',P*G==G*P)
    ck('normal_skew_duality',P.T*W+W*P==s.zeros(9))
    ck('zero_semisimple',P.rank()==(P**2).rank()==6)
    ck('restricted_current_radical',Je.rank()==2 and Je[:,0]==s.zeros(3,1))
    Jr=Je[1:,1:];ck('image_current_nondegenerate',Jr.det()!=0 and Jr.T==-Jr)
    D=s.Matrix.vstack(s.eye(2),s.eye(2));B=s.diag(Jr,-Jr)
    ck('doubled_diagonal_isotropic',D.T*B*D==s.zeros(2))
    ck('doubled_diagonal_maximal',D.rank()==2 and B.rank()==4 and (D.T*B).nullspace()==D.columnspace())
    # Kernel reconstruction may use tangential derivatives without changing normal current.
    t,rho=s.symbols('t rho',real=True);r=s.Matrix([s.exp(-t*t),t*s.exp(-t*t)]);R0=s.Matrix([[1+rho,2]]);R1=s.Matrix([[rho,1]])
    q=(R0*r+R1*r.diff(t))[0];v=s.Matrix([q,*r]);w=s.Matrix([q.diff(t),*r.diff(t)])
    ck('reconstructed_normal_current',s.simplify((v.T*Je*w)[0]-(r.T*Jr*r.diff(t))[0])==0)
    # Values at one time do not determine reconstructed kernel values.
    rr=s.Matrix([t,0]);qrr=(R0*rr+R1*rr.diff(t))[0]
    ck('one_time_value_countercontrol',rr.subs(t,0)==s.zeros(2,1) and qrr.subs(t,0)==rho)
    # Changing the pairing destroys the fixed-space conclusion if invariance is omitted.
    Wbad=s.diag(1,-1);S=s.Matrix([[0,1],[1,0]]);u=s.ones(2,1)
    ck('noninvariant_pairing_countercontrol',S.T*Wbad*S!=Wbad and (u.T*Wbad*u)[0]==0)
    # A noncompact isometry can have a degenerate fixed subspace.
    Wn=s.Matrix([[0,0,1],[0,1,0],[1,0,0]]);N=s.Matrix([[0,-1,0],[0,0,1],[0,0,0]]);un=N.nullspace()[0]
    ck('noncompact_fixed_null_countercontrol',N.T*Wn+Wn*N==s.zeros(3) and (un.T*Wn*un)[0]==0)
    # Variable coefficients: full jets agree when the same analytic expression crosses the face.
    f=s.exp(-t*t/(1+rho))/s.sqrt(1+rho);rfield=s.Matrix([f,t*f]);qfield=(R0*rfield+R1*rfield.diff(t))[0]
    ck('derivative_reconstruction',s.simplify(s.diff(qfield,rho)-(R0.diff(rho)*rfield+R0*rfield.diff(rho)+R1.diff(rho)*rfield.diff(t)+R1*rfield.diff(t,rho))[0])==0)
    ck('moving_coefficients_not_frozen',s.simplify(s.diff(qfield,rho)-(R0*rfield.diff(rho)+R1*rfield.diff(t,rho))[0])!=0)
    return dict(id='d2-clock-trace-2026-12-20',status='ESTABLISHED',check_count=len(checks),checks=checks,scope='Auxiliary exact algebra controls; native applicability is the compact-isotropy and actual-solution proof in owner.',native_conclusions=['Normal current on the actual invariant image is nondegenerate','Same Gaussian profile has a unique local two-sided continuation within the inherited Fourier class, with matching jets','Doubled image-current diagonal is pointwise maximal isotropic'],limitations=['No numeric invariant-image dimension computed','No physical Lagrangian admission, positivity or exterior bound','No full real-metric L2 or global trace theorem'])
def main():
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=compute()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d
    print('PASS',d['check_count'],'clock-trace controls')
if __name__=='__main__':main()
