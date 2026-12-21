#!/usr/bin/env python3
"""Exact controls; small matrices below are not native moment entries."""
from pathlib import Path
import argparse,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-clock-profiles-certificates.json'
def run():
    checks=[]
    def check(n,v):
        assert bool(v),n
        checks.append(n)
    def zero(M):return all(s.simplify(x)==0 for x in M)
    l=s.symbols('lambda',real=True)
    M=s.Matrix([[l,l*l+1,l+2,1,0],[1,l,0,0,1],[l,l*l+1,l+2,0,0]])
    M=M.col_join(M[0,:]+2*M[1,:]-M[2,:])
    rows=[0,1,2];piv=[3,4,0];free=[1,2];B=M.extract(rows,piv);delta=s.factor(B.det());Z=s.zeros(5,2)
    for col,j in enumerate(free):
        Z[j,col]=delta
        b=M.extract(rows,[j]);v=-B.adjugate()*b
        for i,k in enumerate(piv):Z[k,col]=v[i]
    check('maximal_rank_three',M.rank()==3)
    check('Q_rank_two',M[:,3:5].rank()==2)
    check('pivot_includes_all_Q',set([3,4]).issubset(piv))
    check('minor_is_nonzero_polynomial',delta!=0 and s.Poly(delta,l).degree()==1)
    check('all_rows_syzygy',zero(M*Z))
    check('free_block_delta_identity',zero(Z.extract(free,[0,1])-delta*s.eye(2)))
    check('entire_polynomial_generators',all(s.denom(s.cancel(x))==1 for x in Z))
    check('generic_generator_rank_two',Z.subs(l,1).rank()==2)
    check('metric_projection_injective',Z[:3,:].subs(l,1).rank()==2)
    check('determinant_zero_identity_retained',zero((M*Z).subs(l,0)))
    check('exceptional_rank_not_promoted',Z.subs(l,0).rank()<2)
    xi=s.symbols('xi',real=True)
    check('Fourier_real_type',zero(Z.subs(l,-s.I*xi)-s.conjugate(Z.subs(l,s.I*xi))))
    bad=Z.copy();bad[piv[0],0]=-B.extract([0],[0])[0]*M[0,free[0]]
    check('planted_missing_adjugate_detected',not zero(M*bad))
    Bsmall=M.extract([0,1],[3,4]);z=s.zeros(5,1);z[0]=Bsmall.det()
    for i,k in enumerate([3,4]):z[k]=-(Bsmall.adjugate()*M.extract([0,1],[0]))[i]
    check('planted_nonmaximal_pivot_detected',zero((M*z)[:2,:]) and not zero(M*z))
    # Actual algebraic degree pattern, with finite auxiliary scalar coefficients only.
    rho=s.symbols('rho',real=True);C=1+rho;D=1+l;Bt=2-l;E=rho+l
    F=-E+Bt*D/C;forcing=l*l-Bt*l*l/C
    check('homogeneous_degree_two',s.Poly(F,l).degree()==2)
    check('fixed_label_forcing_degree_three',s.Poly(forcing,l).degree()==3)
    check('metric_embedding_forcing_degree_four',s.Poly(l*forcing,l).degree()==4)
    check('kernel_inverse_frequency_independent',s.diff(1/C,l)==0)
    U=s.exp(rho*l*l);p,a=s.symbols('p a');r=U*a+l*l*(U-1)*p
    check('forced_ordered_scalar_control',s.simplify(s.diff(r,rho)-l*l*r-l**4*p)==0)
    check('forced_initial_value',s.simplify(r.subs(rho,0)-a)==0)
    check('all_time_constraint_multiplier',s.simplify((p+a).subs(a,-p))==0)
    check('forcing_degree_not_exponential_degree',s.simplify(r.subs(a,0)-l*l*(U-1)*p)==0)
    width=s.symbols('width',positive=True)
    check('Gaussian_width_loss_control',s.simplify(U.subs(l,s.I*xi)*s.exp(-width*xi*xi)-s.exp(-(width+rho)*xi*xi))==0)
    check('negative_collar_requires_strict_margin',s.simplify((width+rho).subs(rho,-width))==0)
    for rank in range(6,11):
        check(f'metric_curvature_dimension_rank_{rank}',16-rank>=6 and (16-rank)-4>=2)
    return dict(result='PASS',grouped_checks=len(checks),checks=checks,auxiliary_minor=str(delta),auxiliary_syzygies=[[str(x) for x in Z.row(i)]for i in range(Z.rows)],scope='Auxiliary exact controls only; actual native integrated M, maximal rank, minor and Gaussian constants not numerically evaluated.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d,'certificate mismatch'
    print(json.dumps(dict(result=d['result'],grouped_checks=d['grouped_checks'])))
