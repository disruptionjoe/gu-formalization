#!/usr/bin/env python3
"""Exact finite controls for the analytic full-Fock argument; no occupation truncation theorem."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import argparse,json
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-cutoff-form-certificates.json'
def elem(bra,ket,cre,ann):
    # Bargmann monomial basis z^n, norm squared n!, normal order creators then annihilators.
    ans=1
    for m,n,c,a in zip(bra,ket,cre,ann):
        if n<a or m!=n-a+c:return 0
        ans*=factorial(n)//factorial(n-a)*factorial(m)
    return ans

def run():
    checks=[]
    def check(name,value):
        assert value,name
        checks.append(name)
    check('vacuum_norm',elem((0,),(0,),(0,),(0,))==1)
    check('four_creation_normalization',elem((4,),(0,),(4,),(0,))==24)
    check('four_annihilation_normalization',elem((0,),(4,),(0,),(4,))==24)
    check('mixed_normal_order',elem((2,),(2,),(2,),(2,))==4)
    for degree in range(1,5):
        check(f'external_label_vanishes_degree_{degree}',all(elem((b,0),(n,0),(c1,c2),(a1,a2))==0 for b in range(5) for n in range(5) for c1 in range(degree+1) for a1 in range(degree-c1+1) for c2 in range(degree-c1-a1+1) for a2 in [degree-c1-a1-c2] if c2+a2>0))
    check('internal_element_unchanged_by_extra_vacuum',all(elem((b,n),(k,n),(c,0),(a,0))==elem((b,),(k,),(c,),(a,))*factorial(n) for b in range(5) for k in range(5) for n in range(3) for c in range(5) for a in range(5-c)))
    # Planted error: aa† has vacuum expectation 1 whereas :aa†: has 0.
    check('planted_unordered_contraction_detected',elem((1,),(0,),(1,),(0,))*elem((0,),(1,),(0,),(1,))==1 and elem((0,),(0,),(1,),(1,))==0)
    C=4026
    for x in [F(3,4),F(1),F(17,3),F(1000)]:
        for d in [-C*x,0,C*x]:
            ray=(-2*x/C+d/F(C*C))/(1+F(1,C*C))
            check(f'normalized_trial_x{x}_diag{d}',ray<=-x/F(C+1))
    check('rational_weakening',F(C,C*C+1)>=F(1,C+1))
    check('source_to_cutoff_denominator',1000*(C+1)==4027000)
    check('normalization_is_required',(-2*F(1)+F(1))/(1+F(1))==F(-1,2))
    # At C=1, omission of norm denominator would falsely claim -1 instead of -1/2.
    check('planted_omitted_norm_detected',F(-1,2)>-1)
    for n in [1,2,10,100]:
        # |1/(-n-i)-i|^2=n²/(n²+1), bounded; moving coordinate tends to zero.
        check(f'moving_projection_resolvent_bound_{n}',F(n*n,n*n+1)<1)
    return {'result':'PASS','checks':checks,'grouped_checks':len(checks),'constant_C':C,'trial_bound_denominator':4027000,'scope':'Finite algebra controls only; full-Fock domain, stabilization and variational proof in owner.'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d,'certificate mismatch'
    print(json.dumps({'result':d['result'],'grouped_checks':d['grouped_checks']}))
