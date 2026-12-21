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


import sympy as s
import hashlib,argparse
checks=[]
def ck(n,b):
 assert bool(b),n
 checks.append(n)
def B3(u,v):return add(N3(add(u,v)),scale(N3(u),-1),scale(N3(v),-1))
a,b,c=s.symbols('a b c',real=True);AA=(a,b,c);rs=[cols[i]for i in(3,4,5)];cs=(4,48,4);gs=[scale(P(1,r),s.Rational(1,z))for r,z in zip(rs,cs)]
for i,(r,g,z)in enumerate(zip(rs,gs,cs)):
 ck('actual inverse identity '+str(i),P(1,g)==r)
 ck('inverse image certificate '+str(i),P(1,scale(r,s.Rational(1,z)))==g)
 ck('native seed null '+str(i),not N3(r))
v=add(*[scale(r,x)for r,x in zip(rs,AA)]);g=add(*[scale(r,x)for r,x in zip(gs,AA)])
ck('full symbolic null span',not N3(v))
D={k:s.expand(-x)for k,x in B3(v,g).items()};Q=D[(3,10)]
expected=-8*a*a-s.Rational(22,3)*b*b-8*c*c
ck('whole quadratic form',s.expand(Q-expected)==0)
H=s.hessian(Q,AA)/2
ck('exact Gram diagonal',H==s.diag(-8,-s.Rational(22,3),-8))
for i in range(3):
 for j in range(i+1,3):ck('mixed coefficient '+str((i,j)),s.diff(Q,AA[i],AA[j])==0)
for i,d in enumerate((8,s.Rational(22,3),8)):ck('positive diagonal gap '+str(i),d>=s.Rational(22,3))
norm=a*a+b*b+c*c
ck('exact gap sum of squares',s.expand(-Q-s.Rational(22,3)*norm-s.Rational(2,3)*(a*a+c*c))==0)
ck('actual half margin algebra',s.expand(Q+s.Rational(11,3)*norm)==-s.Rational(13,3)*a*a-s.Rational(11,3)*b*b-s.Rational(13,3)*c*c)
ck('wrong principal replacement detected',s.expand(-B3(v,P(1,v))[(3,10)]-Q)!=0)
ck('complex null control',s.simplify(Q.subs({a:1,b:0,c:s.I}))==0)
ck('sign error detector',s.expand(B3(v,g)[(3,10)]-Q)!=0)
ck('source homogeneity',s.expand(Q.subs({a:2*a,b:2*b,c:2*c},simultaneous=True)-4*Q)==0)
# Differentiate a moving reconstructed kernel instead of freezing its coefficients.
h,z=s.symbols('h z',positive=True);rr=s.exp(-z/h);qq=-(1+z)*rr/(1/h+2+z)
ck('kernel derivative coefficient retained',s.simplify(s.diff(qq,z)+(1+z)*s.diff(rr,z)/(1/h+2+z))!=0)
ck('scaled kernel derivative order',s.limit((h*s.diff(qq,z)).subs(z,0),h,0)==0)
ck('normal image derivative limit',s.limit((h*s.diff(rr,z)).subs(z,0),h,0)==-1)
ck('normal geometry derivative scaling',s.diff(1+h*z,z)==h)
files=['lab/process/d2-clock-compatibility-certificates.json','lab/process/d2-self-null-transport-certificates.json','tests/program-focus/shiab_graded_derivation_probe.py','lab/process/d2-null-span-preregistration-2026-12-21.json']
out=dict(id='d2-null-span-2026-12-21',checks=checks,checks_passed=len(checks),seed_indices=[3,4,5],source_coordinate=[3,10],source_derivative=str(Q),gram=[[str(x)for x in row]for row in H.tolist()],margin='22/3',actual_half_margin='11/3',full_polarized_derivative=[[k[0],k[1],str(x)]for k,x in sorted(D.items())],scope='Exact full real three-dimensional family; uniform actual ODE transfer is the written proof, not numerical sampling.',owner_hashes={p:hashlib.sha256((w/p).read_bytes()).hexdigest()for p in files},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();assert args.write or args.verify
path=w/'lab/process/d2-null-span-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps(dict(checks=len(checks),Q=str(Q),margin='22/3')))
