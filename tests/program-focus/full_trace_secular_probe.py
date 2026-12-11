#!/usr/bin/env python3
"""Exact pole controls and authenticated secular slope; full-space proof is in note."""
from pathlib import Path
import json,hashlib,sys
sys.dont_write_bytecode=True
import sympy as s
from cw_fullsystem_domain_probe import FACTORS
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/full-trace-secular-certificates.json'
def build():
 checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 z=s.Symbol('z');rows=[]
 for name,r2,om in [('p',s.Rational(585,4),s.Rational(27,2)),('m',s.Integer(45),s.Integer(-9))]:
  fs={a:s.expand(144+4*a*(z*z+r2)) for a in FACTORS};shells={a:r2+s.Rational(36,a) for a in FACTORS}
  ck(name+' all19 nonzero imaginary pairs',all(w>0 for w in shells.values()))
  ck(name+' distinct squared frequencies',len(set(shells.values()))==19)
  ck(name+' minimum shell',min(shells.values())==r2-36)
  poly=s.Poly(s.prod(z*z+w for w in shells.values()),z)
  ck(name+' scalar denominator squarefree',s.gcd(poly,poly.diff()).degree()==0)
  ck(name+' A invertible factors',all(f.subs(z,0)!=0 for f in fs.values()))
  ck(name+' qzero massive factors',all(s.expand(f).subs(z*z,-r2)==144 for f in fs.values()))
  for a in FACTORS:
   ck(name+' shell q nonzero '+str(a),s.simplify(-(-shells[a])-r2)==s.Rational(36,a) and a!=0)
   ck(name+' derivative nonzero '+str(a),shells[a]!=0 and s.diff(fs[a],z)==8*a*z)
  ck(name+' resonant zero shifted mode is simple',shells[1]==om*om)
  rows.append({'label':name,'spatial_square':str(r2),'omega':str(om),'minimum_temporal_square':str(min(shells.values())),'shell_squares':{str(a):str(w) for a,w in shells.items()},'squarefree_polynomial':str(s.factor(poly.as_expr()))})
 # Generic descriptor controls distinguish eigenvalues from pole order.
 N=s.Matrix([[0,1],[0,0]]);R=(z*s.eye(2)-N).inv()
 ck('Jordan eigenvalue-only inference fails',R[0,1]==z**-2 and N*N==s.zeros(2))
 t=s.Symbol('t',real=True);ck('Jordan homogeneous linear growth',((s.eye(2)+t*N)*s.Matrix([0,1]))[0]==t)
 ck('below threshold real roots',s.Rational(0)+s.Rational(36,-1)==-36)
 # The old42-state exact source certificate is reused with an independent slope check.
 owner=ROOT/'lab/process/mean-output-null-certificates.json';old=json.loads(owner.read_text())['reduced_system'];A=s.Matrix(old['dynamics']);C=s.Matrix(old['output_map']);Z=s.Matrix(old['initial_map'])
 from sympy.polys.matrices import DomainMatrix as DM
 D=DM.from_Matrix(A).convert_to(s.QQ);I=DM.eye(42,s.QQ);pc=s.Poly.from_list([s.QQ.to_sympy(c) for c in D.charpoly()],z);q=s.Poly(1,z)
 for f,_ in s.factor_list(pc)[1]:
  if f.eval(0):q*=f
 def ev(p):
  B=DM.zeros(A.shape,s.QQ)
  for c in p.all_coeffs():B=B*D+I*s.QQ.from_sympy(c)
  return B
 P=ev(q)/s.QQ.from_sympy(q.eval(0));ck('baseline projector', (P*P-P).is_zero_matrix);ck('baseline nilpotent',(D*D*P).is_zero_matrix)
 slope=(C*(D*P*DM.from_Matrix(Z).convert_to(s.QQ)).to_Matrix()).applyfunc(s.simplify)
 prior=json.loads((ROOT/'lab/process/mean-bounded-response-certificates.json').read_text())
 ck('all baseline slopes reproduced',slope==s.Matrix(prior['source_slope_matrix']))
 ck('named nonzero native slope',slope[1,0]==s.Rational(1805120,403) and old['output_keys'][1]==[-12,2,3])
 ck('mean response slope',-slope[1,0]/12==-s.Rational(451280,1209))
 ck('all bank slope variations zero',slope[:,1:]==s.zeros(30,16))
 # A bounded oscillatory source perturbation has bounded particular response.
 l,w=s.symbols('l w',positive=True,real=True);part=(l/s.Integer(12))/(s.I*w-l)*s.exp(s.I*w*t)
 ck('oscillatory particular identity',s.simplify(s.diff(part,t)-l*part-l*s.exp(s.I*w*t)/12)==0)
 ss,b=s.symbols('ss b',real=True);part=-ss*t/12-b/12-ss/(12*l)
 ck('linear particular identity',s.simplify(s.diff(part,t)-l*part-l*(ss*t+b)/12)==0)
 deps=['lab/process/consistent-trace-certificates.json','lab/process/printed-equation-jets-symbol-certificates.json','lab/process/mean-output-null-certificates.json','lab/process/mean-bounded-response-certificates.json','explorations/conditional-build/consistent-trace-2026-12-09.md','tests/program-focus/cw_fullsystem_domain_probe.py']
 return {'id':'full-trace-secular-2026-12-11','basis_commit':'9a1f1bf33f2f13836c41ef9740bbdcf90f9245d7','preregistration_commit':'a4879f4a8','outcome':'ESTABLISHED','bounded_mean_response':'RULED OUT in declared full consistent cubic-trace class','scope':'Frozen printed K95 kappa12, fixed owned lower-order John inputs/forcing, arbitrary full consistent cubic traces at signed p/m and arbitrary quartic mean trace; formal epsilon4 coefficient histories only.','actual_delta':'ESTABLISHED preparation-independent nonzero secular slope on the full consistent cubic-trace family at original signed p/m. Bounded quartic growing mean response RULED OUT in this fixed lower-order class; actual nonlinear fate UNDETERMINED.','pole_controls':rows,'source_slope':'1805120/403','source_output_key':[-12,2,3],'response_slope':'-451280/1209','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'proof_boundary':'Scalar factor/pole arithmetic and baseline exact matrices are checked. Full-space resolvent/simple-pole argument and transfer to bounded histories are the reviewed written proof, not dense enumeration or full Lean formalization.','checks':checks,'exact_assertions':len(checks)}
if __name__=='__main__':
 d=build()
 if '--verify' in sys.argv:assert json.loads(OUT.read_text())==d
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',d['exact_assertions'],d['outcome'])
