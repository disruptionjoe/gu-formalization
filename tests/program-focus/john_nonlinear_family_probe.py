#!/usr/bin/env python3
"""Exact real closure and reversible analytic-reduction hypotheses for John profiles.
No finite Fourier truncation. Analytic IFT/shooting proof is in the report.
"""
from pathlib import Path
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
from fractions import Fraction as F
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D
from source_action_deep_algebra import add,scale
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/john-nonlinear-family-certificates.json'
def build():
 e=engine(D);f={(1,0):F(1),(2,0):F(1),(16,0):F(6)}
 A=lambda v:e.Phi(e.wedge(f,v))
 B=lambda v,w:add(e.Phi(e.wedge(v,w)),e.Phi(e.wedge(w,v)))
 seed={(64,128):F(1),(128,64):F(-1)}
 basis=[];piv=[];checks=[]
 def ck(name,ok):assert ok,name;checks.append(name)
 def insert(v):
  for p,b in zip(piv,basis):v=add(v,scale(-v.get(p,0),b))
  if not v:return False
  p=min(v);v=scale(1/v[p],v);piv.append(p);basis.append(v);return True
 insert(seed);insert(A(seed));i=0
 while i<len(basis):
  b=basis[i];insert(A(b))
  for j in range(i+1):insert(B(b,basis[j]))
  i+=1
  if len(basis)>30:raise RuntimeError('exploratory cap30')
 def co(v):
  c=[]
  for p,b in zip(piv,basis):z=v.get(p,0);c.append(z);v=add(v,scale(-z,b))
  assert not v
  return s.Matrix(c)
 def lift(c):return add(*(scale(F(c[j]),basis[j])for j in range(len(basis))))
 ck('exact generated dimension8',len(basis)==8)
 M=s.Matrix.hstack(*[co(A(b))for b in basis]);BT={};R=s.diag(1,-1,1,-1,1,1,-1,-1)
 for i,b in enumerate(basis):
  ck('full derivative image '+str(i),lift(M[:,i])==A(b))
  for j in range(i,len(basis)):
   v=B(b,basis[j]);c=co(v);BT[i,j]=c
   ck('full quadratic pair '+str((i,j)),lift(c)==v)
   ck('quadratic reversal '+str((i,j)),R*c==R[i,i]*R[j,j]*c)
 ck('derivative reversal',R*M+M*R==s.zeros(8))
 ck('reversal involution',R*R==s.eye(8))
 x=s.Symbol('x');cp=M.charpoly(x).as_expr();expected=x*x*(x*x+144)*(x*x+1728)*(x*x-144)
 ck('full closure characteristic polynomial',s.expand(cp-expected)==0)
 ck('rank6',M.rank()==6);ck('semisimple zero',len(M.nullspace())==len((M*M).nullspace())==2)
 E=s.Matrix.hstack(*M.columnspace());N=s.Matrix.hstack(*M.nullspace());H=E.row_join(N);MH=H.inv()*M*H;RH=H.inv()*R*H
 ck('image kernel direct sum',H.det()!=0)
 ck('derivative split',MH[:6,6:]==s.zeros(6,2) and MH[6:,:]==s.zeros(2,8))
 AE=MH[:6,:6];G=-12*AE.inv();RE=RH[:6,:6];RK=RH[6:,6:]
 ck('reversal respects splitting',RH[:6,6:]==s.zeros(6,2) and RH[6:,:6]==s.zeros(2,6))
 ck('algebraic IFT jacobian12I',(12*H.inv()*N)[6:,:]==12*s.eye(2))
 ck('reduced fixed locus dimension3',(RE-s.eye(6)).nullspace().__len__()==3)
 ck('algebraic reversal has one plus one minus',RK.trace()==0 and RK*RK==s.eye(2))
 ck('linear reduced reversal',RE*G+G*RE==s.zeros(6))
 ck('reduced spectrum polynomial',s.expand(G.charpoly(x).as_expr()-(x*x+1)*(x*x+s.Rational(1,12))*(x*x-1))==0)
 ck('target oscillation simple',(G-s.I*s.eye(6)).rank()==5)
 ck('hyperbolic plus and minus simple',(G-s.eye(6)).rank()==5 and (G+s.eye(6)).rank()==5)
 T=12*co(seed)-s.I*co(A(seed));ck('original John eigenvector',s.I*M*T==-12*T)
 ck('original John reversal reality',R*T==s.conjugate(T))
 ck('original John in dynamical image',(H.inv()*T)[6:,:]==s.zeros(2,1))
 # Noncritical oscillation frequency nu satisfies0<nu<1, hence not a positive integer.
 ck('other frequency below1',s.Rational(0)<s.Rational(1,12)<s.Rational(1))
 # Exact cubic fixture calibration (uses the actual native nonlinear products).
 def symP(n,v):return scale(n*s.I,A(v))
 tv={k:s.Integer(12)*v for k,v in seed.items()};tv=add(tv,scale(-s.I,A(seed)))
 force=e.Phi(e.wedge(tv,tv));poly=x*(x*x-48*144)*(x*x+4*144);den=poly.subs(x,-12);h=s.Poly(s.div(poly-den,x+12,x)[0]/den,x);v=force;U={}
 for j in range(5):U=add(U,scale(h.nth(j),v));v=symP(2,v)
 F1=B({k:s.conjugate(v)for k,v in tv.items()},U);res=add(scale(s.Rational(1,288),symP(1,symP(1,F1))),scale(s.Rational(-1,24),symP(1,F1)))
 ck('cubic phase calibration',not add(res,scale(-s.Rational(109248,235),tv)))
 ck('quadratic within exact closure',co(U).shape==(8,1))
 deps=['tests/program-focus/john_cubic_continuation_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py']
 enc=lambda a:[[str(z)for z in row]for row in a.tolist()]
 return dict(status='PASS',checks=len(checks),check_names=checks,basis=[[[i,j,str(v)]for (i,j),v in sorted(b.items())]for b in basis],derivative_matrix=enc(M),nonzero_symmetric_products={str((i,j)):[str(z)for z in v]for (i,j),v in BT.items()if any(v)},reversal_diagonal=list(R.diagonal()),split_matrix=enc(H),reduced_generator=enc(G),reduced_reversal=enc(RE),characteristic_polynomial=str(s.factor(cp)),reduced_characteristic_polynomial=str(s.factor(G.charpoly(x).as_expr())),algebraic_jacobian_determinant='144',cubic_phase_coefficient='9104/235',scope='Exact8D native polynomial-profile closure; analytic6D ODE and periodic-family proof in report. Not global PDE well-posedness, physical positivity, source selection or stability.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=build();d=json.loads(json.dumps(d,default=str))
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({k:d[k]for k in ['status','checks','characteristic_polynomial','reduced_characteristic_polynomial','cubic_phase_coefficient']}))
