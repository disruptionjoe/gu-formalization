#!/usr/bin/env python3
"""Exact finite controls for the conditional 2+1/current bridge, not GU amplitudes."""
import json
import sympy as s


def run():
    checks = []
    def check(name, value):
        assert bool(value), name
        checks.append(name)
    I3, I2 = s.eye(3), s.eye(2)
    Z3 = s.zeros(3)
    q = s.Matrix([[s.Rational(2, 7), 1], [1, 0]])
    check('trace_augmented_two_slot_injection', q.det() == -1)
    check('literal_observation_rank_one', q[:1, :].rank() == 1)
    check('literal_observation_kernel', q[:1, :] * s.Matrix([1, -s.Rational(2,7)]) == s.zeros(1,1))
    check('trace_recovers_lost_coordinate', q * q.inv() == I2)
    check('nu_plus_augmented_slots_rank_three', s.diag(q, 1).rank() == 3)
    check('imposter_is_horizontal_trace', q * s.Matrix([0, 1]) == s.Matrix([1, 0]))
    C = s.Matrix([[2, 1, 0], [0, 3, 1], [0, 0, 1]])
    G = C.H * C
    check('positive_kinetic_gram', all(G[:i,:i].det() > 0 for i in (1,2,3)))
    K = s.kronecker_product(G, I2)
    R = s.kronecker_product(C.inv(), I2)
    check('canonical_kinetic_normalization', R.H * K * R == s.eye(6))
    generators = [s.Matrix([[0,1],[1,0]]), s.Matrix([[0,-s.I],[s.I,0]]), s.diag(1,-1)]
    L = s.eye(6); L[0,3] = 2; L[2,5] = -1
    for i, t in enumerate(generators):
        T = s.kronecker_product(I3, t)
        V = K * T
        check(f'kinetic_commutes_with_weak_{i}', K*T == T*K)
        check(f'normalized_minimal_vertex_{i}', R.H*V*R == T)
        check(f'kinetic_relative_charge_{i}', K.inv()*V == T)
        check(f'independent_dual_transport_{i}', (L*K*R).inv()*(L*V*R) == R.inv()*T*R)
    P = s.ones(3) / 3
    check('democratic_projector', P*P == P and P.H == P)
    check('democratic_rank_one', P.rank() == 1)
    A = I3 + P
    check('genuine_two_plus_one_singular_values', (A.H*A).eigenvals() == {s.Integer(1): 2, s.Integer(4): 1})
    S = A*A.H
    check('inclusive_strengths_equal', list(S.diagonal()) == [2,2,2])
    check('off_diagonal_information_retained', S[0,1] == 1 and S[1,2] == 1)
    check('inclusive_ratios_all_one', all(S[i,i]/S[j,j] == 1 for i in range(3) for j in range(3)))
    Ua = s.Matrix([[s.Rational(3,5), -s.Rational(4,5),0],[s.Rational(4,5),s.Rational(3,5),0],[0,0,1]])
    check('neutrino_unitary_control', Ua*Ua.H == I3)
    check('inclusive_neutrino_basis_cancels', (A*Ua)*(A*Ua).H == S)
    Plight = s.diag(1,1,0)
    check('missing_neutrino_channel_control', A*Plight*A.H != S)
    Paligned = s.diag(0,0,1)
    check('aligned_exceptional_strength_detectable', list(((I3+Paligned)*(I3+Paligned).H).diagonal()) == [1,1,4])
    extra = s.kronecker_product(Paligned,generators[2])
    T = s.kronecker_product(I3,generators[2])
    check('independent_vertex_not_removed', K.inv()*(K*T + K*extra) == T+extra and extra != s.zeros(6))
    Kindef = s.diag(1,1,-1)
    check('indefinite_algebra_not_positive', Kindef.inv()*Kindef == I3 and Kindef.det() == -1)
    check('degenerate_kinetic_inverse_unavailable', s.diag(1,1,0).det() == 0)
    center, sigma, z = s.Rational(10016,10000), s.Rational(14,10000), s.Rational(196,100)
    low, high = center-z*sigma, center+z*sigma
    check('published_ratio_interval', (low, high) == (s.Rational(998856,1000000), s.Rational(1004344,1000000)))
    check('universality_inside_interval', low < 1 < high)
    check('epsilon_interval', (low-1, high-1) == (-s.Rational(1144,1000000),s.Rational(4344,1000000)))
    check('positive_ratio_square_monotone', low>0 and low**2<1<high**2)
    a2,b2,wt,wm=s.symbols('a2 b2 wt wm',positive=True)
    num=a2+(b2-a2)*wt; den=a2+(b2-a2)*wm
    check('mixing_weight_blind_direction', s.simplify((num/den).subs(wt,wm)) == 1)
    check('equal_singular_strength_blind_direction', s.simplify((num/den).subs(b2,a2)) == 1)
    check('aligned_weight_formula', s.simplify((num/den).subs({wt:1,wm:0})) == b2/a2)
    return {'count':len(checks),'checks':checks,'status':'PASS','scope':'Finite exact controls only; source and physical-current transfer require the written conditional proof and independent review.','nominal_95_ratio_interval':[str(low),str(high)],'nominal_95_epsilon_interval':[str(low-1),str(high-1)]}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
