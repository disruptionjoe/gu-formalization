#!/usr/bin/env python3
"""Five finite controls for the doubled coefficient-history comparator.

No physical adjoint, positive state, coupled CW history or PDE domain is tested.
"""
import json
import sympy as s


def run():
    x, y, z = s.symbols('x y z', real=True)
    past = s.Matrix([[1, x], [0, 1]])
    future = s.Matrix([[1, 0], [y, 1]])
    insertion = s.Matrix([[0, 0], [1, 0]])
    m = s.Matrix([[1, 0]])
    j = m.T
    plus = future * (s.eye(2) + z * insertion) * past
    minus = future * past
    overlap = (m * minus.inv() * plus * j)[0]
    response = s.simplify(s.diff(overlap, z).subs(z, 0))
    p = (m * past * j)[0]
    extension = p * m * past.inv()
    lift = past * j / p
    checks = {
        'plus_variation_matches_initial_dual': s.simplify(
            response - (m * past.inv() * insertion * past * j)[0]) == 0,
        'future_parameter_derivative_zero': s.diff(response, y) == 0,
        'diagonal_overlap_is_one': s.simplify(overlap.subs(z, 0)) == 1,
        'extension_left_inverse': (extension * lift)[0] == 1,
        'chart_insertion_matches_variation': s.simplify(
            (extension * insertion * lift)[0] - response) == 0,
    }
    assert all(checks.values()), checks
    return dict(status='PASS', checks_passed=len(checks), checks=checks,
                response=str(response), scope='finite coefficient comparator only')


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
