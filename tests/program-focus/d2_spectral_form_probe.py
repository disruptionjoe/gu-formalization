#!/usr/bin/env python3
"""Spectral form of the D2 leading coefficient and the near-section sign of ell-star.

Exact rational and symbolic checks only. With S = eta^-1 y and X = S^-1:

  I    A_P = S^-1 [S, R_P] and the eigenframe form of B_y;
  II   clock dependence of ell-star on co-diagonal metrics (interpolation in a 10-dimensional space);
  III  global closed forms of mu and ell-star in the invariants e_j(X) and clock moments m_j = eta(u, X^j u),
       replayed on real, complex-pair and Jordan-type metrics;
  IV   the fourth-order form at the section, its invariant expression, the algebraic identities behind its
       nonnegativity, its zero cone and the rank of its Hessian there;
  V    second-order vanishing on the eta-multiple plus rank-one family; planted-error controls.

No floating point is used as evidence. The analytic lemma and the inequalities are prose in the owner note.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse
import hashlib
import itertools
import json
import sys

sys.dont_write_bytecode = True
import sympy as sp
import d2_cone_decision_probe as base

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/d2-spectral-form-certificates.json'
ETA, PAIRS, MU, ELL = base.ETA, base.PAIRS, base.MU, base.ELL
mm, tr, dot = base.mm, base.tr, base.dot
MATCH = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]


class Dual:
    """a + b*eps with eps^2 = 0 over the rationals: exact first derivatives."""

    def __init__(self, a, b=F(0)):
        self.a, self.b = F(a), F(b)

    def _c(self, o):
        return o if isinstance(o, Dual) else Dual(o)

    def __add__(self, o):
        o = self._c(o)
        return Dual(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return Dual(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-self._c(o))

    def __rsub__(self, o):
        return self._c(o) + (-self)

    def __mul__(self, o):
        o = self._c(o)
        return Dual(self.a * o.a, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def __truediv__(self, o):
        assert not isinstance(o, Dual)
        return Dual(self.a / o, self.b / o)

    def __pow__(self, n):
        out = Dual(1)
        for _ in range(n):
            out = out * self
        return out


def R_(x):
    return sp.Rational(x.numerator, x.denominator) if isinstance(x, F) else sp.Integer(x)


def charpoly_e(X):
    """Elementary symmetric functions e1..e4 of the eigenvalues of a 4x4 rational matrix (Faddeev-LeVerrier)."""
    n = 4
    M = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    c = []
    for k in range(1, n + 1):
        AM = mm(X, M)
        ck_ = -(AM[0][0] + AM[1][1] + AM[2][2] + AM[3][3]) / k
        c.append(ck_)
        M = [[AM[i][j] + (ck_ if i == j else 0) for j in range(n)] for i in range(n)]
    return [-c[0], c[1], -c[2], c[3]]          # det(t - X) = t^4 - e1 t^3 + e2 t^2 - e3 t + e4


def invariants_of(y):
    yi = base.inv4([[F(v) for v in r] for r in y])
    X = [[yi[i][j] * ETA[j] for j in range(4)] for i in range(4)]            # X = y^-1 eta
    e = charpoly_e(X)
    m, P = [], [[F(int(i == j)) for j in range(4)] for i in range(4)]
    for _ in range(4):
        m.append(ETA[0] * P[0][0])                                           # m_j = (eta X^j)_00
        P = mm(P, X)
    return e, m


def N0_of(e):
    e1, e2, e3, e4 = e
    return -9 * e1 ** 2 * e4 + e1 * e2 * e3 + 32 * e2 * e4 - 9 * e3 ** 2


def N2_of(e, m):
    e1, e2, e3, e4 = e
    m0, m1, m2, m3 = m
    return (e1 ** 3 * m1 * m2 - e1 ** 2 * e2 * m1 ** 2 + e1 ** 2 * e3 * m0 * m1 - e1 ** 2 * e4 * m0 ** 2 - e1 ** 2 * m1 * m3
            + e1 ** 2 * m2 ** 2 - 5 * e1 * e2 * m1 * m2 + 2 * e1 * e3 * m0 * m2 - e1 * e3 * m1 ** 2 - e1 * e4 * m0 * m1
            - 3 * e1 * m2 * m3 + 4 * e2 ** 2 * m1 ** 2 - 4 * e2 * e3 * m0 * m1 + 4 * e2 * e4 * m0 ** 2 + 6 * e2 * m1 * m3
            - 3 * e3 * m0 * m3 + e3 * m1 * m2 + 2 * e4 * m1 ** 2 + 2 * m3 ** 2)


def ell_closed(y, twelve=12):
    e, m = invariants_of(y)
    return F(2, 5) * (N0_of(e) - twelve * N2_of(e, m)) / e[3]


def mu_closed(y):
    (e1, e2, e3, e4), _ = invariants_of(y)
    return (e1 ** 2 * e4 + e1 * e2 * e3 - 16 * e2 * e4 - e3 ** 2) / e4


def real_root_count(y):
    """Real eigenvalues of X with multiplicity, how many are positive, and whether the characteristic polynomial is squarefree."""
    e, _ = invariants_of(y)
    t = sp.Symbol('t')
    p = sp.Poly(t ** 4 - R_(e[0]) * t ** 3 + R_(e[1]) * t ** 2 - R_(e[2]) * t + R_(e[3]), t)
    rr = p.real_roots()                                                      # with multiplicity
    return len(rr), sum(1 for r in rr if r > 0), bool(sp.gcd(p, p.diff(t)).degree() == 0)


class FrameEntry:
    """The quadratic form R -> R(e_a, e_b, e_m, e_n)^2 for a frame e."""

    def __init__(self, E, idx):
        self.E, self.idx = E, idx

    def A(self, R):
        a, b, m, n = self.idx
        E = self.E
        return sum(E[a][i] * E[b][j] * E[m][k] * E[n][l] * R[i][j][k][l]
                   for i, j, k, l in itertools.product(range(4), repeat=4) if R[i][j][k][l] != 0)

    def bil(self, x, y):
        return F(x * y)


def frame_of(L):
    Li = base.inv4([[F(v) for v in r] for r in L])
    return [[Li[i][a] for i in range(4)] for a in range(4)]                  # e'_a = L^-1 e_a


def M_predicted(u, P, Q, twelve=12):
    """Coefficient of g_PQ in ell-star: 2 eps_P eps_Q ell_u(R_PQ^2), as a function of the clock u in the eigenframe."""
    z = [-u[0] ** 2, u[1] ** 2, u[2] ** 2, u[3] ** 2]
    t = [z[a] * z[b] + z[c] * z[d] for (a, b), (c, d) in MATCH]
    pi = lambda pr: next(i for i, mt in enumerate(MATCH) if pr in mt)
    p, q = pi(PAIRS[P]), pi(PAIRS[Q])
    if p == q:
        return F(-4, 5) * (1 - F(twelve, 2) * (sum(t) - t[p]))
    return F(2, 5) * (1 - twelve * t[3 - p - q])


def smat9(v):
    """Eta-traceless symmetric 4x4 matrix from (a, v1, v2, v3, t11, t22, t12, t13, t23)."""
    a, v1, v2, v3, t11, t22, t12, t13, t23 = v
    s = sp.zeros(4, 4)
    s[0, 0] = a
    for i, vv in enumerate([v1, v2, v3]):
        s[0, i + 1] = s[i + 1, 0] = vv
    T = sp.Matrix([[t11, t12, t13], [t12, t22, t23], [t13, t23, -t11 - t22]])
    for i in range(3):
        for j in range(3):
            s[i + 1, j + 1] = T[i, j] + (a / 3 if i == j else 0)
    return s, T


def f4_poly(s, twelve=12):
    """(4/5)(Delta - 12 Psi) for sigma = eta^-1 s: the fourth-order Taylor coefficient of ell-star at eta."""
    eta = sp.diag(-1, 1, 1, 1)
    sig = eta * s                                                             # eta^-1 = eta
    cp = sig.charpoly(sp.Symbol('X')).all_coeffs()
    e1, e2, e3, e4 = -cp[1], cp[2], -cp[3], cp[4]
    m0, m1, m2, m3 = [(eta * sig ** j)[0, 0] for j in range(4)]
    Psi = (e1 ** 2 * m0 * m2 - e1 ** 2 * m1 ** 2 - e1 * m0 * m3 - 2 * e1 * m1 * m2 - e2 * m0 * m2 + 4 * e2 * m1 ** 2
           - 3 * e3 * m0 * m1 + 3 * e4 * m0 ** 2 + 4 * m1 * m3 - m2 ** 2)
    Delta = -6 * e1 * e3 + 2 * e2 ** 2 + 24 * e4
    return sp.Rational(4, 5) * (Delta - twelve * Psi)


def run():
    checks = []

    def ck(name, cond):
        assert cond, name
        checks.append(name)

    eta_m = [[F(ETA[i]) if i == j else F(0) for j in range(4)] for i in range(4)]
    lor = [mm(base.rot(*r1), mm(base.boost_x(b), base.rot(*r2))) for b, r1, r2 in [
        (F(1, 2), (F(1, 2), F(-1, 3), 1), (0, 0, 0)), (F(-3, 5), (1, F(1, 5), 2), (F(2, 3), 1, F(-1, 2))),
        (F(9, 10), (F(-1, 4), F(3, 2), F(1, 7)), (1, 1, 1)), (F(1, 3), (2, F(1, 2), F(-1, 5)), (F(1, 2), 0, 1)),
        (F(2, 3), (F(-2, 3), 1, F(3, 4)), (0, 2, F(1, 3))), (F(-1, 4), (F(1, 6), -2, 1), (3, F(1, 2), -1)),
        (F(4, 5), (0, 1, F(-1, 2)), (F(-1, 3), F(2, 5), 2)), (F(-1, 2), (F(3, 2), F(1, 3), -1), (1, 0, F(-3, 4))),
        (F(3, 4), (1, -1, F(1, 2)), (2, -1, F(1, 4))), (F(1, 5), (F(-1, 2), F(1, 4), 3), (F(1, 7), 1, 1)),
        (F(-2, 5), (2, 2, F(1, 3)), (F(-1, 2), F(1, 3), F(1, 5))), (F(5, 7), (F(1, 3), -1, -1), (1, F(-2, 3), F(1, 2))),
        (F(-7, 9), (1, F(1, 2), F(1, 3)), (F(3, 5), -1, 2)), (F(1, 7), (F(-3, 2), 1, 0), (0, F(1, 2), -2))]]
    ck('fourteen rational frames are Lorentz transformations of eta', all(mm(mm(tr(L), eta_m), L) == eta_m for L in lor))
    curv = [base.riem_from_C(base.C_basis(k)) for k in range(20)]

    # ---- I. commutator identity and eigenframe form ---------------------------------------------
    cplx = [[-1, 2, 0, 0], [2, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 2]]
    for y in [base.METRICS[1], base.METRICS[4], cplx]:
        fm = base.Form(y)
        S = [[ETA[a] * fm.y[a][b] for b in range(4)] for a in range(4)]
        Si = base.inv4(S)
        ok = True
        for R in curv:
            for XP, AP in zip(base.endos(R), fm.A(R)):
                com = [[a - b for a, b in zip(r1, r2)] for r1, r2 in zip(mm(S, XP), mm(XP, S))]
                ok &= mm(Si, com) == AP
        ck('A_P = S^-1 [S, R_P] on all 20 basis curvatures', ok)
    dvals = [[F(7, 3), F(1, 2), 3, F(5, 4)], [F(1, 9), 9, F(1, 2), 3], [2, 5, 5, F(1, 3)]]
    for L, d in zip(lor[:3], dvals):
        y = base.congr(L, [-F(d[0]), F(d[1]), F(d[2]), F(d[3])])
        fm, E = base.Form(y), frame_of(L)
        ok = True
        mixed = [[[[curv[1][a][b][m][n] + 2 * curv[7][a][b][m][n] - curv[18][a][b][m][n] for n in range(4)] for m in range(4)] for b in range(4)] for a in range(4)]
        for R in curv[::3] + [mixed]:
            A = fm.A(R)
            direct = fm.bil(A, A)
            spec = 0
            for (a, b) in PAIRS:
                for (m, n) in PAIRS:
                    g = (F(d[a]) - F(d[b])) ** 2 / (F(d[a]) * F(d[b]) * F(d[m]) * F(d[n]))
                    spec += 2 * ETA[a] * ETA[b] * ETA[m] * ETA[n] * g * FrameEntry(E, (a, b, m, n)).A(R) ** 2
            ok &= direct == spec
        ck('eigenframe spectral form equals B_y on boosted co-diagonal metrics', ok)

    # ---- II. clock dependence --------------------------------------------------------------------
    design, okM, okbad = [], True, True
    for L in lor:
        u = [L[a][0] for a in range(4)]
        assert -u[0] ** 2 + u[1] ** 2 + u[2] ** 2 + u[3] ** 2 == -1
        design.append([u[a] ** 2 * u[b] ** 2 for a in range(4) for b in range(a, 4)])
        E = frame_of(L)
        for P, (a, b) in enumerate(PAIRS):
            for Q, (m, n) in enumerate(PAIRS):
                val = 2 * ETA[a] * ETA[b] * ETA[m] * ETA[n] * dot(ELL, base.reduce7(base.project(FrameEntry(E, (a, b, m, n)))))
                okM &= val == M_predicted(u, P, Q)
                okbad &= val == M_predicted(u, P, Q, twelve=11)
    ck('clock coefficients of ell-star equal the matching formula on fourteen frames', okM)
    ck('the fourteen clocks determine an even quartic uniquely (design rank 10)', base.rank(design) == 10)
    ck('planted wrong clock constant is rejected', not okbad)
    k = sp.symbols('k0:4')
    z = sp.symbols('z0:4')
    e4s = k[0] * k[1] * k[2] * k[3]
    th = [k[a] * k[b] + k[c] * k[d] for (a, b), (c, d) in MATCH]
    ts = [z[a] * z[b] + z[c] * z[d] for (a, b), (c, d) in MATCH]
    res = sum((1 - 12 * ts[i]) * th[i] * (th[(i + 1) % 3] - th[(i + 2) % 3]) ** 2 for i in range(3))
    tot = 0
    for P, (a, b) in enumerate(PAIRS):
        for Q, (m, n) in enumerate(PAIRS):
            p_ = next(i for i, mt in enumerate(MATCH) if PAIRS[P] in mt)
            q_ = next(i for i, mt in enumerate(MATCH) if PAIRS[Q] in mt)
            Mz = sp.Rational(-4, 5) * (1 - 6 * (sum(ts) - ts[p_])) if p_ == q_ else sp.Rational(2, 5) * (1 - 12 * ts[3 - p_ - q_])
            tot += (k[a] - k[b]) ** 2 / (k[a] * k[b]) * k[m] * k[n] * Mz
    ck('sum over 36 pairs collapses to the resolvent-cubic form', sp.expand(sp.cancel(tot * e4s) - sp.Rational(2, 5) * res) == 0)
    ck('resolvent differences are products of eigenvalue differences',
       sp.expand((th[0] - th[1]) - (k[0] - k[3]) * (k[1] - k[2])) == 0 and sp.expand((th[0] - th[2]) - (k[0] - k[2]) * (k[1] - k[3])) == 0
       and sp.expand((th[1] - th[2]) - (k[0] - k[1]) * (k[2] - k[3])) == 0)
    es = [sum(sp.prod(c) for c in itertools.combinations(k, j)) for j in range(1, 5)]
    ms = [sum(z[a] * k[a] ** j for a in range(4)) for j in range(4)]
    ck('resolvent form equals N0 - 12 N2 in invariants and clock moments', sp.expand(res - (N0_of(es) - 12 * N2_of(es, ms))) == 0)
    muk = 0
    for P, (a, b) in enumerate(PAIRS):
        for Q, (m, n) in enumerate(PAIRS):
            c = sp.Rational(2, 3) if P == Q else (sp.Rational(1, 3) if P + Q == 5 else sp.Rational(1, 2))
            muk += c * 2 * (k[a] - k[b]) ** 2 / (k[a] * k[b]) * k[m] * k[n]
    e1, e2, e3, e4 = es
    ck('mu closed form is the symmetric function (e1^2 e4 + e1 e2 e3 - 16 e2 e4 - e3^2)/e4',
       sp.expand(sp.cancel(muk * e4s) - (e1 ** 2 * e4 + e1 * e2 * e3 - 16 * e2 * e4 - e3 ** 2)) == 0)

    # ---- III. global replay on all strata --------------------------------------------------------
    n_ = [1, 1, 0, 0]                                                          # null vector
    jordan = [[[eta_m[i][j] + n_[i] * n_[j] for j in range(4)] for i in range(4)],
              [[eta_m[i][j] + n_[i] * n_[j] + (F(1, 2) if i == j == 2 else 0) for j in range(4)] for i in range(4)],
              [[eta_m[i][j] + F(1, 3) * (n_[i] * (j == 2) + n_[j] * (i == 2)) for j in range(4)] for i in range(4)]]
    kk = [5, 3, 0, 4]                                                         # a second null vector
    ks = [jordan[0], [[2 * (eta_m[i][j] - F(1, 7) * kk[i] * kk[j]) for j in range(4)] for i in range(4)]]
    for yk in ks:
        assert base.signature(yk) == (3, 1)
        fm = base.Form(yk)
        As = [fm.A(R) for R in curv]
        ck('the whole coefficient B_y vanishes on Kerr-Schild metrics a(eta + c k k^T), k null (all 210 basis pairs)',
           all(fm.bil(As[i], As[j]) == 0 for i in range(20) for j in range(i, 20)))
    near = []
    for n in range(6):
        ent = [F(((7 * n + 3) * (q + 2) * (q + 5) + 11 * n * n) % 13 - 6, 60) for q in range(10)]
        smn = base.sm({pos: v for pos, v in zip([(i, j) for i in range(4) for j in range(i, 4)], ent)})
        near.append([[eta_m[i][j] + smn[i][j] for j in range(4)] for i in range(4)])
    codiag = [base.congr(L, [-F(d[0]), F(d[1]), F(d[2]), F(d[3])]) for L, d in zip(lor[3:6], dvals)]
    bank = ([('certificate', y) for y in base.METRICS] + [('complex-pair', cplx)] + [('jordan', y) for y in jordan]
            + [('near', y) for y in near] + [('co-diagonal', y) for y in codiag]
            + [('two-negative', base.congr(lor[6], [F(2), F(-3), F(1), F(1, 2)])), ('two-negative', base.congr(lor[7], [F(1, 3), F(-1), F(4), F(2)]))])
    rows = []
    for tag, y in bank:
        assert base.signature(y) == (3, 1)
        q = base.q_of(y)
        le, lm = dot(ELL, q), dot(MU, q)
        ck('global closed form of ell-star equals the native value', ell_closed(y) == le)
        ck('global closed form of mu equals the native value', mu_closed(y) == lm)
        nreal, npos, sqfree = real_root_count(y)
        kind = 'complex-pair' if nreal == 2 else ('positive-real' if npos == 4 else 'two-negative-real' if npos == 2 else 'other')
        kind += '' if sqfree else ' (repeated eigenvalue)'
        rows.append({'class': tag, 'spectrum': kind, 'mu': str(lm), 'ell': str(le)})
    kinds = {r['spectrum'] for r in rows}
    ck('bank contains positive-real, two-negative-real, complex-pair and repeated-eigenvalue spectra',
       {'positive-real', 'two-negative-real', 'complex-pair', 'positive-real (repeated eigenvalue)', 'complex-pair (repeated eigenvalue)'} <= kinds
       and not any(x.startswith('other') for x in kinds))
    ck('mu is nonnegative on every bank metric with four positive real eigenvalues, positive when they are distinct',
       all(F(r['mu']) >= 0 for r in rows if r['spectrum'].startswith('positive-real')) and all(F(r['mu']) > 0 for r in rows if r['spectrum'] == 'positive-real'))
    ck('every bank metric with negative mu lies outside the positive-real class',
       all(not r['spectrum'].startswith('positive-real') for r in rows if F(r['mu']) < 0) and any(F(r['mu']) < 0 for r in rows))
    ck('planted wrong constant in the global form is rejected', any(ell_closed(y, twelve=11) != dot(ELL, base.q_of(y)) for _, y in bank[:3]))
    tv = F(1, 50)
    yv = [[eta_m[i][j] + (tv if (i, j) in ((0, 1), (1, 0)) else 0) for j in range(4)] for i in range(4)]
    ck('mu is negative on a complex-pair metric at distance 1/50 from eta', mu_closed(yv) < 0 and real_root_count(yv) == (2, 2, False))
    static = [[[-F(3), 0, 0, 0], [0, 2, 1, 0], [0, 1, 3, F(1, 2)], [0, 0, F(1, 2), 1]], [[-F(1, 2), 0, 0, 0], [0, 5, -1, 2], [0, -1, 2, 0], [0, 2, 0, 4]]]
    for y in static:
        e, m = invariants_of(y)
        ck('static metrics (clock an eigenvector): N2 = 0 and ell-star = (2/5) N0/e4 >= 0', N2_of(e, m) == 0 and dot(ELL, base.q_of(y)) == F(2, 5) * N0_of(e) / e[3] > 0)

    # ---- IV. fourth-order form -------------------------------------------------------------------
    xs = sp.symbols('y0:9')
    s9, T = smat9(xs)
    f4 = sp.expand(f4_poly(s9))
    a_ = xs[0]
    v = sp.Matrix(xs[1:4])
    V2, q2, q3 = (v.T * v)[0], (T * T).trace(), (T * T * T).trace()
    vTv, vT2v = (v.T * T * v)[0], (v.T * T * T * v)[0]
    inv_expr = (sp.Rational(64, 15) * a_ ** 2 * q2 - sp.Rational(32, 5) * a_ * q3 - sp.Rational(32, 5) * a_ * vTv + sp.Rational(8, 5) * V2 ** 2
                + 8 * V2 * q2 + sp.Rational(2, 5) * q2 ** 2 - sp.Rational(48, 5) * vT2v)
    ck('fourth-order form equals its rotation-invariant expression on all nine traceless coordinates', sp.expand(f4 - inv_expr) == 0)
    A, W, C, D, Q2, Q3, tt = sp.symbols('a W vTv vT2v q2 q3 t')
    Fi = 32 * A ** 2 * Q2 - 48 * A * Q3 - 48 * A * C + 12 * W ** 2 + 60 * W * Q2 + 3 * Q2 ** 2 - 72 * D
    G = (3 * Q2 ** 3 - 18 * Q3 ** 2) + (60 * Q2 ** 2 * W - 72 * Q2 * D - 36 * Q3 * C) + (12 * Q2 * W ** 2 - 18 * C ** 2)
    ck('completed-square identity q2 * (15/2) f4 = 2 (4 q2 a - 3 (q3 + vTv))^2 + G', sp.expand(Q2 * Fi - 2 * (4 * Q2 * A - 3 * (Q3 + C)) ** 2 - G) == 0)
    ck('per-eigenvalue factorization 60 q2^2 - 72 q2 t^2 - 36 q3 t = 6 (2 q2 - 3 t^2)(5 q2 + 6 t^2) when q3 = 3 t^3 - (3/2) q2 t',
       sp.expand((60 * Q2 ** 2 - 72 * Q2 * tt ** 2 - 36 * Q3 * tt).subs(Q3, 3 * tt ** 3 - sp.Rational(3, 2) * Q2 * tt) - 6 * (2 * Q2 - 3 * tt ** 2) * (5 * Q2 + 6 * tt ** 2)) == 0)
    t1, t2 = sp.symbols('t1 t2')
    t3 = -t1 - t2
    ck('3 q2^3 - 18 q3^2 is six times the discriminant of the traceless eigenvalues',
       sp.expand(3 * (t1 ** 2 + t2 ** 2 + t3 ** 2) ** 3 - 18 * (t1 ** 3 + t2 ** 3 + t3 ** 3) ** 2 - 6 * ((t1 - t2) * (t1 - t3) * (t2 - t3)) ** 2) == 0)
    pos = [(i, j) for i in range(4) for j in range(i, 4)]
    dirs = [base.sm(dd) for dd in [{(0, 1): 1}, {(1, 2): 1}, {(0, 0): 1}, {(1, 1): 1}, {(0, 1): 1, (1, 2): 1}, {(0, 0): 1, (0, 1): 1},
                                   {(0, 1): 1, (2, 3): 1}, {(1, 1): 1, (2, 2): -1, (0, 3): 1}, {(0, 0): 2, (1, 2): 1, (0, 2): -1},
                                   {(0, 1): 1, (0, 2): 2, (2, 3): -1, (3, 3): 1}, {(0, 0): 1, (1, 1): -1, (0, 1): 2, (1, 3): 1},
                                   {(0, 0): 1, (0, 1): 1, (1, 1): 1}, {(0, 2): 1, (1, 2): 1, (0, 1): 1}]]   # last two: null rank one, nilpotent of order 3
    vals4 = []
    for smd in dirs:
        c = base.reduce7(base.project(base.FormSer(smd)))
        t4 = dot(ELL, [base.Ser.lift(x).c[4] for x in c])
        pred = f4_poly(sp.Matrix(4, 4, lambda i, j: R_(smd[i][j])))
        ck('fourth-order Taylor coefficient of ell-star equals (4/5)(Delta - 12 Psi), trace part included', R_(t4) == pred and t4 >= 0)
        vals4.append(str(t4))
    ck('fourth-order value vanishes on the null rank-one direction and is positive on the order-3 nilpotent direction',
       F(vals4[-2]) == 0 and F(vals4[-1]) > 0)
    c0, s0 = sp.symbols('c s')
    eta_s = sp.diag(-1, 1, 1, 1)
    H = sp.hessian(f4, xs)
    w = sp.Matrix([c0, s0, 0, 0])
    p = w * w.T - ((-c0 ** 2 + s0 ** 2) / 4) * eta_s
    pt = [p[0, 0], p[0, 1], p[0, 2], p[0, 3], p[1, 1] - p[0, 0] / 3, p[2, 2] - p[0, 0] / 3, p[1, 2], p[1, 3], p[2, 3]]
    sub = dict(zip(xs, pt))
    ck('fourth-order form and its gradient vanish on the eta-multiple plus rank-one cone',
       sp.expand(f4.subs(sub)) == 0 and all(sp.expand(sp.diff(f4, x).subs(sub)) == 0 for x in xs))
    ck('fourth-order form is even', sp.expand(f4 - f4.subs({x: -x for x in xs}, simultaneous=True)) == 0)
    cp = sp.Poly(H.subs(sub).charpoly(sp.Symbol('X')).as_expr(), sp.Symbol('X')).all_coeffs()
    lead = sp.factor(sp.expand(cp[5]))
    target = -sp.Rational(2359296, 3125) * (c0 ** 2 + s0 ** 2) ** 4 * (c0 ** 4 + 6 * c0 ** 2 * s0 ** 2 + s0 ** 4) ** 2 * (81 * c0 ** 4 + 126 * c0 ** 2 * s0 ** 2 + 89 * s0 ** 4)
    ck('Hessian on the cone has rank exactly 5: four zero eigenvalues and a nowhere-vanishing fifth symmetric function',
       all(sp.expand(q) == 0 for q in cp[6:]) and sp.expand(lead - target) == 0)
    ck('nonzero Hessian eigenvalues on the cone are positive (alternating characteristic coefficients at three sample points)',
       all(all((-1) ** i * cp[i].subs({c0: cv, s0: sv}) > 0 for i in range(6)) for cv, sv in [(1, 0), (0, 1), (1, 1)]))

    # ---- V. second-order vanishing on the eta-multiple plus rank-one family ------------------------------
    ok2 = True
    for wv, a0, c1 in [([2, 1, 0, 0], F(1), F(1, 5)), ([1, 2, 0, 1], F(3, 2), F(-1, 5)), ([1, 1, 0, 0], F(1), F(1, 2)), ([0, 1, 2, 0], F(2), F(1, 7)),
                       ([3, 1, -1, 2], F(1, 2), F(1, 9)), ([1, 0, 1, 0], F(1), F(-1, 3))]:
        y0 = [[a0 * eta_m[i][j] + c1 * wv[i] * wv[j] for j in range(4)] for i in range(4)]
        assert base.signature(y0) == (3, 1)
        ok2 &= ell_closed(y0) == 0 and dot(ELL, base.q_of(y0)) == 0
        y0i = base.inv4(y0)
        X0 = [[y0i[i][j] * ETA[j] for j in range(4)] for i in range(4)]
        for i0, j0 in pos:                                                   # all ten coordinate directions of the fibre
            sdir = base.sm({(i0, j0): 1})
            X1 = [[-v * ETA[j] for j, v in enumerate(row)] for row in mm(mm(y0i, sdir), y0i)]
            Xd = [[Dual(X0[i][j], X1[i][j]) for j in range(4)] for i in range(4)]
            e = charpoly_e(Xd)
            m, P = [], [[Dual(F(int(i == j))) for j in range(4)] for i in range(4)]
            for _ in range(4):
                m.append(ETA[0] * P[0][0])
                P = mm(P, Xd)
            val = N0_of(e) - 12 * N2_of(e, m)
            ok2 &= val.a == 0 and val.b == 0
    ck('ell-star and its full gradient vanish on eta-multiples plus rank one (timelike, spacelike and null vectors; exact dual numbers)', ok2)

    deps = {p_: hashlib.sha256((ROOT / p_).read_bytes()).hexdigest() for p_ in [
        'tests/program-focus/d2_cone_decision_probe.py', 'lab/process/d2-spectral-form-preregistration-2026-12-15.json']}
    return {
        'outcome': 'ESTABLISHED',
        'statement': 'ell-star o q is nonnegative on a neighbourhood of the section metric; its fourth-order form is nonnegative with zero set the eta-multiple plus rank-one cone and transverse Hessian of rank 5.',
        'ell_closed_form': '(2/5) (N0 - 12 N2) / e4 with X = y^-1 eta, e_j elementary symmetric functions of X, m_j = (eta X^j)_00',
        'N0': '-9 e1^2 e4 + e1 e2 e3 + 32 e2 e4 - 9 e3^2',
        'N2': 'e1^3 m1 m2 - e1^2 e2 m1^2 + e1^2 e3 m0 m1 - e1^2 e4 m0^2 - e1^2 m1 m3 + e1^2 m2^2 - 5 e1 e2 m1 m2 + 2 e1 e3 m0 m2 - e1 e3 m1^2 - e1 e4 m0 m1 - 3 e1 m2 m3 + 4 e2^2 m1^2 - 4 e2 e3 m0 m1 + 4 e2 e4 m0^2 + 6 e2 m1 m3 - 3 e3 m0 m3 + e3 m1 m2 + 2 e4 m1^2 + 2 m3^2',
        'mu_closed_form': '(e1^2 e4 + e1 e2 e3 - 16 e2 e4 - e3^2) / e4',
        'f4_invariant_form': '(64/15) a^2 q2 - (32/5) a q3 - (32/5) a vTv + (8/5) |v|^4 + 8 |v|^2 q2 + (2/5) q2^2 - (48/5) vT^2v',
        'hessian_fifth_symmetric_function': str(-lead),
        'bank': rows, 'fourth_order_values': vals4,
        'check_count': len(checks), 'checks': sorted(set(checks)), 'dependencies': deps,
        'probe_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--verify', action='store_true')
    a = ap.parse_args()
    r = run()
    if a.write:
        OUT.write_text(json.dumps(r, indent=2) + '\n')
    if a.verify:
        assert json.loads(OUT.read_text()) == r, 'exact certificate mismatch'
        print('PASS exact replay')
    print(json.dumps({k: r[k] for k in ['outcome', 'check_count', 'fourth_order_values']}, indent=1))
    for row in r['bank']:
        print(row)
