#!/usr/bin/env python3
"""Exact priority04 diagnostics, not a physical admission or positivity theorem."""
from pathlib import Path
import argparse, hashlib, json, sys
sys.dont_write_bytecode = True
import sympy as s
from printed_equation_jets_symbol_probe import engine, compact
from cw_fullsystem_domain_probe import D, add, scale
ROOT = Path(__file__).resolve().parents[2]
CERT = ROOT / 'lab/process/causal-admission-interventions-certificates.json'

def run():
    checks = []
    def ck(name, passed):
        assert passed, name
        checks.append(name)
    e = engine(D)
    seed = {(64, 128): s.Integer(1), (128, 64): s.Integer(-1)}
    freq = {0: 1, 1: 1, 4: 6}
    def symbol(xi, z):
        return e.Phi(e.wedge({(1 << i, 0): v for i, v in xi.items() if v}, z))
    def fourier(z):
        return symbol({i: s.I*v for i, v in freq.items()}, z)
    mode = add(scale(12, seed), scale(-1, fourier(seed)))
    ck('native linear John equation', not add(scale(12, mode), fourier(mode)))
    parts = [{k: part(v) for k, v in mode.items() if part(v)} for part in (s.re, s.im)]
    images = [symbol({0: s.Integer(1)}, z) for z in parts]
    for i, z in enumerate(parts):
        ck(f'independent compact time-symbol formula {i}', images[i] == compact(e, z))
    keys = sorted(set().union(*images))
    matrix = s.Matrix([[im.get(k, 0) for im in images] for k in keys])
    ck('two time-symbol images independent', matrix.rank() == 2)
    minor = s.Matrix([[im.get(k, 0) for im in images] for k in [(128, 65), (128, 64)]])
    ck('exact native minor', minor.det() == 96)
    ck('coefficient Gram only, not energy', matrix.T*matrix == s.diag(1152, 23712))
    c, d = s.symbols('c d', real=True)
    rotated = matrix*s.Matrix([[c, d], [-d, c]])
    ck('quadrature rotation minor', s.expand(rotated.extract([keys.index((128,65)), keys.index((128,64))],[0,1]).det()) == 96*(c*c+d*d))
    a, b = s.symbols('a b')
    ck('cutoff residual zero forces both amplitude derivatives zero', s.solve(list(minor*s.Matrix([a,b])),[a,b]) == {a:0,b:0})
    spatial_square = sum(D[j]*v*v for j,v in freq.items() if j != 0)
    ck('held frequency strict all19 spatial-support margin', spatial_square - 12**2//4 == 1)
    # Constant coefficients: product rule, not a new sourced GU law.
    t, r = s.symbols('t r', real=True, positive=True)
    A = s.Function('A')(t)
    z = s.exp(s.I*t)
    ck('time-cutoff product rule', s.simplify(s.diff(A*z,t)-A*s.diff(z,t)-s.diff(A,t)*z) == 0)
    omegas = [-2,-1,0,1,2]
    V = s.Matrix([[(s.I*w)**j for w in omegas] for j in range(5)])
    ck('finite first-quadratic temporal jets independent', V.det() == -288)
    # Existing CF5 control: future window shifted to [0,1], x=1, h'=r*h+f.
    q = t**3*(1-t)**3
    forcing = s.diff(q,t)-r*q
    ck('nonzero endpoint-preserving future forcing', s.expand(forcing) != 0)
    ck('forced hidden response', s.simplify(s.diff(q,t)-r*q-forcing) == 0)
    for endpoint in (0,1):
        for order in range(3):
            ck(f'future bump C2 endpoint {endpoint} jet {order}', s.diff(q,t,order).subs(t,endpoint) == 0)
    ck('weighted moment is a boundary derivative', s.simplify(s.exp(-r*t)*forcing-s.diff(s.exp(-r*t)*q,t)) == 0)
    for j in range(4):
        gj=q*t**j; fj=s.diff(gj,t)-r*gj
        ck(f'nonzero admissible control {j}', fj != 0 and gj.subs(t,0)==0 and gj.subs(t,1)==0)
        ck(f'exact weighted primitive {j}', s.simplify(s.diff(s.exp(-r*t)*gj,t)-s.exp(-r*t)*fj)==0)
    # Explicit non-kernel control and past readout: no probabilities invoked.
    moment=(1-s.exp(-r))/r
    ck('constant future force moment', s.simplify(s.integrate(s.exp(-r*t),(t,0,1))-moment)==0)
    h0=-moment
    ck('terminal selection control', s.simplify(s.exp(r)*(h0+moment))==0)
    tp=s.symbols('tp',real=True); h=s.symbols('h',real=True)
    U=s.diag(1,s.exp(r*tp)); M=s.Matrix([[1,0]]); C=s.Matrix([[0,1],[0,0]]); J=s.Matrix([1,h])
    current=(M*U.inv()*C*U*J)[0]
    ck('current detects hidden initial change', current == h*s.exp(r*tp))
    ck('literal M alone misses hidden initial change', (M*J)[0]==1)
    ck('no positive norm required for coefficient identity', s.diff(current,h)==s.exp(r*tp))
    deps=['tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/native_graph_preservation_probe.py','explorations/conditional-build/native-boundary-causality-2026-12-01.md','explorations/conditional-build/counterfactual-five-2026-12-03.md']
    return {'status':'PASS','count':len(checks),'checks':checks,'native':{'frequency':{str(k):v for k,v in freq.items()},'time_symbol_rank':int(matrix.rank()),'minor':str(minor),'minor_determinant':str(minor.det()),'coefficient_gram':str(matrix.T*matrix),'spatial_support_margin':spatial_square-36,'finite_frequency_vandermonde_determinant':str(V.det())},'control':{'future_response':str(q),'required_forcing':str(s.expand(forcing)),'allowed_future_condition':'integral_tm^T exp(-r*s) delta_f(s) ds = 0','codimension':1},'ceiling':'Native finite homogeneous John quadratures and CF5 finite comparator separately; no coupled physical intervention/selection domain, quantum norm or causal-signalling verdict.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}

if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    result=run()
    if args.check:
        assert json.loads(CERT.read_text())==result,'certificate differs'
    else:
        CERT.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',result['count'],'exact checks; native cutoff rank2; control future kernel codimension1')
