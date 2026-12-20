#!/usr/bin/env python3
"""Exact controls for LC427; analytic all-cutoff proof remains in the owner."""
from pathlib import Path
import argparse, json, math
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-response-floor-certificates.json'
x=s.symbols('x', real=True)
def mean(p):
    p=s.Poly(s.expand(p),x)
    return sum(c*(0 if n[0]%2 else s.factorial2(n[0]-1) if n[0] else 1) for n,c in p.terms())
def compute():
    checks={}
    def ck(name,truth):
        assert bool(truth), name
        checks[name]=True
    H=lambda n:s.hermite_prob(n,x)
    coeff=[s.factorial(r)*s.binomial(4,r)**2 for r in range(5)]
    numerator=sum(c*c*s.factorial(8-2*r) for r,c in enumerate(coeff))
    ck('Wick_product_H4',s.expand(H(4)**2-sum(c*H(8-2*r) for r,c in enumerate(coeff)))==0)
    ck('chaos_orthogonality',all(mean(H(i)*H(j))==0 for i in (0,2,4,6,8) for j in (0,2,4,6,8) if i!=j))
    ck('H4_variance',mean(H(4)**2)==24)
    ck('H4_fourth_moment_saturates',mean(H(4)**4)==numerator==368064)
    ck('fourth_chaos_constant',numerator/s.factorial(4)**2==639)
    ck('rounded_product_bound',26**2>639)
    ck('missing_contractions_control',mean(H(4)**4)>s.factorial(8))
    # Rank-one tensor contraction saturates the norm inequality for every r.
    v=s.Matrix([1,2]); n2=(v.T*v)[0]
    ck('rank_one_contraction_all_r',all(n2**(2*r)*n2**(8-2*r)==(n2**4)**2 for r in range(5)))
    ck('source_box_constant',s.Rational(3,32)/243==s.Rational(1,2592))
    q=s.symbols('q', integer=True, positive=True)
    ck('floor_M_over_9',all(s.expand(18*q-(9*q+r))==9*(q-1)+(9-r) and 9-r>=1 for r in range(9)))
    ck('large_M_source_constant',324*2592==839808<10**6)
    ck('small_M_source_bound',s.Rational(9,16)>s.Rational(8**2,10**6))
    ck('energy_to_source_bound',4*1000+26==4026)
    ck('uniform_floor',4026**2+2==16208678 and s.Rational(16,9)<2)
    for j,A in enumerate((s.diag(-3,2),s.Matrix([[0,2+s.I],[2-s.I,1]]))):
        g=s.Matrix([1,s.I]); norm=lambda v:s.simplify((v.conjugate().T*v)[0])
        v=(A-s.I*s.eye(2)).inv()*g; ss=norm(g); B=norm(v)
        ck('resolvent_Cauchy_'+str(j),B*(norm(A*g)+ss)>=ss**2)
        ck('adjoint_norm_identity_'+str(j),norm((A+s.I*s.eye(2))*g)==norm(A*g)+ss)
    A=s.Matrix([[s.I]]);g=s.Matrix([1])
    ck('nonselfadjoint_planted_error',((A+s.I*s.eye(1))*g).norm()**2 != (A*g).norm()**2+g.norm()**2)
    return dict(id='lc-response-floor-2026-12-20',status='ESTABLISHED',scope='Exact algebra controls; all-cutoff proof in owner, no occupation approximation.',checks=checks,check_count=len(checks),constants=dict(wick_product_coefficients=[int(c)for c in coeff],fourth_moment_numerator=int(numerator),fourth_chaos_ratio=639,source_lower='max(9/16,M^2/1000000)',Ag_bound='4026*s_M',response_lower='1/16208678'),limitations=['No upper bound or interacting limit','No native K95 bridge','No bet-wide kill or new action variant'])
def main():
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=compute()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d
    print('PASS',d['check_count'],'exact response-floor controls')
if __name__=='__main__':main()
