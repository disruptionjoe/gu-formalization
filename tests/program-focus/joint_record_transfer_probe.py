"""Exact record transfer on held K95 coefficients. No dense carrier matrices.
AST-loads only the owned native rational fixture; exact Clifford identities
certify the complete spinor blocks, not one numerical representation.
"""
import argparse
import ast
from fractions import Fraction
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def fixture(root):
    owner = root / 'tests/program-focus/joint_view_cover_probe.py'
    tree = ast.parse(owner.read_text())
    functions = [n for n in tree.body if isinstance(n, ast.FunctionDef)
                 and n.name in {'native_fixture', 'checks'}]
    assert len(functions) == 2
    ns = {'Fraction': Fraction, 'Path': Path, 'ast': ast, 'REPO': root}
    exec(compile(ast.Module(body=functions, type_ignores=[]), str(owner), 'exec'), ns)
    return ns['checks'](root)


def run(root):
    n = fixture(root)
    I, g = n['qI'], n['qg']
    add, scale, comp, qs, qm = [n[k] for k in ['qoadd', 'qos', 'qcomp', 'qs', 'qm']]
    O, J, Fop, d = [n[k] for k in ['O', 'J', 'Fop', 'd']]
    f = Fraction
    checks = {}

    def ok(name, value):
        checks[name] = bool(value)
        assert value, name

    IE = {(j, j): I for j in range(15)}
    I3 = {(j, j): I for j in range(3)}
    P = add(IE, scale(comp(J, O), -1))
    ok('inherited joint record right inverse', comp(O, J) == I3)
    ok('joint kernel projection', not comp(O, P) and comp(P, P) == P)
    T = qs(qm(g[4], g[5]), f(1, 4))
    C = {a: comp(n['qinv'](n['qraw'](a)), {(j, j): T for j in range(15)})
         for a in [4, 5, 6]}
    K4 = {(0, 2): qs(I, f(1, 2)), (1, 0): qs(qm(g[4], g[5]), f(1, 8)),
          (2, 0): qs(I, f(-1, 4)), (2, 1): qs(qm(g[0], g[4]), f(1, 4)),
          (2, 2): qs(qm(g[0], g[5]), f(1, 4))}
    K5 = {(0, 1): qs(I, f(-1, 2)), (1, 0): qs(I, f(1, 4)),
          (1, 1): qs(qm(g[0], g[4]), f(-1, 4)),
          (1, 2): qs(qm(g[0], g[5]), f(-1, 4)),
          (2, 0): qs(qm(g[4], g[5]), f(1, 8))}
    for a, K in [(4, K4), (5, K5)]:
        ok(f'announced native leg{a} exact joint update', comp(O, C[a]) == comp(K, O))
        ok(f'leg{a} unique update from onto record', comp(comp(O, C[a]), J) == K)
        ok(f'leg{a} preserves joint record kernel', not comp(comp(O, C[a]), P))
    ok('noncommuting native pair', comp(K4, K5) != comp(K5, K4))
    ok('mixed word transfer control', comp(O, comp(C[4], C[5])) == comp(comp(K4, K5), O))
    kp = I3
    for _ in range(4):
        kp = comp(kp, K4)
    ok('record generator fourth power', kp == scale(I3, f(1, 64)))
    for sign, q in [(1, n['qplus']), (-1, n['qminus'])]:
        w = comp(J, {(1, 0): qs(I, -sign), (2, 0): I})
        ok(f'view {sign} alone identical record control', not comp(q, w))
        ok(f'view {sign} alone cannot update even common F',
           comp(comp(Fop, C[4]), w) == {(0, 0): qs(I, f(1, 2))})
    # Independent native leg: same record and same announced operation, different target.
    W = {(4, 0): qs(I, f(1, 2)), (5, 0): qs(qm(g[4], g[5]), f(-1, 4))}
    R = comp(d, C[6])
    ok('outside-plane witness joint record zero', not comp(O, W))
    ok('outside-plane witness old target zero', not comp(d, W))
    ok('outside-plane response exact invertible block', comp(R, W) == {(0, 0): qs(g[6], f(3, 16))})
    ok('gamma6 square normalization', qm(g[6], g[6]) == qs(I, 2))
    # Rank128 response defect; minimal128 extra complex linear coordinates for this task.
    Wn = comp(W, {(0, 0): qs(g[6], f(8, 3))})
    ok('defect response right inverse within joint kernel', comp(R, Wn) == {(0, 0): I} and not comp(O, Wn))
    J0 = add(J, scale(comp(Wn, comp(R, J)), -1))
    Oaug = dict(O)
    Oaug.update({(3, b): v for (_, b), v in R.items()})
    Jaug = dict(J0)
    Jaug.update({(a, 3): v for (a, _), v in Wn.items()})
    ok('one-step augmented record onto512', comp(Oaug, Jaug) == {(j, j): I for j in range(4)})
    ok('augmented record recovers old target', comp({(0, 2): qs(I, f(1, 2))}, Oaug) == d)
    ok('augmented record recovers new derivative', comp({(0, 3): I}, Oaug) == R)
    # Exact Euler control, not an assertion that Euler is native dynamics.
    step = add(IE, scale(C[6], f(1, 7)))
    ok('same announced step distinguishes equal records', comp(comp(d, step), Wn) == {(0, 0): qs(I, f(1, 7))})
    ok('one-step decoder control', comp({(0, 2): qs(I, f(1, 2)), (0, 3): qs(I, f(1, 7))}, Oaug) == comp(d, step))
    # Adding the obvious next normal summary is NOT the needed derivative record.
    Os = dict(O)
    Os.update({(3, b): v for (_, b), v in n['FN'][6].items()})
    Js = {(0, 0): qs(g[0], f(1, 3))}
    for col, b in enumerate([4, 5, 6], 1):
        for a in range(4, 14):
            term = qs(qm(g[a], qm(g[b], g[0])), f(1, 48))
            if a == b:
                term = n['qa'](term, qs(g[0], f(-n['signs'][a], 6)))
            if term:
                Js[a, col] = term
    ok('obvious third normal summary onto control', comp(Os, Js) == {(j, j): I for j in range(4)})
    Ps = add(IE, scale(comp(Js, Os), -1))
    ok('third normal summary is not response derivative', bool(comp(R, Ps)))
    deps = ['tests/program-focus/joint_view_cover_probe.py', 'tests/program-focus/compact_invariant_state_probe.py']
    return {'status': 'PASS', 'checks_passed': len(checks), 'checks': checks,
            'ranks_complex': {'carrier': 1920, 'joint_record': 384, 'joint_kernel': 1536,
                              'response_defect': 128, 'one_step_augmented_record': 512},
            'scientific_ceiling': 'Held GU* K95 coefficient algebra; known two-generator record update. No physical record, PDE control, positivity, finality or source-selected rule.',
            'dependencies_sha256': {p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in deps},
            'probe_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', type=Path, default=ROOT)
    ap.add_argument('--verify', action='store_true')
    ap.add_argument('--output', type=Path)
    args = ap.parse_args()
    result = run(args.repo.resolve())
    encoded = json.dumps(result, indent=2) + '\n'
    dest = args.output or args.repo / 'lab/process/joint-record-transfer-certificates.json'
    if args.verify:
        assert dest.read_text() == encoded, 'certificate drift'
    else:
        dest.write_text(encoded)
    print('PASS', result['checks_passed'], 'exact checks; joint two-generator survivor; outside-plane defect128')
