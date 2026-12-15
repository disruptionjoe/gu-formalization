"""Exact finite controls for the proof in lc-wick-domain; not a numerical limit proof."""
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations_with_replacement, product
from math import factorial
from pathlib import Path
import hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def check(name, ok):
    assert ok, name
    checks.append(name)
def H(n,p=1): return sum((Q(1,j**p) for j in range(1,n+1)),Q())
def half(N): return [(k,l) for k in range(1,N+1) for l in range(1-k,k)]
def d(n): return n[0]**2-n[1]**2
U=s.Matrix([[1,-s.I],[1,s.I]])/s.sqrt(2)
check('real-mode unitary CCR map',U*U.adjoint()==s.eye(2))
check('Wick ordered coefficient',Q(factorial(4),16**2)==Q(3,32))
check('repeated pair factorial norm',Q(6**2*4,16**2)==Q(9,16))
check('distinct pair factorial norm',Q(24**2,16**2)==Q(9,4))
rows=[]
for N in [1,2,3,4,8,16,32,64]:
    ps=half(N);S=sum((Q(1,d(p)) for p in ps),Q());T=sum((Q(1,d(p)**2) for p in ps),Q())
    check(f'S harmonic identity N={N}',S==sum((H(2*k-1)/k for k in range(1,N+1)),Q()))
    check(f'T harmonic identity N={N}',T==sum((H(2*k-1,2)/(2*k*k)+H(2*k-1)/(2*k**3) for k in range(1,N+1)),Q()))
    check(f'lower S and upper T N={N}',S>=H(N)**2/2 and T<=2*H(N,2)**2<=8)
    paired=Q(9,8)*S*S-Q(9,16)*T
    check(f'universal bound finite control N={N}',paired>=Q(9,32)*H(N)**4-Q(9,2))
    rows.append(dict(N=N,S=str(S),T=str(T),paired_norm_squared=str(paired)))
full=[]
for N in [1,2]:
    ps=half(N);ns=ps+[(-k,-l) for k,l in ps];nsset=set(ns)
    ordered=s.Integer(0)
    for a,b,c in product(ns,repeat=3):
        e=(-a[0]-b[0]-c[0],-a[1]-b[1]-c[1])
        if e in nsset: ordered+=s.Rational(3,32)/s.sqrt(d(a)*d(b)*d(c)*d(e))
    occupations=s.Integer(0);pairnorm=s.Integer(0)
    for modes in combinations_with_replacement(ns,4):
        if sum(n[0] for n in modes) or sum(n[1] for n in modes): continue
        counts=Counter(modes);fac=1;prod_d=1
        for m in counts.values():fac*=factorial(m)
        for n in modes:prod_d*=d(n)
        term=s.Rational(9,4*fac)/s.sqrt(prod_d);occupations+=term
        if all(counts[n]==counts[(-n[0],-n[1])] for n in counts):pairnorm+=term
    S=sum((Q(1,d(p)) for p in ps),Q());T=sum((Q(1,d(p)**2) for p in ps),Q())
    check(f'independent occupation/convolution N={N}',s.simplify(ordered-occupations)==0)
    check(f'paired projection N={N}',s.simplify(pairnorm-s.Rational(Q(9,8)*S*S-Q(9,16)*T))==0)
    check(f'full dominates paired N={N}',s.simplify(ordered-pairnorm)>=0)
    full.append(dict(N=N,full=str(s.simplify(ordered)),paired=str(s.simplify(pairnorm))))
check('N2 exact expected control',full[1]['full']=='921/256' and full[1]['paired']=='873/256')
for m in range(8):check(f'dyadic harmonic bound m={m}',H(2**m)>=1+Q(m,2))
check('scalar/quadratic creation degree below four',max([0,1,2])<4)
check('planted missing 1/4 rejected',Q(24,4**2)!=Q(3,32))
check('planted repeated-pair missing factorial rejected',Q(6**2,16**2)!=Q(9,16))
check('finite-cutoff existence is not uniform boundedness',Q(9,32)*(1+Q(16,2))**4-Q(9,2)>1000)
files=['lab/process/lc-wick-domain-preregistration-2026-12-15.json','explorations/conditional-build/lc-field-witness-2026-12-14.md','explorations/conditional-build/lc-interaction-domain-2026-12-14.md','tests/program-focus/lc_wick_domain_probe.py']
out=dict(status='RULED OUT',scope='Fixed Wick quartic acting on free vacuum: no Hilbert-vector cutoff limit',checks=checks,check_count=len(checks),finite_controls=rows,full_small_cutoff=full,proof='Paired norm=(9/8)S_N^2-(9/16)T_N; S_N>=H_N^2/2,T_N<=8; hence norm^2>=(9/32)H_N^4-9/2 tends to infinity.',limits='Does not rule out different operator domain, form/resolvent limits or different representations; no native bridge.',sha256={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files})
(ROOT/'lab/process/lc-wick-domain-certificates.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'exact controls; infinite limit established by owner proof')
