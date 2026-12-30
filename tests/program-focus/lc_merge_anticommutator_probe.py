#!/usr/bin/env python3
"""Exact verification of supplied structural claims (a)-(i) on the frozen merge pair N, C.

Carrier: the 48-dimensional rational model, six coordinates times the left regular representation of the
8-dimensional even coefficient algebra E on the generators g0, g4, g5, g6.  Two implementations are compared:
the owned Clifford block multiplication of joint_view_cover_probe.py and independent 48 x 48 rational matrices.
All ranks are over the rationals.  Complex statements (the fixed generator L = -iN - lambda C) are realified.
SPECULATIVE lane-C coefficient structure only.
"""
from fractions import Fraction as F
from pathlib import Path
import ast, hashlib, json, sys
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/lc-merge-anticommutator-certificates.json'
DEPS = ['lab/process/lc-merge-anticommutator-preregistration-2026-12-30.json', 'lab/process/lc-connection-merge-certificates.json',
        'lab/process/lc-merge-map-certificates.json', 'lab/process/lc-fixed-flow-certificates.json',
        'lab/process/lc-merge-ideal-certificates.json', 'tests/program-focus/joint_view_cover_probe.py']
GENS, SQ = [0, 4, 5, 6], {0: F(-1), 4: F(2), 5: F(2), 6: F(2)}
MASKS = [sum(1 << i for j, i in enumerate(GENS) if w >> j & 1) for w in range(16) if bin(w).count('1') % 2 == 0]
D = 48


# ------------------------------------------------------------------ sparse exact linear algebra
class Span:
    """Echelon basis of sparse rational vectors (dict index -> Fraction); reduce() is linear with kernel the span."""

    def __init__(self, vectors=()):
        self.basis, self.piv = [], {}
        for v in vectors:
            self.add(v)

    def reduce(self, v):
        v = {k: c for k, c in v.items() if c}
        for p in sorted(self.piv):
            c = v.get(p)
            if c:
                for k, z in self.basis[self.piv[p]].items():
                    t = v.get(k, 0) - c * z
                    if t:
                        v[k] = t
                    else:
                        v.pop(k, None)
        return v

    def add(self, v):
        r = self.reduce(v)
        if not r:
            return False
        p = min(r)
        d = r[p]
        self.basis.append({k: c / d for k, c in r.items()})
        self.piv[p] = len(self.basis) - 1
        return True

    def has(self, v):
        return not self.reduce(v)

    def __len__(self):
        return len(self.basis)


def nullspace(cols, nrows_hint=None):
    """Kernel of the matrix whose columns are the given sparse vectors: list of sparse coefficient vectors."""
    sp, comb, out = Span(), [], []
    for j, v in enumerate(cols):
        v = {k: c for k, c in v.items() if c}
        co = {j: F(1)}
        for p in sorted(sp.piv):
            c = v.get(p)
            if c:
                i = sp.piv[p]
                for k, z in sp.basis[i].items():
                    t = v.get(k, 0) - c * z
                    if t:
                        v[k] = t
                    else:
                        v.pop(k, None)
                for k, z in comb[i].items():
                    t = co.get(k, 0) - c * z
                    if t:
                        co[k] = t
                    else:
                        co.pop(k, None)
        if not v:
            out.append(co)
            continue
        p = min(v)
        d = v[p]
        sp.basis.append({k: c / d for k, c in v.items()})
        sp.piv[p] = len(sp.basis) - 1
        comb.append({k: c / d for k, c in co.items()})
    return out


def mmul(A, B):
    out = {}
    for i, row in A.items():
        acc = {}
        for k, a in row.items():
            for j, b in B.get(k, {}).items():
                t = acc.get(j, 0) + a * b
                if t:
                    acc[j] = t
                else:
                    acc.pop(j, None)
        if acc:
            out[i] = acc
    return out


def madd(A, B, ca=1, cb=1):
    out = {}
    for M, c in ((A, F(ca)), (B, F(cb))):
        for i, row in M.items():
            acc = out.setdefault(i, {})
            for j, v in row.items():
                t = acc.get(j, 0) + c * v
                if t:
                    acc[j] = t
                else:
                    acc.pop(j, None)
    return {i: r for i, r in out.items() if r}


def ident(n=D, c=1):
    return {i: {i: F(c)} for i in range(n)}


def flat(A, n=D):
    return {i * n + j: v for i, row in A.items() for j, v in row.items()}


def unflat(v, n=D):
    out = {}
    for k, c in v.items():
        out.setdefault(k // n, {})[k % n] = c
    return out


def apply(A, v):
    out = {}
    for i, row in A.items():
        t = sum(a * v[j] for j, a in row.items() if j in v)
        if t:
            out[i] = t
    return out


def columns(A, n=D):
    cols = [dict() for _ in range(n)]
    for i, row in A.items():
        for j, v in row.items():
            cols[j][i] = v
    return cols


def rank(A, n=D):
    return len(Span(columns(A, n)))


def closure(vectors, ops):
    sp, queue = Span(), []
    for v in vectors:
        if sp.add(v):
            queue.append(v)
    i = 0
    while i < len(queue):
        for op in ops:
            w = apply(op, queue[i])
            if sp.add(w):
                queue.append(w)
        i += 1
    return sp


def preimage(T, W, n=D):
    """{v : T v in W} as a Span."""
    cols = [W.reduce(c) for c in columns(T, n)]
    return Span(nullspace(cols))


def same(S1, S2):
    return len(S1) == len(S2) and all(S2.has(b) for b in S1.basis)


def intersect(S1, S2):
    out = []
    for co in nullspace([S2.reduce(b) for b in S1.basis]):
        v = {}
        for i, c in co.items():
            for k, z in S1.basis[i].items():
                t = v.get(k, 0) + c * z
                if t:
                    v[k] = t
                else:
                    v.pop(k, None)
        out.append(v)
    return Span(out)


def join(*spans):
    return Span([b for S in spans for b in S.basis])


def ideal(gens, N, C, cap=80):
    sp, queue = Span(), []
    for g in gens:
        if sp.add(flat(g)):
            queue.append(g)
    i = 0
    while i < len(queue):
        B = queue[i]
        for P in (mmul(N, B), mmul(C, B), mmul(B, N), mmul(B, C)):
            if sp.add(flat(P)):
                queue.append(P)
                assert len(sp) <= cap
        i += 1
    return sp


def realify(Re, Im, n=D):
    """Real 2n x 2n matrix of the complex matrix Re + i Im acting on x + i y stored as (x, y)."""
    out = {}
    for i, row in Re.items():
        for j, v in row.items():
            out.setdefault(i, {})[j] = v
            out.setdefault(i + n, {})[j + n] = v
    for i, row in Im.items():
        for j, v in row.items():
            out.setdefault(i, {})[j + n] = -v
            out.setdefault(i + n, {})[j] = v
    return out


# ------------------------------------------------------------------ independent Clifford law
def cl_mul(a, b):
    sign, bits_a = 1, [i for i in GENS if a >> i & 1]
    for i in [i for i in GENS if b >> i & 1]:
        sign *= (-1) ** sum(1 for x in bits_a if x > i)
    coeff = F(sign)
    for i in GENS:
        if a >> i & 1 and b >> i & 1:
            coeff *= SQ[i]
    return a ^ b, coeff


def block_to_matrix(A, rows=6, cols=6):
    out = {}
    for (i, j), entry in A.items():
        for m, c in entry.items():
            for kk, k in enumerate(MASKS):
                r, s = cl_mul(m, k)
                acc = out.setdefault(8 * i + MASKS.index(r), {})
                acc[8 * j + kk] = acc.get(8 * j + kk, 0) + F(c) * s
    return {i: {j: v for j, v in row.items() if v} for i, row in out.items()}


def frac_list(v, n):
    return [str(v.get(i, F(0))) for i in range(n)]


def run(fast=False):
    checks = []

    def ck(name, ok):
        if not ok:
            if '--explore' in sys.argv:
                print('FAILED:', name, flush=True)
                return
            raise AssertionError(name)
        checks.append(name)

    src = ROOT / 'tests/program-focus/joint_view_cover_probe.py'
    ns = {'Fraction': F, 'Path': Path, 'ast': ast, 'REPO': ROOT}
    tree = ast.parse(src.read_text())
    exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name in ['native_fixture', 'checks']],
                            type_ignores=[]), str(src), 'exec'), ns)
    n = ns['checks'](ROOT)
    qm, qcomp, qadd, qsc = n['qm'], n['qcomp'], n['qoadd'], n['qos']
    old = json.loads((ROOT / 'lab/process/lc-connection-merge-certificates.json').read_text())

    def unpack(A):
        return {(i, j): {m: F(c) for m, c in v} for i, j, v in A}
    Nb, Cb = unpack(old['natural_N']), unpack(old['natural_C'])
    Idb = {(i, i): n['qI'] for i in range(6)}

    # ---------------- 0. two implementations and owned facts
    ck('independent Clifford law reproduces the owned product on all 64 pairs of even monomials',
       all(qm({a: F(1)}, {b: F(1)}) == {cl_mul(a, b)[0]: cl_mul(a, b)[1]} for a in MASKS for b in MASKS)
       and all(n['signs'][i] == SQ[i] for i in GENS))
    N, C, I = block_to_matrix(Nb), block_to_matrix(Cb), ident()
    Kb = qadd(qcomp(Nb, Cb), qcomp(Cb, Nb))
    N2, C2, NC, CN = mmul(N, N), mmul(C, C), mmul(N, C), mmul(C, N)
    K = madd(NC, CN)
    ck('matrix implementation agrees with owned block multiplication on N^2, C^2, NC and K',
       N2 == block_to_matrix(qcomp(Nb, Nb)) and C2 == block_to_matrix(qcomp(Cb, Cb)) and NC == block_to_matrix(qcomp(Nb, Cb))
       and K == block_to_matrix(Kb))
    ck('owned: N^2 = I/2', N2 == ident(c=F(1, 2)) and qcomp(Nb, Nb) == qsc(Idb, F(1, 2)))
    A = Span()
    queue = [I]
    A.add(flat(I))
    i = 0
    while i < len(queue):
        for P in (mmul(queue[i], N), mmul(queue[i], C)):
            if A.add(flat(P)):
                queue.append(P)
        i += 1
    Abasis = list(queue)
    ck('owned: dim A = 68, closed under left and right multiplication by N and C',
       len(A) == 68 and all(A.has(flat(mmul(G, B))) for B in Abasis for G in (N, C)))
    H = madd(C2, I, 1, F(1, 8))
    J = ideal([H], N, C)
    ck('owned: J = ideal(C^2 + I/8) has dimension 64 and does not contain I', len(J) == 64 and not J.has(flat(I)))

    # ---------------- (a) anticommutator
    K2 = mmul(K, K)
    K3 = mmul(K2, K)
    ranks_K = [rank(K), rank(K2), rank(K3)]
    ck('(a) K = NC + CN is nonzero and commutes with N', bool(K) and mmul(K, N) == mmul(N, K))
    ck('(a) K^3 = 0 and K^2 != 0; ranks of K, K^2, K^3 are 16, 8, 0', not K3 and bool(K2) and ranks_K == [16, 8, 0])
    KC = madd(mmul(K, C), mmul(C, K), 1, -1)
    ck('control: K does not commute with C, and the anticommutator with the wrong sign (NC - CN) is not nilpotent of order 3',
       bool(KC) and bool(mmul(mmul(madd(NC, CN, 1, -1), madd(NC, CN, 1, -1)), madd(NC, CN, 1, -1))))

    # ---------------- (b) ideals
    IK = ideal([K], N, C)
    ck('(b) ideal(K) has dimension 60', len(IK) == 60)
    ck('(b) ideal(K) lies strictly inside J', all(J.has(b) for b in IK.basis) and len(IK) < len(J))
    comm = ideal([madd(NC, CN, 1, -1)], N, C)
    ck('(b) the commutator ideal is all of A', len(comm) == 68 and comm.has(flat(I)))
    ck('control: a wrong generator (K + I/8) generates a different ideal', len(ideal([madd(K, I, 1, F(1, 8))], N, C)) != 60)

    # ---------------- (c) two anticommuting factors
    C4 = mmul(C2, C2)
    Hm = madd(C2, I, 1, F(-1, 8))
    ck('(c) (C^2)^2 - 1/64 lies in ideal(K)', IK.has(flat(madd(C4, I, 1, F(-1, 64)))))
    J2 = ideal([K, Hm], N, C)
    JK = ideal([K, H], N, C)
    both = Span(list(J.basis) + list(J2.basis))
    ck('(c) A/ideal(K) has dimension 8 and splits: ideal(K, C^2 + 1/8) = J (64), ideal(K, C^2 - 1/8) = J2 (64), J + J2 = A',
       len(A) - len(IK) == 8 and same(JK, J) and len(J2) == 64 and len(both) == 68)
    Z2 = madd(N, C, 1, 2)
    Z2sq = mmul(Z2, Z2)
    ck('(c) both factors are split quaternion algebras, i.e. 2 x 2 matrix algebras over the rationals: (N + 2C)^2 lies in J, and (N + 2C)^2 - I lies in J2',
       J.has(flat(Z2sq)) and J2.has(flat(madd(Z2sq, I, 1, -1))) and not J.has(flat(Z2)) and not J2.has(flat(madd(Z2, I, 1, -1)))
       and not J2.has(flat(madd(Z2, I, 1, 1))))
    JcapJ2 = intersect(J, J2)
    ck('(c) J and J2 intersect exactly in ideal(K) (dimension 60), so A/ideal(K) is the product of A/J and A/J2',
       len(JcapJ2) == 60 and same(JcapJ2, IK))

    # ---------------- (d) module decomposition
    ops = (N, C)
    W = closure(columns(K), ops)
    Pm, Pp = preimage(H, W), preimage(Hm, W)
    ck('(d) W = invariant closure of im K has dimension 24', len(W) == 24)
    ck('(d) on V/W, C^2 = -1/8 on a 16-dimensional part and C^2 = +1/8 on an 8-dimensional part, and these exhaust V/W',
       len(Pm) - 24 == 16 and len(Pp) - 24 == 8 and len(Span(list(Pm.basis) + list(Pp.basis))) == 48)
    quart = madd(madd(C4, C2, 1, F(-49, 288)), I, 1, F(1, 64))
    Wq = closure(nullspace(columns(quart)), ops)
    ck('(d) W equals the invariant closure of ker(C^4 - (49/288) C^2 + 1/64)', same(W, Wq))
    ck('(d) ideal(K) acts as zero on V/W and A V-images of ideal(K) fill W',
       all(all(W.has(c) for c in columns(unflat(b))) for b in IK.basis) and len(Span([c for b in IK.basis for c in columns(unflat(b))])) == 24)
    kerquart = Span(nullspace(columns(quart)))

    # ---------------- (e) kernel of the positive map
    unit = [{k: F(1)} for k in range(24, 48)]
    Ucl = closure(unit, ops)
    ck('(e) invariant closure of the unobserved coordinates (c,d,e) has dimension 32', len(Ucl) == 32)
    ck('(e) it equals the preimage of the C^2 = +1/8 factor', same(Ucl, Pp))
    mm = json.loads((ROOT / 'lab/process/lc-merge-map-certificates.json').read_text())
    Q = block_to_matrix(unpack(mm['selected_Q']))
    Q = {i: row for i, row in Q.items()}
    kerQ = Span(nullspace(columns(Q)))
    ck('(e) the owned map Q has kernel 32 on the model (stored rank 16), ker Q is invariant, and ker Q is that closure: the smallest invariant subspace containing ker O',
       len(kerQ) == 32 == mm['regular_kernel_dimension'] and mm['regular_rank'] == 16 and same(kerQ, Ucl)
       and all(kerQ.has(apply(G, b)) for b in kerQ.basis for G in ops))
    kerO = Span(unit)
    WO = Span(list(W.basis) + list(kerO.basis))
    dim_W_cap_kerO = len(W) + len(kerO) - len(WO)
    O = {i: {i: F(1)} for i in range(24)}
    OW = Span([{k: c for k, c in b.items() if k < 24} for b in W.basis])
    OkerQ = Span([{k: c for k, c in b.items() if k < 24} for b in kerQ.basis])
    Vm, Vp, Vc = Span(nullspace(columns(H))), Span(nullspace(columns(Hm))), kerquart

    def Oimg(S):
        return Span([{k: c for k, c in v.items() if k < 24} for v in S.basis])
    ck('structure: the eigenspaces of C^2 for -1/8, +1/8 and the complex pair have dimension 16 each and sum to V; each is C-invariant and none is N-invariant',
       [len(Vm), len(Vp), len(Vc)] == [16, 16, 16] and len(join(Vm, Vp, Vc)) == 48
       and all(all(S.has(apply(C, v)) for v in S.basis) and not all(S.has(apply(N, v)) for v in S.basis) for S in (Vm, Vp, Vc)))
    ck('structure: ker Q is the sum of the C^2 eigenspaces other than -1/8, and the joint readout is injective on the -1/8 eigenspace',
       same(kerQ, join(Vp, Vc)) and len(Oimg(Vm)) == 16 and len(intersect(Vm, kerO)) == 0)
    VpW, VpO = intersect(Vp, W), intersect(Vp, kerO)
    NkerO = Span(list(kerO.basis) + [apply(N, v) for v in kerO.basis])
    ck('structure: ker O is C-invariant and not N-invariant, and ker O + N ker O = ker Q, so ker Q is also the smallest subspace containing ker O that is invariant under any single generator -iN - lambda C',
       all(kerO.has(apply(C, v)) for v in kerO.basis) and not all(kerO.has(apply(N, v)) for v in kerO.basis) and same(NkerO, kerQ))
    ck('structure: the complex-pair eigenspace lies inside ker O and inside W; W is its sum with the 8-dimensional part of the +1/8 eigenspace inside W',
       all(kerO.has(v) and W.has(v) for v in Vc.basis) and len(VpW) == 8 and same(W, join(Vc, VpW)) and len(intersect(Vm, W)) == 0)
    ck('refinement of (e): W + ker O = ker Q and the +1/8 eigenspace splits as (V+ in W) + (V+ in ker O), 8 + 8',
       len(WO) == 32 and same(WO, kerQ) and dim_W_cap_kerO == 16 and len(VpO) == 8 and len(intersect(VpW, VpO)) == 0 and same(Vp, join(VpW, VpO)))
    ck('refinement of (e): the discarded readout O(ker Q), of dimension 8, is the injective image of the +1/8 eigenvectors inside W; the second factor ker Q / W is represented by +1/8 eigenvectors inside ker O, invisible to the readout',
       len(OkerQ) == 8 and same(OW, OkerQ) and same(Oimg(VpW), OkerQ) and len(intersect(VpW, kerO)) == 0 and len(Oimg(VpO)) == 0
       and same(join(VpO, W), kerQ))

    # ---------------- (g) spectrum
    pw, P = [I], I
    for _ in range(8):
        P = mmul(P, C)
        pw.append(P)
    low = Span([flat(p) for p in pw[:8]])
    minpoly = madd(madd(madd(pw[8], pw[6], 1, F(-49, 288)), pw[2], 1, F(49, 288 * 64)), I, 1, F(-1, 64 * 64))
    ck('(g) minimal polynomial of C has degree 8 and equals (x^2 - 1/64)(x^2 - (49/288) x + 1/64) in x = C^2',
       len(low) == 8 and not minpoly and mmul(madd(C4, I, 1, F(-1, 64)), quart) == minpoly)
    evens = Span([flat(p) for p in (pw[0], pw[2], pw[4], pw[6])])
    disc = F(49, 288) ** 2 - 4 * F(1, 64)
    res_plus = F(1, 64) - F(49, 288) * F(1, 8) + F(1, 64)
    res_minus = F(1, 64) + F(49, 288) * F(1, 8) + F(1, 64)
    ck('(g) C^2 has minimal polynomial of degree 4 with four distinct roots (two real +-1/8, one complex pair of modulus 1/8, cos(theta) = 49/72), so C^2 is semisimple',
       len(evens) == 4 and disc < 0 and res_plus != 0 and res_minus != 0 and F(49, 288) / (2 * F(1, 8)) == F(49, 72))

    # ---------------- (h) algebra structure
    def trace(M):
        return sum(row.get(i, 0) for i, row in M.items())
    gram = {}
    for a, Ba in enumerate(Abasis):
        for b in range(a, 68):
            t = trace(mmul(Ba, Abasis[b]))
            if t:
                gram.setdefault(a, {})[b] = t
                gram.setdefault(b, {})[a] = t
    grank = rank(gram, 68)
    radco = nullspace(columns(gram, 68))
    rad = []
    for co in radco:
        M = {}
        for k, c in co.items():
            M = madd(M, Abasis[k], 1, c)
        rad.append(M)
    radS = Span([flat(r) for r in rad])
    ck('(h) trace form on the model has rank 44; its kernel, of dimension 24, is a two-sided ideal contained in ideal(K)',
       grank == 44 and len(radS) == 24 and all(radS.has(flat(P)) for r in rad for P in (mmul(N, r), mmul(r, N), mmul(C, r), mmul(r, C)))
       and all(IK.has(flat(r)) for r in rad))
    cols = []
    for B in Abasis:
        v = flat(madd(mmul(B, N), mmul(N, B), 1, -1))
        w = flat(madd(mmul(B, C), mmul(C, B), 1, -1))
        v.update({k + D * D: c for k, c in w.items()})
        cols.append(v)
    cen = nullspace(cols)
    ck('(h) the center of A has dimension 2', len(cen) == 2)
    cenM = []
    for co in cen:
        M = {}
        for k, c in co.items():
            M = madd(M, Abasis[k], 1, c)
        cenM.append(M)
    cenS = Span([flat(M) for M in cenM])
    # radical powers and semisimple center, reported as structure
    def prod_span(X, Y):
        return Span([flat(mmul(x, y)) for x in X for y in Y])
    rad2 = prod_span(rad, rad)
    rad2M = [unflat(b) for b in rad2.basis]
    rad3 = prod_span(rad2M, rad) if len(rad2) else Span()
    cols = []
    for B in Abasis:
        v = radS.reduce(flat(madd(mmul(B, N), mmul(N, B), 1, -1)))
        w = radS.reduce(flat(madd(mmul(B, C), mmul(C, B), 1, -1)))
        v = dict(v)
        v.update({k + D * D: c for k, c in w.items()})
        cols.append(v)
    cen_ss = nullspace(cols)
    # center of A/rad = {x : [x, A] in rad}/rad
    dim_center_quotient = len(cen_ss) - 24
    ck('structure: the trace-form kernel has square zero, the center of A modulo it has dimension 3, and 44 = 4 + 4 + 36',
       len(rad2) == 0 and dim_center_quotient == 3 and len(A) - len(radS) == 44 == 4 + 4 + 36)
    radV = Span([c for r in rad for c in columns(r)])
    onW = Span([{D * idx + k: c for idx, w in enumerate(W.basis) for k, c in apply(B, w).items()} for B in Abasis])
    ck('structure: A acts on W through a 36-dimensional quotient and the radical acts on W as zero, so W is a semisimple module of the 36-dimensional simple block',
       len(onW) == 36 and all(not apply(r, w) for r in rad for w in W.basis))
    Z2m = madd(Z2, I, 1, -1)
    eigW = intersect(W, Span(nullspace(columns(Z2m))))
    ck('structure: N + 2C has eigenvalue 1 on W with a 4-dimensional eigenspace; 4 is not divisible by 8, which excludes a quaternionic 36-dimensional block, so the block is the 6 x 6 rational matrices',
       len(eigW) == 4)
    ck('structure: K is nilpotent but not in the radical, and neither is K^2; the radical maps V into W',
       not radS.has(flat(K)) and not radS.has(flat(K2)) and all(W.has(v) for v in radV.basis))

    # ---------------- (f) exceptional amplitudes, realified
    Zr = {}
    Wc = Span([b for b in W.basis] + [{k + D: c for k, c in b.items()} for b in W.basis])
    Ppc = Span([b for b in Pp.basis] + [{k + D: c for k, c in b.items()} for b in Pp.basis])
    Pmc = Span([b for b in Pm.basis] + [{k + D: c for k, c in b.items()} for b in Pm.basis])
    kerOc = [{k: F(1)} for k in range(24, 48)] + [{k + D: F(1)} for k in range(24, 48)]
    fdata = {}
    f_identity, f_factors = True, True
    for lam in (F(2), F(-2), F(1), F(0), F(3)):
        L = realify(madd({}, C, 1, -lam), madd({}, N, 1, -1))
        L2 = mmul(L, L)
        target = realify(madd(madd({}, I, 1, F(-1, 2)), C2, 1, lam * lam), madd({}, K, 1, lam))
        f_identity = f_identity and L2 == target
        on_minus = all(Wc.has(apply(madd(L2, ident(2 * D), 1, F(1, 2) + lam * lam / 8), b)) for b in Pmc.basis)
        on_plus = all(Wc.has(apply(madd(L2, ident(2 * D), 1, F(1, 2) - lam * lam / 8), b)) for b in Ppc.basis)
        f_factors = f_factors and on_minus and on_plus
        # kernel of L on the second factor Pp/W (complex dimension)
        cols_ = [Wc.reduce(apply(L, b)) for b in Ppc.basis]
        ker2 = (len(nullspace(cols_)) - len(Wc)) // 2
        cols_ = [Wc.reduce(apply(L, b)) for b in Pmc.basis]
        ker1 = (len(nullspace(cols_)) - len(Wc)) // 2
        # permanently invisible subspace: largest L-invariant subspace of ker O
        Zs = Span(kerOc)
        while True:
            cols_ = [Zs.reduce(apply(L, b)) for b in Zs.basis]
            nz = nullspace(cols_)
            vecs = []
            for co in nz:
                v = {}
                for k, c in co.items():
                    for kk, z in Zs.basis[k].items():
                        t = v.get(kk, 0) + c * z
                        if t:
                            v[kk] = t
                        else:
                            v.pop(kk, None)
                vecs.append(v)
            Zn = Span(vecs)
            if len(Zn) == len(Zs):
                break
            Zs = Zn
        stationary = all(not apply(L, b) for b in Zs.basis)
        kerL = Span(nullspace(columns(L, 2 * D)))
        kerLW = intersect(kerL, Wc)
        kerLWvisible = len(intersect(kerLW, Span(kerOc))) == 0
        meetW = len(Zs) + len(Wc) - len(Span(list(Zs.basis) + list(Wc.basis)))
        inPp = all(Ppc.has(b) for b in Zs.basis)
        fdata[str(lam)] = {'kernel_on_second_factor': ker2, 'kernel_on_first_factor': ker1, 'invisible_complex_dimension': len(Zs) // 2,
                           'invisible_is_stationary': stationary, 'kernel_on_V': len(kerL) // 2, 'kernel_in_W': len(kerLW) // 2, 'kernel_in_W_meets_ker_O_in_zero': kerLWvisible, 'invisible_meet_W_complex_dimension': meetW // 2, 'invisible_inside_preimage_of_second_factor': inPp}
        Zr[str(lam)] = Zs
    ck('(f) L^2 = -1/2 + lambda^2 C^2 + i lambda K exactly; modulo W it is -1/2 - lambda^2/8 on the C^2 = -1/8 part and -1/2 + lambda^2/8 on the C^2 = +1/8 part (five amplitudes)', f_identity and f_factors)
    ck('(f) on the second factor L has a half-dimensional kernel (4 of 8) exactly at lambda = +-2 among the tested amplitudes, and is invertible on the first factor there',
       fdata['2']['kernel_on_second_factor'] == 4 == fdata['-2']['kernel_on_second_factor'] and fdata['1']['kernel_on_second_factor'] == 0
       and fdata['0']['kernel_on_second_factor'] == 0 and fdata['3']['kernel_on_second_factor'] == 0
       and all(fdata[k]['kernel_on_first_factor'] == 0 for k in fdata))
    ck('(f) relation to the fixed-flow owner: at lambda = +-2 the permanently invisible subspace has complex dimension 4 (64 scaled), is stationary, lies in the preimage of the second factor, meets W in zero, and so maps isomorphically onto the kernel of L on the second factor',
       all(fdata[k]['invisible_complex_dimension'] == 4 and fdata[k]['invisible_is_stationary'] and fdata[k]['invisible_meet_W_complex_dimension'] == 0
           and fdata[k]['invisible_inside_preimage_of_second_factor'] for k in ('2', '-2')))
    ck('(f) at lambda = +-2 the full kernel of L on V has complex dimension 8: the 4 invisible stationary dimensions plus 4 inside W that meet ker O in zero',
       all(fdata[k]['kernel_on_V'] == 8 and fdata[k]['kernel_in_W'] == 4 and fdata[k]['kernel_in_W_meets_ker_O_in_zero'] for k in ('2', '-2')))
    ff = json.loads((ROOT / 'lab/process/lc-fixed-flow-certificates.json').read_text())
    ck('(f) owned fixed-flow table reproduced: invisible complex dimensions 4 at lambda = +-2, 16 at 0, 0 at the generic test amplitudes (64, 256, 0 scaled)',
       fdata['0']['invisible_complex_dimension'] == 16 and fdata['1']['invisible_complex_dimension'] == 0 == fdata['3']['invisible_complex_dimension']
       and ff['exceptional']['2']['hidden_complex_dimension'] == 64 and ff['zero_amplitude_observable_dimension'] == 512)

    # ---------------- (i) sign symmetries
    sym = {}
    if not fast:
        for s1 in (1, -1):
            for s2 in (1, -1):
                eqs = Span()
                for G, s in ((N, s1), (C, s2)):
                    Gc = columns(G)
                    for i_ in range(D):
                        for j_ in range(D):
                            # (X G - s G X)[i_, j_] = sum_k X[i_,k] G[k,j_] - s sum_k G[i_,k] X[k,j_]
                            row = {}
                            for k, g in Gc[j_].items():
                                row[i_ * D + k] = row.get(i_ * D + k, 0) + g
                            for k, g in G.get(i_, {}).items():
                                t = row.get(k * D + j_, 0) - s * g
                                if t:
                                    row[k * D + j_] = t
                                else:
                                    row.pop(k * D + j_, None)
                            eqs.add(row)
                free = [k for k in range(D * D) if k not in eqs.piv]
                # back-substitution: solutions parametrized by free variables
                order = sorted(eqs.piv, reverse=True)

                def solve(assign):
                    x = dict(assign)
                    for p in order:
                        b = eqs.basis[eqs.piv[p]]
                        t = -sum(c * x.get(k, 0) for k, c in b.items() if k != p)
                        if t:
                            x[p] = t
                    return x
                x = solve({k: F((7 * idx * idx + 3 * idx + 1) % 11 - 5) for idx, k in enumerate(free)})
                X = unflat(x)
                okN = mmul(X, N) == madd({}, mmul(N, X), 1, s1)
                okC = mmul(X, C) == madd({}, mmul(C, X), 1, s2)
                sym[f'{s1:+d},{s2:+d}'] = {'dimension': len(free), 'witness_rank': rank(X), 'intertwines': bool(okN and okC)}
        ck('(i) for each sign pair the space of X with XN = +-NX, XC = +-CX has dimension 32 and contains an invertible element, so the four pairs are equivalent',
           all(v['dimension'] == 32 and v['witness_rank'] == 48 and v['intertwines'] for v in sym.values()) and len(sym) == 4)

    outcome = 'RULED OUT'
    cert = {
        'id': 'lc-merge-anticommutator-2026-12-30', 'outcome': outcome,
        'registered_question': 'all supplied claims (a)-(e), (g)-(i) and the algebraic part of (f) correct as stated',
        'statement': 'Every supplied number, inclusion and dimension is confirmed exactly. One identification is false as stated, the last clause of (e): the discarded readout O(ker Q) is O(W), carried by the +1/8 eigenvectors of C^2 inside W, and the second factor ker Q / W is represented by vectors invisible to the joint readout. Under the registered criteria that single clause makes the registered all-claims question RULED OUT.',
        'claims': {'a': 'confirmed', 'b': 'confirmed', 'c': 'confirmed', 'd': 'confirmed', 'e': 'dimensions and equalities confirmed; final identification clause corrected', 'f': 'confirmed, and the relation to the fixed-flow stationary subspace is an isomorphism onto the kernel in the factor', 'g': 'confirmed', 'h': 'confirmed', 'i': 'confirmed'},
        'check_count': len(checks), 'checks': checks,
        'ranks_K_K2_K3': ranks_K, 'dim_A': len(A), 'dim_J': len(J), 'dim_ideal_K': len(IK), 'dim_J2': len(J2), 'dim_commutator_ideal': len(comm),
        'dim_W': len(W), 'dim_minus_part': len(Pm) - 24, 'dim_plus_part': len(Pp) - 24, 'dim_closure_unobserved': len(Ucl), 'dim_ker_Q': len(kerQ),
        'dim_W_plus_kerO': len(WO), 'dim_W_cap_kerO': dim_W_cap_kerO, 'dim_O_of_W': len(OW), 'dim_O_of_kerQ': len(OkerQ),
        'dim_ker_quartic': len(kerquart),
        'trace_form_rank': grank, 'dim_radical': len(radS), 'dim_radical_squared': len(rad2), 'dim_radical_cubed': len(rad3),
        'dim_center': len(cen), 'dim_center_of_semisimple_quotient': dim_center_quotient, 'dim_radical_image_in_V': len(radV), 'dim_image_of_A_on_W': len(onW), 'dim_eigenspace_of_N_plus_2C_for_1_on_W': len(eigW), 'dim_J_cap_J2': len(JcapJ2),
        'eigenspace_dimensions_minus_plus_complex': [len(Vm), len(Vp), len(Vc)], 'dim_plus_eigenspace_in_W': len(VpW), 'dim_plus_eigenspace_in_kerO': len(VpO),
        'minimal_polynomial_of_C_in_x_equals_C2': '(x^2 - 1/64)(x^2 - (49/288) x + 1/64)', 'cos_theta': '49/72',
        'fixed_generator': fdata, 'sign_symmetries': sym,
        'scaling': 'Dimensions of subspaces and subquotients of the carrier are 16 times the model dimensions by the owned multiplicity argument (nonidentity even monomials are traceless on S128); algebra dimensions do not scale and intertwiner spaces scale by 256. Not recomputed on 768 dimensions.',
        'scope': 'SPECULATIVE frozen coefficient pair. Coefficient dimensions only; no native, physical, particle, state or domain claim; no bet credit.',
        'sha256': {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in DEPS},
    }
    return cert


def main():
    fast = '--fast' in sys.argv
    cert = run(fast)
    text = json.dumps(cert, indent=1) + '\n'
    if '--write' in sys.argv:
        assert not fast
        OUT.write_text(text)
    if '--verify' in sys.argv:
        if fast:
            old = json.loads(OUT.read_text())
            skip = ('sign_symmetries', 'checks', 'check_count')
            assert {k: v for k, v in old.items() if k not in skip} == {k: v for k, v in cert.items() if k not in skip}, 'certificate replay mismatch'
        else:
            assert OUT.read_text() == text, 'certificate replay mismatch'
        print('PASS exact replay')
    print(json.dumps({k: v for k, v in cert.items() if k not in ('checks', 'sha256')}, indent=1))


if __name__ == '__main__':
    main()
