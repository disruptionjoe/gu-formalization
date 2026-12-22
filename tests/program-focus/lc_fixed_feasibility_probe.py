#!/usr/bin/env python3
"""Exact fixed-amplitude feasibility certificate for the owned six-block flow."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import sympy as s
import json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2]
def matrices(eps=1):
 I=s.eye(2);X=s.Matrix([[0,1],[1,0]]);Y=eps*s.Matrix([[0,-s.I],[s.I,0]]);Z=s.diag(1,-1)
 blades={0:I,17:s.sqrt(2)*X,33:s.sqrt(2)*Y,65:-s.sqrt(2)*Z,48:2*X*Y,80:-2*X*Z,96:-2*Y*Z}
 blades[113]=blades[17]*blades[96]
 d=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text());out=[]
 for name in ['natural_N','natural_C']:
  M=s.zeros(12)
  for i,j,coeffs in d[name]:
   M[2*i:2*i+2,2*j:2*j+2]=sum((s.Rational(c)*blades[m] for m,c in coeffs),s.zeros(2))
  out.append(M)
 return out,blades
def run():
 from sympy.polys.matrices import DomainMatrix
 checks=[]
 def ck(name,x):assert bool(x),name;checks.append(name)
 def zero(M):return all(s.expand(x)==0 for x in M)
 def pack(M):return [[str(s.expand(x)) for x in row] for row in M.tolist()]
 old=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text())
 ck('owned matrix dependency hashes',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in old['sha256'].items()))
 inherited=json.loads((ROOT/'lab/process/lc-fixed-flow-certificates.json').read_text())
 ck('owned fixed-flow dependency hashes',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in inherited['dependencies'].items()))
 l,z,u=s.symbols('lambda z u',real=True);Q=u*u-s.Rational(49,288)*l*l*u+l**4/64
 expected=(z*z+s.Rational(1,2)-l*l/8)**2*(z*z+s.Rational(1,2)+l*l/8)**2*Q.subs(u,z*z+s.Rational(1,2))
 square=(u-s.Rational(49,576)*l*l)**2+s.Rational(2783,331776)*l**4
 ck('completed square exact',s.expand(Q-square)==0)
 ck('strict positive coefficient',s.Rational(2783,331776)>0)
 ck('quadratic discriminant strictly negative factor',s.discriminant(Q,u)==-s.Rational(2783,82944)*l**4)
 domain=s.QQ.algebraic_field(s.sqrt(2),s.I).poly_ring(l)
 irrep={}
 signs={0:-1,4:2,5:2,6:2}
 for eps in [1,-1]:
  (N,C),b=matrices(eps);L=-s.I*N-l*C
  ck('all actual coefficients represented '+str(eps),all(m in b for name in ['natural_N','natural_C'] for i,j,v in old[name] for m,c in v))
  def mulmask(x,y):
   co=(-1)**sum((y&((1<<j)-1)).bit_count() for j in range(14) if x>>j&1)
   for j,sg in signs.items():
    if (x&y)>>j&1:co*=sg
   return co,x^y
  ck('complete eight-dimensional even Clifford multiplication '+str(eps),all(zero(b[x]*b[y]-mulmask(x,y)[0]*b[mulmask(x,y)[1]]) for x in b for y in b))
  D=-b[65]/2;U=b[17]/2;V=b[33]/2;I=s.eye(2)
  ck('Hermitian generators and anticommutation '+str(eps),all(zero(A-A.H) and zero(A*A-I/2) for A in [D,U,V]) and all(zero(A*B+B*A) for A,B in [(D,U),(D,V),(U,V)]))
  ck('both central characters represented '+str(eps),zero((s.sqrt(2)*D)*(s.sqrt(2)*U)*(s.sqrt(2)*V)-eps*s.I*I))
  ck('native N square '+str(eps),zero(N*N-s.eye(12)/2))
  dm=DomainMatrix.from_Matrix(L).convert_to(domain);coeff=dm.charpoly();poly=sum(domain.to_sympy(c)*z**(12-k) for k,c in enumerate(coeff))
  ck('exact symbolic characteristic polynomial '+str(eps),s.expand(poly-expected)==0)
  ck('zero amplitude inherited spectrum '+str(eps),s.expand(poly.subs(l,0)-(z*z+s.Rational(1,2))**6)==0)
  exception={}
  for a in [2,-2]:
   H=(I+s.I*a*b[96]/4)/2;K=s.zeros(12);K[10:12,10:12]=H;Pi=s.eye(12)-K;La=L.subs(l,a)
   ck('stationary hidden projector '+str((eps,a)),zero(K*K-K) and zero(La*K) and s.trace(K)==1)
   ck('quotient invariant and original views unchanged '+str((eps,a)),zero(Pi*La-Pi*La*Pi) and all(K[i,j]==0 for i in range(6) for j in range(12)))
   # Removing its invariant zero-generator line divides each block charpoly by z.
   quotient=s.div(s.Poly(poly.subs(l,a),z),s.Poly(z,z))
   ck('exceptional quotient removes only a zero root '+str((eps,a)),quotient[1].is_zero and quotient[0].degree()==11)
   exception[str(a)]=dict(hidden_projector=pack(K),quotient_characteristic=str(s.factor(quotient[0].as_expr())))
  X=-D/2;Y=U*D/2;Z=V*D/2
  Sigma=s.zeros(8);Sigma[:2,:2]=I;Sigma[2:4,2:4]=I/2;Sigma[4:6,4:6]=I/2;Sigma[6:8,6:8]=I/2
  Sigma[:2,6:8]=X;Sigma[6:8,:2]=X.H;Sigma[2:4,6:8]=Y;Sigma[6:8,2:4]=Y.H;Sigma[4:6,6:8]=Z;Sigma[6:8,4:6]=Z.H
  ck('zero witness Hermitian and conserved '+str(eps),zero(Sigma-Sigma.H) and zero(N[:8,:8]*Sigma-Sigma*N[:8,:8].H))
  qp=s.zeros(4,8);qm=s.zeros(4,8)
  for q,sg in [(qp,1),(qm,-1)]:q[:2,:2]=I;q[2:4,2:4]=I;q[2:4,4:6]=sg*I
  ck('both original unit costs '+str(eps),zero(qp*Sigma*qp.H-s.eye(4)) and zero(qm*Sigma*qm.H-s.eye(4)))
  T1=s.eye(8);T1[6:8,:2]=-X.H;T2=s.eye(8);T2[6:8,2:4]=-2*Y.H;T2[6:8,4:6]=-2*Z.H;T=T2*T1;diag=s.diag(I,I/2,I/2,I/8)
  ck('positive zero-witness exact Schur congruence '+str(eps),zero(T*Sigma*T.H-diag) and T.det()==1)
  ck('identity covariance fails unchanged conservation control '+str(eps),not zero(N[:8,:8]-N[:8,:8].H))
  irrep[str(eps)]=dict(characteristic_coefficients=[str(s.expand(domain.to_sympy(c))) for c in coeff],exceptional=exception,zero_witness=pack(Sigma),schur_congruence=pack(T))
  print('certified irreducible type',eps,flush=True)
 ck('imaginary-axis substitution preserves completed square',s.expand(Q.subs(u,s.Rational(1,2)-z*z)-square.subs(u,s.Rational(1,2)-z*z))==0)
 ck('wrong quartic sign detected',s.expand(Q-((u-s.Rational(49,576)*l*l)**2-s.Rational(2783,331776)*l**4))!=0)
 ck('nonzero amplitude hypothesis necessary',Q.subs({l:0,u:0})==0)
 deps=['lab/process/lc-fixed-feasibility-preregistration-2026-12-22.json','lab/process/lc-connection-merge-certificates.json','lab/process/lc-fixed-flow-certificates.json','explorations/conditional-build/lc-observable-cost-2026-12-21.md','explorations/conditional-build/lc-merge-family-2026-12-21.md']
 return dict(id='lc-fixed-feasibility-2026-12-22',outcome='ESTABLISHED',checks=checks,check_count=len(checks),characteristic_factorization=str(expected),completed_square=str(square),full_carrier_characteristic_power=64,irreducible_types=irrep,classification='Feasible exactly at lambda=0; every nonzero real amplitude has observable off-imaginary-axis eigenvalues. Frozen coefficient comparator only.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');a=ap.parse_args();d=run();path=ROOT/'lab/process/lc-fixed-feasibility-certificates.json'
 if a.write:path.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(path.read_text())==d
 print(json.dumps({k:d[k] for k in ['outcome','check_count','classification']}))
