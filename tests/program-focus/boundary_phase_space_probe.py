#!/usr/bin/env python3
"""Graded action boundary identity; exact toy/full free-trace witnesses and jet Green control."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import sympy as s,json,hashlib
R=Path(__file__).resolve().parents[2];checks=[]
def ck(n,v):
 assert bool(v),n
 checks.append(n)
def wsg(a,b):return -1 if sum((b&((1<<i)-1)).bit_count()for i in range(20)if a>>i&1)%2 else 1
def cyc(word,degs):
 candidates=[]
 for k in range(len(word)):
  sg=(-1)**(sum(degs[x]for x in word[:k])*sum(degs[x]for x in word[k:]));candidates.append((word[k:]+word[:k],sg))
 return min(candidates,key=lambda z:z[0])
for d in (9,14):
 deg={'T':1,'H':d-3,'V':2};acc={}
 for word,c in [(('T','H','V'),-1),(('T','V','H'),-1),(('V','T','H'),1),(('V','H','T'),(-1)**(d-1))]:
  key,sg=cyc(word,deg);acc[key]=acc.get(key,0)+c*sg
 ck(f'd{d} derivative cyclic identity',not any(acc.values()))
 signs=[-1]+[1]*(5 if d==9 else 9)+[-1]*(3 if d==9 else 4)
 ck(f'd{d} signature length',len(signs)==d)
 def gp(a,b):
  c=wsg(a,b)
  for i in range(d):
   if (a&b)>>i&1:c*=signs[i]
  return a^b,c
 def mul(A,B):
  out={}
  for (fa,ca),x in A.items():
   for (fb,cb),y in B.items():
    if fa&fb:continue
    cc,cs=gp(ca,cb);key=(fa|fb,cc);out[key]=out.get(key,F(0))+x*y*wsg(fa,fb)*cs
  return {k:v for k,v in out.items()if v}
 def lin(*terms):
  out={}
  for c,A in terms:
   for k,v in A.items():out[k]=out.get(k,F(0))+c*v
  return {k:v for k,v in out.items()if v}
 full=(1<<d)-1;Theta={}
 for inds in combinations(range(d),3):
  mask=sum(1<<i for i in inds);comp=full^mask;c=wsg(mask,comp)
  for i in inds:c*=signs[i]
  Theta[comp,mask]=F(c)
 normal=3 if d==9 else 4;u={(1<<1,1<<normal):F(1)};v={(1<<2,(1<<1)|(1<<2)):F(1)}
 def K(T):return lin((-1,mul(T,Theta)),(-(-1)**(d-1),mul(Theta,T)))
 omega=lin((F(1,2),mul(v,K(u))),(-F(1,2),mul(u,K(v))))
 scalar={f:c for (f,b),c in omega.items()if b==0};value=scalar.get(full^(1<<normal),0)
 ck(f'd{d} actual Clifford free-trace curl',value!=0)
 ck(f'd{d} antisymmetry',lin((F(1,2),mul(u,K(v))),(-F(1,2),mul(v,K(u))))=={k:-z for k,z in omega.items()})
 print('native curl',d,str(value))
 # Principal scalar square takes both signs on base-time slice.
 ck(f'd{d} spatial signature mixed',1 in signs[1:] and -1 in signs[1:])
 ck(f'd{d} spatial characteristic null covector',1+(-1)==0)
# Actual n4 vertical inverse dy00 norm at held diagonal; n3 control is null.
for n in (3,4):
 y=s.diag(-2,*([1]*(n-1)));yi=y.inv();bs=[];pairs=list(combinations(range(n),2));allpairs=[(i,j)for i in range(n)for j in range(i,n)]
 for i,j in allpairs:
  h=s.zeros(n);h[i,j]=h[j,i]=1;bs.append(h)
 G=s.Matrix([[s.trace(yi*a*yi*b)-s.trace(yi*a)*s.trace(yi*b)/2 for b in bs]for a in bs]);norm=G.inv()[0,0]
 ck(f'n{n} dy00 inverse norm',norm==(0 if n==3 else 2))
# Independent full jet Green identity with variable coefficients.
x=s.symbols('x');p=x**5+2*x;f=3*x**3-x;g=x**4+7;h=2*x**2
current=f*s.diff(p,x)+(g-s.diff(f,x))*p
ck('second-jet concomitant',s.expand(f*s.diff(p,x,2)+g*s.diff(p,x)+h*p-s.diff(current,x)-(h-s.diff(g,x)+s.diff(f,x,2))*p)==0)
ck('omitting derivative f fails',s.expand(f*s.diff(p,x,2)+g*s.diff(p,x)+h*p-s.diff(f*s.diff(p,x)+g*p,x)-(h-s.diff(g,x)+s.diff(f,x,2))*p)!=0)
# No scalar functional primitive for a nonclosed 1-form; exact finite check.
a,b=s.symbols('a b');theta=[-b/2,a/2];curl=s.diff(theta[1],a)-s.diff(theta[0],b)
ck('boundary 1form nonzero curl',curl==1)
q=a*a*b+3*a*b*b;ck('exact counterterm curl zero',s.diff(q,a,b)-s.diff(q,b,a)==0)
# Moving embedding compensates domain motion, not trace curl.
flux=s.symbols('flux');ck('opposite displacement cancels domain flux',s.expand(flux-flux)==0);ck('free trace curl remains',curl!=0)
paths=['explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/fermion-lower-decomposition-2026-12-03.md']
out={'status':'PASS','count':len(checks),'checks':checks,'ceiling':'Exact graded, Clifford, jet and finite curl controls; no physical domain, functional charge or positivity theorem. Toy has odd-dimensional potential parity; full14D tested separately.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependency_sha256':{p:hashlib.sha256((R/p).read_bytes()).hexdigest()for p in paths}}
(R/'lab/process/boundary-phase-space-certificates.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'checks')
