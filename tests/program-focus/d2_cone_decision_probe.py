#!/usr/bin/env python3
"""Exact decision of the SO(3)-invariant D2 all-clock cone.

Certifies, in exact rational arithmetic and with no optimizer:
  I.   a strictly positive balance of eight SO(3)-orbit averages of rank 7, in the
       owned invariant coordinates W of d2-invariant-cone-certificates.json;
  II.  agreement of an independent electric/magnetic/spatial block implementation
       with the inherited native pipeline (all 210 coefficients, and one invertible
       7x7 map between the two invariant coordinate systems);
  III. a Lorentz-invariant functional that is a manifest sum of positive terms on
       metrics diagonal in an eta-orthonormal frame with positive relative eigenvalues;
  IV.  the exact Taylor classification at the section metric through fourth order.
The eight metrics and weights were fixed by a scratch scout before registration;
this file only reconstructs and verifies them.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse, hashlib, itertools, json, sys
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
OUT = ROOT / 'lab/process/d2-cone-decision-certificates.json'
BASIS = '93135c1fa5fa020f3b95f2df6cb06c419bbd00e3'
ETA = [-1, 1, 1, 1]
PAIRS = [(i, j) for i in range(4) for j in range(i + 1, 4)]
CP = [(i, j) for i in range(6) for j in range(i, 6) if (i, j) != (2, 3)]
HP = [(i, j) for i in range(20) for j in range(i, 20)]

# ---------------------------------------------------------------- fixed certificate data
METRICS = [
    [[0, 0, -1, -1], [0, 1, 0, 0], [-1, 0, -2, -1], [-1, 0, -1, 1]],
    [[-1, 0, 1, -1], [0, 2, 0, 1], [1, 0, 1, 2], [-1, 1, 2, 2]],
    [[-1, -1, 1, -2], [-1, 1, 0, -1], [1, 0, 0, 2], [-2, -1, 2, -2]],
    [[-2, 0, 1, -1], [0, 2, 2, -1], [1, 2, 2, -1], [-1, -1, -1, 2]],
    [[-1, 2, 0, 2], [2, -2, 1, -2], [0, 1, 2, 1], [2, -2, 1, 0]],
    [[0, 1, -2, -1], [1, 2, -2, -1], [-2, -2, 2, 1], [-1, -1, 1, 1]],
    [[-1, -2, 1, 0], [-2, -1, 2, 1], [1, 2, 0, 0], [0, 1, 0, 1]],
    [[2, -1, -2, 2], [-1, 1, 1, -1], [-2, 1, 2, -1], [2, -1, -1, 2]],
]
WEIGHTS = [246796295, 1990432384, 118663027, 82488114, 294627348, 44664246, 275978560, 304851052]
MU = [F(0), F(3), F(0), F(-3, 2), F(5), F(5), F(-5, 2)]      # Lorentz-invariant functional, block coordinates
ELL = [F(-6), F(-6), F(-6), F(-3), F(2), F(2), F(3)]          # residual near-section functional, block coordinates
NAMES = ['(trE)^2', 'trE trS', '(trS)^2', '|Ha|^2', '|E0|^2', '|S0|^2', '|Hs|^2', 'E0.S0', 'E0.Hs', 'S0.Hs']


# ---------------------------------------------------------------- truncated series over Q
NSER = 5


class Ser:
    __slots__ = ('c',)

    def __init__(self, c):
        self.c = [F(x) for x in c] + [F(0)] * (NSER - len(c))

    @staticmethod
    def lift(x):
        return x if isinstance(x, Ser) else Ser([x])

    def __add__(self, o):
        o = Ser.lift(o)
        return Ser([a + b for a, b in zip(self.c, o.c)])
    __radd__ = __add__

    def __neg__(self):
        return Ser([-a for a in self.c])

    def __sub__(self, o):
        return self + (-Ser.lift(o))

    def __rsub__(self, o):
        return Ser.lift(o) - self

    def __mul__(self, o):
        o = Ser.lift(o)
        out = [F(0)] * NSER
        for i, a in enumerate(self.c):
            if a:
                for j in range(NSER - i):
                    if o.c[j]:
                        out[i + j] += a * o.c[j]
        return Ser(out)
    __rmul__ = __mul__

    def __truediv__(self, o):
        return Ser([a / F(o) for a in self.c])

    def __eq__(self, o):
        return self.c == Ser.lift(o).c

    def __ne__(self, o):
        return not self == o


# ---------------------------------------------------------------- independent block implementation
def zeros4():
    return [[[[0] * 4 for _ in range(4)] for _ in range(4)] for _ in range(4)]


def eps3(i, j, k):
    return ((i - j) * (j - k) * (k - i)) // 2


Z3 = [[0] * 3 for _ in range(3)]
I3 = [[int(i == j) for j in range(3)] for i in range(3)]


def el(i, j):
    m = [[0] * 3 for _ in range(3)]
    m[i][j] = 1
    return m


def add(a, b, ca=1, cb=1):
    return [[ca * a[i][j] + cb * b[i][j] for j in range(3)] for i in range(3)]


def riem_from_EHS(E, H, S):
    """R_{0i0j}=E_ij, R_{0ijk}=eps_{jkl}H_il, R_{ijkl}=eps_{ijm}eps_{kln}S_mn (lower indices)."""
    R = zeros4()
    for i in range(3):
        for j in range(3):
            e = E[i][j]
            R[0][i + 1][0][j + 1] += e
            R[i + 1][0][j + 1][0] += e
            R[0][i + 1][j + 1][0] -= e
            R[i + 1][0][0][j + 1] -= e
    for i, j, k in itertools.product(range(3), repeat=3):
        v = sum(eps3(j, k, l) * H[i][l] for l in range(3))
        if v:
            R[0][i + 1][j + 1][k + 1] += v
            R[i + 1][0][j + 1][k + 1] -= v
            R[j + 1][k + 1][0][i + 1] += v
            R[j + 1][k + 1][i + 1][0] -= v
    for i, j, k, l in itertools.product(range(3), repeat=4):
        v = sum(eps3(i, j, m) * eps3(k, l, n) * S[m][n] for m in range(3) for n in range(3))
        if v:
            R[i + 1][j + 1][k + 1][l + 1] += v
    return R


def EHS_from_riem(R):
    E = [[R[0][i + 1][0][j + 1] for j in range(3)] for i in range(3)]
    H = [[sum(F(eps3(j, k, l)) * R[0][i + 1][j + 1][k + 1] for j in range(3) for k in range(3)) / 2
          for l in range(3)] for i in range(3)]
    S = [[sum(F(eps3(i, j, m) * eps3(k, l, n)) * R[i + 1][j + 1][k + 1][l + 1]
              for i in range(3) for j in range(3) for k in range(3) for l in range(3)) / 4
          for n in range(3)] for m in range(3)]
    return E, H, S


def is_algebraic(R):
    for a, b, c, d in itertools.product(range(4), repeat=4):
        if not (R[a][b][c][d] == -R[b][a][c][d] == -R[a][b][d][c] == R[c][d][a][b]):
            return False
        if R[a][b][c][d] + R[a][c][d][b] + R[a][d][b][c] != 0:
            return False
    return True


def riem_from_C(Cm):
    R = zeros4()
    for P, (a, b) in enumerate(PAIRS):
        for Q, (c, d) in enumerate(PAIRS):
            v = Cm[P][Q]
            R[a][b][c][d] = v
            R[b][a][c][d] = -v
            R[a][b][d][c] = -v
            R[b][a][d][c] = v
    return R


def C_basis(k):
    i, j = CP[k]
    Cm = [[0] * 6 for _ in range(6)]
    Cm[i][j] = Cm[j][i] = 1
    Cm[2][3] = Cm[3][2] = Cm[1][4] - Cm[0][5]
    return Cm


def coords(R):
    return [R[PAIRS[i][0]][PAIRS[i][1]][PAIRS[j][0]][PAIRS[j][1]] for i, j in CP]


def inv4(y):
    n = 4
    a = [[F(x) for x in row] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(y)]
    for j in range(n):
        k = next(k for k in range(j, n) if a[k][j] != 0)
        a[j], a[k] = a[k], a[j]
        z = a[j][j]
        a[j] = [x / z for x in a[j]]
        for i in range(n):
            if i != j and a[i][j] != 0:
                z = a[i][j]
                a[i] = [x - z * w for x, w in zip(a[i], a[j])]
    return [row[n:] for row in a]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def tr(A):
    return [list(x) for x in zip(*A)]


def endos(R):
    return [[[ETA[a] * R[a][b][m][n] for b in range(4)] for a in range(4)] for m, n in PAIRS]


class Form:
    """B_y(R1,R2)=sum_{P,Q} (y^-1 wedge y^-1)_{PQ} tr(A1_P A2_Q), A=R+y^-1 R^T y, R^a_b=eta^{aa}R_{ab..}."""

    def __init__(self, y):
        self.y = [[F(x) for x in r] for r in y]
        self.yi = inv4(self.y)
        self._g()

    def _g(self):
        yi = self.yi
        self.G = [[yi[m][r] * yi[n][t] - yi[m][t] * yi[n][r] for r, t in PAIRS] for m, n in PAIRS]

    def A(self, R):
        out = []
        for X in endos(R):
            V = mm(mm(self.yi, tr(X)), self.y)
            out.append([[X[a][b] + V[a][b] for b in range(4)] for a in range(4)])
        return out

    def bil(self, A1, A2):
        tot = 0
        for i in range(6):
            for j in range(6):
                g = self.G[i][j]
                if g == 0:
                    continue
                tot += g * sum(A1[i][a][b] * A2[j][b][a] for a in range(4) for b in range(4))
        return tot


class FormSer(Form):
    """Same form at y=eta+t*s as a truncated power series in t (Neumann series for y^-1)."""

    def __init__(self, sm):
        Nm = [[F(ETA[i]) * F(sm[i][j]) for j in range(4)] for i in range(4)]
        pw = [[F(int(i == j)) for j in range(4)] for i in range(4)]
        coef = []
        for k in range(NSER):
            coef.append([[(-1) ** k * pw[i][j] * F(ETA[j]) for j in range(4)] for i in range(4)])
            pw = mm(pw, Nm)
        self.yi = [[Ser([coef[k][i][j] for k in range(NSER)]) for j in range(4)] for i in range(4)]
        self.y = [[Ser([F(ETA[i]) if i == j else F(0), F(sm[i][j])]) for j in range(4)] for i in range(4)]
        self._g()


class CoordForm:
    """Elementary quadratic monomial c_i c_j in the 20 inherited curvature coordinates."""

    def __init__(self, i, j):
        self.i, self.j = i, j

    def A(self, R):
        return coords(R)

    def bil(self, x, y):
        return F(x[self.i] * y[self.j] + x[self.j] * y[self.i], 2)


def slot(kind, M):
    return riem_from_EHS(M if kind == 'E' else Z3, M if kind == 'H' else Z3, M if kind == 'S' else Z3)


def project(form):
    """Coefficients on NAMES of the SO(3) average of a quadratic form on algebraic curvature.

    Each coefficient is a contraction with an SO(3)-invariant tensor: the scalar block uses the
    identity matrices, the spin-1 block the antisymmetric H, the spin-2 blocks the trace-removed
    contraction over symmetric matrices. The H 'identity' term violates the Bianchi trace condition
    but enters only through the subtraction that removes it again; the map is linear in the slot.
    """
    cache = {}

    def a(kind, M, key):
        if key not in cache:
            cache[key] = form.A(slot(kind, M))
        return cache[key]
    uE = a('E', I3, 'uE')
    uS = a('S', I3, 'uS')
    c = [form.bil(uE, uE) / F(9), 2 * form.bil(uE, uS) / F(9), form.bil(uS, uS) / F(9)]
    tot = 0
    for i in range(3):
        for j in range(i + 1, 3):
            x = a('H', add(el(i, j), el(j, i), 1, -1), ('Ha', i, j))
            tot += form.bil(x, x) / 2
    c.append(tot / F(3))

    def contr(k1, k2):
        t = 0
        for i in range(3):
            t += form.bil(a(k1, el(i, i), (k1, 'd', i)), a(k2, el(i, i), (k2, 'd', i)))
            for j in range(i + 1, 3):
                t += form.bil(a(k1, add(el(i, j), el(j, i)), (k1, 'o', i, j)),
                              a(k2, add(el(i, j), el(j, i)), (k2, 'o', i, j))) / 2
        t -= form.bil(a(k1, I3, (k1, 'I')), a(k2, I3, (k2, 'I'))) / 3
        return t
    c += [contr('E', 'E') / F(5), contr('S', 'S') / F(5), contr('H', 'H') / F(5),
          2 * contr('E', 'S') / F(5), 2 * contr('E', 'H') / F(5), 2 * contr('S', 'H') / F(5)]
    return c


def invariants(E, H, S):
    t = lambda M: sum(M[i][i] for i in range(3))
    d = lambda A, B: sum(A[i][j] * B[i][j] for i in range(3) for j in range(3))
    E0 = add(E, I3, 1, -t(E) * F(1, 3))
    S0 = add(S, I3, 1, -t(S) * F(1, 3))
    Ha = [[(H[i][j] - H[j][i]) * F(1, 2) for j in range(3)] for i in range(3)]
    Hs = [[(H[i][j] + H[j][i]) * F(1, 2) for j in range(3)] for i in range(3)]
    return [t(E) ** 2, t(E) * t(S), t(S) ** 2, d(Ha, Ha), d(E0, E0), d(S0, S0), d(Hs, Hs), d(E0, S0), d(E0, Hs), d(S0, Hs)]


KERNEL = [[0, F(1, 3), 0, -1, 0, 0, 1, 1, 0, 0], [0] * 8 + [1, 0], [0] * 9 + [1]]


def reduce7(c):
    """Quotient of the ten invariants by the three principal-null ones (KERNEL)."""
    return [c[0], c[1] - c[7] / 3, c[2], c[3] + c[7], c[4], c[5], c[6] - c[7]]


def q_of(y):
    return reduce7(project(Form(y)))


def lin_curv(p, x):
    """Flat linearized curvature symbol in the repository convention, all indices lowered."""
    R = zeros4()
    g = [[[(x[m] * p[z][b] + x[b] * p[z][m] - x[z] * p[m][b]) * F(1, 2) for b in range(4)] for z in range(4)] for m in range(4)]
    for m, n, a, b in itertools.product(range(4), repeat=4):
        R[a][b][m][n] = x[m] * g[n][a][b] - x[n] * g[m][a][b]
    return R


# ---------------------------------------------------------------- exact linear algebra over Q
def rank(rows):
    m = [[F(x) for x in r] for r in rows]
    r = 0
    for c in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        z = m[r][c]
        m[r] = [x / z for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                z = m[i][c]
                m[i] = [x - z * w for x, w in zip(m[i], m[r])]
        r += 1
    return r


def solve(A, b):
    """Solve square A x=b exactly; A invertible."""
    n = len(A)
    m = [[F(x) for x in A[i]] + [F(b[i])] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if m[i][c] != 0)
        m[c], m[p] = m[p], m[c]
        z = m[c][c]
        m[c] = [x / z for x in m[c]]
        for i in range(n):
            if i != c and m[i][c] != 0:
                z = m[i][c]
                m[i] = [x - z * w for x, w in zip(m[i], m[c])]
    return [m[i][n] for i in range(n)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def signature(y):
    """Exact inertia: a real symmetric matrix has a real-rooted characteristic polynomial,
    so Descartes' rule on its nonzero coefficients counts the positive eigenvalues exactly."""
    import sympy as s
    cs = s.Matrix(y).charpoly(s.Symbol('lam')).all_coeffs()
    assert cs[-1] != 0, 'degenerate metric'
    nz = [c for c in cs if c != 0]
    pos = sum(1 for a, b in zip(nz, nz[1:]) if a * b < 0)
    return pos, 4 - pos


def boost_x(u):
    g = (1 + u * u) / (1 - u * u)
    gb = 2 * u / (1 - u * u)
    return [[g, gb, 0, 0], [gb, g, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


def rot(a, b, c):
    """Rational rotation by the Cayley transform of a skew matrix, embedded in 4x4."""
    K = [[0, -c, b], [c, 0, -a], [-b, a, 0]]
    Ip = [[F(int(i == j)) + K[i][j] for j in range(3)] for i in range(3)]
    Im = [[F(int(i == j)) - K[i][j] for j in range(3)] for i in range(3)]
    cols = [solve(Ip, [F(int(i == j)) for i in range(3)]) for j in range(3)]
    Ipi = [[cols[j][i] for j in range(3)] for i in range(3)]
    R3 = mm(Im, Ipi)
    return [[1, 0, 0, 0]] + [[0] + R3[i] for i in range(3)]


def congr(L, D):
    return [[sum(L[k][i] * D[k] * L[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def sm(entries):
    m = [[F(0)] * 4 for _ in range(4)]
    for (i, j), v in entries.items():
        m[i][j] = m[j][i] = F(v)
    return m


def mu_closed_form(d):
    """sum_{P,Q} c_PQ 2 (d_a-d_b)^2/(d_a d_b d_m d_n), c=2/3 (P=Q), 1/3 (Q dual to P), 1/2 otherwise."""
    tot = F(0)
    for P, (a, b) in enumerate(PAIRS):
        for Q, (m, n) in enumerate(PAIRS):
            c = F(2, 3) if P == Q else (F(1, 3) if P + Q == 5 else F(1, 2))
            tot += c * 2 * (F(d[a]) - F(d[b])) ** 2 / (F(d[a]) * F(d[b]) * F(d[m]) * F(d[n]))
    return tot


def generator_on_coords(b):
    """20x20 matrix D of the infinitesimal action of b (4x4) on lower-index curvature coordinates."""
    cols = []
    for l in range(20):
        R = riem_from_C(C_basis(l))
        dR = zeros4()
        for a, bb, c, d in itertools.product(range(4), repeat=4):
            dR[a][bb][c][d] = sum(b[e][a] * R[e][bb][c][d] + b[e][bb] * R[a][e][c][d]
                                  + b[e][c] * R[a][bb][e][d] + b[e][d] * R[a][bb][c][e] for e in range(4))
        assert is_algebraic(dR)
        cols.append(coords(dR))
    return [[cols[l][k] for l in range(20)] for k in range(20)]


LOOK = {p: k for k, p in enumerate(HP)}


def act_on_functional(D, m):
    """(H m)_{(i,j)} where d(c_i c_j)=sum H[(i,j),(k,l)] c_k c_l; H m=0 iff the functional m is invariant."""
    out = []
    for (i, j) in HP:
        v = F(0)
        for k in range(20):
            if D[i][k]:
                v += D[i][k] * m[LOOK[tuple(sorted((k, j)))]]
            if D[j][k]:
                v += D[j][k] * m[LOOK[tuple(sorted((i, k)))]]
        out.append(v)
    return out


def run():
    checks = []

    def ck(name, cond):
        assert cond, name
        checks.append(name)

    import sympy as s
    import d2_symbol_span_probe as old
    import d2_positive_balance_probe as native
    cone = json.loads((ROOT / 'lab/process/d2-invariant-cone-certificates.json').read_text())
    W = [[F(v) for v in row] for row in cone['W_rows']]
    ck('owned invariant matrix has 210 rows and 7 columns', len(W) == 210 and all(len(r) == 7 for r in W))
    rb = old.curvature_bases()

    def native_h(y):
        yq = [[F(x) for x in r] for r in y]
        scale = 1
        for r in yq:
            for x in r:
                scale = scale * x.denominator // __import__('math').gcd(scale, x.denominator)
        yp = [[int(scale * x) for x in r] for r in yq]
        h, d = native.native_integer(yp, rb)
        return [F(v) * F(scale ** 2, d ** 4) for v in h]

    def f_of(y):
        h = native_h(y)
        return [sum(W[r][k] * h[r] for r in range(210)) for k in range(7)]

    # ---- II. custody of the independent implementation -------------------------------------
    basisR = [riem_from_C(C_basis(k)) for k in range(20)]
    ck('20 inherited coordinate curvatures are algebraic', all(is_algebraic(R) for R in basisR))
    ehs_rows = []
    for kind, mats in (('E', [el(i, j) if i == j else add(el(i, j), el(j, i)) for i in range(3) for j in range(i, 3)]),
                       ('H', [el(i, j) for i in range(3) for j in range(3) if i != j] + [add(el(0, 0), el(2, 2), 1, -1), add(el(1, 1), el(2, 2), 1, -1)]),
                       ('S', [el(i, j) if i == j else add(el(i, j), el(j, i)) for i in range(3) for j in range(i, 3)])):
        for M in mats:
            R = slot(kind, M)
            assert is_algebraic(R)
            assert EHS_from_riem(R) == ((M if kind == 'E' else Z3), (M if kind == 'H' else Z3), (M if kind == 'S' else Z3))
            ehs_rows.append(coords(R))
    ck('electric/magnetic/spatial blocks parametrize all 20 algebraic curvature dimensions', rank(ehs_rows) == 20)

    def my_h(y):
        f = Form(y)
        As = [f.A(R) for R in basisR]
        return [f.bil(As[i], As[j]) * (1 if i == j else 2) for i, j in HP]
    seeds = [[[-2, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
             [[-4, 0, 0, 0], [0, F(1, 4), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
             [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]]
    for y in seeds + METRICS[:2]:
        ck('independent block form equals inherited native form on all 210 coefficients', my_h(y) == native_h(y))
    seed_f = [[str(v) for v in f_of(y)] for y in seeds]
    ck('owned seed invariant coordinates reproduced', seed_f == cone['seed_invariant_coordinates'])

    # the ten invariants: projection fixes them, and exactly three vanish on every principal symbol
    xs = s.symbols('x0:4')
    psym = s.symbols('p0:10')
    pm = [[0] * 4 for _ in range(4)]
    for z, (i, j) in zip(psym, [(i, j) for i in range(4) for j in range(i, 4)]):
        pm[i][j] = pm[j][i] = z
    inv_sym = invariants(*EHS_from_riem(lin_curv(pm, xs)))
    for n in KERNEL:
        ck('principal-null invariant vanishes identically on symbols', s.expand(sum(a * b for a, b in zip(n, inv_sym))) == 0)
    sym_rows = []
    for t in range(12):
        p = [[F((3 * i + 5 * j + 7 * t * (i + 1) * (j + 2)) % 11 - 5) for j in range(4)] for i in range(4)]
        p = [[p[i][j] + p[j][i] for j in range(4)] for i in range(4)]
        x = [F((2 * t + 3 * k * k + 1) % 7 - 3) for k in range(4)]
        sym_rows.append(invariants(*EHS_from_riem(lin_curv(p, x))))
    ck('invariants have rank exactly 7 on principal symbols', rank(sym_rows) == 7 and rank(sym_rows + KERNEL) == 10)

    # dual tensors of the ten invariants on the 210 monomials, and exact so(3) invariance
    T = [project(CoordForm(i, j)) for i, j in HP]          # T[mono][a] = c_a(monomial)
    Tm = [[T[r][a] for r in range(210)] for a in range(10)]
    rotgens = []
    for a, b in ((1, 2), (2, 3), (3, 1)):
        g = [[0] * 4 for _ in range(4)]
        g[a][b], g[b][a] = 1, -1
        rotgens.append(generator_on_coords(g))
    boostgens = []
    for i in (1, 2, 3):
        g = [[0] * 4 for _ in range(4)]
        g[0][i] = g[i][0] = 1
        boostgens.append(generator_on_coords(g))
    for a in range(10):
        for D in rotgens:
            ck('projection coefficient functional is so(3)-invariant', all(v == 0 for v in act_on_functional(D, Tm[a])))
    # invariants as quadratic forms in coordinates: evaluate the projection on each invariant
    cc = s.symbols('c0:20')
    Cs = [[0] * 6 for _ in range(6)]
    for z, (i, j) in zip(cc, CP):
        Cs[i][j] = Cs[j][i] = z
    Cs[2][3] = Cs[3][2] = Cs[1][4] - Cs[0][5]
    inv_c = [s.Poly(s.expand(v), *cc) for v in invariants(*EHS_from_riem(riem_from_C(Cs)))]
    inv_vec = []
    for poly in inv_c:
        vec = []
        for i, j in HP:
            pw = [0] * 20
            pw[i] += 1
            pw[j] += 1
            co = poly.coeff_monomial(tuple(pw))
            vec.append(F(int(co.p), int(co.q)))
        inv_vec.append(vec)
    for b in range(10):
        got = [dot(Tm[a], inv_vec[b]) for a in range(10)]
        ck('projection is the identity on each invariant', got == [F(int(a == b)) for a in range(10)])
    fixed_rows = []
    for D in rotgens:
        # functionals m with H m=0: assemble H as rows acting on unit vectors
        cols = [act_on_functional(D, [F(int(r == k)) for r in range(210)]) for k in range(210)]
        fixed_rows += [[cols[k][r] for k in range(210)] for r in range(210)]
    ck('so(3)-invariant functionals on curvature quadratics form a 10-dimensional space', 210 - rank(fixed_rows) == 10)
    ck('the ten projection functionals are independent', rank(Tm) == 10)

    # ---- I. the balance in owned coordinates -----------------------------------------------
    for y in METRICS:
        ck('certificate metric is symmetric with integer entries of size at most 2',
           all(y[i][j] == y[j][i] and abs(y[i][j]) <= 2 for i in range(4) for j in range(4)))
        ck('certificate metric has Lorentz signature (3,1)', signature(y) == (3, 1))
    fs = [f_of(y) for y in METRICS]
    qs = [q_of(y) for y in METRICS]
    ck('all eight weights strictly positive integers', all(isinstance(w, int) and w > 0 for w in WEIGHTS))
    ck('exact zero balance in the owned invariant coordinates', all(sum(w * f[k] for w, f in zip(WEIGHTS, fs)) == 0 for k in range(7)))
    ck('exact zero balance in the independent block coordinates', all(sum(w * q[k] for w, q in zip(WEIGHTS, qs)) == 0 for k in range(7)))
    ck('eight invariant vectors have rank 7', rank(fs) == 7 and rank(qs) == 7)
    for drop in range(8):
        ck('every seven of the eight vectors are independent (zero is interior to the simplex)',
           rank([f for i, f in enumerate(fs) if i != drop]) == 7)
    # invertible map f = Amat q fixed by seven metrics, verified on everything else
    cols = [solve([qs[i] for i in range(7)], [fs[i][k] for i in range(7)]) for k in range(7)]   # row k of Amat
    Amat = cols
    ck('coordinate change between the two invariant systems is invertible', rank(Amat) == 7)
    extra = seeds + [METRICS[7]] + [congr(mm(boost_x(F(1, 2)), rot(F(1, 2), F(-1, 3), 1)), [-F(3), F(1, 2), 2, 5])]
    for y in extra:
        ck('owned coordinates equal the fixed linear image of block coordinates', f_of(y) == [dot(Amat[k], q_of(y)) for k in range(7)])
    # controls
    bad = list(WEIGHTS)
    bad[0] += 1
    ck('corrupted weight is rejected', any(sum(w * f[k] for w, f in zip(bad, fs)) != 0 for k in range(7)))
    badm = [row[:] for row in METRICS[0]]
    badm[1][1] = 2
    ck('corrupted metric is rejected', any(sum(w * f[k] for w, f in zip(WEIGHTS, [f_of(badm)] + fs[1:])) != 0 for k in range(7)))
    positive = lambda ws: all(isinstance(w, int) and w > 0 for w in ws)
    neg = [-WEIGHTS[0]] + WEIGHTS[1:]
    ck('sign-flipped weight fails both the positivity predicate and the balance',
       positive(WEIGHTS) and not positive(neg) and any(sum(w * f[k] for w, f in zip(neg, fs)) != 0 for k in range(7)))
    flip = [[-v for v in row] for row in METRICS[0]]
    ck('signature predicate is a genuine control: -y has the same coordinates and is rejected only by signature',
       f_of(flip) == fs[0] and signature(flip) == (1, 3))
    Lr = rot(F(1, 3), F(1, 2), F(-1, 4))
    ck('invariant coordinates unchanged by a rational non-cube rotation', q_of(mm(mm(tr(Lr), [[F(x) for x in r] for r in METRICS[3]]), Lr)) == qs[3])

    # ---- III. Lorentz-invariant functional and the co-diagonal class ------------------------
    mu10 = MU + [F(0)] * 3
    ell10 = ELL + [F(-4), F(0), F(0)]
    ck('mu annihilates the three principal-null invariants', all(dot(mu10, n) == 0 for n in KERNEL))
    ck('ell annihilates the three principal-null invariants', all(dot(ell10, n) == 0 for n in KERNEL))
    mu210 = [dot(mu10, T[r]) for r in range(210)]
    ell210 = [dot(ell10, T[r]) for r in range(210)]
    for D in rotgens + boostgens:
        ck('mu is invariant under every Lorentz generator', all(v == 0 for v in act_on_functional(D, mu210)))
    ck('ell is rotation-invariant but not boost-invariant',
       all(all(v == 0 for v in act_on_functional(D, ell210)) for D in rotgens)
       and any(any(v != 0 for v in act_on_functional(D, ell210)) for D in boostgens))

    def casimir(m):
        out = [F(0)] * 210
        for D in rotgens:
            out = [a - b for a, b in zip(out, act_on_functional(D, act_on_functional(D, m)))]
        for D in boostgens:
            out = [a + b for a, b in zip(out, act_on_functional(D, act_on_functional(D, m)))]
        return out
    # wedge (principal-null) quadratics C J C, used to compare functionals modulo the quotient
    J = [[0] * 6 for _ in range(6)]
    for i, j, sg in ((0, 5, 1), (1, 4, -1), (2, 3, 1)):
        J[i][j] = J[j][i] = sg
    Cmat = s.Matrix(Cs)
    Qw = Cmat * s.Matrix(J) * Cmat
    wedge = []
    for i in range(6):
        for j in range(i, 6):
            poly = s.Poly(s.expand(Qw[i, j]), *cc)
            vec = []
            for a, b in HP:
                pw = [0] * 20
                pw[a] += 1
                pw[b] += 1
                co = poly.coeff_monomial(tuple(pw))
                vec.append(F(int(co.p), int(co.q)))
            wedge.append(vec)
    ck('21 wedge quadratics are independent', rank(wedge) == 21)
    ck('mu and ell vanish on all 21 wedge quadratics', all(dot(mu210, w) == 0 and dot(ell210, w) == 0 for w in wedge))
    ck('Casimir annihilates mu', all(v == 0 for v in casimir(mu210)))
    cas_ell = casimir(ell210)
    piv = next(k for k in range(210) if ell210[k] != 0)
    cas_ratio = cas_ell[piv] / ell210[piv]
    ck('ell is a Casimir eigenvector', all(a == cas_ratio * b for a, b in zip(cas_ell, ell210)))
    dsamples = [[2, 1, 1, 1], [4, F(1, 4), 1, 1], [1, 2, 3, 5], [7, F(1, 3), 2, F(5, 2)], [F(1, 9), 9, F(1, 2), 3], [5, 5, 5, 6]]
    for d in dsamples:
        y = [[0] * 4 for _ in range(4)]
        y[0][0] = -F(d[0])
        for i in range(1, 4):
            y[i][i] = F(d[i])
        val = dot(MU, q_of(y))
        ck('mu equals its manifestly positive closed form on diagonal aligned metrics', val == mu_closed_form(d) and val > 0)
    ck('closed form vanishes only on multiples of eta among the samples', mu_closed_form([3, 3, 3, 3]) == 0)
    # Identity for ALL positive d: both sides are homogeneous of degree -2, and after multiplying by
    # (d0 d1 d2 d3)^2 are polynomials of degree at most 3 in each variable. Fix d3=1 and compare on a
    # 5x5x5 grid of distinct nodes: tensor-product interpolation then gives the polynomial identity.
    nodes = [F(1, 2), F(2), F(3), F(5), F(7)]
    grid_ok = True
    for d0, d1, d2 in itertools.product(nodes, repeat=3):
        y = [[0] * 4 for _ in range(4)]
        y[0][0], y[1][1], y[2][2], y[3][3] = -d0, d1, d2, F(1)
        grid_ok &= dot(MU, q_of(y)) == mu_closed_form([d0, d1, d2, 1])
    ck('closed form of mu holds on the complete 125-node interpolation grid', grid_ok)
    # the 36 elementary values behind the closed form: mu(R_{ab mn}^2) = eps_ab eps_mn c_PQ
    class EntryForm:
        def __init__(self, idx):
            self.idx = idx

        def A(self, R):
            a, b, m, n = self.idx
            return R[a][b][m][n]

        def bil(self, x, y):
            return F(x * y)
    cpq_ok = True
    for P, (a, b) in enumerate(PAIRS):
        for Q, (m, n) in enumerate(PAIRS):
            c = F(2, 3) if P == Q else (F(1, 3) if P + Q == 5 else F(1, 2))
            val = dot(MU, reduce7(project(EntryForm((a, b, m, n)))))
            cpq_ok &= val == ETA[a] * ETA[b] * ETA[m] * ETA[n] * c
    ck('mu on each squared curvature entry is eps_P eps_Q c_PQ with c in {2/3, 1/3, 1/2}', cpq_ok)
    ck('invariant coordinates are homogeneous of degree -2', q_of([[3 * x for x in r] for r in METRICS[1]]) == [v / 9 for v in q_of(METRICS[1])])
    lorentz = [mm(boost_x(F(1, 2)), rot(F(1, 2), F(-1, 3), 1)), mm(rot(1, F(1, 5), 2), mm(boost_x(F(-3, 5)), rot(F(2, 3), 1, F(-1, 2)))),
               mm(boost_x(F(9, 10)), rot(F(-1, 4), F(3, 2), F(1, 7)))]
    eta_m = [[F(ETA[i]) if i == j else F(0) for j in range(4)] for i in range(4)]
    for L in lorentz:
        ck('rational Lorentz transformation preserves eta', mm(mm(tr(L), eta_m), L) == eta_m)
        for d in dsamples[2:5]:
            y = congr(L, [-F(d[0]), F(d[1]), F(d[2]), F(d[3])])
            ck('mu on a boosted co-diagonal metric equals the closed form of its eigenvalues', dot(MU, q_of(y)) == mu_closed_form(d))
    # the positivity statement needs positive relative eigenvalues: co-diagonal metrics with a negative pair escape it
    yneg = [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 4, 0], [0, 0, 0, 4]]
    ck('mu is negative on the co-diagonal Lorentz metric diag(1,-1,4,4) with a negative relative eigenvalue pair',
       signature(yneg) == (3, 1) and dot(MU, q_of(yneg)) == F(-25, 16))
    cod = json.loads((ROOT / 'lab/process/d2-cone-decision-codiagonal-balance.json').read_text())['points']
    cq, cw = [], []
    for pt in cod:
        Lc = [[F(v) for v in row] for row in pt['L']]
        Dc = [F(v) for v in pt['D']]
        assert mm(mm(tr(Lc), eta_m), Lc) == eta_m and Dc[0] > 0 and Dc[1] < 0 and Dc[2] > 0 and Dc[3] > 0 and len({ETA[i] * Dc[i] for i in range(4)}) == 4
        yc = congr(Lc, Dc)
        assert signature(yc) == (3, 1)
        cq.append(q_of(yc))
        cw.append(F(pt['weight']))
    ck('exact positive balance supported on co-diagonal metrics with two negative relative eigenvalues (rank 7)',
       all(w > 0 for w in cw) and all(sum(w * q[k] for w, q in zip(cw, cq)) == 0 for k in range(7)) and rank(cq) == 7)
    mu_cert = [dot(MU, q) for q in qs]
    ck('mu takes both signs on the certificate metrics', min(mu_cert) < 0 < max(mu_cert))

    # ---- IV. Taylor classification at the section ------------------------------------------
    def taylor(smat):
        c = reduce7(project(FormSer(smat)))
        return [[Ser.lift(x).c[k] for x in c] for k in range(NSER)]
    TS, TV, TT = taylor(sm({(0, 0): 1})), taylor(sm({(0, 1): 1})), taylor(sm({(1, 2): 1}))
    aS, aV, aT = TS[2], TV[2], [x / 2 for x in TT[2]]
    ck('a_S a_V a_T have the recorded exact values',
       aS == [F(2, 3), 0, 0, -2, 2, 0, -2] and aV == [F(-4, 3), 0, F(-4, 9), F(16, 3), -4, F(-4, 3), F(16, 3)]
       and aT == [F(2, 9), 0, F(2, 3), F(-8, 3), F(2, 3), 2, F(-8, 3)])
    ck('positive second-order relation 16 a_S + 9 a_V + 6 a_T = 0', all(16 * a + 9 * b + 6 * c == 0 for a, b, c in zip(aS, aV, aT)))
    ck('second-order vectors span a plane', rank([aS, aV, aT]) == 2)
    ck('conformal direction is exactly null at every computed order',
       all(all(x == 0 for x in row) for row in taylor(sm({(0, 0): -1, (1, 1): 1, (2, 2): 1, (3, 3): 1}))))
    slist = [sm({(0, 1): 1, (1, 2): 1}), sm({(0, 0): 1, (0, 1): 1}), sm({(0, 1): 1, (2, 3): 1}), sm({(1, 1): 1, (2, 2): -1, (0, 3): 1}),
             sm({(0, 0): 2, (1, 2): 1, (0, 2): -1}), sm({(1, 1): 1, (1, 2): 1, (0, 1): 1}), sm({(0, 1): 1, (0, 2): 2, (2, 3): -1, (3, 3): 1}),
             sm({(0, 0): 1, (1, 1): -1, (0, 1): 2, (1, 3): 1}), sm({(0, 2): 1, (1, 3): 1, (2, 2): 2}), sm({(0, 0): -1, (0, 3): 1, (1, 2): 2, (2, 2): 1})]
    tays = [taylor(x) for x in slist]
    for smat, Ty in zip(slist, tays):
        tau = smat[1][1] + smat[2][2] + smat[3][3]
        sig = smat[0][0] + tau / 3
        v2 = sum(smat[0][i] ** 2 for i in range(1, 4))
        t2 = sum((smat[i][j] - (tau / 3 if i == j else 0)) ** 2 for i in range(1, 4) for j in range(1, 4))
        ck('orders 0 and 1 vanish and order 2 obeys the scalar/vector/tensor law',
           all(x == 0 for x in Ty[0] + Ty[1]) and Ty[2] == [sig ** 2 * a + v2 * b + t2 * c for a, b, c in zip(aS, aV, aT)])
    q3 = [Ty[3] for Ty in tays]
    ck('second and third order together span exactly 6 of the 7 dimensions', rank([aS, aT] + q3) == 6)
    ck('ell annihilates second and third order', dot(ELL, aS) == dot(ELL, aV) == dot(ELL, aT) == 0 and all(dot(ELL, v) == 0 for v in q3))
    ck('mu does not annihilate second order', dot(MU, aS) == 18 and dot(MU, aV) == -48 and dot(MU, aT) == 24)
    q4vals = [dot(ELL, Ty[4]) for Ty in tays]
    ck('fourth-order coefficient of ell is positive on the ten mixed directions', all(v > 0 for v in q4vals))
    ck('fourth-order coefficient of ell vanishes on single-eigenvalue directions', dot(ELL, TS[4]) == 0 and dot(ELL, taylor(sm({(1, 1): 1}))[4]) == 0)
    ck('fourth-order coefficient of ell on pure vector and tensor directions is 8/5', dot(ELL, TV[4]) == F(8, 5) and dot(ELL, TT[4]) == F(8, 5))
    one_eig = [[[-2, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], [[-1, 0, 0, 0], [0, 3, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
               congr(lorentz[0], [-F(1), F(1), F(7, 2), F(1)]), congr(lorentz[2], [-F(5), F(1), F(1), F(1)])]
    ck('ell vanishes exactly on metrics eta plus one rank-one eigen-direction, boosted or not', all(dot(ELL, q_of(y)) == 0 for y in one_eig))
    ell_cert = [dot(ELL, q) for q in qs]
    ck('ell takes both signs on the certificate metrics', min(ell_cert) < 0 < max(ell_cert))
    # finite evidence only: deterministic rational perturbations of eta at four scales
    near_vals = []
    for n in range(48):
        scale = [F(1, 2), F(1, 5), F(1, 20), F(1, 100)][n % 4]
        ent = [F(((7 * n + 3) * (k + 2) * (k + 5) + 11 * n * n) % 13 - 6, 6) for k in range(10)]
        smat = sm({pos: v for pos, v in zip([(i, j) for i in range(4) for j in range(i, 4)], ent)})
        y = [[(F(ETA[i]) if i == j else F(0)) + scale * smat[i][j] for j in range(4)] for i in range(4)]
        assert signature(y) == (3, 1)
        near_vals.append(dot(ELL, q_of(y)))
    ck('ell is nonnegative on 48 deterministic rational perturbations of eta (finite evidence, not a theorem)', all(v >= 0 for v in near_vals))
    for L in lorentz[:2]:
        for d in dsamples[2:5]:
            ck('ell is nonnegative on sampled boosted co-diagonal metrics', dot(ELL, q_of(congr(L, [-F(d[0]), F(d[1]), F(d[2]), F(d[3])]))) >= 0)

    deps = {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in [
        'lab/process/d2-invariant-cone-certificates.json', 'tests/program-focus/d2_symbol_span_probe.py',
        'tests/program-focus/d2_positive_balance_probe.py', 'lab/process/d2-cone-decision-preregistration-2026-12-15.json']}
    Ainv_T_mu = solve(tr(Amat), MU)      # functional in owned coordinates: mu(q)=sum_k x_k f_k
    Ainv_T_ell = solve(tr(Amat), ELL)
    ck('mu and ell expressed in owned coordinates reproduce their values', all(dot(Ainv_T_mu, f) == dot(MU, q) and dot(Ainv_T_ell, f) == dot(ELL, q) for f, q in zip(fs, qs)))
    st = lambda v: [str(x) for x in v]
    return {
        'basis_revision': BASIS, 'outcome': 'RULED OUT',
        'statement': 'No nonzero linear functional has one weak sign on the native all-clock leading coefficient over the full Lorentz fibre.',
        'metrics': METRICS, 'weights': WEIGHTS,
        'owned_invariant_coordinates': [st(f) for f in fs], 'block_invariant_coordinates': [st(q) for q in qs],
        'block_coordinate_names': ['(trE)^2', 'trE trS - E0.S0/3', '(trS)^2', '|Ha|^2 + E0.S0', '|E0|^2', '|S0|^2', '|Hs|^2 - E0.S0'],
        'principal_null_invariants': [st(n) for n in KERNEL],
        'owned_from_block_matrix': [st(r) for r in Amat],
        'mu_block': st(MU), 'mu_owned': st(Ainv_T_mu), 'mu_on_certificate': st(mu_cert),
        'ell_block': st(ELL), 'ell_owned': st(Ainv_T_ell), 'ell_on_certificate': st(ell_cert), 'ell_casimir_eigenvalue': str(cas_ratio),
        'second_order': {'a_S': st(aS), 'a_V': st(aV), 'a_T': st(aT), 'positive_relation': [16, 9, 6]},
        'ell_fourth_order_on_listed_directions': st(q4vals),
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
    print(json.dumps({k: r[k] for k in ['outcome', 'check_count', 'weights', 'mu_on_certificate', 'ell_on_certificate', 'ell_casimir_eigenvalue']}, indent=1))
