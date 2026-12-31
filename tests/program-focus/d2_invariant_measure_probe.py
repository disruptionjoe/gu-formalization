#!/usr/bin/env python3
"""Exact checks of the ingredients of the invariant-measure theorem (d2-invariant-measure-2026-12-31).

The theorem itself is measure theory and is proved in the note.  This probe certifies, with exact rational
arithmetic, every finite-dimensional fact the proof and its application use:

  I    the owned leading coefficient F(y) = B_y is equivariant under Lorentz maps of the section metric;
  II   boost generators act real-diagonalizably on symmetric matrices and on curvature tensors;
  III  the three boost generators generate the Lorentz algebra;
  IV   the only symmetric matrices fixed by the three boosts are the multiples of eta;
  V    F vanishes on the conformal ray and on null rank-one perturbations, and not elsewhere on the bank;
  VI   controls: a non-Lorentz map breaks equivariance; a compact (finite rotation) group has an invariant
       measure with nonzero integrated coefficient;
  VII  a positive rotation-invariant, non-Lorentz-invariant measure can have an exactly Lorentz-invariant nonzero
       integrated coefficient (owned orbit averages), so the theorem constrains the measure, not the value.

    python3 tests/program-focus/d2_invariant_measure_probe.py --write
    python3 tests/program-focus/d2_invariant_measure_probe.py --verify
"""
import hashlib
import itertools
import json
import sys
from fractions import Fraction as F
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import d2_cone_decision_probe as base          # noqa: E402
import d2_regulator_class_probe as reg         # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/d2-invariant-measure-certificates.json'
DEPS = ['lab/process/d2-invariant-measure-preregistration-2026-12-31.json', 'tests/program-focus/d2_cone_decision_probe.py',
        'tests/program-focus/d2_regulator_class_probe.py']
ETA = [[F(-1) if i == j == 0 else F(int(i == j)) for j in range(4)] for i in range(4)]
SYM = [(i, j) for i in range(4) for j in range(i, 4)]
SYM20 = [(i, j) for i in range(20) for j in range(i, 20)]


def fm(y):
    return [[F(x) for x in r] for r in y]


def congr(L, y):
    """y -> L^T y L."""
    return base.mm(base.mm(base.tr(L), fm(y)), fm(L))


def pull(L, R):
    """Covariant four-tensor pulled back by L, one index at a time."""
    r = range(4)
    R = [[[[sum(L[c][a] * R[c][b][m][n] for c in r) for n in r] for m in r] for b in r] for a in r]
    R = [[[[sum(L[c][b] * R[a][c][m][n] for c in r) for n in r] for m in r] for b in r] for a in r]
    R = [[[[sum(L[c][m] * R[a][b][c][n] for c in r) for n in r] for m in r] for b in r] for a in r]
    R = [[[[sum(L[c][n] * R[a][b][m][c] for c in r) for n in r] for m in r] for b in r] for a in r]
    return R


def deriv(K, R):
    """Derivative at t = 0 of pull(exp(tK), R)."""
    r = range(4)
    return [[[[sum(K[c][a] * R[c][b][m][n] + K[c][b] * R[a][c][m][n] + K[c][m] * R[a][b][c][n] + K[c][n] * R[a][b][m][c] for c in r)
               for n in r] for m in r] for b in r] for a in r]


BASIS = [base.riem_from_C(base.C_basis(k)) for k in range(20)]


def on_curv(op):
    """20 x 20 matrix (columns = images of the basis) of a linear map of curvature tensors."""
    cols = [base.coords(op(R)) for R in BASIS]
    return [[F(cols[j][i]) for j in range(20)] for i in range(20)]


def gram(y):
    f = base.Form(y)
    As = [f.A(R) for R in BASIS]
    return [[F(f.bil(As[i], As[j])) for j in range(20)] for i in range(20)]


def is_zero(M):
    return all(x == 0 for r in M for x in r)


def madd(A, B, cb=1):
    return [[a + cb * b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def poly_at(M, roots):
    n = len(M)
    P = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    for k in roots:
        P = base.mm(P, [[M[i][j] - (k if i == j else 0) for j in range(n)] for i in range(n)])
    return P


def gen(i):
    """Boost generator along spatial axis i."""
    K = [[F(0)] * 4 for _ in range(4)]
    K[0][i] = K[i][0] = F(1)
    return K


def sym_action(K):
    """10 x 10 matrix of y -> K^T y + y K on symmetric matrices."""
    rows = []
    cols = []
    for (p, q) in SYM:
        y = [[F(0)] * 4 for _ in range(4)]
        y[p][q] = y[q][p] = F(1)
        z = madd(base.mm(base.tr(K), y), base.mm(y, K))
        cols.append([z[i][j] for i, j in SYM])
    for i in range(10):
        rows.append([cols[j][i] for j in range(10)])
    return rows


def run():
    checks = []

    def ck(name, ok):
        if not ok:
            raise AssertionError(name)
        checks.append(name)

    bx, rot = base.boost_x, base.rot

    def boost(axis, u):
        L = bx(u)
        p = [0, axis] + [k for k in (1, 2, 3) if k != axis]
        inv = [p.index(k) for k in range(4)]
        return [[L[inv[i]][inv[j]] for j in range(4)] for i in range(4)]

    lorentz = [boost(1, F(1, 2)), boost(2, F(-1, 3)), boost(3, F(3, 5)), rot(F(1, 2), F(-1, 3), 1),
               base.mm(boost(1, F(2, 3)), rot(1, F(1, 5), 2)), base.mm(rot(F(1, 3), 2, F(-1, 2)), boost(3, F(-1, 4)))]
    ck('the Lorentz bank preserves eta exactly', all(congr(L, ETA) == ETA for L in lorentz))
    ck('all 20 basis tensors are algebraic curvature tensors and the coordinate map inverts the basis',
       all(base.is_algebraic(R) for R in BASIS) and on_curv(lambda R: R) == [[F(int(i == j)) for j in range(20)] for i in range(20)])
    bank = [base.METRICS[1], base.METRICS[3], [[-2, 1, 0, 0], [1, 3, 1, 0], [0, 1, 5, 2], [0, 0, 2, 7]],
            [[-1, 0, 2, 1], [0, 2, 0, 1], [2, 0, 1, 0], [1, 1, 0, 3]], [[-1, 0, 0, 0], [0, 2, 0, 0], [0, 0, 3, 0], [0, 0, 0, 5]]]
    ck('the metric bank has signature (3,1)', all(base.signature(y) == (3, 1) for y in bank))

    # ---------------- I. equivariance
    grams = [gram(y) for y in bank]
    ck('F is nonzero on every bank metric', all(not is_zero(G) for G in grams))
    eq_count = 0
    for L in lorentz:
        D = on_curv(lambda R, L=L: pull(L, R))
        for y, G in zip(bank, grams):
            yp = congr(L, y)
            assert base.signature(yp) == (3, 1)
            assert base.mm(base.mm(base.tr(D), gram(yp)), D) == G, 'equivariance'
            eq_count += 1
    ck('equivariance: B_{L^T y L}(L.R1, L.R2) = B_y(R1, R2) for every bank metric and every Lorentz map in the bank (30 pairs)', eq_count == 30)
    shear = [[1, F(1, 2), 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    Ds = on_curv(lambda R: pull(shear, R))
    ys = congr(shear, bank[4])
    ck('control: a non-Lorentz shear does not preserve eta and breaks the equivariance identity',
       congr(shear, ETA) != ETA and base.signature(ys) == (3, 1) and base.mm(base.mm(base.tr(Ds), gram(ys)), Ds) != grams[4])

    # ---------------- II. real-diagonalizable boosts
    Ks = [gen(i) for i in (1, 2, 3)]
    roots = [F(k) for k in (-2, -1, 0, 1, 2)]
    dS = [sym_action(K) for K in Ks]
    dR = [on_curv(lambda R, K=K: deriv(K, R)) for K in Ks]
    ck('each boost generator on symmetric matrices is annihilated by X(X^2-1)(X^2-4): real-diagonalizable with weights in -2..2',
       all(is_zero(poly_at(M, roots)) for M in dS))
    ck('each boost generator on the 20-dimensional curvature space is annihilated by X(X^2-1)(X^2-4): real-diagonalizable with weights in -2..2',
       all(is_zero(poly_at(M, roots)) for M in dR))
    ck('control: no proper subproduct with four of the five roots annihilates the boost generator on curvature, so all five weights occur',
       all(not is_zero(poly_at(dR[0], [r for r in roots if r != s])) for s in roots))
    L_small = boost(1, F(1, 3))
    Dfin = on_curv(lambda R: pull(L_small, R))
    proj = {}
    for k in roots:
        Pk = poly_at(dR[0], [r for r in roots if r != k])
        den = F(1)
        for r in roots:
            if r != k:
                den *= (k - r)
        proj[k] = [[x / den for x in row] for row in Pk]
    spectral = [[sum(F(2) ** int(k) * proj[k][i][j] for k in roots) for j in range(20)] for i in range(20)]
    ck('the finite boost with rapidity log 2 equals the sum over weights k of 2^k times the weight projector of its generator on the curvature space',
       Dfin == spectral and base.mm(Dfin, dR[0]) == base.mm(dR[0], Dfin))
    J3 = [[F(0)] * 4 for _ in range(4)]
    J3[2][1], J3[1][2] = F(1), F(-1)

    def comm4(A, B):
        return madd(base.mm(A, B), base.mm(B, A), -1)
    Hh = [[2 * x for x in r] for r in Ks[0]]
    ee, ff = madd(Ks[1], J3, -1), madd(Ks[1], J3)
    ck('sl(2,R) triple: with H = 2 K1, e = K2 - J3, f = K2 + J3 one has [H,e] = 2e, [H,f] = -2f, [e,f] = H, all eta-skew',
       comm4(Hh, ee) == [[2 * x for x in r] for r in ee] and comm4(Hh, ff) == [[-2 * x for x in r] for r in ff] and comm4(ee, ff) == Hh
       and all(is_zero(madd(base.mm(base.tr(M), ETA), base.mm(ETA, M))) for M in (Hh, ee, ff, J3)))

    # ---------------- III. three boosts generate the Lorentz algebra
    def comm(A, B):
        return madd(base.mm(A, B), base.mm(B, A), -1)
    span = [[x for r in M for x in r] for M in Ks + [comm(Ks[0], Ks[1]), comm(Ks[0], Ks[2]), comm(Ks[1], Ks[2])]]
    ck('the three boost generators and their commutators span a 6-dimensional algebra of eta-skew matrices',
       base.rank(span) == 6 and all(is_zero(madd(base.mm(base.tr(M), ETA), base.mm(ETA, M)))
                                     for M in Ks + [comm(Ks[0], Ks[1]), comm(Ks[0], Ks[2]), comm(Ks[1], Ks[2])]))

    # ---------------- IV. fixed points
    stacked = [row for M in dS for row in M]
    eta_vec = [ETA[i][j] for i, j in SYM]
    ck('the symmetric matrices annihilated by the three boost generators are exactly the multiples of eta',
       10 - base.rank(stacked) == 1 and all(sum(r[k] * eta_vec[k] for k in range(10)) == 0 for r in stacked))
    # invariant quadratic forms on curvature: Q with d^T Q + Q d = 0 for the three boosts
    rows = []
    for d in dR:
        for (p, q) in SYM20:
            row = [F(0)] * 210
            for k, (i, j) in enumerate(SYM20):
                # coefficient of Q_ij in (d^T Q + Q d)_{pq}
                c = F(0)
                for (a, b) in {(i, j), (j, i)}:
                    if b == q:
                        c += d[a][p]
                    if a == p:
                        c += d[b][q]
                row[k] = c
            rows.append(row)
    dim_inv = 210 - base.rank(rows)
    ck('the quadratic forms on curvature annihilated by the three boosts form a space of dimension 4', dim_inv == 4)

    # ---------------- V. zeros of F
    ray = [[[c * ETA[i][j] for j in range(4)] for i in range(4)] for c in (F(1), F(2), F(1, 3))]
    ck('F vanishes at eta and at 2 eta and eta/3', all(is_zero(gram(y)) for y in ray))
    k_null = [F(1), F(1), F(0), F(0)]
    ks = [[ETA[i][j] + F(1, 2) * k_null[i] * k_null[j] for j in range(4)] for i in range(4)]
    kb = congr(boost(1, F(1, 2)), ks)
    ck('F vanishes on a null rank-one perturbation of eta, which is not on the ray and is moved by a boost',
       sum(ETA[i][i] * k_null[i] ** 2 for i in range(4)) == 0 and base.signature(ks) == (3, 1) and is_zero(gram(ks))
       and kb != ks and is_zero(gram(kb)))
    y0 = bank[4]
    G0 = grams[4]
    kG = madd(base.mm(base.tr(dR[0]), G0), base.mm(G0, dR[0]))
    ck('at a diagonal metric off the ray F is not fixed by the boost generator', not is_zero(kG))

    # ---------------- VI. compact-subgroup control
    perms = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            M = [[F(0)] * 4 for _ in range(4)]
            M[0][0] = F(1)
            for i in range(3):
                M[1 + i][1 + p[i]] = F(s[i])
            m3 = [[M[1 + i][1 + j] for j in range(3)] for i in range(3)]
            d3 = (m3[0][0] * (m3[1][1] * m3[2][2] - m3[1][2] * m3[2][1]) - m3[0][1] * (m3[1][0] * m3[2][2] - m3[1][2] * m3[2][0])
                  + m3[0][2] * (m3[1][0] * m3[2][1] - m3[1][1] * m3[2][0]))
            if d3 == 1:
                perms.append(M)
    orbit = {}
    for P in perms:
        yp = congr(P, y0)
        orbit.setdefault(json.dumps([[str(x) for x in r] for r in yp]), yp)
    avg = [[F(0)] * 20 for _ in range(20)]
    for yp in orbit.values():
        avg = madd(avg, gram(yp))
    avg = [[x / len(orbit) for x in r] for r in avg]
    inv_ok = True
    for P in perms:
        D = on_curv(lambda R, P=P: pull(P, R))
        inv_ok &= base.mm(base.mm(base.tr(D), avg), D) == avg
    ck('control (compactness is essential): the 24 cube rotations preserve eta, and the uniform measure on the orbit of a diagonal metric is invariant under all 24 with a nonzero integrated coefficient',
       len(perms) == 24 and all(congr(P, ETA) == ETA for P in perms) and len(orbit) == 6 and not is_zero(avg) and inv_ok)
    q0 = base.q_of(y0)
    mu0 = sum(a * b for a, b in zip(base.MU, q0))
    ck('control for the full rotation group: the owned Lorentz-invariant functional mu is positive at the diagonal metric, hence on its average over any compact group of Lorentz maps, so that average is nonzero in the coefficient quotient',
       mu0 > 0)

    # ---------------- VII. invariant value from a non-invariant measure
    qs = [base.q_of(y) for y in base.METRICS]
    W = base.WEIGHTS
    c10 = {k: base.project(reg.Inv(k)) for k in ('riem', 'ric', 'scal')}
    q7 = {k: base.reduce7(c10[k]) for k in c10}
    weyl = [q7['riem'][i] - 2 * q7['ric'][i] + q7['scal'][i] / 3 for i in range(7)]
    ck('owned data reproduced: the eight orbit averages balance with the owned positive weights and have rank 7',
       len(qs) == 8 and all(w > 0 for w in W) and all(sum(w * q[k] for w, q in zip(W, qs)) == 0 for k in range(7)) and base.rank(qs) == 7)
    targets = {'Weyl^2': weyl, '-Weyl^2': [-x for x in weyl], 'R^2': q7['scal']}
    weights_out = {}
    for name, tgt in targets.items():
        # particular solution on the first seven orbit averages, then shift along the positive balancing relation
        A7 = [[qs[i][k] for i in range(7)] for k in range(7)]
        x = base.solve(A7, tgt) + [F(0)]
        t = max(-xi / w for xi, w in zip(x, W)) + F(1, 10 ** 9)
        c = [xi + t * w for xi, w in zip(x, W)]
        assert all(ci > 0 for ci in c) and all(sum(ci * q[k] for ci, q in zip(c, qs)) == tgt[k] for k in range(7))
        weights_out[name] = [str(ci) for ci in c]
    ck('strictly positive combinations of the eight rotation-orbit averages equal the classes of Weyl-squared, minus Weyl-squared and scalar-squared exactly: a positive rotation-invariant measure with a Lorentz-invariant nonzero integrated coefficient',
       len(weights_out) == 3 and any(v != 0 for v in weyl) and (sum(a * b for a, b in zip(reg.AW, weyl)), sum(a * b for a, b in zip(reg.AR, weyl))) == (1, 0))

    cert = {
        'id': 'd2-invariant-measure-2026-12-31',
        'scope': 'Finite-dimensional ingredients only. The theorem is proved in the note; this certificate does not prove a statement about measures.',
        'check_count': len(checks), 'checks': checks,
        'equivariance_pairs': eq_count, 'boost_weights': [-2, -1, 0, 1, 2],
        'dimension_fixed_symmetric_matrices': 10 - base.rank(stacked), 'dimension_invariant_quadratic_forms_on_curvature': dim_inv,
        'lorentz_algebra_dimension_from_three_boosts': base.rank(span), 'compact_control_orbit_size': len(orbit),
        'compact_control_average_nonzero_entries': sum(1 for r in avg for x in r if x != 0),
        'mu_at_diagonal_control': str(mu0), 'positive_weights_for_invariant_values': weights_out,
        'sha256': {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in DEPS},
    }
    return cert


def main():
    cert = run()
    text = json.dumps(cert, indent=1) + '\n'
    if '--write' in sys.argv:
        OUT.write_text(text)
    if '--verify' in sys.argv:
        assert OUT.read_text() == text, 'certificate replay mismatch'
        print('PASS exact replay')
    print(json.dumps({k: v for k, v in cert.items() if k not in ('checks', 'sha256')}, indent=1))


if __name__ == '__main__':
    main()
