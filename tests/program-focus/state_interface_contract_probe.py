"""Exact elementary controls for Packet C's interface specification; no GU result."""
import json
import sympy as s

def main():
    checks = {}
    # Evaluation at a real coordinate x; an expanding coordinate is equally valid.
    x = s.symbols('x', real=True)
    p = x + s.I * (x*x + 1)
    checks['evaluation_positive_square'] = s.expand(s.conjugate(p)*p - (x*x+(x*x+1)**2)) == 0
    checks['expanding_value_still_positive'] = s.expand(s.conjugate(p.subs(x, 2))*p.subs(x, 2)) == 29
    M = s.diag(1,0)
    N = s.Matrix([0,1])
    good, bad = s.Matrix([[1,0]]), s.Matrix([[0,1]])
    checks['null_descent_pass'] = good*N == s.zeros(1,1)
    checks['null_descent_fail'] = bad*N != s.zeros(1,1)
    checks['null_matches_gram'] = M*N == s.zeros(2,1)
    collapsed = s.zeros(1,2)
    checks['descent_not_inherited_isometry'] = (collapsed*N == s.zeros(1,1) and collapsed*s.Matrix([1,0]) == s.zeros(1,1) and M[0,0] == 1)
    beta = s.Matrix([[0,1],[-1,0]])
    full, line = s.eye(2), s.Matrix([1,0])
    checks['positive_domain_not_isotropic'] = (full.T*full).is_positive_definite and full.T*beta*full != s.zeros(2)
    checks['line_is_lagrangian'] = line.T*beta*line == s.zeros(1) and line.rank() == beta.rank()//2
    preserve, mix = s.diag(1,-1), s.Matrix([[0,1],[1,0]])
    checks['line_invariant'] = line.row_join(preserve*line).rank() == line.rank()
    checks['line_not_invariant'] = line.row_join(mix*line).rank() > line.rank()
    degenerate = s.diag(beta,s.zeros(1))
    line3 = s.Matrix([1,0,0]); radical = s.Matrix([0,0,1])
    maximal = line3.row_join(radical)
    checks['isotropic_can_miss_radical'] = line3.T*degenerate*line3 == s.zeros(1) and line3.row_join(radical).rank() > line3.rank()
    checks['degenerate_maximal_isotropic'] = maximal.T*degenerate*maximal == s.zeros(2) and maximal.rank() == 3-degenerate.rank()//2
    checks['owned_boundary_dimension_arithmetic'] = 212992-122850 == 90142 and 90142+122850//2 == 151567
    assert all(bool(v) for v in checks.values()), checks
    print(json.dumps({'scope':'elementary interface controls, not native physical-state verification','checks':{k:bool(v) for k,v in checks.items()},'passed':len(checks)},indent=2))

if __name__ == '__main__':
    main()
