#!/usr/bin/env python3
"""Known-answer geometry controls and scoped replay of an owned D2 coefficient.
No physical state, regulator or new native dynamics is constructed.
Run from anywhere; prints deterministic JSON and never writes repository files.
"""
import json
import sys
from fractions import Fraction
import sympy as s

sys.dont_write_bytecode = True
import d2_cone_decision_probe as native


def main():
    checks = []
    def check(name, condition):
        assert bool(condition), name
        checks.append(name)
    def equal(name, a, b):
        check(name, s.simplify(a - b) == 0)

    eta = s.diag(-1, 1, 1, 1)
    positions = [(i, j) for i in range(4) for j in range(i, 4)]
    basis = []
    for i, j in positions:
        b = s.zeros(4); b[i,j] = b[j,i] = 1
        basis.append(b)
    e = [s.eye(4)[:,i] for i in range(4)]
    nulls = [e[0] + sign*e[i] for i in range(1,4) for sign in (-1,1)]
    nulls += [e[0]+s.Rational(3,5)*e[i]+s.Rational(4,5)*e[j]
              for i in range(1,4) for j in range(i+1,4)]
    check('nine_test_vectors_are_eta_null', all((v.T*eta*v)[0] == 0 for v in nulls))
    cone = s.Matrix([[(v.T*b*v)[0] for b in basis] for v in nulls])
    coords_eta = s.Matrix([eta[i,j] for i,j in positions])
    equal('cone_constraints_rank_nine', cone.rank(), 9)
    check('cone_kernel_contains_eta', cone*coords_eta == s.zeros(9,1))
    trace = s.Matrix([[s.trace(eta*b) for b in basis]])
    equal('volume_differential_removes_remaining_scale', cone.col_join(trace).rank(), 10)
    equal('trace_on_pure_scale', (trace*coords_eta)[0], 4)

    a, t, c = s.symbols('a t c', real=True)
    equal('four_dimensional_determinant_scale', (a*eta).det(), -a**4)
    # a>0: density ratio is a^2; metric factor a=Omega^2.
    equal('positive_scale_density_square', a**4, (a**2)**2)
    equal('volume_log_differential_scale_direction', s.diff((1+t)**2,t).subs(t,0),2)
    H = s.zeros(4)
    hs = s.symbols('h0:10')
    for x,b in zip(hs,basis): H += x*b
    equal('jacobi_determinant_differential', s.diff((eta+t*H).det(),t).subs(t,0),-s.trace(eta*H))
    equal('log_volume_differential', s.trace(eta*H)/2,(-hs[0]+hs[4]+hs[7]+hs[9])/2)
    check('false_trace_factor_detected', s.trace(eta*eta)/2 != s.trace(eta*eta)/4)
    # Six positive trace-free basis vectors and three negative tilts.
    tf = [s.diag(1,int(i==1),int(i==2),int(i==3)) for i in range(1,4)]
    tf += [basis[positions.index((i,j))] for i in range(1,4) for j in range(i+1,4)]
    tf += [basis[positions.index((0,i))] for i in range(1,4)]
    check('fixed_volume_tangents_trace_free', all(s.trace(eta*b)==0 for b in tf))
    G = s.Matrix([[s.trace(eta*b*eta*d)-s.trace(eta*b)*s.trace(eta*d)/2 for d in tf] for b in tf])
    eigs = G.eigenvals()
    inertia = [sum(m for ev,m in eigs.items() if ev>0),sum(m for ev,m in eigs.items() if ev<0),sum(m for ev,m in eigs.items() if ev==0)]
    check('fixed_volume_tangent_inertia_6_3_0', inertia == [6,3,0])
    check('three_negative_tilts_remain', G[6:,6:] == -2*s.eye(3))

    # Null rank-one (Kerr-Schild) deformation: pointwise comparison with eta fixed.
    k = s.Matrix([1,1,0,0]); K=eta*k*k.T; y=eta+c*k*k.T
    equal('covector_null', (k.T*eta*k)[0],0)
    check('relative_nilpotent_square_zero', K*K == s.zeros(4))
    equal('kerr_schild_determinant_constant', y.det(),-1)
    check('kerr_schild_inverse', (y*(eta-c*eta*k*k.T*eta)).applyfunc(s.simplify) == s.eye(4))
    v=s.Matrix([1,0,1,0])
    equal('comparison_ray_eta_null',(v.T*eta*v)[0],0)
    equal('same_volume_different_null_cone',(v.T*y*v)[0],c)
    Y=y.subs(c,s.Rational(1,2)); S=eta*Y
    check('relative_operator_not_identity', S != s.eye(4))
    check('nontrivial_jordan_not_positive_codiagonal', (S-s.eye(4))**2 == s.zeros(4) and (S-s.eye(4)).rank()==1)
    check('reference_time_axis_stays_timelike', Y[0,0] < 0)
    check('reference_time_covector_stays_timelike', Y.inv()[0,0] < 0)
    equal('native_fibre_density_unchanged',8/Y.det()**2,8)
    equal('induced_base_density_square_unchanged',-Y.det(),1)

    # Existing owner implementation: whole curvature bilinear form, all 210 entries.
    curv = [native.riem_from_C(native.C_basis(i)) for i in range(20)]
    def form_data(metric):
        values=[[Fraction(x) for x in row] for row in metric.tolist()]
        f=native.Form(values)
        As=[f.A(R) for R in curv]
        entries=[f.bil(As[i],As[j]) for i in range(20) for j in range(i,20)]
        return As,entries
    As, entries = form_data(Y)
    check('owned_kerr_schild_B_all_210_pairs_zero',all(x==0 for x in entries))
    check('zero_form_does_not_mean_zero_sharp_curvature',any(x!=0 for A in As for P in A for row in P for x in row))
    _, conformal = form_data(2*eta)
    check('owned_conformal_B_all_210_pairs_zero',all(x==0 for x in conformal))
    different = s.diag(-4,s.Rational(1,4),1,1)
    equal('same_volume_nonnull_control_det',different.det(),-1)
    _, control = form_data(different)
    check('same_volume_does_not_force_coefficient_zero',any(x!=0 for x in control))
    # Standard null-dyad identities independently explain the old native zero.
    lorentz_basis=[]
    for i in range(4):
        for j in range(i+1,4):
            z=s.zeros(4); z[i,j]=1; z[j,i]=-1
            lorentz_basis.append(eta*z)
    check('lorentz_endomorphism_bases_typed',all(R.T*eta+eta*R==s.zeros(4) for R in lorentz_basis))
    check('null_dyad_KRK_zero',all(K*R*K==s.zeros(4) for R in lorentz_basis))
    # Raising the null covector matters; a wrong inverse is rejected below.
    sharp=[R+Y.inv()*R.T*Y for R in lorentz_basis]
    check('null_dyad_sharp_trace_pairs_zero',all(s.trace(A*B)==0 for A in sharp for B in sharp))
    wrong_inverse=eta-k*k.T/2
    check('wrong_covector_raise_detected',Y*wrong_inverse != s.eye(4))
    print(json.dumps({
        'kind':'known_answer_reference_controls_and_owned_coefficient_replay',
        'basis_commit':'9c8e0dc43b791d3a9066f71eba74a60f4ed627e2',
        'scientific_counter_credit':0,
        'checks_passed':len(checks),'checks':checks,
        'cone_constraint_rank':9,'cone_plus_volume_differential_rank':10,
        'fixed_volume_fibre_tangent_inertia':inertia,
        'kerr_schild_metric':[[str(x) for x in row] for row in Y.tolist()],
        'kerr_schild_det':'-1','changed_null_ray_value':'1/2',
        'owned_coefficient_pairs_checked_per_metric':210,
        'kerr_schild_coefficient_zero':True,
        'equal_volume_control_nonzero_entries':sum(x!=0 for x in control),
        'scope':'Pointwise four-dimensional Lorentz metrics; leading D2 coefficient replay only. Not a solution, gauge reduction or finite-h test.'
    },indent=2))

if __name__ == '__main__': main()
