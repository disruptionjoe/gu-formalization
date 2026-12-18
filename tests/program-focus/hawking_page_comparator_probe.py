#!/usr/bin/env python3
"""Exact LITERATURE/reference controls; not a new GU action or thermal model.
Run with SymPy. Prints deterministic JSON; no repository writes by default.
"""
import json
import sympy as s


def main():
    checks = []
    def equal(name, actual, expected):
        assert s.simplify(actual - expected) == 0, name
        checks.append(name)
    x, y, a, d, g, c = s.symbols('x y a d g c', real=True)
    # Reference elimination, d nonzero. A negative d is stationary elimination,
    # not minimization of a bounded hidden-sector energy.
    V = a*x**2 + d*y**2 + 2*g*x**2*y + c*x**4
    ys = -g*x**2/d
    equal('hidden_stationarity', s.diff(V,y).subs(y,ys), 0)
    reduced = s.expand(V.subs(y,ys))
    equal('quartic_correction', reduced, a*x**2+(c-g**2/d)*x**4)
    equal('positive_hidden_downward', (-g**2/d).subs({g:2,d:1}), -4)
    equal('negative_hidden_upward', (-g**2/d).subs({g:2,d:-1}), 4)
    equal('no_coupling_no_shift', (-g**2/d).subs(g,0), 0)
    # Fixed polynomial reference normal form, NOT a proposed GU action.
    F = a*x**2-x**4+x**6
    first, second = s.diff(F,x), s.diff(F,x,2)
    equal('stationary_polynomial', first, 2*x*(a-2*x**2+3*x**4))
    equal('birth_stationarity', first.subs({a:s.Rational(1,3),x:1/s.sqrt(3)}),0)
    equal('birth_hessian', second.subs({a:s.Rational(1,3),x:1/s.sqrt(3)}),0)
    equal('birth_value_not_equal_to_origin', F.subs({a:s.Rational(1,3),x:1/s.sqrt(3)}),s.Rational(1,27))
    equal('coexistence_stationarity',first.subs({a:s.Rational(1,4),x:1/s.sqrt(2)}),0)
    equal('coexistence_equal_values',F.subs({a:s.Rational(1,4),x:1/s.sqrt(2)}),0)
    equal('coexistence_nonzero_hessian',second.subs({a:s.Rational(1,4),x:1/s.sqrt(2)}),2)
    equal('origin_still_stable_at_coexistence',second.subs({a:s.Rational(1,4),x:0}),s.Rational(1,2))
    equal('origin_hessian_loss',second.subs({a:0,x:0}),0)
    # Finite diagnostic closure inspired by P^2 b=4q b, not full D2.
    q,k,z,H,A = s.symbols('q k z H A', nonzero=True)
    P=s.Matrix([[0,4*q],[1,0]]); W=s.diag(H,-4*q*H)
    E=k*s.eye(2)+z*P
    M=s.Matrix([0,z**3]); N=s.Matrix([[0,4*q*H*z**3]])
    full=s.Matrix([[A,0,4*q*H*z**3],[0,k,4*q*z],[z**3,z,k]])
    den=k**2-4*q*z**2
    equal('source_pair_square',(P**2)[0,0],4*q)
    assert P.T*W+W*P == s.zeros(2); checks.append('source_pair_indefinite_skew')
    equal('connection_determinant',E.det(),den)
    schur=s.factor(A-(N*E.inv()*M)[0])
    equal('effective_block',schur,A-4*q*k*H*z**6/den)
    equal('full_determinant',full.det(),A*den-4*q*k*H*z**6)
    equal('schur_identity_away_from_pole',full.det(),den*schur)
    pole={q:1,k:2,z:1,H:1}
    equal('connection_singular_at_test_point',E.det().subs(pole),0)
    equal('full_regular_at_same_point',full.det().subs(pole),-8)
    equal('coupled_solution_finite',full.subs(pole).det(),-8)
    # At a nonpole the full block can instead be singular.
    zero={q:1,k:3,z:1,H:1,A:s.Rational(12,5)}
    equal('connection_regular_at_full_zero',E.det().subs(zero),5)
    equal('full_zero_away_from_connection_pole',full.det().subs(zero),0)
    decoupled=full.copy();decoupled[0,2]=0;decoupled[2,0]=0
    equal('decoupled_pole_remains_full_zero',decoupled.det().subs(pole),0)
    out={'scope':'T3 exact reference controls only; no native thermal or full D2 result',
         'basis_commit':'5d7883bd9e44ed710515024bca0561917a4aa6f7',
         'checks':checks,'checks_passed':len(checks),
         'elimination':'quartic c-g^2/d; sign requires d>0',
         'reference_events':{'pair_birth':'a=1/3','equal_potential':'a=1/4','origin_hessian_loss':'a=0'},
         'pencil':{'connection_det':'k^2-4*q*z^2','full_det':'A*(k^2-4*q*z^2)-4*q*k*H*z^6','at_connection_pole':'full_det=-8 for q=1,k=2,z=1,H=1, every A'},
         'native_ceiling':'D2 metric row is fibre integrated, lower terms/domain unclosed. H=0 invalidates the nondegenerate source-pair interpretation; no null-Gram determinant inference.'}
    print(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
