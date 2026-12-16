#!/usr/bin/env python3
"""Exact probe for d2-regulator-class-2026-12-16.

Six questions about the fixed-connection leading D2 coefficient B_y, answered with exact rational
arithmetic and computer algebra only:

  I    invariant part: the Euler form vanishes in the coefficient space; ell-star annihilates the
       two Lorentz-invariant vectors; dual functionals for the Weyl-squared and scalar-squared
       coefficients and their signs on positively co-diagonal metrics;
  II   Lorentz-invariant weights: invariance of the density, finite stabilizers at regular points
       of each spectral class, and the Weyl-type slice Jacobian;
  III  signature: a second implementation valid for any section metric; positivity in
       positive-definite signature and indefiniteness in Lorentzian signature;
  IV   object: this chain's implementation against the owner's Clifford-contraction control
       matrices, and the connection-eliminated leading matrices against -B/8;
  V    admissibility: the class A of metrics keeping the section's 3+1 split.

The primary registered question (ell-star >= 0 on all of A) is NOT decided here: the probe certifies a
proved subfamily, exact finite evidence and controls, and records the outcome UNDETERMINED.

    python3 tests/program-focus/d2_regulator_class_probe.py --write
    python3 tests/program-focus/d2_regulator_class_probe.py --verify
"""
import itertools
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import d2_cone_decision_probe as base          # noqa: E402
import d2_spectral_form_probe as spec          # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/d2-regulator-class-certificates.json'
PAIRS, ETA, MU, ELL, dot = base.PAIRS, base.ETA, base.MU, base.ELL, base.dot
# dual functionals of the invariant vectors [Weyl^2], [R^2] (block coordinates)
AW = [F(1, 24), F(1, 24), F(1, 24), F(-1, 24), F(19, 144), F(19, 144), F(-1, 16)]
AR = [F(5, 72), F(-1, 18), F(5, 72), F(-1, 144), F(5, 432), F(5, 432), F(0)]
CW = {'same': F(1, 45), 'dual': F(1, 120), 'adj': F(19, 1440)}
CR = {'same': F(1, 108), 'dual': F(0), 'adj': F(1, 864)}
SYM = [(i, j) for i in range(4) for j in range(i, 4)]


# ---------------------------------------------------------------- small exact helpers
def fm(y):
    return [[F(x) for x in r] for r in y]


def det(M):
    m = [[F(x) for x in r] for r in M]
    n, d = len(m), F(1)
    for j in range(n):
        k = next((k for k in range(j, n) if m[k][j] != 0), None)
        if k is None:
            return F(0)
        if k != j:
            m[j], m[k] = m[k], m[j]
            d = -d
        d *= m[j][j]
        for i in range(j + 1, n):
            if m[i][j] != 0:
                z = m[i][j] / m[j][j]
                m[i] = [a - z * b for a, b in zip(m[i], m[j])]
    return d


def inertia(M):
    """(+, -, 0) of a rational symmetric matrix by exact congruence diagonalization."""
    m = [[F(x) for x in r] for r in M]
    n = len(m)
    pos = neg = 0
    act = list(range(n))
    while act:
        p = next((i for i in act if m[i][i] != 0), None)
        if p is None:
            pr = next(((i, j) for i in act for j in act if i < j and m[i][j] != 0), None)
            if pr is None:
                break
            i, j = pr                      # make the diagonal entry nonzero: row/col i += row/col j
            for k in range(n):
                m[i][k] += m[j][k]
            for k in range(n):
                m[k][i] += m[k][j]
            p = i
        d = m[p][p]
        pos, neg = pos + (d > 0), neg + (d < 0)
        for i in act:
            if i != p and m[i][p] != 0:
                z = m[i][p] / d
                for k in range(n):
                    m[i][k] -= z * m[p][k]
                for k in range(n):
                    m[k][i] -= z * m[k][p]
        act.remove(p)
    return pos, neg, n - pos - neg


def congr_full(L, y):
    return base.mm(base.mm(base.tr(L), fm(y)), L)


def in_A(y):
    """y_00 < 0 and positive-definite spatial block (Sylvester), exact."""
    h = [[F(y[i][j]) for j in (1, 2, 3)] for i in (1, 2, 3)]
    m2 = h[0][0] * h[1][1] - h[0][1] ** 2
    return bool(F(y[0][0]) < 0 and h[0][0] > 0 and m2 > 0 and det(h) > 0)


def perm(L, p):
    return [[L[p[i]][p[j]] for j in range(4)] for i in range(4)]


# ---------------------------------------------------------------- invariant quadratic forms
class Inv:
    """Riemann-squared, Ricci-squared and scalar-squared with the section metric, from the definition."""

    def __init__(self, kind):
        self.kind = kind

    def A(self, R):
        return R

    def bil(self, R1, R2):
        r = range(4)
        if self.kind == 'riem':
            return sum(F(ETA[a] * ETA[b] * ETA[c] * ETA[d]) * R1[a][b][c][d] * R2[a][b][c][d]
                       for a in r for b in r for c in r for d in r)
        ric = lambda R: [[sum(F(ETA[a]) * R[a][b][a][d] for a in r) for d in r] for b in r]   # noqa: E731
        r1, r2 = ric(R1), ric(R2)
        if self.kind == 'ric':
            return sum(F(ETA[b] * ETA[d]) * r1[b][d] * r2[b][d] for b in r for d in r)
        sc = lambda q: sum(F(ETA[b]) * q[b][b] for b in r)                                   # noqa: E731
        return sc(r1) * sc(r2)


class EntryForm:
    def __init__(self, idx):
        self.idx = idx

    def A(self, R):
        a, b, m, n = self.idx
        return R[a][b][m][n]

    def bil(self, x, y):
        return F(x * y)


def kind_of(P, Q):
    return 'same' if P == Q else ('dual' if P + Q == 5 else 'adj')


def spectral_sum(d, C):
    tot = F(0)
    for P, (a, b) in enumerate(PAIRS):
        for Q, (m, n) in enumerate(PAIRS):
            tot += C[kind_of(P, Q)] * 2 * (F(d[a]) - F(d[b])) ** 2 / (F(d[a]) * F(d[b]) * F(d[m]) * F(d[n]))
    return tot


# ---------------------------------------------------------------- second implementation, any signature
class GenForm:
    """B_y(R1,R2) = sum (y^-1 wedge y^-1)_{PQ} tr(A1_P A2_Q), A = R + y^-1 R^T y, for an arbitrary section metric g."""

    def __init__(self, g, y):
        self.g, self.y = fm(g), fm(y)
        self.gi, self.yi = base.inv4(self.g), base.inv4(self.y)
        yi = self.yi
        self.G = [[yi[m][r] * yi[n][t] - yi[m][t] * yi[n][r] for r, t in PAIRS] for m, n in PAIRS]

    def A(self, R):
        out = []
        for m, n in PAIRS:
            low = [[R[a][b][m][n] for b in range(4)] for a in range(4)]
            X = base.mm(self.gi, low)
            V = base.mm(base.mm(self.yi, base.tr(X)), self.y)
            out.append([[X[a][b] + V[a][b] for b in range(4)] for a in range(4)])
        return out

    def bil(self, A1, A2):
        return sum(self.G[i][j] * sum(A1[i][a][b] * A2[j][b][a] for a in range(4) for b in range(4))
                   for i in range(6) for j in range(6) if self.G[i][j] != 0)


def gram20(form):
    As = [form.A(base.riem_from_C(base.C_basis(k))) for k in range(20)]
    return [[form.bil(As[i], As[j]) for j in range(20)] for i in range(20)]


def symbol_matrix(y, xi, order):
    f = base.Form(y)
    As = []
    for i, j in order:
        p = [[0] * 4 for _ in range(4)]
        p[i][j] = p[j][i] = 1
        As.append(f.A(base.lin_curv(p, xi)))
    return [[f.bil(a, b) for b in As] for a in As]


# ---------------------------------------------------------------- aligned-shift closed form
def aligned_metric(a, v, h1, h2, h3):
    return [[-F(a), F(v), 0, 0], [F(v), F(h1), 0, 0], [0, 0, F(h2), 0], [0, 0, 0, F(h3)]]


def aligned_N(a, w, h1, h2, h3):
    a, w, h1, h2, h3 = map(F, (a, w, h1, h2, h3))
    N2 = (a + h1) * (h2 + h3) + 4 * (h2 - h3) ** 2
    N1 = (2 * a * h1 * (a + h1) * (h2 + h3) + (a * a + h1 * h1) * (h2 * h2 - 6 * h2 * h3 + h3 * h3)
          - 2 * a * h1 * (h2 + h3) ** 2 + (a + h1) * (h2 + h3) * (h2 * h2 + h3 * h3) + 4 * h2 * h3 * (h2 - h3) ** 2)
    k = [1 / a, 1 / h1, 1 / h2, 1 / h3]
    th = [k[0] * k[1] + k[2] * k[3], k[0] * k[2] + k[1] * k[3], k[0] * k[3] + k[1] * k[2]]
    N0 = (th[0] * (th[1] - th[2]) ** 2 + th[1] * (th[2] - th[0]) ** 2 + th[2] * (th[0] - th[1]) ** 2) * (a * h1) ** 3 * (h2 * h3) ** 3
    return N0 + N1 * w + N2 * w * w


def run():
    checks = []

    def ck(name, ok):
        if not ok:
            raise AssertionError(name)
        checks.append(name)

    eta_m = [[F(ETA[i]) if i == j else F(0) for j in range(4)] for i in range(4)]
    # ============================================================ I. invariant part
    c10 = {k: base.project(Inv(k)) for k in ('riem', 'ric', 'scal')}
    q = {k: base.reduce7(c10[k]) for k in c10}
    euler10 = [c10['riem'][i] - 4 * c10['ric'][i] + c10['scal'][i] for i in range(10)]
    ck('Euler quadratic form is nonzero as a form but zero in the seven coefficient coordinates',
       any(v != 0 for v in euler10) and all(v == 0 for v in base.reduce7(euler10)))
    weyl = [q['riem'][i] - 2 * q['ric'][i] + q['scal'][i] / 3 for i in range(7)]
    ck('ell-star annihilates Riemann-squared, Ricci-squared, scalar-squared and Weyl-squared',
       all(dot(ELL, v) == 0 for v in (q['riem'], q['ric'], q['scal'], weyl)))
    ck('the classes of Weyl-squared and scalar-squared are independent', base.rank([weyl, q['scal']]) == 2)
    ck('dual functionals: aW(Weyl^2)=1, aW(R^2)=0, aR(Weyl^2)=0, aR(R^2)=1',
       (dot(AW, weyl), dot(AW, q['scal']), dot(AR, weyl), dot(AR, q['scal'])) == (1, 0, 0, 1))
    ck('mu = 40 aW - 24 aR', [40 * a - 24 * b for a, b in zip(AW, AR)] == MU)
    ck('planted wrong dual functional is rejected', dot([x * 2 for x in AW], weyl) != 1)
    inv_bank = [base.METRICS[1], base.METRICS[3], [[-2, 1, 0, 0], [1, 3, 1, 0], [0, 1, 5, 2], [0, 0, 2, 7]],
                [[-1, 0, 2, 1], [0, 2, 0, 1], [2, 0, 1, 0], [1, 1, 0, 3]]]
    rows, inv_ok, ell_moves = [], True, False
    for y in inv_bank:
        q0 = base.q_of(y)
        for u in (F(3, 5), F(5, 13)):
            yb = congr_full(base.boost_x(u), y)
            assert base.signature(yb) == (3, 1)
            q1 = base.q_of(yb)
            rows.append([a - b for a, b in zip(q1, q0)])
            inv_ok &= dot(AW, q1) == dot(AW, q0) and dot(AR, q1) == dot(AR, q0)
            ell_moves |= dot(ELL, q1) != dot(ELL, q0)
    ck('aW and aR are unchanged by boosts on the invariance bank', inv_ok)
    ck('boost-invariant functionals of the seven coordinates form a space of dimension exactly 2', base.rank(rows) == 5)
    ck('ell-star is not boost-invariant', ell_moves)
    entry_ok = True
    for P, (a, b) in enumerate(PAIRS):
        for Q, (m, n) in enumerate(PAIRS):
            q7 = base.reduce7(base.project(EntryForm((a, b, m, n))))
            s = ETA[a] * ETA[b] * ETA[m] * ETA[n]
            entry_ok &= dot(AW, q7) == s * CW[kind_of(P, Q)] and dot(AR, q7) == s * CR[kind_of(P, Q)]
    ck('aW and aR on each squared curvature entry: eps_P eps_Q times (1/45, 1/120, 19/1440) and (1/108, 0, 1/864)', entry_ok)
    lor = [base.mm(base.boost_x(F(1, 2)), base.rot(F(1, 2), F(-1, 3), 1)), base.mm(base.rot(1, F(1, 5), 2), base.boost_x(F(-3, 5)))]
    dsamples = [[2, 3, 5, 7], [F(1, 2), 1, 4, 9], [3, 1, 1, 2]]
    cod = []
    for (li, L), d in itertools.product(enumerate(lor), dsamples):
        y = base.congr(L, [-F(d[0]), F(d[1]), F(d[2]), F(d[3])])
        qy = base.q_of(y)
        ck('spectral closed forms of aW and aR on boosted positively co-diagonal metrics',
           dot(AW, qy) == spectral_sum(d, CW) and dot(AR, qy) == spectral_sum(d, CR))
        ck('both invariant couplings are positive off the conformal ray in the positively co-diagonal class',
           dot(AW, qy) > 0 and dot(AR, qy) > 0)
        cod.append({'frame': li, 'd': [str(F(x)) for x in d], 'aW': str(dot(AW, qy)), 'aR': str(dot(AR, qy))})
    near_c = [[eta_m[i][j] + (F(1, 50) if (i, j) in ((0, 1), (1, 0)) else 0) for j in range(4)] for i in range(4)]
    qn = base.q_of(near_c)
    # second-order form of the invariant part at the section: a single direction times the traceless norm
    sdirs = [base.sm({(0, 0): 1}), base.sm({(0, 1): 1}), base.sm({(1, 2): 1}), base.sm({(0, 1): 1, (1, 2): 1}),
             base.sm({(0, 0): 2, (1, 2): 1, (0, 2): -1}), base.sm({(0, 1): 1, (0, 2): 2, (2, 3): -1, (3, 3): 1}),
             base.sm({(0, 0): -1, (0, 3): 1, (1, 2): 2, (2, 2): 1}), base.sm({(1, 1): 1, (2, 2): -3, (0, 3): 5, (1, 3): 2})]
    hess_ok, tl_signs = True, set()
    for sd in sdirs:
        ah = [[F(ETA[i]) * F(sd[i][j]) for j in range(4)] for i in range(4)]
        a2 = base.mm(ah, ah)
        tl = sum(a2[i][i] for i in range(4)) - sum(ah[i][i] for i in range(4)) ** 2 / 4
        ser = base.reduce7(base.project(base.FormSer(sd)))
        c2 = [base.Ser.lift(x).c[2] for x in ser]
        lower = all(base.Ser.lift(x).c[k] == 0 for x in ser for k in (0, 1))
        hess_ok &= lower and dot(AW, c2) == F(2, 3) * tl and dot(AR, c2) == F(1, 9) * tl and dot(MU, c2) == 24 * tl
        tl_signs.add((tl > 0) - (tl < 0))
    ck('second order at the section: aW = (2/3) T, aR = (1/9) T, mu = 24 T with T the traceless norm of eta^-1(y - eta); T takes both signs',
       hess_ok and tl_signs >= {1, -1})
    ck('on the tilted ray at distance 1/50 from the section both invariant couplings are negative',
       dot(AW, qn) < 0 and dot(AR, qn) < 0 and in_A(near_c))

    # ============================================================ II. Lorentz-invariant weights
    for L in lor + [perm(base.boost_x(F(1, 3)), [0, 2, 1, 3])]:
        ck('test transformations are Lorentz', congr_full(L, eta_m) == eta_m)
        J = []
        for (i, j) in SYM:
            E = [[F(int((r, c) in ((i, j), (j, i)))) for c in range(4)] for r in range(4)]
            Y = congr_full(L, E)
            J.append([Y[r][c] for (r, c) in SYM])
        ck('congruence by a Lorentz transformation preserves Lebesgue measure on symmetric matrices and det y',
           abs(det(J)) == 1 and det(congr_full(L, inv_bank[2])) == det(inv_bank[2]))
    gens = []
    for a, b in PAIRS:                      # so(eta): omega = eta^-1 A, A antisymmetric
        A = [[0] * 4 for _ in range(4)]
        A[a][b], A[b][a] = 1, -1
        gens.append([[F(ETA[i]) * A[i][j] for j in range(4)] for i in range(4)])

    def orbit_rank(y):
        y = fm(y)
        rws = []
        for om in gens:
            dY = [[sum(om[k][i] * y[k][j] for k in range(4)) + sum(y[i][k] * om[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
            rws.append([dY[r][c] for (r, c) in SYM])
        return base.rank(rws)
    two_neg = base.congr(lor[0], [F(2), F(-3), F(1), F(1, 2)])
    cplx = [[-1, 1, 0, 0], [1, 2, 0, 0], [0, 0, 3, 0], [0, 0, 0, 5]]
    ppos = base.congr(lor[1], [-F(2), F(3), F(5), F(7)])
    cls = {'positive': spec.real_root_count(ppos), 'two-negative': spec.real_root_count(two_neg), 'complex': spec.real_root_count(cplx)}
    ck('class representatives are regular: (4 real, 4 positive), (4 real, 2 positive), (2 real, 2 positive)',
       cls == {'positive': (4, 4, True), 'two-negative': (4, 2, True), 'complex': (2, 2, True)})
    ck('Lorentz orbits of regular metrics of all three classes are 6-dimensional (finite stabilizer)',
       orbit_rank(ppos) == orbit_rank(two_neg) == orbit_rank(cplx) == 6)
    ck('control: the orbit dimension drops at the section and at a repeated eigenvalue',
       orbit_rank(eta_m) == 0 and orbit_rank([[-1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 3]]) == 3)
    for d in ([2, 3, 5, 7], [F(1, 2), 1, 4, 9], [5, 1, 2, 3]):
        D = [[F(ETA[i]) * F(d[i]) if i == j else F(0) for j in range(4)] for i in range(4)]
        J = []
        for om in gens:
            dY = [[sum(om[k][i] * D[k][j] for k in range(4)) + sum(D[i][k] * om[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
            J.append([dY[r][c] for (r, c) in SYM])
        for a in range(4):
            J.append([F(ETA[a]) if (r, c) == (a, a) else F(0) for (r, c) in SYM])
        want = F(1)
        bad = F(1)
        for a, b in PAIRS:
            want *= abs(F(d[a]) - F(d[b]))
            bad *= abs(F(d[a]) + F(d[b]))
        ck('slice Jacobian on the positively co-diagonal class is prod |d_a - d_b|', abs(det(J)) == want)
        ck('planted wrong spectral density prod |d_a + d_b| is rejected', abs(det(J)) != bad)
    ck('mu is constant on Lorentz orbits and positive on the positively co-diagonal representative',
       spec.mu_closed(ppos) == base.mu_closed_form([2, 3, 5, 7]) > 0 and spec.mu_closed(congr_full(lor[0], cplx)) == spec.mu_closed(cplx))

    # ============================================================ III. signature
    I4 = [[F(int(i == j)) for j in range(4)] for i in range(4)]
    ylor = [[-2, 1, 0, 1], [1, 3, 1, 0], [0, 1, 5, 2], [1, 0, 2, 7]]
    g1, g0 = gram20(GenForm(eta_m, ylor)), gram20(base.Form(ylor))
    ck('second implementation equals the inherited form on all 210 curvature pairs in Lorentzian signature', g1 == g0)
    yE = [[2, 1, 0, 1], [1, 3, 1, 0], [0, 1, 5, 2], [1, 0, 2, 7]]
    ck('Euclidean test metric is positive definite with distinct relative eigenvalues',
       all(det([r[:k] for r in yE[:k]]) > 0 for k in range(1, 5))
       and sp.Poly(sp.Matrix(yE).charpoly().as_expr()).discriminant() != 0)
    for g, y in ((eta_m, ylor), (I4, yE)):
        f = GenForm(g, y)
        sa = True
        for k in (0, 5, 11, 17):
            for Ap in f.A(base.riem_from_C(base.C_basis(k))):
                M = base.mm(f.y, Ap)
                sa &= all(M[i][j] == M[j][i] for i in range(4) for j in range(4))
        ck('y A_P is symmetric: A_P is y-self-adjoint in either signature', sa)
    inE = inertia(gram20(GenForm(I4, yE)))
    ck('positive-definite signature: the form is positive definite on all 20 curvature dimensions at a regular metric', inE == (20, 0, 0))
    inE2 = inertia(gram20(GenForm(I4, [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3]])))
    ck('positive-definite signature: semidefinite with kernel of dimension 1 at a double eigenvalue, zero at the section',
       inE2 == (19, 0, 1) and inertia(gram20(GenForm(I4, I4))) == (0, 0, 20))
    inL = inertia(g0)
    inLd = inertia(gram20(base.Form([[-2, 0, 0, 0], [0, 3, 0, 0], [0, 0, 5, 0], [0, 0, 0, 7]])))
    ck('Lorentzian signature: the same form is indefinite of full rank at regular metrics',
       inL[0] > 0 and inL[1] > 0 and inL[2] == 0 and inLd[0] > 0 and inLd[1] > 0 and inLd[2] == 0)
    sym_rows = []
    for xi in ([1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 0], [1, 2, 3, 0], [0, 0, 1, 1], [1, 0, 2, -1], [2, 1, 0, 3], [0, 1, 1, 1], [1, 1, 1, 1], [3, 0, 1, 2]):
        for (i, j) in SYM:
            p = [[0] * 4 for _ in range(4)]
            p[i][j] = p[j][i] = 1
            sym_rows.append(base.coords(base.lin_curv(p, xi)))
    ck('linearized curvature symbols span all 20 algebraic curvature dimensions', base.rank(sym_rows) == 20)

    # ============================================================ IV. object
    c4 = json.loads((ROOT / 'lab/process/d2-metric-fourth-certificates.json').read_text())
    cn = json.loads((ROOT / 'lab/process/d2-fourth-normal-certificates.json').read_text())
    order = [tuple(x) for x in c4['metric_amplitude_order']]
    pts = {'section': eta_m, 'off_section_1': [[-2, 0, 0, 0], [0, 3, 0, 0], [0, 0, 5, 0], [0, 0, 0, 7]],
           'off_section_2': [[-3, 0, 0, 0], [0, 2, 0, 0], [0, 0, 4, 0], [0, 0, 0, 9]]}
    ok = True
    for c in c4['native_controls']:
        B = symbol_matrix(pts[c['point']], c['xi'], order)
        ok &= all(F(c['matrix'][i][j]) == F(-39, 2) * B[i][j] for i in range(10) for j in range(10))
    ck('this chain reproduces all 12 owner Clifford-contraction control matrices as -(39/2) B', ok and len(c4['native_controls']) == 12)
    ck('owner control value B(p11,p11) = 1/72 at diag(-2,3,5,7), xi = e0',
       symbol_matrix(pts['off_section_1'], [1, 0, 0, 0], order)[4][4] == F(1, 72))
    nm = {'off1': 'off_section_1', 'off2': 'off_section_2', 'section': 'section'}
    ok = planted = True
    nz = 0
    for c in cn['native_controls']:
        xi = [int(i == c['normal']) for i in range(4)]
        B = symbol_matrix(pts[nm[c['point']]], xi, order)
        for i in range(10):
            for j in range(10):
                ok &= F(c['matrix'][i][j]) == F(-1, 8) * B[i][j]
                nz += B[i][j] != 0
                planted &= F(c['matrix'][i][j]) == F(-1, 4) * B[i][j]
    ck('connection-eliminated leading matrices equal -B/8 at all six published controls, entry by entry', ok and nz >= 20)
    ck('planted wrong constant -1/4 is rejected', not planted)
    ext = []
    if '--no-extended' not in sys.argv:
        argv, sys.argv = sys.argv, [sys.argv[0], '--verify']       # the owner probe replays itself on import
        try:
            import d2_fourth_normal_probe as fnp
        finally:
            sys.argv = argv
        n = fnp.n
        assert [tuple(p) for p in n.PAIRS] == order
        for yd in ((-1, 2, 3, 5), (-5, 1, 2, 11), (-2, 3, 5, 7), (-1, 1, 1, 3), (-7, 2, 2, 2)):
            for tau in range(4):
                xi = tuple(int(i == tau) for i in range(4))
                bs, qs = [], []
                for p in n.BASIS:
                    raw, metric, b, *_ = n.mixed_native_symbol(p, xi, fnp.s.diag(*yd))
                    metric = tuple(map(fnp.s.Rational, metric))
                    b = {(a.bit_length() - 1, M): fnp.s.Rational(v) for (a, M), v in b.items()}
                    qb, _pb = fnp.project_and_act(b, metric, tau)
                    bs.append(b)
                    qs.append(qb)
                H = [[fnp.pair(bs[i], qs[j], metric) for j in range(10)] for i in range(10)]
                B = symbol_matrix([[yd[i] if i == j else 0 for j in range(4)] for i in range(4)], list(xi), order)
                ck('extended: owner eliminated Gram equals -B/8 on further diagonal metrics and all four axis normals',
                   all(F(str(H[i][j])) == F(-1, 8) * B[i][j] for i in range(10) for j in range(10)))
                ext.append({'y': list(yd), 'normal': tau, 'nonzero_entries': sum(B[i][j] != 0 for i in range(10) for j in range(10))})

    # ============================================================ V. admissibility class A
    ck('A contains the section and the static and tilted-ray controls', in_A(eta_m) and in_A(near_c) and in_A(aligned_metric(2, 0, 3, 5, 7)))
    ck('none of the eight balance certificate metrics lies in A', not any(in_A(y) for y in base.METRICS))
    bal = json.loads((ROOT / 'lab/process/d2-cone-decision-codiagonal-balance.json').read_text())
    bpts = bal['points'] if isinstance(bal, dict) else bal
    bm = [base.congr([[F(x) for x in r] for r in pt['L']], [F(x) for x in pt['D']]) for pt in bpts]
    ck('none of the eight metrics of the two-negative co-diagonal balance lies in A', len(bm) == 8 and not any(in_A(y) for y in bm))
    # two-negative regular metrics admit no common 3+1 split with the section, for any section observer
    tn_ok = True
    us = [(F(1), F(0), F(0), F(0))] + [tuple(base.boost_x(u)[0]) for u in (F(1, 3), F(-1, 2), F(4, 5))]
    Rq, bq = base.rot(F(1, 2), F(1, 3), F(-1)), base.boost_x(F(2, 3))[0]
    us.append(tuple(sum(F(Rq[i][k]) * bq[k] for k in range(4)) for i in range(4)))
    for d in ([2, -3, 1, F(1, 2)], [F(1, 3), -1, 4, 2], [5, -1, 2, 3], [1, -7, 3, 3]):
        D = [[F(d[i]) if i == j else F(0) for j in range(4)] for i in range(4)]      # y = diag(+,-,+,+): relative eigenvalues (-,-,+,+)
        assert base.signature(D) == (3, 1) and spec.real_root_count(D)[:2] == (4, 2)
        Di = base.inv4(D)
        for u in us:
            assert sum(ETA[i] * u[i] * u[i] for i in range(4)) == -1
            yuu = sum(D[i][i] * u[i] * u[i] for i in range(4))
            ub = [ETA[i] * u[i] for i in range(4)]
            yinv = sum(Di[i][i] * ub[i] * ub[i] for i in range(4))
            tn_ok &= not (yuu < 0 and yinv < 0)
    ck('sampled observers: a co-diagonal metric with two negative relative eigenvalues never has both y(u,u) < 0 and y^-1(u,u) < 0', tn_ok)
    # aligned shift: closed form, both block types
    a_, w_, h1_, h2_, h3_ = sp.symbols('a w h1 h2 h3', positive=True)
    dl = a_ * h1_ + w_
    s_, p_, m1_, k2_, k3_ = (a_ + h1_) / dl, 1 / dl, -h1_ / dl, 1 / h2_, 1 / h3_
    th_, sm_ = p_ + k2_ * k3_, s_ * (k2_ + k3_)
    pr_ = k2_ * k3_ * (s_ ** 2 - 2 * p_) + p_ * (k2_ ** 2 + k3_ ** 2)
    zz_ = -(m1_ ** 2 + s_ * m1_ + p_) / (s_ ** 2 - 4 * p_)
    qsym = th_ * (sm_ ** 2 - 4 * pr_) * (1 - 12 * zz_) + pr_ * sm_ - 4 * th_ * pr_ + th_ ** 2 * sm_
    al_, be2_ = sm_ / 2, pr_ - sm_ ** 2 / 4
    ck('aligned shift: resolvent form equals 2 alpha (alpha - theta)^2 + beta^2 [2 alpha + 8 theta (6 zeta - 1)]',
       sp.simplify(qsym - (2 * al_ * (al_ - th_) ** 2 + be2_ * (2 * al_ + 8 * th_ * (6 * zz_ - 1)))) == 0)
    ck('aligned shift: 4 zeta - 1 = (a - h1)^2 / (4 w - (a - h1)^2), so zeta >= 1/4 for a complex block',
       sp.simplify(4 * zz_ - 1 - (a_ - h1_) ** 2 / (4 * w_ - (a_ - h1_) ** 2)) == 0)
    N2s = (a_ + h1_) * (h2_ + h3_) + 4 * (h2_ - h3_) ** 2
    N1s = (2 * a_ * h1_ * (a_ + h1_) * (h2_ + h3_) + (a_ ** 2 + h1_ ** 2) * (h2_ ** 2 - 6 * h2_ * h3_ + h3_ ** 2)
           - 2 * a_ * h1_ * (h2_ + h3_) ** 2 + (a_ + h1_) * (h2_ + h3_) * (h2_ ** 2 + h3_ ** 2) + 4 * h2_ * h3_ * (h2_ - h3_) ** 2)
    ks = [1 / a_, 1 / h1_, 1 / h2_, 1 / h3_]
    ths = [ks[0] * ks[1] + ks[2] * ks[3], ks[0] * ks[2] + ks[1] * ks[3], ks[0] * ks[3] + ks[1] * ks[2]]
    N0s = (ths[0] * (ths[1] - ths[2]) ** 2 + ths[1] * (ths[2] - ths[0]) ** 2 + ths[2] * (ths[0] - ths[1]) ** 2) * (a_ * h1_) ** 3 * (h2_ * h3_) ** 3
    Nsym = N0s + N1s * w_ + N2s * w_ ** 2
    ck('aligned shift: resolvent form equals N / (h2^3 h3^3 (a h1 + w)^3) with N quadratic in the squared shift',
       sp.simplify(qsym - Nsym / (h2_ ** 3 * h3_ ** 3 * dl ** 3)) == 0)
    aligned = []
    for (a, v, h1, h2, h3) in ((2, 1, 3, 5, 7), (1, 3, 2, 1, 4), (F(1, 2), 2, 1, 3, 3), (3, F(1, 2), 1, 2, 5), (1, 1, 1, 1, 1), (4, 5, 2, 7, 1), (1, 2, 5, 1, 1)):
        y = aligned_metric(a, v, h1, h2, h3)
        assert in_A(y)
        w = F(v) ** 2
        N = aligned_N(a, w, h1, h2, h3)
        native = dot(ELL, base.q_of(y))
        ck('aligned shift: ell-star = (2/5) N / (h2^2 h3^2 (a h1 + w)^2) equals the native value, and N >= 0',
           native == F(2, 5) * N / (F(h2) ** 2 * F(h3) ** 2 * (F(a) * F(h1) + w) ** 2) and N >= 0)
        aligned.append({'a': str(F(a)), 'v': str(F(v)), 'h': [str(F(h1)), str(F(h2)), str(F(h3))],
                        'block': 'complex' if 4 * w > (F(a) - F(h1)) ** 2 else 'real', 'ell': str(native)})
    ck('aligned samples include both a real and a complex block', {r['block'] for r in aligned} == {'real', 'complex'})
    # exact finite evidence on a deterministic grid in A
    rots = [base.rot(0, 0, 0), base.rot(F(1, 2), F(-1, 3), 1), base.rot(1, F(1, 5), 2), base.rot(F(-2, 3), 1, F(1, 4))]
    hs = [(1, 1, 1), (1, 2, 3), (F(1, 2), 1, 5), (3, 3, 1), (1, 4, 9), (2, F(1, 3), 7)]
    vs = [(0, 0, 0), (1, 0, 0), (0, 2, 0), (1, 1, 0), (1, 1, 1), (3, -1, 2), (F(1, 2), 0, -4), (5, 5, 0), (0, F(1, 3), F(1, 3)), (2, -3, 1)]
    grid_n, grid_min, grid_zero, natives = 0, None, 0, 0
    for a in (F(1, 3), 1, 4):
        for h in hs:
            for Rm in rots:
                R3 = [r[1:] for r in Rm[1:]]
                H = [[sum(R3[k][i] * F(h[k]) * R3[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
                for v in vs:
                    y = [[-F(a)] + [F(x) for x in v]] + [[F(v[i])] + H[i] for i in range(3)]
                    assert in_A(y)
                    val = spec.ell_closed(y)
                    if grid_n % 37 == 0:
                        assert val == dot(ELL, base.q_of(y))
                        natives += 1
                    if val < 0:
                        raise AssertionError('negative value of ell-star in A: registered question would be RULED OUT')
                    grid_zero += val == 0
                    if val > 0 and (grid_min is None or val < grid_min):
                        grid_min = val
                    grid_n += 1
    ck('finite evidence: ell-star >= 0 on every metric of the deterministic rational grid in A (closed form; native on a subsample)',
       grid_n == 720 and natives >= 19)
    wv = (F(1, 2), 1, 2, 0)
    zy = [[eta_m[i][j] + F(1, 2) * F(wv[i]) * F(wv[j]) for j in range(4)] for i in range(4)]
    ck('a zero-family metric eta + c w w^T with a time component of w lies in A and gives exactly zero',
       in_A(zy) and spec.ell_closed(zy) == 0 and dot(ELL, base.q_of(zy)) == 0)
    # outside A the sign is lost even in the positively co-diagonal class
    Lneg = base.mm(perm(base.boost_x(F(1, 2)), [0, 2, 1, 3]), perm(base.boost_x(F(4, 5)), [0, 3, 2, 1]))
    yneg = base.congr(Lneg, [-F(1, 4), F(7, 2), F(8), F(2)])
    vneg = dot(ELL, base.q_of(yneg))
    ck('outside A: a positively co-diagonal metric with ell-star < 0 (native and closed form agree), mu > 0',
       congr_full(Lneg, eta_m) == eta_m and spec.real_root_count(yneg) == (4, 4, True) and not in_A(yneg)
       and vneg == spec.ell_closed(yneg) < 0 < spec.mu_closed(yneg))
    ck('control: dropping the condition y_00 < 0 from the class test would admit that negative metric',
       F(yneg[0][0]) > 0 and all(det([[yneg[i][j] for j in range(1, k + 1)] for i in range(1, k + 1)]) > 0 for k in (1, 2, 3)))

    cert = {
        'outcome': 'UNDETERMINED',
        'registered_question': 'ell-star >= 0 on all of A = {y_00 < 0, spatial block positive definite}',
        'statement': 'No negative value found and a proved aligned-shift subfamily; no proof on all of A. Secondary structure established as listed.',
        'check_count': len(checks), 'checks': sorted(set(checks)),
        'weyl_class_block': [str(x) for x in weyl], 'scalar_class_block': [str(x) for x in q['scal']],
        'aW_block': [str(x) for x in AW], 'aR_block': [str(x) for x in AR],
        'entry_constants': {'aW': {k: str(v) for k, v in CW.items()}, 'aR': {k: str(v) for k, v in CR.items()}},
        'codiagonal_couplings': cod,
        'euclidean_inertia_regular': list(inE), 'euclidean_inertia_double_eigenvalue': list(inE2),
        'lorentzian_inertia_regular': list(inL), 'lorentzian_inertia_diag_2_3_5_7': list(inLd),
        'eliminated_over_fixed_connection_form': '-1/8', 'fixed_connection_constant': '-39/2',
        'extended_eliminated_cases': ext,
        'aligned_samples': aligned,
        'grid_in_A': {'metrics': grid_n, 'exact_zeros': grid_zero, 'smallest_positive_value': str(grid_min), 'native_subsample': natives},
        'negative_outside_A': {'y': [[str(x) for x in r] for r in yneg], 'ell': str(vneg), 'mu': str(spec.mu_closed(yneg))},
    }
    return cert


def main():
    cert = run()
    text = json.dumps(cert, indent=1) + '\n'
    if '--write' in sys.argv:
        OUT.write_text(text)
    if '--verify' in sys.argv:
        if '--no-extended' in sys.argv:        # fast replay: everything except the slow owner-probe comparison
            old = json.loads(OUT.read_text())
            skip = ('extended_eliminated_cases', 'checks', 'check_count')
            assert {k: v for k, v in old.items() if k not in skip} == {k: v for k, v in cert.items() if k not in skip}, 'certificate replay mismatch'
            assert set(cert['checks']) <= set(old['checks'])
        else:
            assert OUT.read_text() == text, 'certificate replay mismatch'
        print('PASS exact replay')
    print(json.dumps({k: cert[k] for k in ['outcome', 'check_count', 'euclidean_inertia_regular', 'lorentzian_inertia_regular', 'grid_in_A']}, indent=1))


if __name__ == '__main__':
    main()
