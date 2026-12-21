#!/usr/bin/env python3
"""Exact native inverse-flow source coefficients; actual ODE transfer is proved in the owner."""
from pathlib import Path
import sys,json
sys.dont_write_bytecode=True
w=Path(__file__).resolve().parents[2];sys.path.insert(0,str(w/'tests/program-focus'))
from shiab_graded_derivation_probe import cmul,theta,prod,add,scale
eta=(-1,1,-1,1,1,1,-1,-1,-1,1,1,1,1,1);th=theta(14,eta);full=(1<<14)-1
old=json.loads((w/'lab/process/d2-clock-compatibility-certificates.json').read_text());cols=[{(a,M):v for a,M,v in old['native_columns'][i]}for i in old['independent_column_indices']]
def P(j,w):
 out={}
 for(b,M),v in w.items():
  if b==j:continue
  for a in range(14):
   if a in (b,j):continue
   c,g=cmul(1<<a,1<<j,eta);d,g=cmul(g,1<<b,eta);u,N=cmul(g,M,eta);uu,NN=cmul(M,g,eta)
   z=-eta[j]*eta[b]*c*d*(u+uu)*v
   if z:out[a,N]=out.get((a,N),0)+z
 return {k:v for k,v in out.items()if v}
def N3(w):
 W={(1<<a,M):v for(a,M),v in w.items()}
 raw=scale(add(prod(prod(th,W,eta),W,eta),prod(prod(W,W,eta),th,eta),scale(prod(prod(W,th,eta),W,eta),-1)),-2)
 return {( (full^f).bit_length()-1,M):v*eta[(full^f).bit_length()-1]*(-1)**((full^f).bit_length()-1)for(f,M),v in raw.items()}


import sympy as sp
import argparse,hashlib
checks=[]
def ck(n,v):
 assert bool(v),n
 checks.append(n)
def serial(v):return [[a,m,str(x)]for(a,m),x in sorted(v.items())]
def B3(u,v):return add(N3(add(u,v)),scale(N3(u),-1),scale(N3(v),-1))
rows=[];tau=sp.symbols('tau',real=True);alpha,beta=sp.symbols('alpha beta',real=True)
for i,c,d in [(3,4,-8),(4,48,sp.Rational(-22,3)),(5,4,-8)]:
 r=cols[i];pr=P(1,r);gr=scale(pr,sp.Rational(1,c))
 ck('native P squared seed '+str(i),P(1,pr)==scale(r,c))
 ck('native inverse solves '+str(i),P(1,gr)==r)
 ck('image certificate '+str(i),P(1,scale(r,sp.Rational(1,c)))==gr)
 ck('inverse squared '+str(i),P(1,P(1,gr))==scale(gr,c))
 ck('initial native null '+str(i),not N3(r))
 b=B3(r,gr);ng=N3(gr);coord=(3,10)
 ck('exact rescaled derivative '+str(i),-b[coord]==d)
 ck('no square term in selected coordinate '+str(i),ng.get(coord,0)==0)
 a=sp.cosh(tau/sp.sqrt(c));bb=-sp.sqrt(c)*sp.sinh(tau/sp.sqrt(c));f=sp.simplify(a*bb*b[coord]);closed=d*sp.sqrt(c)/2*sp.sinh(2*tau/sp.sqrt(c))
 ck('exact inverse-flow component '+str(i),sp.simplify(sp.expand_trig(f-closed))==0)
 ck('first derivative nonzero '+str(i),sp.diff(f,tau).subs(tau,0)==d and d!=0)
 ck('zero initial source '+str(i),f.subs(tau,0)==0)
 # ODE for coefficients of r and Gr in exp(-tau G)r.
 ck('actual limiting ODE first coefficient '+str(i),sp.simplify(sp.diff(a,tau)+bb/c)==0)
 ck('actual limiting ODE second coefficient '+str(i),sp.simplify(sp.diff(bb,tau)+a)==0)
 trial=add(scale(r,2),scale(gr,3))
 ck('ordered quadratic polarization '+str(i),N3(trial)==add(scale(b,6),scale(ng,9)))
 ck('principal is not the inverse '+str(i),pr!=gr)
 ck('sign convention detector '+str(i),b[coord]!=d)
 rows.append(dict(seed=i,c=c,r=serial(r),P_r=serial(pr),G_r=serial(gr),three_B=serial(b),three_N_G=serial(ng),source_coordinate=list(coord),rescaled_derivative=str(d),source_formula=str(closed)))
# Scalar variable-coefficient reconstruction control keeps frame/lower derivatives.
h,z=sp.symbols('h z',positive=True);D=1+z;C=1/h+2+z;r=sp.exp(-z/h);q=-D*r/C
ck('full kernel reconstruction identity',sp.simplify(C*q+D*r)==0)
ck('derivative of kernel coefficients retained',sp.simplify(sp.diff(q,z)+D*sp.diff(r,z)/C)!=0)
ck('scaled kernel derivative vanishes at limit',sp.limit((h*sp.diff(q,z)).subs(z,0),h,0)==0)
ck('kernel value vanishes at limit',sp.limit(q.subs(z,0),h,0)==0)
ck('scaled image derivative retained',sp.limit((h*sp.diff(r,z)).subs(z,0),h,0)==-1)
files=['lab/process/d2-clock-compatibility-certificates.json','lab/process/d2-self-null-screen-certificates.json','tests/program-focus/shiab_graded_derivation_probe.py','lab/process/d2-self-null-transport-preregistration-2026-12-21.json']
out=dict(id='d2-self-null-transport-2026-12-21',checks=checks,checks_passed=len(checks),rows=rows,normalization='three_N and three_B use original native interaction with factor3; s=sqrt(2)(rho-1), s=h tau',scope='Exact native group-inverse flow; actual finite-h transfer uses full ODE estimate in owner, not replacement of full operator by principal symbol',owner_hashes={p:hashlib.sha256((w/p).read_bytes()).hexdigest()for p in files},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();assert args.write or args.verify
path=w/'lab/process/d2-self-null-transport-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps({'checks_passed':len(checks),'inverse_blocks':[row['c']for row in rows],'source_derivatives':[row['rescaled_derivative']for row in rows]}))
