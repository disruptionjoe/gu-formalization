#!/usr/bin/env python3
"""Exact descriptor controls; native transfer is the owner's reviewed proof."""
from pathlib import Path
import argparse, hashlib, json
import sympy as S
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-frozen-trace-certificates.json'
DEPS=['explorations/conditional-build/d2-common-functional-2026-12-08.md',
'explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md',
'explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md',
'explorations/conditional-build/wedge-retained-symbol-2026-11-28.md',
'explorations/conditional-build/wedge-coupled-sector-2026-11-28.md',
'explorations/conditional-build/d2-stationary-conjugation-2026-12-19.md',
'explorations/conditional-build/d2-schur-current-2026-12-19.md',
'lab/process/d2-frozen-trace-preregistration-2026-12-19.json']

def compute():
    checks=[]
    def ck(name,condition):
        assert bool(condition),name
        checks.append(name)
    def zero(m): return all(S.cancel(x)==0 for x in m)
    a,b,c,lam,k,t=S.symbols('a b c lam k t', nonzero=True, real=True)
    A=S.Matrix([[0,-1],[1,0]])
    for sig in (1,-1):
        label=f'sign_{sig}'
        H=S.Matrix([[a,-lam,0],[lam,b,-S.I*k],[0,S.I*sig*k,c]])
        det=a*b*c-a*sig*k*k+c*lam*lam
        ck(label+'_determinant',S.expand(H.det()-det)==0)
        F=S.Matrix([[0,sig*k*k/c-b],[a,0]])
        L=S.Matrix([[0,-S.I*sig*k/c]])
        R=S.eye(3)[:,:2];R[2,:]=L
        P=H.diff(lam);Z=H.subs(lam,0)
        ck(label+'_all_rows_reconstruct',zero(P*R*F+Z*R))
        ck(label+'_characteristic',S.cancel((lam*S.eye(2)-F).det()-det/c)==0)
        ck(label+'_total_degree',S.Poly(det,lam,k).total_degree()==2)
        ck(label+'_quadratic_leading_nilpotent',zero(F.diff(k,2)**2))
        mu=a*(sig*k*k/c-b)
        ck(label+'_square_identity',zero(F**2-mu*S.eye(2)))
        ck(label+'_four_normal_jets',all(zero(P*R*F**(j+1)+Z*R*F**j) for j in range(4)))
        ck(label+'_real_fourier_pairing',zero(F.subs(k,-k)-S.conjugate(F)) and zero(L.subs(k,-k)-S.conjugate(L)))
        ck(label+'_both_rate_regimes', (mu.subs({a:2,b:3,c:5,k:7})>0)==(sig==1))
    cs=S.symbols('c0:9', real=True)
    C=S.Matrix(3,3,cs)
    P=S.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
    T=S.Matrix([[0,0,0],[0,0,-1],[0,1,0]])
    H=C+lam*P+S.I*k*T
    D=H[2:3,:2];E=H[:2,2:3];B=C[:2,:2];M=C[2,2]
    F=-A.inv()*(B-E*D/M)
    ck('generic_lower_schur_identity',S.cancel(H.det()-M*(lam*S.eye(2)-F).det())==0)
    ck('generic_lower_total_degree',S.Poly(H.det(),lam,k).total_degree()==2)
    ck('generic_lower_top_coefficient',S.Poly(H.det(),lam).coeff_monomial(lam**2)==M)
    cp=S.Poly(S.cancel((lam*S.eye(2)-F).det()),lam)
    ck('generic_lower_characteristic_weighted_degrees',all(S.Poly(cp.coeff_monomial(lam**(2-j)),k).degree()<=j for j in (1,2)))
    ck('principal_rank_bound',S.expand((lam*P+S.I*k*T).det())==0 and P.rank()==2)
    ck('singular_kernel_rejects_monic_degree',S.Poly(H.det().subs(M,0),lam).degree()<2)
    bad=S.Matrix([[0,k*k],[k,0]])
    ck('nilpotence_alone_insufficient',zero(bad.diff(k,2)**2) and zero(bad**2-k**3*S.eye(2)))
    ck('bad_characteristic_fails_degree',S.Poly((lam*S.eye(2)-bad).det(),lam,k).total_degree()==3)
    N=S.Matrix([[0,k*k],[0,0]])
    ck('nonnormal_polynomial_prefactor_required',zero(N**2) and zero((S.eye(2)+t*N).diff(t)-N*(S.eye(2)+t*N)) and N.eigenvals()=={0:2})
    N3=S.Matrix([[0,1,2],[0,0,3],[0,0,0]])
    D1=S.diag(2,3,5);D2=S.diag(7,11,13)
    ck('interleaved_triangular_termination',zero(N3*D1*N3*D2*N3))
    # Elementary polynomial comparison underlying monic root bound.
    z,Bb=S.symbols('z Bb', positive=True)
    ck('root_geometric_sum',S.expand((z-1)*sum(z**(4-j) for j in range(1,5))-(z**4-1))==0)
    # Heat has a quadratic eigenvalue: it fails the same total-degree hypothesis.
    ck('heat_not_covered',S.Poly(lam-k*k,lam,k).total_degree()==2)
    # For any epsilon>0, exponential decay absorbs a fixed polynomial; check the
    # derivative giving the exact positive maximum x=m/epsilon, not numerical tails.
    x,eps=S.symbols('x eps', positive=True)
    ck('polynomial_absorption_stationary_point',all(S.simplify(S.diff(x**m*S.exp(-eps*x),x).subs(x,S.Integer(m)/eps))==0 for m in (1,3,7)))
    return dict(schema_version=1,scope='Exact finite descriptor controls only; complete native determinant/propagator theorem proved in owner note.',checks=checks,check_count=len(checks),facts={'calibration_determinant':'abc-a*sigma*k^2+c*lambda^2','generic_total_degree':2,'nilpotence_counterexample':'[[0,k^2],[k,0]] squares to k^3 I','native_full_lower_matrix':'retained symbolically in proof; not assembled by this probe'},dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in DEPS},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');args=ap.parse_args();d=compute()
    if args.write: OUT.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
    else: assert json.loads(OUT.read_text())==d,'certificate differs'
    print('PASS',d['check_count'],'exact descriptor and bound controls')
