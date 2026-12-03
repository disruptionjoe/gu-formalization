#!/usr/bin/env python3
"""T3 null-cone transfer diagnostics: no physical norm or boundary rule selected."""
from pathlib import Path
import argparse, hashlib, json, sys
sys.dont_write_bytecode = True
import sympy as s
from native_graph_preservation_probe import fixture
from bet_2plus1_graph_current_reality_probe import run as native_reality
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/null-cone-transfer-certificates.json'

def run():
    checks = []
    def ck(name, condition):
        assert condition, name
        checks.append(name)
    def zero(A):
        return A.applyfunc(s.simplify) == s.zeros(*A.shape)
    t = s.symbols('t', real=True)
    h, k = s.symbols('h k', positive=True)
    U = s.Matrix([[1,t],[0,1]])
    M = s.Matrix([[1,0]]); J = M.T; X = s.Matrix([[0,1]])
    K0 = M.T*h*M + X.T*k*X
    Kt = s.simplify(U.inv().T*K0*U.inv())
    G = s.diff(U,t)*U.inv()
    ck('transported positive metric leading minor', Kt[0,0] == h)
    ck('transported positive metric determinant', s.simplify(Kt.det()) == h*k)
    ck('initial graph bar compatibility', J.T*K0 == h*M)
    ck('moving norm conservation', zero(s.diff(Kt,t)+G.T*Kt+Kt*G))
    ck('initial dual equals moving Riesz row on graph', zero((U*J).T*Kt-h*M*U.inv()))
    ck('inverse is adjoint between two time metrics', zero(K0.inv()*U.T*Kt-U.inv()))
    ck('inverse is not fixed Euclidean adjoint', not zero(U.T-U.inv()))
    C = s.Matrix([[0,0],[1,0]])
    z = s.symbols('z', real=True)
    response = s.diff((M*U.inv()*(s.eye(2)+z*C)*U*J)[0],z)
    ck('branch response retained', s.simplify(response) == -t)
    # Each history has a positive norm; using a different terminal metric per
    # backward history need not define ONE Hermitian kernel of preparations.
    histories = [s.eye(2),s.Matrix([[1,0],[1,1]]),s.Matrix([[1,1],[0,1]])]
    Z = s.Matrix(3,3,lambda i,j:(M*histories[i].inv()*histories[j]*J)[0])
    ck('cross-history diagonals normalized', all(Z[i,i]==1 for i in range(3)))
    ck('cross-history inverse kernel not Hermitian control', Z[1,2]==1 and Z[2,1]==0)
    ck('moving metric reproduces each kernel row', all(
        (histories[i]*J).T*(histories[i].inv().T*histories[i].inv())*(histories[j]*J)
        == s.Matrix([[Z[i,j]]]) for i in range(3) for j in range(3)))
    # A genuinely common Euclidean reference produces a Gram matrix, but changes Z.
    V = s.Matrix.hstack(*(u*J for u in histories)); gram=V.T*V
    ck('common reference Gram Hermitian', gram==gram.T)
    ck('common reference Gram eigenvalues nonnegative', all(v>=0 for v in gram.eigenvals()))
    ck('common reference changes inverse kernel', gram != Z)
    # Coefficient cotangent lift: independent bars are required. This is not
    # the graded odd-field symplectic form or geometric quantization.
    ell=U*J; E=M*U.inv()
    T=s.diag(ell,E.T)
    O=s.BlockMatrix([[s.zeros(2),s.eye(2)],[-s.eye(2),s.zeros(2)]]).as_explicit()
    o=s.Matrix([[0,1],[-1,0]])
    ck('coefficient cotangent lift symplectic', zero(T.T*O*T-o))
    ck('cotangent lift has two independent coordinates', T.rank()==2)
    frozen=s.diag(ell,M.T)
    ck('single shear frozen-bar slice control', zero(frozen.T*O*frozen-o))
    # The preceding equal-time test alone does not determine the history law.
    ck('frozen and transported cotangent embeddings differ', frozen != T)
    # Existing native observation identities, NOT a new census or a clock bound.
    n,ops,m,j,H,x,N=fixture(); comp=n['qcomp']; I=n['qI']
    ck('native record annihilates discarded H', not comp(m,H))
    ck('native discarded H injective', comp(x,H)=={(a,a):I for a in range(3)})
    ck('native record graph right inverse', comp(m,j)=={(a,a):I for a in range(12)})
    ck('native cotangent left inverse suffices', not comp(x,j))
    native = native_reality()
    ck('owned actual John reality reproduction', native['status']=='PASS')
    ck('native positive trace-square retained',native['traces']['first_real']['trace_square']=='492032')
    ck('native negative trace-square retained',native['traces']['first_imag']['trace_square']=='-7254784/9')
    # Non-GU control only: nonuniform expansion cannot determine exact cutoff limit.
    a=s.symbols('a', positive=True); cutoff=s.symbols('N',positive=True)
    exact=1-s.exp(-a*cutoff)
    ck('finite coupling control cutoff limit',s.limit(exact,cutoff,s.oo)==1)
    ck('first expansion coefficient diverges',s.limit(s.diff(exact,a).subs(a,0),cutoff,s.oo)==s.oo)
    deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/bet_2plus1_graph_current_reality_probe.py']
    return dict(status='PASS',checks=len(checks),check_names=checks,
        inverse_kernel=[list(map(str,Z.row(i))) for i in range(3)],
        common_gram=[list(map(str,gram.row(i))) for i in range(3)],
        native_reality=native,
        scope='T3 controls plus reproduction; no physical adjoint, quantum state, clock, GR edge mode or continuum convergence certified.',
        probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps})

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();d=run()
    if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if args.verify:assert json.loads(OUT.read_text())==d
    print(json.dumps({'status':d['status'],'checks':d['checks'],'native_checks':d['native_reality']['checks'],'inverse_kernel':d['inverse_kernel']}))
