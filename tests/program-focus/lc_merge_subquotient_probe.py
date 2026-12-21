"""Exact bounded subquotient obstruction audit on the unchanged frozen pair."""
from pathlib import Path
from fractions import Fraction as F
import ast
import hashlib
import json
import sys
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]


def run():
    checks = []
    def ck(name, condition):
        assert condition, name
        checks.append(name)
    src = ROOT/'tests/program-focus/joint_view_cover_probe.py'
    ns = {'Fraction': F, 'Path': Path, 'ast': ast, 'REPO': ROOT}
    tree = ast.parse(src.read_text())
    exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name in ['native_fixture', 'checks']], type_ignores=[]), str(src), 'exec'), ns)
    n = ns['checks'](ROOT)
    mul, add, sc = n['qcomp'], n['qoadd'], n['qos']
    def unpack(A):
        return {(i, j): {m: F(c) for m, c in v} for i, j, v in A}
    def pack(A):
        return [[i, j, [[m, str(c)] for m, c in sorted(v.items())]] for (i, j), v in sorted(A.items())]
    def flat(A):
        return {(i, j, m): c for (i, j), v in A.items() for m, c in v.items()}
    old = json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text())
    owned = json.loads((ROOT/'lab/process/lc-merge-restriction-certificates.json').read_text())
    N, C, Z = [unpack(old[k]) for k in ['natural_N', 'natural_C', 'natural_readout']]
    P = unpack(owned['C_imaginary_projector'])
    Id = {(i, i): n['qI'] for i in range(6)}
    ck('owned quotient dependencies match', all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest() == h for p, h in old['sha256'].items()))
    ck('owned restriction dependencies match', all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest() == h for p, h in owned['dependencies'].items()))
    ck('actual N quotient intertwiner', mul(N, Z) == mul(Z, n['qinv'](n['qraw'](6))))
    ck('actual C quotient intertwiner', mul(C, Z) == mul(Z, n['C45']))
    ck('N square', mul(N, N) == sc(Id, F(1, 2)))
    C2 = mul(C, C); C4 = mul(C2, C2); C6 = mul(C4, C2); C8 = mul(C4, C4)
    ck('C polynomial', not add(add(add(C8, sc(C6, F(-49, 288))), sc(C2, F(49, 18432))), sc(Id, F(-1, 4096))))
    H = add(C2, sc(Id, F(1, 8)))
    quartic = add(add(sc(C4, 576), sc(C2, -98)), sc(Id, 9))
    ck('P is the fixed polynomial in C', P == sc(mul(add(sc(C2, 8), sc(Id, -1)), quartic), F(-2, 121)))
    ck('P projector', mul(P, P) == P)
    ck('P commutes C', mul(P, C) == mul(C, P))
    ck('H kills P', not mul(H, P))
    ck('P has rank256', 128*sum(P.get((i, i), {}).get(0, 0) for i in range(6)) == 256)
    L = mul(mul(P, N), P)
    S = mul(L, L)
    ck('compressed square exactly P over two', S == sc(P, F(1, 2)))
    ck('compressed square supported in P', mul(P, S) == S == mul(S, P))
    ck('old restriction leakage persists', bool(mul(mul(H, N), P)))
    ck('compression square is not an invariance test', mul(N, P) != L)

    # Span of A H B, with A and B words in N,C and |A|+|B|+2 <=6.
    words = {'': Id}
    for length in range(1, 5):
        for word, matrix in list(words.items()):
            if len(word) == length-1:
                words[word+'N'] = mul(matrix, N)
                words[word+'C'] = mul(matrix, C)
    basis = {}
    def reduce(vector):
        vector = dict(vector)
        while vector:
            pivot = min(vector)
            if pivot not in basis:
                break
            factor = vector[pivot]
            for k, c in basis[pivot].items():
                vector[k] = vector.get(k, F(0))-factor*c
                if not vector[k]:
                    del vector[k]
        return vector
    def ell(A):
        return A.get((0, 0), {}).get(0, F(0))-2*A.get((1, 0), {}).get(17, F(0))
    stages = []
    word_labels = []
    for degree in range(5):
        count = 0
        for a, A in words.items():
            for b, B in words.items():
                if len(a)+len(b) != degree:
                    continue
                product = mul(mul(A, H), B)
                assert ell(product) == 0, (a, b)
                word_labels.append([a, b]); count += 1
                v = reduce(flat(product))
                if v:
                    pivot = min(v); c = v[pivot]
                    basis[pivot] = {k: value/c for k, value in v.items()}
        ck('separator annihilates all words at degree '+str(degree+2), count == (degree+1)*2**degree)
        stages.append(dict(total_word_degree=degree+2,word_count=count,cumulative_rank=len(basis)))
    ck('all129 preregistered words included', len(word_labels) == 129)
    ck('degree six span rank40', len(basis) == 40)
    ck('identity not in bounded span by reduction', bool(reduce(flat(Id))))
    ck('identity not in bounded span by independent explicit separator', ell(Id) == 1)
    ck('rank augmented by identity is41', len(basis)+bool(reduce(flat(Id))) == 41)
    ck('separator vanishes on a nonzero coordinate projection', ell({(1, 1): n['qI']}) == 0)
    ck('wrong separator omitting blade term fails', any(mul(mul(A, H), B).get((0, 0), {}).get(0, 0) != 0 for a, A in words.items() for b, B in words.items() if len(a)+len(b)<=4))
    ck('wrong use of full-state identity as ideal word detected', ell(Id) != ell(H))
    deps = ['tests/program-focus/joint_view_cover_probe.py', 'tests/program-focus/compact_invariant_state_probe.py', 'lab/process/lc-connection-merge-certificates.json', 'lab/process/lc-merge-restriction-certificates.json', 'lab/process/lc-merge-subquotient-preregistration-2026-12-20.json']
    return dict(outcome='UNDETERMINED', check_count=len(checks), checks=checks,
        compression=pack(L), compressed_square=pack(S), relation='(PNP)^2=P/2',
        H=pack(H), P=pack(P), stages=stages, word_pairs=word_labels,
        bounded_span_rank=40, identity_augmented_rank=41,
        separator=[[0,0,0,'1'],[1,0,17,'-2']], separator_on_identity='1',
        limits=['No I in degree<=6 two-sided H-word span; not a certificate on the full ideal.', 'Compression identity is necessary-compatible, not a subquotient construction.', 'No positivity or physical-readout typing of the coefficient separator is supplied.', 'Full common positive invariant subquotient existence remains UNDETERMINED.'],
        dependencies={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
        probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__ == '__main__':
    result = run(); output = ROOT/'lab/process/lc-merge-subquotient-certificates.json'
    if '--write' in sys.argv:
        output.write_text(json.dumps(result, indent=2)+'\n')
    if '--verify' in sys.argv:
        assert json.loads(output.read_text()) == result
    print(result['outcome'], result['check_count'], 'checks; bounded span40, augmented41')
