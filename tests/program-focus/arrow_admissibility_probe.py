#!/usr/bin/env python3
"""Exact small controls for the arrow adapter. Not a full PDE/physical proof."""
from fractions import Fraction as F
from itertools import product
import json
import sympy as s


def run_controls():
    checks = {}
    def check(name, value):
        assert bool(value), name
        checks[name] = True
    mu, u = s.symbols('mu u', positive=True)
    N = s.Matrix([[0, 1], [mu**2, 0]])
    E = s.Matrix([[(u+1/u)/2, (u-1/u)/(2*mu)], [mu*(u-1/u)/2, (u+1/u)/2]])
    check('pair_square', N*N == mu**2*s.eye(2))
    check('finite_time_inverse', s.simplify(E*E.subs(u,1/u)) == s.eye(2))
    check('pair_determinant', s.simplify(E.det()) == 1)
    stable = s.Matrix([1,-mu])
    check('stable_multiplier', s.simplify(E*stable-stable/u) == s.zeros(2,1))
    exact = E.subs({mu:s.Rational(7,4),u:2})
    v = stable.subs(mu,s.Rational(7,4))
    check('actual_hook_halving', exact*v == v/2)
    check('actual_hook_recovery', exact.inv()*(v/2) == v)
    R = s.diag(1,-1)
    check('time_reflection', R*N*R == -N)
    check('boundary_exchange', (s.Matrix([[mu,1]])*stable)[0] == 0 and (s.Matrix([[-mu,1]])*R*stable)[0] == 0)
    N0 = s.Matrix([[0,1],[0,0]]);t=s.symbols('t',real=True)
    check('jordan_inverse', (s.eye(2)+t*N0)*(s.eye(2)-t*N0)==s.eye(2))
    check('jordan_injective', (s.eye(2)+t*N0).det()==1)
    # Calibration: exact finite maps, not a physical erasure or reset implementation.
    points=[F(-1),F(0),F(1),F(2)]
    check('contraction_injective', len({x/2 for x in points})==len(points))
    check('reset_detected', len({F(0) for x in points})<len(points))
    check('projection_detected', len({x for x,y in product(points,repeat=2)})<len(points)**2)
    check('quantizer_collision', int(F(1,4))==int(F(1,2)) and F(1,4)!=F(1,2))
    # A sign-reversing action cannot select a fixed orientation from an invariant flag.
    check('invariant_flag_no_equivariant_selector', all(e != -e for e in [-1,1]))
    signs=list(product([-1,1],repeat=3))
    orbits={min(x,tuple(-a for a in x)) for x in signs}
    check('simultaneous_flip_four_orbits',len(orbits)==4)
    invariants={(x[0]*x[1],x[0]*x[2]) for x in signs}
    check('relative_sign_invariants',len(invariants)==4 and all((x[0]*x[1],x[0]*x[2])==((-x[0])*(-x[1]),(-x[0])*(-x[2])) for x in signs))
    # Signed finite-reference moments are not just one bit (reuses owned Vandermonde mechanism).
    V=s.Matrix([[x**k for x in [1,2,3]] for k in range(3)])
    check('moment_vandermonde',V.det()==2)
    a=s.Matrix([1,1,1]);b=s.Matrix([1,-1,1])
    check('opposite_relative_moments_realizable',V*(V.inv()*a)==a and V*(V.inv()*b)==b)
    check('global_weight_sign_preserves_ratio',(-a[1])/(-a[0])==a[1]/a[0])
    check('relative_weight_changes_ratio',a[1]/a[0] != b[1]/b[0])
    # T110 control: a monotone real score on a finite permutation cycle must be constant.
    cycle=(1,2,0)
    scores=[f for f in product(range(3),repeat=3) if all(f[cycle[i]]>=f[i] for i in range(3))]
    check('finite_cycle_no_strict_monotone',all(len(set(f))==1 for f in scores))
    return {'checks':checks,'count':len(checks),'scope':'Exact finite calibration and consequence checks; packet/PDE/domain and physical transfer are reviewed in the report. No physical deletion or full-theory symmetry certification.'}

if __name__=='__main__':
    print(json.dumps(run_controls(),indent=2))
