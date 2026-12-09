#!/usr/bin/env python3
"""Complete native two-term mean residual; frozen error response only."""
from pathlib import Path
import sys,json,hashlib
from functools import lru_cache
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
 cj=lambda v:{k:s.conjugate(a) for k,a in v.items()}
 T=lambda v:compact(e,v)
 H=lambda u,v:e.Phi(e.wedge(u,v))
 B=lambda u,v:add(H(u,v),H(v,u))
 freq=lambda z:{0:s.Rational(27,2)*z[0]-9*z[1],4:s.Rational(21,2)*z[0]-3*z[1],5:6*(z[0]-z[1])}
 q=lambda z:sum(D[j]*a*a for j,a in freq(z).items())
 P=lambda z,v:e.Phi(e.wedge({(1<<i,0):s.I*a for i,a in freq(z).items() if a},v))
 zvar=s.Symbol('x')
 @lru_cache(None)
 def inverse_polys(Q):
  m=s.Poly(zvar*zvar*s.prod(zvar*zvar+4*a*Q for a in FACTORS),zvar)
  if m.eval(-12)!=0:
   h,rem=s.div(m-s.Poly(m.eval(-12),zvar),s.Poly(zvar+12,zvar));assert rem.is_zero
   return -h/m.eval(-12),None
  pp,rem=s.div(m,s.Poly(zvar+12,zvar));assert rem.is_zero
  Pi=pp/pp.eval(-12);Pi=s.Poly(Pi,zvar);G0,rem=s.div(s.Poly(1,zvar)-Pi,s.Poly(zvar+12,zvar));assert rem.is_zero
  return G0-G0.eval(-12)*Pi,Pi
 def ev(poly,z,v):
  if not v:return {}
  if not isinstance(poly,s.Poly):poly=s.Poly(poly,zvar)
  out={}
  for a in poly.all_coeffs():out=clean(add(P(z,out),scale(a,v)))
  return out
 def solve(z,S,label):
  S=clean(S)
  if z==(0,0):v=scale(s.Rational(1,12),S)
  else:
   G,Pi=inverse_polys(q(z))
   if Pi is not None:ck(label+' resonant solvability',not ev(Pi,z,S))
   v=ev(G,z,S)
   if Pi is not None:ck(label+' complementary kernel zero',not ev(Pi,z,v))
  ck(label+' all native rows',not clean(add(scale(12,v),P(z,v),scale(-1,S))))
  return v
 def hconv(A,B):
  out={}
  for k,u in A.items():
   for l,v in B.items():
    z=(k[0]+l[0],k[1]+l[1]);out[z]=add(out.get(z,{}),H(u,v))
  return {k:clean(v) for k,v in out.items() if clean(v)}
 def bmean(A,Bb):return clean(add(*(B(u,Bb.get((-k[0],-k[1]),{})) for k,u in A.items())))
 sp={(2,4):s.Integer(1),(4,2):s.Integer(1)}
 sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
 up=add(scale(12,sp),scale(-1,P((1,0),sp)));um=add(scale(12,sm),scale(-1,P((0,1),sm)))
 U={(1,0):up,(0,1):um,(-1,0):cj(up),(0,-1):cj(um)}
 Q=hconv(U,U);Ud={}
 for z,F in Q.items():
  if abs(q(z))==36:
   _,Pi=inverse_polys(q(z));Ud[z]=scale(-s.I*q(z)/(12*freq(z)[0]),ev(Pi,z,F))
 Ud={k:clean(v) for k,v in Ud.items() if clean(v)}
 ck('initial derivative exactly generated signed pair',set(Ud)=={(1,1),(-1,-1)})
 V={}
 for z in sorted(set(Q)|set(Ud)):
  V[z]=solve(z,add(scale(-1,T(Ud.get(z,{}))),scale(-1,Q.get(z,{}))),'V'+str(z))
  print('V',z,len(V[z]),flush=True)
 ck('complete nonzero quadratic support',set(V)=={(-1,-1),(-1,1),(0,0),(1,-1),(1,1)})
 for zz,vv in V.items():ck('coefficient-conjugate correction '+str(zz),V[(-zz[0],-zz[1])]==cj(vv))
 # Only U'' at occupied initial frequencies is needed for V' at -supp U.
 Qd={};h1=hconv(Ud,U);h2=hconv(U,Ud)
 for z in set(h1)|set(h2):Qd[z]=clean(add(h1.get(z,{}),h2.get(z,{})))
 Vd={};Udd={}
 for z in U:
  _,Pi=inverse_polys(q(z));Udd[z]=scale(-s.I*q(z)/(12*freq(z)[0]),ev(Pi,z,Qd.get(z,{})))
  Vd[z]=solve(z,add(scale(-1,T(Udd[z])),scale(-1,Qd.get(z,{}))),'Vprime'+str(z))
 owner=json.loads((ROOT/'lab/process/metric-response-certificates.json').read_text())['stages']['complement']
 ck('original forward V control',ser(V[(1,1)])==owner['native_complement'])
 feedback=json.loads((ROOT/'lab/process/mass-gap-resonant-feedback-certificates.json').read_text())
 rm={(a,b):s.sympify(v) for a,b,v in feedback['projected_forces']['return_minus']}
 ck('actual plus second amplitude jet',clean(Udd[(1,0)])==scale(s.Rational(80,3),up))
 ck('actual minus second amplitude jet',clean(Udd[(0,1)])==scale(-60,rm))
 mean=json.loads((ROOT/'lab/process/mean-source-certificates.json').read_text());Q2={(a,b):s.sympify(v) for a,b,v in mean['mean_second_derivative']}
 # Finite-jet support: empty newly generated values cannot contribute to Q''.
 second=add(bmean(Udd,U),bmean(Ud,Ud))
 ck('independent complete second mean jet',clean(second)==Q2)
 ck('quadratic mean corrector',V[(0,0)]==scale(-s.Rational(1,12),Q[(0,0)]))
 ck('mean first source derivative zero',not Qd.get((0,0),{}))
 R30=bmean(U,V)
 parts={'slow':scale(-s.Rational(1,12),T(Q2)),'Ud_V':bmean(Ud,V),'U_Vd':bmean(U,Vd)}
 R31=clean(add(*parts.values()));R40=hconv(V,V).get((0,0),{})
 # Every retained mean contraction uses an exact required jet, not an invariant finite truncation.
 rows={}
 for label,src in [('R30',R30),('R31',R31),('R40',R40),*parts.items()]:
  powers=[src]
  for _ in range(19):powers.append(T(T(powers[-1])))
  rows[label]={}
  for a in range(-1,-13,-1):
   pp=s.Poly(zvar/(-4*a)*s.prod((zvar+4*b)/(4*(b-a)) for b in FACTORS if b!=a),zvar)
   W=clean(add(*(scale(pp.nth(j),powers[j]) for j in range(pp.degree()+1))))
   G=clean(scale(s.Rational(1,2),add(W,scale(-1/(2*s.sqrt(-a)),T(W)))))
   ck(label+' growing eigenrow '+str(a),not clean(add(T(G),scale(2*s.sqrt(-a),G))))
   rows[label][a]=G
 combined={a:clean(add(rows['R31'][a],scale(6/s.sqrt(-a),rows['R40'][a]))) for a in range(-1,-13,-1)}
 ck('all cubic mean initial projections vanish',not R30)
 ck('only two growing next coefficients',set(a for a,v in combined.items() if v)=={-1,-12})
 ck('fast coefficient exact',combined[-1][16,32]==s.Rational(750068928,4619))
 print('PROJECTED', {label:{a:ser(v) for a,v in r.items() if v} for label,r in rows.items()},flush=True)
 print('COMBINED',{a:ser(v) for a,v in combined.items() if v},flush=True)
 # Exact independent scalar variation-of-constants control including both source orders.
 t,ep,l,A,Bb,C=s.symbols('t ep l A B C',positive=True)
 response=ep**3*A*(s.exp(l*t)-1)/12+ep**4*(Bb*(s.exp(l*t)-1-l*t)/(12*l)+C*(s.exp(l*t)-1)/12)
 force=ep**3*(A+ep*t*Bb)+ep**4*C
 ck('full residual scalar response',s.simplify(s.diff(response,t)-l*response-l*force/12)==0)
 ck('frozen response starts at zero',response.subs(t,0)==0)
 ck('same-order cancellation control',s.simplify(response.subs({A:0,C:-Bb/l})+ep**4*Bb*t/12)==0)
 deps=['tests/program-focus/metric_response_continuation_probe.py','lab/process/metric-response-certificates.json','lab/process/mean-source-certificates.json','lab/process/mass-gap-resonant-feedback-certificates.json','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py']
 return {'status':'PASS','checks':checks,'V':{str(k):ser(v) for k,v in V.items()},'needed_Vprime':{str(k):ser(v) for k,v in Vd.items()},'mean_residual':{'R30':ser(R30),'R31':ser(R31),'R40':ser(R40)},'projections':{label:{str(a):ser(v) for a,v in rr.items()} for label,rr in rows.items()},'weighted_coefficient':{str(a):ser(v) for a,v in combined.items()},'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'scope':'Complete mean residual jet of owned epsilonU+epsilon2V; frozen linear error response, not nonlinear error or physical instability.'}
if __name__=='__main__':
 d=build();p=ROOT/'lab/process/mean-residual-certificates.json'
 if '--verify' in sys.argv:assert json.loads(p.read_text())==d
 else:p.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',len(d['checks']))
