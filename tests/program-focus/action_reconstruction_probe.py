#!/usr/bin/env python3
"""Exact free graded-trace identities and a declared residual-boundary control."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,argparse,sympy as s
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(n,v):
 assert v,n
 checks.append(n)
# Free differential algebra; cyclic trace includes form-degree signs.
deg={'T':1,'F':2,'U':2,'H':11,'X':12,'u':1,'v':1,'du':2,'dv':2,'B':1,'b':2,'t':2}
def add(*ps):
 z={}
 for p in ps:
  for w,c in p.items():z[w]=z.get(w,0)+c
 return {w:s.expand(c) for w,c in z.items()if s.expand(c)!=0}
def scale(p,c):return {w:s.expand(c*v)for w,v in p.items()if s.expand(c*v)!=0}
def mul(*ps):
 z={():s.Integer(1)}
 for p in ps:
  out={}
  for a,c in z.items():
   for b,d in p.items():out[a+b]=out.get(a+b,0)+c*d
  z=add(out)
 return z
def atom(x):return {(x,):s.Integer(1)}
def tr(p):
 z={}
 for w,c in p.items():
  rots=[];total=sum(deg[x]for x in w)
  for i in range(len(w)):
   d=sum(deg[x]for x in w[:i]);rots.append((w[i:]+w[:i],(-1)**(d*(total-d))))
  low=min(a for a,b in rots);signs={b for a,b in rots if a==low}
  if len(signs)==1:z[low]=z.get(low,0)+c*next(iter(signs))
 return add(z)
def diff(p,rules):
 z={}
 for w,c in p.items():
  prefix=0
  for i,x in enumerate(w):
   z=add(z,scale(mul({w[:i]:1},rules.get(x,{}),{w[i+1:]:1}),c*(-1)**prefix));prefix+=deg[x]
 return z
def variation(p,rules):
 z={}
 for w,c in p.items():
  for i,x in enumerate(w):z=add(z,scale(mul({w[:i]:1},rules.get(x,{}),{w[i+1:]:1}),c))
 return z
def integ(p,t):return {w:s.integrate(c,(t,0,1))for w,c in p.items()}
def sub(p,t,v):return add({w:c.subs(t,v)for w,c in p.items()})
def eq(n,p,q):ck(n,tr(add(p,scale(q,-1)))=={})
def transgression():
 T,F,U,H,X,u,v,du,dv,B,b,dt=[atom(x)for x in ['T','F','U','H','X','u','v','du','dv','B','b','t']];tau=s.symbols('tau');T2=mul(T,T);Ft=add(F,scale(U,tau),scale(T2,tau**2));C=integ(Ft,tau)
 eq('path average coefficients',C,add(F,scale(U,s.Rational(1,2)),scale(T2,s.Rational(1,3))))
 ordinary=scale(integ(mul(T,Ft),tau),2);eq('half transgression exact equality',mul(T,C),scale(ordinary,s.Rational(1,2)))
 DB={'T':U,'F':{},'U':add(mul(F,T),scale(mul(T,F),-1)),'H':X,'u':du,'v':dv}
 FA=sub(Ft,tau,1);eq('ordinary Chern Weil derivative',diff(ordinary,DB),add(mul(FA,FA),scale(mul(F,F),-1)))
 # Explicit local CS difference with dB=b,dT=t.
 A=add(B,T);dA=add(b,dt)
 cs=lambda a,da:add(mul(a,da),scale(mul(a,a,a),s.Rational(2,3)))
 Fc=add(b,mul(B,B));Uc=add(dt,mul(B,T),mul(T,B));Q3=add(scale(mul(T,Fc),2),mul(T,Uc),scale(mul(T,T,T),s.Rational(2,3)))
 eq('CS difference plus exact term',Q3,add(cs(A,dA),scale(cs(B,b),-1),diff(mul(B,T),{'B':b,'T':dt})))
 W=mul(T,add(mul(H,C),mul(C,H)));q=integ(mul(H,add(mul(T,Ft),mul(Ft,T))),tau);eq('odd inserted action sign',q,scale(W,-1))
 Dth=add(X,scale(add(mul(T,H),mul(H,T)),tau));R=integ(mul(Dth,add(mul(T,Ft),mul(Ft,T))),tau)
 eq('weighted differential identity',diff(q,DB),add(scale(mul(H,add(mul(FA,FA),scale(mul(F,F),-1))),-1),R))
 # Compatibility removes X, not the path commutator. Constant flat example F=U=X=0.
 zero_filter=lambda p:{w:c for w,c in p.items()if not set(w)&{'F','U','X'}}
 eq('compatible flat insertion remainder',zero_filter(R),mul(H,T,T,T,T));ck('formal compatible remainder not trace zero',bool(tr(zero_filter(R))))
 # Full connection-derivative variation; theta fixed, delta B=v, delta T=u.
 delta=variation(q,{'T':u,'F':dv,'U':add(du,mul(v,T),mul(T,v))})
 K=add(mul(H,T),scale(mul(T,H),-1));potential=mul(add(v,scale(u,s.Rational(1,2))),K)
 remainder=tr(add(delta,scale(diff(potential,DB),-1)))
 ck('owned connection potential cancels all derivative variations',all(not(set(w)&{'du','dv'})for w in remainder))
 ck('DBTheta dependent Euler terms retained',any('X'in w for w in remainder))
 ck('compatible cubic Euler remains',bool(tr(zero_filter(remainder))))
 # Wrong even-insertion sign is detected.
 ck('wrong odd insertion sign rejected',tr(add(q,scale(W,-1)))!={})
 # Independent dimension14 central-insertion matrix control, not GU Clifford specialization.
 import itertools
 B1=s.Matrix([[0,1],[0,0]]);B2=s.Matrix([[0,0],[1,0]]);B3=s.diag(1,-1);Bs=[B1,B2,B3];alt=0
 for perm in itertools.permutations(range(3)):
  sign=(-1)**sum(perm[i]>perm[j]for i in range(3)for j in range(i+1,3));alt+=sign*s.trace(Bs[perm[0]]*Bs[perm[1]]*Bs[perm[2]])
 ck('dimension14 cubic trace witness',alt==6)
 ck('dimension14 inserted action witness',s.Rational(2,3)*alt==4)
 ck('dimension14 scaling Euler witness',3*s.Rational(2,3)*alt==12)
 return {'class':'universal matrix exterior algebra, graded cyclic trace, Theta degree11','weighted_remainder':{','.join(w):str(c)for w,c in tr(R).items()},'variation_bulk':{','.join(w):str(c)for w,c in remainder.items()},'status':'ESTABLISHED identities; pure boundary/topological inference not licensed'}
def residual():
 t,L,lam,a,b=s.symbols('t L lam a b',positive=True);q=s.Function('q')(t);r=s.diff(q,t)-lam*q;lag=r*r/2
 e=s.simplify(s.diff(lag,q)-s.diff(s.diff(lag,s.diff(q,t)),t));ck('square Euler',s.simplify(e-(-s.diff(q,t,2)+lam**2*q))==0)
 sol=a*s.exp(lam*t)+b*s.exp(-lam*t);rs=s.simplify(s.diff(sol,t)-lam*sol);ck('extra residual branch',rs==-2*b*lam*s.exp(-lam*t));ck('residual adjoint transport',s.simplify(s.diff(rs,t)+lam*rs)==0)
 ck('natural boundary momentum is residual',s.diff(lag,s.diff(q,t))==r)
 # Arbitrary matrix dynamics and indefinite regular pairing: residual initial datum is additional.
 M=s.Matrix([[1,2],[0,-1]]);G=s.diag(1,-1);A=-G.inv()*M.T*G
 ck('residual adjoint block',G*A+M.T*G==s.zeros(2))
 V=s.Matrix.vstack(s.Matrix.hstack(M,s.eye(2)),s.Matrix.hstack(s.zeros(2),A));inj=s.Matrix.vstack(s.eye(2),s.zeros(2))
 ck('r zero invariant without positive norm',V*inj==inj*M)
 # Endpoint map for real lambda: endpoints may be arbitrary, but first-order ones satisfy qL=e^(lambda L)q0.
 E=s.Matrix([[1,1],[s.exp(lam*L),s.exp(-lam*L)]])
 ck('Dirichlet endpoint determinant',s.simplify(E.det()+2*s.sinh(lam*L))==0)
 ck('fixed initial free final forces extra coefficient zero',s.simplify(rs.subs(t,L)/b)==-2*lam*s.exp(-lam*L))
 return {'status':'ESTABLISHED finite regular residual endpoint selection','native_transfer':'UNDETERMINED; no physical adjoint, PDE domain or Grassmann total-square supplied','new_delta':'mixed endpoint versus fixed endpoint laws and residual Cauchy condition; H2 factorization reused'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['residual','transgression']);p.add_argument('--write',action='store_true');a=p.parse_args();out=globals()[a.stage]();out.update(count=len(checks),checks=checks,probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest());out['dependencies']={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in ['explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/boundary-phase-space-2026-12-03.md','explorations/conditional-build/source-layer-state-closure-2026-11-28.md']}
 if a.write:
  f=ROOT/'lab/process/action-reconstruction-certificates.json';d=json.loads(f.read_text())if f.exists()else{};d[a.stage]=out;f.write_text(json.dumps(d,indent=2)+'\n')
 print(a.stage,'PASS',len(checks))
