#!/usr/bin/env python3
"""Initial descriptor compatibility of the owned cubic correction; no fitted trace."""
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
 cj=lambda v:{k:s.conjugate(a) for k,a in v.items()}
 T=lambda v:compact(e,v)
 H=lambda u,v:e.Phi(e.wedge(u,v))
 B=lambda u,v:add(H(u,v),H(v,u))
 freq=lambda z:{0:s.Rational(27,2)*z[0]-9*z[1],4:s.Rational(21,2)*z[0]-3*z[1],5:6*(z[0]-z[1])}
 P=lambda z,v:e.Phi(e.wedge({(1<<i,0):s.I*a for i,a in freq(z).items() if a},v))
 sp={(2,4):s.Integer(1),(4,2):s.Integer(1)}
 sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
 up=add(scale(12,sp),scale(-1,P((1,0),sp)));um=add(scale(12,sm),scale(-1,P((0,1),sm)))
 U={(1,0):up,(0,1):um,(-1,0):cj(up),(0,-1):cj(um)}
 owner=json.loads((ROOT/'lab/process/mean-residual-certificates.json').read_text())
 for p,d in owner['dependencies'].items():ck('owner dependency '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==d)
 V={ast.literal_eval(k):de(v) for k,v in owner['V'].items()};Vd={ast.literal_eval(k):de(v) for k,v in owner['needed_Vprime'].items()}
 x=s.Symbol('x');zp=s.Poly(s.prod((x+4*a)/(4*a) for a in FACTORS),x)
 def Z(v):
  out={}
  for a in zp.all_coeffs():out=clean(add(T(T(out)),scale(a,v)))
  return out
 R={};w={};parts={}
 for k,u in U.items():
  cross=clean(add(*(B(uj,V.get((k[0]-j[0],k[1]-j[1]),{})) for j,uj in U.items())))
  slow=T(Vd[k]);src=clean(add(slow,cross));R[k]=src
  z=Z(src);w[k]=clean(T(z));parts[k]={'slow':ser(slow),'cross':ser(cross),'Zsource':ser(z)}
  ck('nilpotent source sector '+str(k),not T(T(z)))
  ck('range term annihilation '+str(k),not T(Z(slow)))
  ck('source conjugation '+str(k),clean(add(src,scale(-1,cj(clean(add(T(Vd[(-k[0],-k[1])]),add(*(B(uj,V.get((-k[0]-j[0],-k[1]-j[1]),{})) for j,uj in U.items()))))))))=={})
  # Controls: any range source T(v) is killed, and Z is idempotent on source.
  ck('compatible range-source control '+str(k),not T(Z(T(u))))
  ck('zero projector idempotent '+str(k),not clean(add(Z(z),scale(-1,z))))
  print('TRACE',k,'source',len(src),'TZsource',ser(w[k]),flush=True)
 # Exact initial trace, rather than only a formal cubic correction.
 def conv(A,C):
  out={}
  for j,u in A.items():
   for k,v in C.items():
    z=(j[0]+k[0],j[1]+k[1]);out[z]=add(out.get(z,{}),H(u,v))
  return {z:clean(v) for z,v in out.items() if clean(v)}
 VV=conv(V,V)
 ck('quartic residual cannot reach original odd labels',not set(U)&set(VV))
 for k,u in U.items():
  spatial=clean(add(P(k,u),scale(-s.I*freq(k)[0],T(u))))
  ck('linear exact trace constraint '+str(k),not T(Z(add(scale(12,u),spatial))))
  ck('quadratic trace at odd label zero '+str(k),k not in V and k not in conv(U,U))

 ck('native minus obstruction theta0 gamma1',w[(0,1)][1,2]==128364*s.I)
 ck('native minus obstruction theta0 gamma01',w[(0,1)][1,3]==-s.Rational(4461476460,4619))
 ck('plus nilpotent test zero is not full compatibility',not w[(1,0)])
 # Scalarizer of the spatial lower operator. Its nonzero constant proves invertibility.
 lower={}
 for k in U:
  fs=freq(k);qs=sum(D[j]*a*a for j,a in fs.items() if j!=0)
  m=s.Poly(x*x*s.prod(x*x+4*a*qs for a in FACTORS),x)
  ck('spatial lower invertible '+str(k),m.eval(-12)!=0)
  lower[str(k)]={'spatial_square':str(qs),'mass_shift_scalarizer':str(m.eval(-12))}
 dims=json.loads((ROOT/'lab/process/printed-equation-jets-symbol-certificates.json').read_text())['dimensions']
 ck('owned complex rank-nullity',dims['rank']+dims['kernel']==dims['carrier']==229376)
 ck('owned nilpotent chain partition',dims['nonzero']+2*dims['zero_size2']+dims['zero_size1']==dims['carrier'])
 # Independent small descriptor countercontrol: solvable forced equation need not permit zero full trace.
 N=s.Matrix([[0,1],[0,0]]);f=s.Matrix([0,1]);t=s.Symbol('t');y=-f/12
 ck('toy forced equation solvable',N*s.diff(y,t)+12*y==-f)
 ck('toy zero trace impossible',N*f!=s.zeros(2,1))
 deps=['lab/process/mean-residual-certificates.json','tests/program-focus/mean_residual_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','lab/process/printed-equation-jets-symbol-certificates.json']
 return {'status':'PASS','checks':checks,'sources':{str(k):ser(v) for k,v in R.items()},'components':{str(k):v for k,v in parts.items()},'range_obstruction':{str(k):ser(v) for k,v in w.items()},'general_zero_projector':str(zp.as_expr()),'spatial_lower':lower,'complex_first_jet_trace_dimension':dims['rank'],'complex_first_jet_trace_codimension':dims['kernel'],'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'scope':'Initial cubic descriptor compatibility at original signed input labels; no prepared trace selected or full nonlinear solution asserted.'}
if __name__=='__main__':
 d=build();p=ROOT/'lab/process/error-trace-certificates.json'
 if '--verify' in sys.argv:assert json.loads(p.read_text())==d
 else:p.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',len(d['checks']))
