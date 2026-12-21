#!/usr/bin/env python3
"""Exact moment/tail controls; infinite-dimensional domain and limit proof in owner."""
from pathlib import Path
from fractions import Fraction as F
import argparse, hashlib, json
import sympy as s

ROOT = Path(__file__).resolve().parents[2]
checks = []
def ck(name, condition):
    assert bool(condition), name
    checks.append(name)

C = 4026
D = 1 + C*C
delta = F(1,4*D)
ck('fourth moment constant', D == 16208677)
ck('escape floor', delta == F(1,64834708))
ck('positive nontrivial floor', 0 < delta < 1)
ck('threshold from inherited source bound', F(1,10**6)/2 == F(1,2000000))

# Finite Hermitian block exercises the actual domain-authorized moment identity.
g = s.Matrix([2,3])
A = s.Matrix([[4,s.I],[-s.I,-2]])
H = s.zeros(3)
H[0,1:] = g.adjoint()
H[1:,0] = g
H[1:,1:] = A
omega = s.Matrix([1,0,0])
norm2 = lambda v: s.simplify((v.adjoint()*v)[0])
source = H*omega
second = norm2(source)
fourth = norm2(H*source)
ck('Hermitian full block', H == H.adjoint())
ck('source norm is second spectral moment', second == norm2(g))
ck('second application retains vacuum return', H*source == s.Matrix([second,*list(A*g)]))
ck('orthogonal fourth moment decomposition', fourth == second**2+norm2(A*g))
ck('omitting vacuum return rejected', fourth != norm2(A*g))
ck('block fourth moment bound', norm2(A*g) <= C*C*second**2 and fourth <= D*second**2)

# Paley-Zygmund on squared energy, tested by independent exact finite sums.
distributions = [
    ([0,1], [F(1,2),F(1,2)]),
    ([-3,0,3], [F(1,6),F(2,3),F(1,6)]),
    ([-7,-1,0,2], [F(1,10),F(1,5),F(1,2),F(1,5)]),
    ([-4,4], [F(1,2),F(1,2)]),
]
records=[]
for i,(energies,weights) in enumerate(distributions):
    m2=sum(w*e**2 for e,w in zip(energies,weights))
    m4=sum(w*e**4 for e,w in zip(energies,weights))
    tail=sum(w for e,w in zip(energies,weights) if e**2 >= m2/2)
    lower=m2*m2/(4*m4)
    ck('exact tail inequality '+str(i),sum(weights)==1 and tail>=lower>0)
    records.append(dict(m2=str(m2),m4=str(m4),tail=str(tail),lower=str(lower)))

# Fixed positive escaping mass versus a rare tail with divergent second moment.
for n in (2,4,16,64):
    p=F(1,3);m2=p*n*n;m4=p*n**4
    ck('fixed tail and bounded ratio '+str(n),m4/(m2*m2)==3 and p>=m2*m2/(4*m4))
    p=F(1,n);m2=p*n*n;m4=p*n**4
    ck('rare tail lacks uniform ratio '+str(n),m2==n and m4/(m2*m2)==n and p<1)

# Fixed Hilbert-space vector weights 3/4^n, normalized over n>=1.
# A_n=-4^n |e_n><e_n| tends in strong resolvent to zero by density.
for n in (1,2,3,4):
    w=F(3,4**n);lam=-(4**n)
    m2=w*lam*lam;m4=w*lam**4
    resolvent_difference_norm2=w*F(lam*lam,lam*lam+1)
    ck('moving projection control '+str(n),m2==3*4**n and m4/(m2*m2)==F(4**n,3) and resolvent_difference_norm2<=w)
ck('fixed vector normalized geometric series', F(3,4)/(1-F(1,4))==1)

# Probability-window contradiction: a genuine limit cannot lose fixed mass.
ck('compact-window gap', 1-delta < 1-delta/2 < 1)
ck('half threshold loss is not full escape', delta < F(1,3) < 1)
ck('subprobability escape control retains local mass', F(2,3)+F(1,3)==1)

deps=['explorations/conditional-build/lc-full-cutoff-2026-12-19.md',
      'explorations/conditional-build/lc-response-floor-2026-12-20.md',
      'explorations/conditional-build/lc-cutoff-form-2026-12-21.md',
      'lab/process/lc-spectral-escape-preregistration-2026-12-21.json']
out=dict(id='lc-spectral-escape-2026-12-21',checks=checks,checks_passed=len(checks),
         C=C,D=D,escape_floor=str(delta),threshold_squared_lower='M^2/2000000',
         finite_distributions=records,block_second_moment=str(second),block_fourth_moment=str(fourth),
         scope='Exact algebraic controls; actual full-cutoff domain, moment transfer and infinite-dimensional no-limit proof are reviewed mathematics in owner.',
         owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
         probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args()
p=ROOT/'lab/process/lc-spectral-escape-certificates.json'
if args.write:p.write_text(json.dumps(out,indent=2)+'\n')
if args.verify:assert json.loads(p.read_text())==out
print(json.dumps(dict(checks=len(checks),D=D,escape_floor=str(delta))))
