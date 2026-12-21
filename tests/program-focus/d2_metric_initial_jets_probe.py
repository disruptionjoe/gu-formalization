#!/usr/bin/env python3
"""Exact finite controls for B462; native theorem rests on the cited analytic proof."""
from pathlib import Path
import hashlib
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[2]
checks = []
def check(name, predicate):
    assert bool(predicate), name
    checks.append(name)

I = s.I
z = s.Symbol('z')
rows = []
for m in range(9):
    n = m + 1
    V = s.Matrix([[(I*j)**ell for j in range(1, n+1)] for ell in range(n)])
    expected = s.prod(I*(j-k) for k in range(1,n+1) for j in range(k+1,n+1))
    check(f'm{m}: Vandermonde determinant', s.simplify(V.det()-expected)==0 and expected!=0)
    inv = V.inv()
    check(f'm{m}: all real basis jets reconstructed', V*inv==s.eye(n) and s.re(V*inv)==s.eye(n))
    p = s.Poly(s.expand(I**(-n)*z*(z-1)**n), z)
    coeff = {j:p.nth(j) for j in range(n+2)}
    check(f'm{m}: finite nonzero-frequency support', coeff[0]==0 and coeff[n+1]!=0)
    jets = [s.simplify(s.re(sum(coeff[j]*(I*j)**ell for j in range(1,n+2)))) for ell in range(n+1)]
    check(f'm{m}: exact first nonzero jet', jets[:-1]==[0]*n and jets[-1]==s.factorial(n))
    completed = [s.simplify(sum((coeff[j]*(I*j)**ell+s.conjugate(coeff[j])*(-I*j)**ell)/2 for j in range(1,n+2))) for ell in range(n+1)]
    check(f'm{m}: half-conjugate completion and doubled-error detection', completed==jets and 2*completed[-1]!=jets[-1])
    rows.append({'m':m,'jet_dimension_per_row':n,'next_jet_at_omega_1':str(jets[-1]),'max_harmonic':n+1})

h, vol = s.symbols('h vol', positive=True)
Q = s.Matrix([[2,1],[1,3]])
raw = vol*Q/h
lift = h*(vol*Q).inv()
check('raw h and volume normalization', raw*lift==s.eye(2))
check('omitting h changes response', raw*(vol*Q).inv()!=s.eye(2))
check('omitting volume changes response', raw*(h*Q.inv())!=s.eye(2))
# A finite nonlinear control, not a native residual: F(a,sigma)=a+sigma^2*u.
sigma = s.Symbol('sigma', real=True)
u = s.Matrix([1,2,3])
a = -sigma**2*u
check('nonlinear exact matching control', a+sigma**2*u==s.zeros(3,1) and a.diff(sigma).subs(sigma,0)==s.zeros(3,1))
# Correction has no first-order tangent, even when higher output mixes with it.
v = s.Matrix([1,0,0])
next_jet = sigma*v+s.Matrix([[1,2,0],[0,1,1],[1,0,1]])*a
check('next jet first-order tangent survives correction', next_jet.diff(sigma).subs(sigma,0)==v)
check('zero mean does not imply zero initial value', s.integrate(s.cos(z),(z,0,2*s.pi))==0 and s.cos(0)==1)
assert len(checks)<=60
paths = [
 'lab/process/d2-metric-initial-jets-preregistration-2026-12-21.json',
 'explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md',
 'explorations/conditional-build/d2-quantitative-harmonics-2026-12-21.md',
 'explorations/conditional-build/d2-temporal-response-2026-12-21.md',
 'explorations/conditional-build/d2-compatible-traces-2026-12-21.md',
 'tests/program-focus/d2_metric_initial_jets_probe.py',
]
cert = {
 'id':'d2-metric-initial-jets-2026-12-21', 'result':'PASS',
 'grouped_controls':len(checks), 'checks':checks, 'finite_orders':rows,
 'dependency_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Exact finite algebra controls m=0..8; the written Vandermonde and analytic implicit-function proof covers every finite m. No native PDE assembly, infinite-order limit, or full coupled preservation is certified by sampling.',
 'native_inference':'Reuse one fixed B457/B458 analytic connection solution map and raw ten-row response; finite IFT supplies actual corrected families. Native applicability requires independent proof review.',
}
out = ROOT/'lab/process/d2-metric-initial-jets-certificates.json'
out.write_text(json.dumps(cert,indent=2)+'\n')
print(json.dumps({'result':'PASS','grouped_controls':len(checks),'certificate':str(out.relative_to(ROOT))}))
