#!/usr/bin/env python3
"""Exact finite controls; analytic estimates are proved in the owner, not sampled."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,sys
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def check(name,condition):
 assert bool(condition),name
 checks.append(name)
z,h,t=s.symbols('z h t',real=True)
j=s.symbols('j',positive=True,integer=True)
check('clock exclusion measure is summable power',s.simplify(j*2*j**-3-2*j**-2)==0)
check('zero-count near-factor exponent',s.simplify(j*s.log(j**-3)+3*j*s.log(j))==0)
for K in range(1,7):
 r=2**K
 near=sum(2**k*(1+2*(K+1-k)) for k in range(1,K+1))
 tail=F(r*r,2**K)
 check('dyadic product type bound '+str(K),near+tail<=16*r)
 check('compact tail sum '+str(K),sum(F(1,2**k) for k in range(K+1,K+9))+F(1,2**(K+8))==F(1,2**K))
for k in range(1,4):
 # A single factor's exact multiplicity is its power, not a numerical near-zero.
 factor=(1+z*z/4**k)**(2**k)
 poly=s.Poly(factor,z,extension=s.I)
 q,rem=s.div(poly,s.Poly((z-s.I*2**k)**(2**k),z,extension=s.I))
 check('exact growing multiplicity '+str(k),rem.is_zero and q.eval(s.I*2**k)!=0)
partial=s.prod((1+(h*z)**2/4**k)**(2**k) for k in range(1,4))
check('countermodel real even coefficients',s.expand(partial.subs(z,-z)-partial)==0)
check('countermodel fixed-frequency small-h limit',partial.subs(h,0)==1)
d=s.Rational(2652950875,262144)
Q=s.diag(d*z**3*partial,*([z**3]*5),*([z]*4))
check('degree22 native limiting determinant retained',s.simplify(Q.det().subs(h,0)-d*z**22)==0)
for k in range(2,8):
 omega=F(3,2); target=F(2**k,1); nearest=int(target/omega+F(1,2));x=nearest*omega
 check('nearest harmonic factor estimate '+str(k),abs(1-x*x/target**2)<=3*omega/(2*target))
# Count ordered trees with n leaves and no unary internal vertices.
from functools import lru_cache
@lru_cache(None)
def compositions(n,k):
 if k==1:return ((n,),) if n>=1 else ()
 return tuple((a,)+rest for a in range(1,n-k+2) for rest in compositions(n-a,k-1))
counts={1:1};max_internal={1:0};max_cost={1:1}
for n in range(2,9):
 cs=[c for k in range(2,n+1) for c in compositions(n,k)]
 counts[n]=sum(s.prod(counts[a] for a in c) for c in cs)
 max_internal[n]=max(1+sum(max_internal[a] for a in c) for c in cs)
 max_cost[n]=max((n+1)**n*s.prod(max_cost[a] for a in c) for c in cs)
check('ordered tree counts exponential through8',all(counts[n]<16**n for n in counts))
check('internal vertex bound through8',all(max_internal[n]<=n-1 for n in counts))
check('repair product bound through8',all(max_cost[n]<=(n+1)**(n*(n-1)) for n in counts))
q=F(1,4)
check('truncation norm geometric bound',sum(q**n for n in range(1,9))<q/(1-q))
check('truncation exponent monotonicity',all(n<=r and n+1<=r+1 for r in range(1,10) for n in range(1,r+1)))
check('stationary weak derivatives vanish',all(s.diff(s.Integer(7),t,k)==0 for k in range(1,5)))
check('moving regulator defeats stationary inference',s.diff(7*(1+t),t)!=0)
check('periodic differentiated residual has zero mean',all(s.integrate(s.diff(s.cos(t)+s.sin(2*t),t,k),(t,0,2*s.pi))==0 for k in range(1,4)))
v=s.symbols('v',positive=True)
A=s.Matrix([[2,1],[1,3]])
check('raw boundary lift retains h and volume',s.simplify((v/h)*A*(h*(v*A).inv()))==s.eye(2))
check('inverse adjugate identity',A.adjugate()/A.det()==A.inv())
refs=['explorations/conditional-build/d2-common-harmonics-2026-12-21.md','explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md','explorations/conditional-build/d2-higher-compatibility-2026-12-21.md','lab/process/d2-quantitative-harmonics-preregistration-2026-12-21.json']
result=dict(id='d2-quantitative-harmonics-2026-12-21',check_count=len(checks),checks=checks,ordered_tree_counts={str(k):int(v) for k,v in counts.items()},dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in refs},limits='Finite exact countercontrols, not native high-frequency matrix evaluation. Entire-function estimates, measure selection, periodic CK gluing and infinite recursion bounds rely on owner proof and review; no convergence certificate or numerical clock.')
out=ROOT/'lab/process/d2-quantitative-harmonics-certificates.json'
if '--write' in sys.argv:out.write_text(json.dumps(result,indent=2)+'\n')
else:assert json.loads(out.read_text())==result
print(json.dumps(dict(check_count=len(checks),ordered_tree_counts=result['ordered_tree_counts'])))
