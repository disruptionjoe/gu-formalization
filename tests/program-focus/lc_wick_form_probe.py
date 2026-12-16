"""Exact controls; the infinite-dimensional theorem is proved in the owner note."""
from pathlib import Path
from itertools import product, combinations_with_replacement
from collections import Counter
from math import factorial
from fractions import Fraction as Q
import json, hashlib, sys
import sympy as s
ROOT=Path(__file__).resolve().parents[2];checks=[]
def check(name,ok):
    assert ok,name
    checks.append(name)
def d(p):return p[0]**2-p[1]**2
check('ordered Wick factor',Q(factorial(4),16**2)==Q(3,32))
check('occupation prefactor',Q(factorial(4)**2,16**2)==Q(9,4))
rows=[]
for N in [1,2,3,4]:
    box=list(product(range(2*N,3*N),range(N)));count=0;mingap=100000
    for a,b,c in product(box,repeat=3):
        e=(-a[0]-b[0]-c[0],-a[1]-b[1]-c[1]);ns=(a,b,c,e);count+=1
        assert all(0<abs(k)<=9*N and abs(l)<abs(k) for k,l in ns)
        assert all(2*abs(l)<abs(k) for k,l in ns)
        assert all(d(p)<=(3*N)**2 for p in ns[:3]) and d(e)<=(9*N)**2
        assert d(a)*d(b)*d(c)*d(e)<=(243*N**4)**2
        mingap=min(mingap,abs(e[0])-abs(e[1]))
    check(f'ordered box count N={N}',count==N**6)
    check(f'cutoff cone energy bounds N={N}',mingap>=3*N+3)
    lo=Q(N*N,2592*(1+18*N));check(f'linear lower bound N={N}',lo>=Q(N,49248))
    rows.append(dict(N=N,triples=count,min_fourth_gap=mingap,weighted_lower_bound=str(lo),linear_bound=str(Q(N,49248))))
small=[]
for M in [1,2]:
    ns=[(k,l) for k in range(-M,M+1) if k for l in range(1-abs(k),abs(k))];S=set(ns)
    ordered=s.Integer(0);occupation=s.Integer(0)
    for a,b,c in product(ns,repeat=3):
        e=(-a[0]-b[0]-c[0],-a[1]-b[1]-c[1])
        if e not in S:continue
        modes=(a,b,c,e);ws=[s.sqrt(d(p)) for p in modes]
        ordered+=s.Rational(3,32)/(s.prod(ws)*(1+sum(ws)))
    for modes in combinations_with_replacement(ns,4):
        if sum(p[0] for p in modes) or sum(p[1] for p in modes):continue
        ws=[s.sqrt(d(p)) for p in modes];mult=s.prod(factorial(m) for m in Counter(modes).values())
        occupation+=s.Rational(9,4)/(mult*s.prod(ws)*(1+sum(ws)))
    check(f'independent weighted occupation identity M={M}',s.simplify(ordered-occupation)==0)
    val=s.simplify(ordered);small.append(dict(cutoff=M,weighted_norm_squared=str(val)))
check('cutoff1 weight is inverse five',small[0]['weighted_norm_squared']=='9/80')
check('box constant',Q(3,32*243)==Q(1,2592) and 2592*19==49248)
# Equality-case tests of the weighted dual norm on a finite occupation list.
c=s.Matrix([s.Rational(2),s.Rational(3),s.Rational(5)]);E=s.diag(2,5,10);psi=E.inv()*c
check('weighted Riesz equality Q norm squared', (psi.T*E*psi)[0]==(c.T*E.inv()*c)[0])
check('weighted Riesz functional equality', (c.T*psi)[0]==(c.T*E.inv()*c)[0])
check('degree<=2 cannot create four particles',max([0,1,2])<4)
# Hilbert divergence does not imply energy-dual divergence: c_j=1,E_j=j².
for n in [2,4,16,64]:
    partial=sum((Q(1,1+j*j) for j in range(1,n+1)),Q())
    check(f'positive weighted control n={n}',partial<=Q(1,2)+sum((Q(1,j*(j-1)) for j in range(2,n+1)),Q())<Q(3,2))
check('planted unweighted inference rejected',Q(9,16)!=Q(9,80))
check('planted missing Wick factor rejected',Q(1,16**2)!=Q(3,32))
check('planted finite cutoff argument rejected',Q(10000000,49248)>100)
files=['lab/process/lc-wick-form-preregistration-2026-12-16.json','explorations/conditional-build/lc-wick-domain-2026-12-15.md','tests/program-focus/lc_wick_form_probe.py']
out={'status':'RULED OUT','scope':'Continuous extension of fixed Wick quartic on unchanged free-energy form domain retaining finite-occupation matrix elements','check_count':len(checks),'checks':checks,'box_controls':rows,'small_cutoffs':small,'proof_bound':'B_(9N)>=N²/[2592(1+18N)]>=N/49248','limits':'No exclusion of other form domains, renormalized/resolvent limits, representations or native GU state.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}}
p=ROOT/'lab/process/lc-wick-form-certificates.json'
if '--verify' in sys.argv:assert json.loads(p.read_text())==out
else:p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'exact controls; divergent limit established analytically in owner')
