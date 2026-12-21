#!/usr/bin/env python3
"""Exact transport and spectral controls, not an evaluation of native moment maps."""
from pathlib import Path
import argparse,json,itertools
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-clock-spatial-certificates.json'
def run():
    checks=[]
    def check(n,v):
        assert bool(v),n
        checks.append(n)
    def zero(m):return all(s.simplify(x)==0 for x in m)
    eta=s.diag(-1,1,1,1);ell=s.Matrix([[1,0,0,0]]);y=s.diag(-1,4,9,16)
    directions=[s.Matrix([s.Rational(1,3),0,0]),s.Matrix([s.Rational(1,5),s.Rational(1,7),s.Rational(1,9)])]
    betas=[]
    for j,z in enumerate(directions):
        q=(z.T*z)[0];g=(1+q)/(1-q);beta=2*z/(1+q);betas.append(beta)
        A=s.zeros(4);A[0,0]=g
        for i in range(3):A[0,i+1]=A[i+1,0]=2*z[i]/(1-q)
        A[1:4,1:4]=s.eye(3)+2*z*z.T/(1-q)
        n=s.Matrix([[1,*beta]])
        check(f'Lorentz_{j}',zero(A.T*eta*A-eta))
        check(f'proper_orientation_{j}',A.det()==1 and g>0)
        check(f'phase_rescaling_{j}',zero(ell*A/g-n))
        check(f'timelike_direction_{j}',(n*eta*n.T)[0]<0)
        yy=A.inv().T*y*A.inv()
        check(f'normal_pullback_{j}',s.simplify(-(ell*yy.inv()*ell.T)[0]+g*g*(n*y.inv()*n.T)[0])==0)
        check(f'parameter_normal_stays_positive_{j}',-(n*y.inv()*n.T)[0]>0)
    xi,b1,b2,b3=s.symbols('xi b1 b2 b3',real=True);b=s.Matrix([b1,b2,b3]);k=s.Matrix([xi,xi*b1,xi*b2,xi*b3])
    check('frequency_Jacobian',s.factor(k.jacobian([xi,b1,b2,b3]).det())==xi**3)
    check('opposite_frequency_same_direction',zero(k.subs(xi,-xi)+k))
    check('zero_frequency_degeneracy_not_ignored',k.jacobian([xi,b1,b2,b3]).subs(xi,0).det()==0)
    # Curvature symbol in symmetric coefficient basis, actual four-tensor algebra.
    pairs=list(itertools.combinations_with_replacement(range(4),2));forms=[]
    for a,c in pairs:
        p=s.zeros(4);p[a,c]=1;p[c,a]=1;forms.append(p)
    antis=list(itertools.combinations(range(4),2))
    def curv(n,p):
        return s.Matrix([s.Rational(1,2)*(n[c]*n[bb]*p[a,d]+n[d]*n[a]*p[bb,c]-n[c]*n[a]*p[bb,d]-n[d]*n[bb]*p[a,c]) for a,bb in antis for c,d in antis])
    for j,beta in enumerate([s.zeros(3,1)]+betas):
        n=s.Matrix([1,*beta]);R=s.Matrix.hstack(*(curv(n,p) for p in forms));G=s.zeros(10,4)
        for v in range(4):
            e=s.eye(4)[:,v];p=n*e.T+e*n.T
            for row,(a,c) in enumerate(pairs):G[row,v]=p[a,c]
        check(f'curvature_rank6_{j}',R.rank()==6)
        check(f'gauge_kernel_dimension4_{j}',G.rank()==4 and zero(R*G))
    l,t=s.symbols('lambda beta',real=True)
    M=s.Matrix([[1,l,t,1,0],[t,1,l,0,1],[l,l*l+1,l+t,0,0]])
    rows=[0,1,2];piv=[3,4,0];free=[1,2];B=M.extract(rows,piv);d=B.det();Z=s.zeros(5,2)
    for col,j in enumerate(free):
        Z[j,col]=d;v=-B.adjugate()*M.extract(rows,[j])
        for i,h in enumerate(piv):Z[h,col]=v[i]
    check('direction_dependent_syzygy',zero(M*Z))
    check('fixed_real_witness_all_directions',s.simplify(d.subs(l,1))==1)
    check('real_type_with_beta_fixed',zero(Z.subs(l,-s.I*xi)-s.conjugate(Z.subs(l,s.I*xi))))
    # Fixed-domain versus moving-domain integrals: scalar guard, not native density.
    yy,shift=s.symbols('y shift',real=True)
    fixed=s.integrate(yy+shift,(yy,0,1));moving=s.integrate(yy+shift,(yy,-shift,1-shift))
    check('fixed_domain_response_changes',s.diff(fixed,shift)==1)
    check('planted_moving_domain_shortcut_detected',s.simplify(fixed-moving)==shift)
    for r in range(6,11):check(f'channel_bounds_rank_{r}',16-r>=6 and 16-r-4>=2)
    return dict(result='PASS',grouped_checks=len(checks),checks=checks,frequency_jacobian='xi^3',curvature_rank=6,gauge_kernel_dimension=4,scope='Exact auxiliary Lorentz/symbol/integration/syzygy controls; native moment map, maximal rank and Gaussian constants not evaluated.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d,'certificate mismatch'
    print(json.dumps(dict(result=d['result'],grouped_checks=d['grouped_checks'])))
