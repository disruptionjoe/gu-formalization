#!/usr/bin/env python3
"""Polynomial retarded inverse and one fixed native forcing-sector control."""
import sys,json,hashlib,argparse
from pathlib import Path
from fractions import Fraction
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine,actual
from cw_fullsystem_domain_probe import D,add,scale
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/forced-descriptor-certificates.json'
def build():
 A=[1,12,22,30,36,40,42]+list(range(-1,-13,-1));z,q,kap,y=s.symbols('z q kap y');checks=[]
 def ck(name,b):assert b,name;checks.append(name)
 m=s.Poly(z*z*s.prod(z*z-4*a*q for a in A),z);m0=m.eval(-kap);h,rem=s.div(m-s.Poly(m0,z),s.Poly(z+kap,z))
 ck('general nonzero kappa Bezout identity',rem.is_zero and (s.Poly(z+kap,z)*h+s.Poly(m0,z)-m).is_zero)
 ck('numerator total differential order39',max(i+2*j for (i,j),v in s.Poly(h.as_expr(),z,q).terms())==39)
 d=kap**2*s.prod(4*a for a in A);L=s.prod(y+kap**2/(4*a) for a in A)
 ck('scalar denominator factorization',s.expand(m0.subs(q,-y)-d*L)==0)
 B=s.Poly(-h.as_expr().subs(kap,12)/d.subs(kap,12),z,q)
 C=sum(abs(c)*s.Integer(2576)**i for (i,j),c in B.terms())
 ck('finite coefficient majorant positive',C>0 and all(i+2*j<=39 for (i,j),c in B.terms()))
 # Independent Horner coefficients for the division at kappa12, q0, q1, q-1.
 for qv in [0,1,-1]:
  pp=s.Poly(m.as_expr().subs(q,qv),z);co=[Fraction(int(c)) for c in pp.all_coeffs()];out=[co[0]]
  for c in co[1:]:out.append(c-12*out[-1])
  hh=s.Poly(sum(s.Rational(c.numerator,c.denominator)*z**(39-i) for i,c in enumerate(out[:-1])),z)
  ck('Fraction division '+str(qv),(hh-s.Poly(h.as_expr().subs({q:qv,kap:12}),z)).is_zero and s.Rational(out[-1].numerator,out[-1].denominator)==pp.eval(-12))
 beta=[s.Rational(36,a) for a in A]
 ck('native all branch inverse frequencies below2',min(abs(b) for b in beta)==s.Rational(6,7) and min(45+b for b in beta)==9)
 ck('native maximal real rate6',max(-b for b in beta if b<0)==36)
 t=s.symbols('t',positive=True);c=s.symbols('c',positive=True)
 ck('nineteen convolution volume',s.integrate((t-c)**17,(c,0,t))/s.factorial(17)==t**18/s.factorial(18))
 ck('source sup integral volume',s.integrate((t-c)**18,(c,0,t))/s.factorial(18)==t**19/s.factorial(19))
 # Generalized-zero projector is exact on the owned full time-symbol annihilator.
 mt=s.Poly(m.as_expr().subs(q,-1),z);p0=s.Poly(s.prod(1+z*z/s.Rational(4*a) for a in A),z)
 ck('time generalized zero projector idempotent',(p0*p0-p0).rem(mt).is_zero)
 ck('time generalized zero square vanishes',(s.Poly(z*z,z)*p0).rem(mt).is_zero)
 e=engine(D);T=lambda u:actual(e,u)
 top=sum(1<<j for j in range(1,14));w={(2,top):s.Integer(1)};v=T(w)
 ck('actual native top chain nonzero',v=={(2,top|1):s.Integer(2)})
 ck('actual native top chain ends',not T(v))
 # Native sharpness/control: u=f*w/12-f_prime*T(w)/144 solves (12+T Dt)u=f*w.
 f=t*t;u=add(scale(f/12,w),scale(-s.diff(f,t)/144,v));du={key:s.diff(val,t) for key,val in u.items() if s.diff(val,t)!=0}
 ck('native nilpotent source identity',not add(scale(12,u),T(du),scale(-f,w)))
 # The exact source fixed by preregistration, not a replacement chosen after outcome.
 owner=json.loads((ROOT/'lab/process/mass-gap-corrector-certificates.json').read_text());F0={(int(a),int(b)):s.sympify(c) for a,b,c in owner['zero_frequency_force']};ck('owned fixed source nonzero',bool(F0))
 Z=F0
 for a in A:Z=add(Z,scale(s.Rational(1,4*a),T(T(Z))))
 Z={k:s.expand(v) for k,v in Z.items() if s.expand(v)!=0};TZ=T(Z);TTZ=T(TZ)
 ck('source projector nilpotent square',not TTZ)
 # Source result deliberately recorded rather than assumed in the assertion.
 out='ESTABLISHED' if not TZ else 'RULED OUT'
 # Consequence for the SAME fixed source line: finite-dimensional causal C0 estimate.
 powers=[F0]
 for j in range(19):powers.append(T(T(powers[-1])))
 X=s.symbols('X');projections={};M=s.Integer(0);sumP=Z
 norm=lambda u:sum((s.Abs(v) for v in u.values()),s.Integer(0))
 for a in A:
  pa=s.Poly(X/(-4*a)*s.prod((X+4*b)/(4*(b-a)) for b in A if b!=a),X)
  W=add(*(scale(pa.nth(j),powers[j]) for j in range(pa.degree()+1)))
  ck('fixed-source squared eigensector '+str(a),not add(T(T(W)),scale(4*a,W)))
  sumP=add(sumP,W)
  if W:projections[str(a)]={'norm':str(norm(W)),'Tnorm':str(norm(T(W)))}
  M+=(24*norm(W)+norm(T(W)))/(4*abs(a))
 ck('fixed-source complete sector sum',not add(sumP,scale(-1,F0)))
 ser=lambda v:[[*k,str(x)] for k,x in sorted(v.items())]
 deps=['tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','lab/process/printed-equation-jets-symbol-certificates.json','explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md','lab/process/mass-gap-corrector-certificates.json','explorations/conditional-build/bet-mass-gap-lattice-evolution-2026-12-07.md']
 return {'status':'PASS','checks':checks,'order':{'numerator':39,'scalar_time':38,'source_time_upper':39,'source_spatial_weight_upper':39},'native_bound_C':str(C),'retarded_bound':'2^19 C integral_0^t exp(6(t-s))(t-s)^18/18! sum_j=0^39 ||f^(j)(s)||_X(sigma+39) ds','source_control':{'statement':'T Pi0 F0=0','outcome':out,'Pi0_F0':ser(Z),'T_Pi0_F0':ser(TZ),'source_entries':len(F0),'nonzero_squared_sectors':projections,'algebraic_C0_coefficient':str(norm(Z)/12),'memory_C0_coefficient':str(M)},'nilpotent_control':{'w':ser(w),'Tw':ser(v),'inverse':'f*w/12 - f_prime*Tw/144','scope':'known one-derivative issue replayed on actual native chain; not new full-source no-go'},'scope':'General polynomial identity plus native frozen K95 lattice bound. Smooth past-vanishing forcing; no arbitrary switch-on or nonlinear contraction theorem. Retarded prescription not physically adopted.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build();txt=json.dumps(d,indent=2)+'\n'
 if a.verify:assert OUT.read_text()==txt
 else:OUT.write_text(txt)
 print(json.dumps({'status':d['status'],'checks':len(d['checks']),'source_control':d['source_control'],'majorant_digits':len(d['native_bound_C'])},indent=2))
