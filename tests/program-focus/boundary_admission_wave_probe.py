#!/usr/bin/env python3
"""Native fixed-geometry trace rank and first-order John graph; no physical law."""
import sys,json,math,hashlib,argparse
from pathlib import Path
from fractions import Fraction as F
sys.dont_write_bytecode=True
import sympy as s
from functools import lru_cache
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/boundary-admission-wave-certificates.json'
checks=[]
def ck(name,value):
 assert value,name
 checks.append(name)
def rank_q(rows):
 a=[[F(x)for x in row]for row in rows];r=0
 for c in range(len(a[0])):
  pivot=next((i for i in range(r,len(a))if a[i][c]),None)
  if pivot is None:continue
  a[r],a[pivot]=a[pivot],a[r];z=a[r][c];a[r]=[v/z for v in a[r]]
  for i in range(r+1,len(a)):
   z=a[i][c]
   if z:a[i]=[x-z*y for x,y in zip(a[i],a[r])]
  r+=1
  if r==len(a):break
 return r

def boundary():
 from shiab_graded_derivation_probe import cmul,theta,prod,add,scale
 from shiab_bianchi_companion_probe import hodge
 def block(n,eta,tau,S):
  trans=[i for i in range(n)if i!=tau]
  keys=[(b,S^(1<<b)^(eps<<tau))for eps in [0,1]for b in trans];idx={v:i for i,v in enumerate(keys)}
  mat=s.zeros(len(keys));weights=[]
  for j,(b,M)in enumerate(keys):
   sg,bl=cmul(M,M,eta);assert bl==0;weights.append(-eta[b]*sg)
   for a in trans:
    if a==b:continue
    c,t=cmul(1<<a,1<<tau,eta);d,t=cmul(t,1<<b,eta)
    v,z=cmul(t,M,eta);w,zz=cmul(M,t,eta);assert z==zz
    value=-eta[tau]*eta[b]*c*d*(v+w)
    if value:
     assert (z^(1<<a))&~(1<<tau)==S
     mat[idx[a,z],j]+=value
  omega=s.diag(*weights)*mat
  assert omega+omega.T==s.zeros(len(keys))
  assert all(not omega[i,j] or (keys[i][1].bit_count()+keys[j][1].bit_count())%2 for i in range(len(keys))for j in range(len(keys)))
  return mat,keys
 result={}
 for n in [4,6,14]:
  tau=0;trans=list(range(1,n));rows=[];total=0
  for p in range(n):
   S=sum(1<<i for i in trans[:p]);A,_=block(n,[1]*n,tau,S);r=int(A.rank());ck(f'n{n}/p{p} independent rational rank',rank_q(A.tolist())==r)
   ck(f'n{n}/p{p} even rank',r%2==0)
   clique=lambda k:k if k>=2 else 0
   predicted=2*(clique(p)+clique(n-1-p)) if p%2==0 else (4 if 0<p<n-1 else 0)
   ck(f'n{n}/p{p} analytic clique-bipartite rank',r==predicted)
   if n<14:
    for bits in range(1<<(n-1)):
     if bits.bit_count()==p:
      B,_=block(n,[1]*n,tau,bits<<1);ck(f'n{n}/subset{bits} covariance',rank_q(B.tolist())==r)
   else:
    eta=[-1]+[1]*9+[-1]*4
    B,_=block(n,eta,tau,S);ck(f'K95/p{p} same rank',rank_q(B.tolist())==r)
   rows.append({'transverse_grade':p,'block_rank':r,'multiplicity':math.comb(n-1,p)});total+=r*math.comb(n-1,p)
  dim=(n-1)*(1<<n);half=total//2
  result[str(n)]={'trace_dimension':dim,'rank':total,'radical':dim-total,'half_rank':half,'branch_containing_lagrangian_dimension_per_point':half*(half-1)//2,'blocks':rows}
 # Independent existing Hodge implementation identifies the full-grade formula.
 eta=[-1]+[1]*9+[-1]*4;n=14;tau=13;th=theta(n,eta)
 for grade in range(n+1):
  b=0;M=(1<<grade)-1;t={(1<<b,M):F(1)};cur=prod({(1<<tau,0):F(1)},t,eta)
  expected=scale(hodge(scale(add(prod(th,cur,eta),prod(cur,th,eta)),-1),eta),(-1)**(n-1+eta.count(-1)))
  S=(M^(1<<b))&~(1<<tau);A,keys=block(n,eta,tau,S);col=keys.index((b,M));actual={(1<<a,cl):F(A[i,col])for i,(a,cl)in enumerate(keys)if A[i,col]}
  ck('Hodge/native formula grade'+str(grade),actual==expected)
 # Higher branch coefficient in the independently owned rational Nomizu frame.
 # This frame has time index3 and trace index4 (not the newer 0/13 frame).
 import source_action_deep_geometry as geo
 from source_action_deep_algebra import Engine,add as ea,scale as es
 from itertools import combinations
 E=Engine(geo)
 phi3={(sum(1<<a for a in inds),sum(1<<a for a in inds)):F(1)for inds in combinations(range(14),3)}
 th=E.star(phi3)
 def P2(Z):return es(-1,E.star_inverse(ea(E.wedge(th,Z),E.wedge(Z,th))))
 T1={(1<<a,1<<a):F(21 if a<5 else 15,4)for a in range(14)}
 ck('Nomizu own-wedge source matches transported T1',P2(E.curvature())==es(-1,T1))
 T2=es(-1,P2(E.D(T1)))
 ck('stationary T2 nonzero pure Clifford grade2',bool(T2)and all(c.bit_count()==2 for e,c in T2))
 ck('stationary T2 primary-minus reality',E.real_skew(T2))
 faces={}
 for tau in range(4,14):
  y=P2(E.wedge({(1<<tau,0):F(1)},T2))
  ck('T2 radical face'+str(tau),bool(y)==(tau!=4))
  faces[str(tau)]={'radical':not y,'coefficients':len(y),'witness':{'exterior':sorted(y)[0][0],'blade':sorted(y)[0][1],'coefficient':str(y[sorted(y)[0]])}if y else None}
 result['stationary_parity']={'frame':'owned rational Nomizu: time3, trace4; tilt10,12,13','T2_coefficients':{str(k):str(v)for k,v in sorted(T2.items())},'normal_faces':faces,'scope':'T2=-P D_B T1 in own-wedge recursion; exact asymptotic coefficient. Odd+radical matches through h2 on trace face, fails through h2 on nine tested other normal faces; no global boundary law.'}
 result['scope']='Nonnull normal; fixed geometry; real u(H) via faithful complexification. Pointwise rank, not physical DOF or a global boundary law.'
 return result

def graph():
 from native_graph_preservation_probe import fixture,john_vertices
 n,ops,M,J,K,X,N=fixture();comp=n['qcomp'];add=n['qoadd'];I={(j,j):n['qI']for j in range(15)}
 @lru_cache(None)
 def canon(v):return s.expand(v)
 def clean(A):
  out={}
  for ab,z in A.items():
   row={m:canon(v)for m,v in z.items()if canon(v)!=0}
   if row:out[ab]=row
  return out
 def scale(c,A):return clean({ab:{m:c*v for m,v in z.items()}for ab,z in A.items()})
 def plus(*args):
  out={}
  for a in args:out=add(out,a)
  return clean(out)
 def mul(a,b):return clean(comp(a,b))
 def witness(A):
  ab=sorted(A)[0];m=sorted(A[ab])[0];return {'slot':list(ab),'blade':m,'coefficient':str(A[ab][m])}
 roots=[s.sqrt(abs(d))for d in n['signs']]
 Nk=plus(scale(-6*roots[4],N[4]),scale(5*roots[10],N[10]))
 ck('input principal square11',not plus(mul(Nk,Nk),scale(-11,I)))
 vertices,oldchecks=john_vertices(n,N);ck('owned quadratic fixture controls',all(oldchecks))
 out={}
 for sign,q,nu in [(1,-24,1),(-1,120,-1)]:
  No=plus(Nk,scale(sign,N[1]),scale(sign*6*roots[4],N[4]))
  ck('output square'+str(q),not plus(mul(No,No),scale(-q,I)))
  V=plus(scale(s.Rational(1,2),vertices['first_real']),scale(sign*s.I/2,vertices['first_imag']))
  def T(A):return plus(mul(No,A),scale(-1,mul(A,Nk)))
  z=s.Symbol('z');poly=z**4-2*(11+q)*z*z+(q-11)**2;den=poly.subs(z,-nu);quot=s.div(poly-den,z+nu,z)[0]
  powers=[V]
  for _ in range(4):powers.append(T(powers[-1]))
  ck('Sylvester polynomial q'+str(q),not plus(*[scale(poly.expand().coeff(z,j),powers[j])for j in range(5)]))
  H=plus(*[scale(s.I*quot.expand().coeff(z,j)/den,powers[j])for j in range(4)])
  ck('forced principal graph q'+str(q),not plus(scale(s.I*nu,H),scale(s.I,T(H)),scale(-1,V)))
  residual=plus(mul(H,ops['L']),scale(-1,mul(ops['L'],H)))
  ck('fixed harmonic denominator '+str(q),den==(1252 if q<0 else 11620))
  ck('full lower residual nonzero '+str(q),bool(residual))
  expected=s.Rational(33,2504)if q<0 else-s.Rational(99,23240)
  ck('full lower residual witness '+str(q),residual[0,0][65]==expected)
  # Independent bit-parity contraction of the selected matrix coefficient.
  def entry_product(U,W,row,col,blade):
   value=0
   for middle in range(15):
    right=W.get((middle,col),{})
    for mask,c in U.get((row,middle),{}).items():
     other=mask^blade
     if other not in right:continue
     parity=sum(1 for a in range(14)for b in range(a)if (mask>>a)&1 and (other>>b)&1)
     metric=s.prod(n['signs'][a]for a in range(14)if (mask&other)>>a&1)
     value+=c*right[other]*(-1)**parity*metric
   return s.expand(value)
  ck('independent lower coefficient '+str(q),entry_product(H,ops['L'],0,0,65)-entry_product(ops['L'],H,0,0,65)==expected)
  row={'q_output':q,'frequency':nu,'denominator':str(den),'H_blocks':len(H),'H_coefficients':sum(map(len,H.values())),'H_nonzero':bool(H),'full_lower_residual_zero':not residual,'full_lower_witness':witness(residual)if residual else None}
  if q<0:
   growing=scale(s.Rational(1,2),plus(H,scale(-s.I/s.sqrt(-q),mul(No,H))))
   visible=mul(n['Fop'],growing)
   ck('growing graph component nonzero',bool(growing))
   ck('F sees growing first-order response',bool(visible))
   ck('F growing witness',visible[0,0][193]==s.Rational(459,313)+54*s.sqrt(6)*s.I/313)
   ck('independent F growing coefficient',entry_product(n['Fop'],growing,0,0,193)==visible[0,0][193])
   row.update(growing_projection_nonzero=bool(growing),growing_witness=witness(growing)if growing else None,F_growing_nonzero=bool(visible),F_growing_witness=witness(visible)if visible else None)
   # Scalar eigenchannel independent inverse check for all four spectral pairs.
   for left in [s.I*s.sqrt(-q),-s.I*s.sqrt(-q)]:
    for right in [s.sqrt(11),-s.sqrt(11)]:
     t=left-right;value=s.I*quot.subs(z,t)/den
     ck('scalar inverse '+str((left,right)),s.simplify(s.I*(nu+t)*value-1)==0)
  out['plus'if sign==1 else'minus']=row
 return out

def run(part='all'):
 d={}
 if part in ['all','boundary']:d['boundary']=boundary()
 if part in ['all','graph']:d['graph']=graph()
 deps=['native_graph_preservation_probe.py','dirac_dressed_quotient_probe.py','shiab_graded_derivation_probe.py','shiab_bianchi_companion_probe.py','wedge_retained_symbol_probe.py','source_action_deep_geometry.py','source_action_deep_algebra.py']
 d.update(status='PASS',checks=len(checks),check_names=checks,dependencies={p:hashlib.sha256((Path(__file__).parent/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
 return d
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--part',default='all',choices=['all','boundary','graph']);p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run(a.part)
 if a.write:assert a.part=='all';OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d,indent=2))
