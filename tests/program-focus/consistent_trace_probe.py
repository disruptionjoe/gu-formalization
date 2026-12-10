#!/usr/bin/env python3
"""Native polynomial resolvent coefficients and complete consistent-trace controls."""
from pathlib import Path
import sys,json,hashlib,ast
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine,compact
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
ROOT=Path(__file__).resolve().parents[2]
def build():
 e=engine(D);checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 def clean(v):return {k:s.expand(a) for k,a in v.items() if s.expand(a)!=0}
 def ser(v):return [[*k,str(a)] for k,a in sorted(v.items())]
 def de(v):return {(a,b):s.sympify(c) for a,b,c in v}
 T=lambda v:compact(e,v)
 freq=lambda k:{0:s.Rational(27,2)*k[0]-9*k[1],4:s.Rational(21,2)*k[0]-3*k[1],5:6*(k[0]-k[1])}
 x=s.Symbol('x');zp=s.Poly(s.prod((x+4*a)/(4*a) for a in FACTORS),x)
 srcowner=json.loads((ROOT/'lab/process/error-trace-certificates.json').read_text())
 for p,h in srcowner['dependencies'].items():ck('dependency '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
 sources={ast.literal_eval(k):de(v) for k,v in srcowner['sources'].items()}
 outputs={}
 for k,f in sources.items():
  kv=freq(k);om=kv[0]
  S=lambda v:e.Phi(e.wedge({(1<<j,0):s.I*a for j,a in kv.items() if j!=0 and a},v))
  A=lambda v:clean(add(scale(12,v),S(v)))
  def Zs(v):
   z={};dz={}
   for a in zp.all_coeffs():
    dz=clean(add(T(T(dz)),T(S(z)),S(T(z))))
    z=clean(add(T(T(z)),scale(a,v)))
   return z,dz
  def C1(v):return clean(scale(-s.Rational(1,144),T(Zs(v)[0])))
  def C0(v):
   z,dz=Zs(v)
   return clean(add(scale(s.Rational(1,12),z),scale(-s.Rational(1,144),add(S(z),T(dz)))))
  J=lambda v:C0(A(v))
  c0=C0(f);c1=C1(f)
  h=clean(add(scale(-1,c0),scale(-s.I*om,c1)))
  ck('TC1 zero '+str(k),not T(c1))
  ck('left polynomial cancellation '+str(k),not clean(add(T(c0),A(c1))))
  ck('right polynomial cancellation '+str(k),not clean(add(C0(T(f)),C1(A(f)))))
  jf=J(f)
  ck('trace projector idempotent on source '+str(k),not clean(add(J(jf),scale(-1,jf))))
  ck('forced algebraic trace fixed '+str(k),not clean(add(J(h),scale(-1,h))))
  ck('algebraic harmonic descriptor identity '+str(k),not clean(add(A(h),scale(s.I*om,T(h)),A(c0))))
  ck('previous range condition met '+str(k),not T(Zs(add(A(h),f))[0]))
  outputs[str(k)]={'C0_source':ser(c0),'C1_source':ser(c1),'forced_algebraic_trace':ser(h),'trace_projector_source':ser(jf)}
  print('TRACE',k,'forced',len(h),'C1',ser(c1),flush=True)
 for k in sources:
  h=de(outputs[str(k)]['forced_algebraic_trace']);hc=de(outputs[str((-k[0],-k[1]))]['forced_algebraic_trace'])
  ck('forced trace conjugation '+str(k),hc=={j:s.conjugate(a) for j,a in h.items()})
 ck('plus forced witness',de(outputs['(1, 0)']['forced_algebraic_trace'])[1,6]==s.Rational(12885154,4619)*s.I)
 ck('minus forced witness',de(outputs['(0, 1)']['forced_algebraic_trace'])[1,2]==s.Rational(670173553,18476))
 # Native free growing mode at spatial zero; no preparation chosen.
 E={(16,32):s.Integer(1),(16,33):s.Integer(1),(32,16):-s.Integer(1),(32,17):-s.Integer(1)}
 def Z(v):
  out={}
  for a in zp.all_coeffs():out=clean(add(T(T(out)),scale(a,v)))
  return out
 ck('owned growing mode T E equals minus2 E',not clean(add(T(E),scale(2,E))))
 ck('growing mode not algebraic',not Z(E))
 ck('homogeneous exp6t solves all native rows',not clean(add(scale(6,T(E)),scale(12,E))))
 # Independent Weierstrass-block control, including derivative forcing and first-jet overcount.
 t,z=s.symbols('t z');N=s.Matrix([[0,1],[0,0]]);K=s.diag(N,s.Rational(-1,6));AA=s.eye(3)
 resol=(AA+z*K).inv();C1=-s.diag(N,0);C0=s.diag(1,1,0);JJ=C0
 ck('toy polynomial resolvent part',s.simplify(resol-(z*C1+C0+s.diag(0,0,1/(1-z/6))))==s.zeros(3))
 f=s.Matrix([t,t*t,1]);ya=-C0*f-C1*s.diff(f,t)
 ck('toy complete algebraic forced solution',K*s.diff(ya,t)+ya==-JJ*f)
 ck('toy firstjet dimension2 consistent dimension1',K.rank()==2 and (AA-JJ).rank()==1)
 dims=json.loads((ROOT/'lab/process/printed-equation-jets-symbol-certificates.json').read_text())['dimensions']
 ck('additional native constraints count',dims['rank']-dims['nonzero']==dims['zero_size2']==8204)
 # Polynomial homogeneity makes every finite eigenspace contribute its dimension to degree at infinity.
 ck('native full trace dimension partition',dims['nonzero']+(dims['carrier']-dims['nonzero'])==229376)
 deps=['lab/process/error-trace-certificates.json','lab/process/printed-equation-jets-symbol-certificates.json','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py']
 return {'status':'PASS','checks':checks,'native':outputs,'free_growing_mode':ser(E),'consistent_trace_dimension_complex':dims['nonzero'],'forced_algebraic_dimension_complex':dims['carrier']-dims['nonzero'],'first_jet_overcount':dims['zero_size2'],'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'scope':'Fixed-frequency linear forced descriptor with C2 forcing; native cubic leading source germ. No physical preparation or uniform nonlinear error theorem.'}
if __name__=='__main__':
 d=build();p=ROOT/'lab/process/consistent-trace-certificates.json'
 if '--verify' in sys.argv:assert json.loads(p.read_text())==d
 else:p.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',len(d['checks']))
