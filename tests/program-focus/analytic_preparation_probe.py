#!/usr/bin/env python3
"""Exact parameter controls and native cubic resolvent residues; no physical rule."""
from pathlib import Path
import sys,json,hashlib,ast
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine,compact
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
ROOT=Path(__file__).resolve().parents[2]
def build():
 e=engine(D);checks=[]
 def ck(n,v):assert bool(v),n;checks.append(n)
 def clean(v):return {k:s.expand(c) for k,c in v.items() if s.expand(c)!=0}
 def ser(v):return [[a,b,str(c)] for (a,b),c in sorted(v.items())]
 def de(v):return {(a,b):s.sympify(c) for a,b,c in v}
 T=lambda v:compact(e,v)
 E=de(json.loads((ROOT/'lab/process/consistent-trace-certificates.json').read_text())['free_growing_mode'])
 ck('native TE=-2E',not clean(add(T(E),scale(2,E))))
 h,t,kap,ep,w=s.symbols('h t kappa epsilon omega',nonzero=True)
 ck('inverse mass growth equation',s.simplify(-2*h*s.diff(s.exp(t/(2*h)),t)+s.exp(t/(2*h)))==0)
 ck('fixed mass amplitude-analytic runaway',s.simplify(-2*s.diff(ep*s.exp(kap*t/2),t)+kap*ep*s.exp(kap*t/2))==0)
 ck('rate6 at kappa12',s.simplify((kap/2).subs(kap,12))==6)
 # Scalar oscillatory finite forcing: native free eigenline with T=-2, S=0.
 z=s.I*w;part=-h*s.exp(z*t)/(1-2*h*z)
 ck('exact analytic finite-frequency particular',s.simplify(part-2*h*s.diff(part,t)+h*s.exp(z*t))==0)
 for n in range(1,7):
  trunc=-h*sum((2*h*z)**j for j in range(n))*s.exp(z*t)
  ck('geometric tail '+str(n),s.simplify(part-trunc+h*(2*h*z)**n*s.exp(z*t)/(1-2*h*z))==0)
 # Real sinusoidal-generator control supplies a pole at the held h=1/12.
 Tr=s.Matrix([[0,-1],[1,0]]);fr=s.Matrix([1,-s.I]);ck('oscillatory eigensector',Tr*fr==s.I*fr)
 Lr=s.I*12*Tr;hr=-h*(s.eye(2)+h*Lr).inv()*fr
 ck('exact resonant pole control',s.simplify(hr+h*fr/(1-12*h))==s.zeros(2,1))
 resonant=s.I*t*s.exp(12*s.I*t)
 ck('resonant history exists at held h',s.simplify(resonant+s.I*s.diff(resonant,t)/12+s.exp(12*s.I*t)/12)==0)
 corrected=-h*(s.exp(12*s.I*t)-s.exp(s.I*t/h))/(1-12*h)
 ck('pole cancellation uses nonanalytic homogeneous history',s.simplify(corrected+s.I*h*s.diff(corrected,t)+h*s.exp(12*s.I*t))==0)
 ck('canceled limit is secular history',s.simplify(s.limit(corrected,h,s.Rational(1,12))-resonant)==0)
 # Homogeneous boundary layers can be smaller than every power on a fixed interval.
 # This identity checks the family; flatness/nonanalyticity is proved in the note.
 T0=s.symbols('T0',positive=True);flat=s.exp((t-2*T0)/(2*h))
 ck('flat growing control solves equation',s.simplify(flat-2*h*s.diff(flat,t))==0)
 # Native fixed Fourier labels and actual leading cubic forcing, not a moving background.
 freq=lambda k:{0:s.Rational(27,2)*k[0]-9*k[1],4:s.Rational(21,2)*k[0]-3*k[1],5:6*(k[0]-k[1])}
 P=lambda k,v:e.Phi(e.wedge({(1<<j,0):s.I*a for j,a in freq(k).items() if a},v))
 x=s.Symbol('x');sources=json.loads((ROOT/'lab/process/error-trace-certificates.json').read_text())['sources'];records={}
 def ev(poly,k,v):
  out={}
  for c in s.Poly(poly,x).all_coeffs():out=clean(add(P(k,out),scale(c,v)))
  return out
 for label,ss in sources.items():
  k=ast.literal_eval(label);f=de(ss);q=sum(D[j]*a*a for j,a in freq(k).items());m=s.Poly(x*x*s.prod(x*x+4*a*q for a in FACTORS),x);p,rem=s.div(m,s.Poly(x+12,x));ck('native pole simple '+label,rem.is_zero and p.eval(-12)!=0)
  proj=p/p.eval(-12);v=ev(proj,k,f)
  ck('native resonant projection eigenidentity '+label,not clean(add(P(k,v),scale(12,v))))
  ck('native resonant projection idempotence '+label,not clean(add(ev(proj,k,v),scale(-1,v))))
  # -h/(1-12h) has residue 1/144 at h=1/12.
  res=scale(s.Rational(1,144),v)
  ck('scalar residue factor '+label,s.limit((h-s.Rational(1,12))*(-h)/(1-12*h),h,s.Rational(1,12))==s.Rational(1,144))
  records[label]={'frequency':{str(j):str(a) for j,a in freq(k).items()},'q':str(q),'resonant_projection':ser(v),'residue_at_h_1_12':ser(res)}
  print('RESIDUE',label,'terms',len(v),'first',ser(v)[:2],flush=True)
 # Independently reconstruct the original p/m free inputs and scale all coordinates.
 sp={(2,4):s.Integer(1),(4,2):s.Integer(1)};sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
 modes={}
 for k,seed in [((1,0),sp),((0,1),sm)]:
  u=clean(add(scale(12,seed),scale(-1,P(k,seed))))
  ck('original free John mode '+str(k),not clean(add(P(k,u),scale(12,u))))
  ck('homothetic mass-frequency scaling '+str(k),not clean(add(scale(1/(12*h),P(k,u)),scale(1/h,u))))
  modes[str(k)]=ser(u)
 for label in records:
  k=ast.literal_eval(label);other=str((-k[0],-k[1]));ck('conjugate resonant forcing '+label,de(records[other]['resonant_projection'])=={j:s.conjugate(a) for j,a in de(records[label]['resonant_projection']).items()})
 deps=['tests/program-focus/analytic_preparation_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/source_action_deep_algebra.py','lab/process/analytic-preparation-preregistration.json','lab/process/consistent-trace-certificates.json','lab/process/error-trace-certificates.json']
 return {'outcome':'ESTABLISHED','checks':checks,'native_fixed_forcing':records,'scaled_free_modes':modes,'finite_band_bound':'For b=max_j ||S+i omega_j T|| and |h|b<1: C1 tail <= |h|(|h|b)^N/(1-|h|b) sum_j(1+|omega_j|)||f_j||; auxiliary induced norm.','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'scope':'Fixed physical-time analytic germs and prescribed forcing. Full nonlinear branch, physical state/current and parameter-dependent source transfer UNDETERMINED.'}
if __name__=='__main__':
 d=build();p=ROOT/'lab/process/analytic-preparation-certificates.json'
 if '--verify' in sys.argv:assert json.loads(p.read_text())==d
 else:p.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',len(d['checks']))
