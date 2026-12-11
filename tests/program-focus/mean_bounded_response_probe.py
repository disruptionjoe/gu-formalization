#!/usr/bin/env python3
"""Exact spectral/output test on the frozen42-state certificate; no bank enlargement."""
import argparse,json,hashlib
from pathlib import Path
import sympy as s
from sympy.polys.matrices import DomainMatrix as DM
ROOT=Path(__file__).resolve().parents[2];OWNER=ROOT/'lab/process/mean-output-null-certificates.json';OUT=ROOT/'lab/process/mean-bounded-response-certificates.json'
def calculate():
 data=json.loads(OWNER.read_text());r=data['reduced_system'];A=s.Matrix(r['dynamics']);C=s.Matrix(r['output_map']);Z=s.Matrix(r['initial_map']);D=DM.from_Matrix(A).convert_to(s.QQ);ZD=DM.from_Matrix(Z).convert_to(s.QQ);I=DM.eye(42,s.QQ);checks=[]
 def check(name,v):
  assert v,name
  checks.append(name)
 check('frozen dimensions',A.shape==(42,42) and C.shape==(30,42) and Z.shape==(42,17))
 x=s.Symbol('x');p=s.Poly.from_list([s.QQ.to_sympy(c) for c in D.charpoly()],x);fac=s.factor_list(p)[1];q=s.Poly(1,x)
 for f,k in fac:
  if f.eval(0)!=0:q*=f
 q=q.monic();m=s.Poly(x*x,x)*q
 def ev(poly):
  R=DM.zeros(A.shape,s.QQ)
  for c in poly.all_coeffs():R=R*D+I*s.QQ.from_sympy(c)
  return R
 check('annihilator x²q(A)=0',ev(m).is_zero_matrix)
 check('zero Jordan degree really2',not ev(s.Poly(x,x)*q).is_zero_matrix)
 check('nonzero spectrum squarefree',s.gcd(q,q.diff()).degree()==0)
 check('even nonzero polynomial',q.as_expr().subs(x,-x)==q.as_expr())
 spectral=[]
 for f,k in fac:
  if f.eval(0)==0:continue
  y=s.Symbol('y');fy=s.Poly(f.as_expr().subs(x**4,y*y).subs(x*x,y),y)
  co=fy.all_coeffs();check('positive coefficients '+str(f.as_expr()),all(v>0 for v in co))
  if fy.degree()==2:
   disc=s.discriminant(fy);check('real negative squared roots '+str(f.as_expr()),disc>0)
  else:disc=None;check('quadratic imaginary pair '+str(f.as_expr()),fy.degree()==1)
  spectral.append({'factor':str(f.as_expr()),'characteristic_multiplicity':k,'squared_frequency_polynomial':str(fy.as_expr()),'discriminant':str(disc) if disc is not None else None})
 P=ev(q)/s.QQ.from_sympy(q.eval(0));N=D*P
 check('zero projector idempotent',(P*P-P).is_zero_matrix)
 check('zero projector commutes',(P*D-D*P).is_zero_matrix)
 check('zero nilpotent square',(N*N).is_zero_matrix)
 check('zero block N nonzero',not N.is_zero_matrix)
 check('complement annihilator',(ev(q)*(I-P)).is_zero_matrix)
 L=s.simplify(C*(N*ZD).to_Matrix());B=L[:,1:];slope=L[:,0]
 check('all16 bank source slope columns zero',B==s.zeros(30,16))
 check('affine slope unavoidable',slope!=s.zeros(30,1))
 check('slope ranks',L.rank()==1 and B.rank()==0)
 check('all30 stored output coordinates have nonzero slope',all(v!=0 for v in slope))
 sep=s.zeros(30,1);sep[1]=1
 check('separator bank annihilation',sep.T*B==s.zeros(1,16))
 check('separator offset',s.simplify((sep.T*slope)[0]-s.Rational(1805120,403))==0)
 resolvents={}
 for a in sorted(set(k[0] for k in r['output_keys'])):
  lam=6/s.sqrt(-a);ml=s.simplify(m.eval(lam));check('nonresonance '+str(a),ml!=0)
  quotient=s.div(m.as_expr()-ml,x-lam,x,extension=s.sqrt(3))[0];inv=-quotient/ml
  check('exact resolvent polynomial '+str(a),s.simplify((x-lam)*inv-(1-m.as_expr()/ml))==0)
  resolvents[str(a)]={'lambda':str(lam),'annihilator_at_lambda':str(ml),'inverse_polynomial':str(s.expand(inv))}
 t,lam,b0,b1=s.symbols('t lam b0 b1',nonzero=True,real=True);part=-b1*t/12-b0/12-b1/(12*lam)
 check('forced linear response coefficient',s.simplify(s.diff(part,t)-lam*part-lam*(b0+b1*t)/12)==0)
 control=-(t+1)/12
 check('exponential cancellation can retain secular growth',s.diff(control,t)==control+t/12)
 return {'schema_version':1,'id':'mean-bounded-response-2026-12-10','basis_commit':'ec64fcf5c14ee83462fa048d80d7e3427c046887','preregistration_commit':'89cc8233f','owner_commit':'03bf44e1bf6834a8b0cb4853f2ebd949ace8f915','owner_certificate_sha256':hashlib.sha256(OWNER.read_bytes()).hexdigest(),'scope':'Fixed16-real-parameter cubic trace bank plus arbitrary growing mean trace; frozen K95 printed kappa12 formal epsilon4 response for t>=0. No uniform nonlinear stability or physical-state result.','outcome':'RULED OUT','actual_delta':'RULED OUT bounded quartic growing-block mean response in the unchanged16-parameter bank, even with arbitrary free mean trace: all30 output coordinates have a nonzero bank-independent secular slope. Exponential cancellation remains possible; actual nonlinear fate UNDETERMINED.','characteristic_polynomial':str(s.factor(p.as_expr())),'annihilating_polynomial':str(s.factor(m.as_expr())),'nonzero_factors':spectral,'zero_projector_polynomial':str(q.as_expr()/q.eval(0)),'zero_projector_rank':P.rank(),'zero_nilpotent_rank':N.rank(),'source_slope_matrix':[[str(v) for v in row] for row in L.tolist()],'output_keys':r['output_keys'],'bank_labels':data['bank_labels'],'response_slope':[str(s.simplify(-v/12)) for v in slope],'separator':[str(v) for v in sep],'separator_offset':str((sep.T*slope)[0]),'resolvent_polynomials':resolvents,'checks':checks,'exact_assertions':len(checks)}
def main():
 p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');a=p.parse_args();d=calculate()
 if a.verify:assert d==json.loads(OUT.read_text()),'certificate mismatch'
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(json.dumps({'outcome':d['outcome'],'exact_assertions':d['exact_assertions'],'zero_rank':d['zero_projector_rank'],'nilpotent_rank':d['zero_nilpotent_rank'],'verify':a.verify}))
if __name__=='__main__':main()
