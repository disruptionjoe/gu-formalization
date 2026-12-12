#!/usr/bin/env python3
"""Exact scalar controls for the owned full-symbol identities; not a dense PDE test."""
from pathlib import Path
import json,hashlib,sys,subprocess
sys.dont_write_bytecode=True
import sympy as s
from cw_fullsystem_domain_probe import FACTORS
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/criticality-pattern-certificates.json'
def build():
 checks=[]
 def ck(n,v):
  assert bool(v),n
  checks.append(n)
 h,c,k,z,t=s.symbols('h c k z t',positive=True)
 a=s.symbols('a',nonzero=True)
 for dep in ['lab/process/analytic-preparation-certificates.json','lab/process/full-trace-secular-certificates.json','lab/process/secular-modulation-certificates.json','lab/process/consistent-trace-certificates.json']:
  blob=subprocess.check_output(['git','show','93316df10c84b40b9154027f6faca2bc2245b2d8:'+dep],cwd=ROOT)
  ck('pinned native custody '+dep,blob==(ROOT/dep).read_bytes())
 native=json.loads((ROOT/'lab/process/analytic-preparation-certificates.json').read_text())
 for label,row in native['native_fixed_forcing'].items():
  ck('nonzero authenticated native projection '+label,bool(row['resonant_projection']))
  ck('fixed signed shell '+label,s.sympify(row['q'])==-36)
 ck('fixed forcing pole',s.denom(s.cancel(-h/(1-12*h)))==12*h-1)
 ck('scaled forcing pole',s.simplify((1-12*c*h).subs(h,1/(12*c)))==0)
 ck('scaled residue',s.limit((h-1/(12*c))*(-h*c*c)/(1-12*c*h),h,1/(12*c))==s.Rational(1,144))
 # B_c=c B, m_c(x)=c^d m(x/c); the -12c projector equals Pi_-12.
 x=s.symbols('x');m=x*x*s.prod(x*x-144*j for j in FACTORS)
 ck('native resonant root simple',m.subs(x,-12)==0 and s.diff(m,x).subs(x,-12)!=0)
 # Prove projector scaling abstractly via cancellation of every root factor.
 roots=[s.Integer(0),s.Integer(0)]+[v for j in FACTORS for v in [12*s.sqrt(j),-12*s.sqrt(j)]]
 rest=roots.copy();rest.remove(s.Integer(-12))
 ck('projector product scale cancellation',all(s.cancel((c*x-c*r)/(-12*c-c*r))==s.cancel((x-r)/(-12-r)) for r in rest))
 # Scalar representative of each derivative/quadratic monomial: all scale c^2.
 u=s.Function('u');scaled=c*u(c*t)
 ck('derivative homogeneity',s.diff(scaled,t)==c*c*s.Subs(s.Derivative(u(t),t),t,c*t))
 ck('mass homogeneity',12*c*scaled==c*c*12*u(c*t))
 ck('quadratic homogeneity',scaled**2==c*c*u(c*t)**2)
 ck('mean rate kappa over2',s.simplify(-2*s.diff(s.exp(k*t/2),t)+k*s.exp(k*t/2))==0)
 rows=[]
 for name,r2,om in [('p',s.Rational(585,4),s.Rational(27,2)),('m',s.Integer(45),s.Integer(-9))]:
  d=k*k+4*a*(z*z+r2)
  ck(name+' original forcing resonance',s.simplify(d.subs({a:1,z:s.I*om,k:12}))==0)
  ck(name+' detuned denominator at forcing frequency',s.simplify(d.subs({a:1,z:s.I*om}))==k*k-144)
  ck(name+' held finite roots imaginary',all(r2+s.Rational(36,j)>0 for j in FACTORS))
  ck(name+' simple near-held roots',r2-36>0)
  thresholds={str(j):str(-4*j*r2) for j in FACTORS if j<0}
  for j in FACTORS:
   ck(name+' scaled temporal square '+str(j),s.expand(c*c*r2+(12*c)**2/(4*j)-c*c*(r2+s.Rational(36,j)))==0)
  first2=4*r2
  ck(name+' first fixed-spatial threshold beyond12',first2>144)
  ck(name+' coalescence derivative',s.diff(d,z).subs(z,0)==0 and s.diff(d,z,2)==8*a)
  rows.append({'label':name,'r2':str(r2),'omega':str(om),'first_threshold_squared':str(first2),'all_negative_block_threshold_squares':thresholds})
 # Descriptor algebraic nilpotent blocks and forced augmentation are not finite homogeneous EPs.
 N=s.Matrix([[0,1],[0,0]])
 ck('nilpotent scaling index',(N/c)**2==s.zeros(2) and N/c!=s.zeros(2))
 b=s.symbols('b',nonzero=True);G=s.Matrix([[0,b],[0,0]])
 ck('forced augmentation Jordan',G*G==s.zeros(2) and G.rank()==1)
 slope=json.loads((ROOT/'lab/process/full-trace-secular-certificates.json').read_text())
 S=s.sympify(slope['source_slope']);R=s.sympify(slope['response_slope'])
 ck('owned response slope',R==-S/12 and R!=0)
 ck('scaled source slope',s.expand(c*c*S*(c*t))==c**3*S*t)
 ck('scaled response slope',s.expand(c*R*(c*t))==c*c*R*t)
 ck('scaled response via scaled mass',s.cancel(-(c**3*S)/(12*c))==c*c*R)
 deps=['lab/process/analytic-preparation-certificates.json','lab/process/full-trace-secular-certificates.json','lab/process/secular-modulation-certificates.json','lab/process/consistent-trace-certificates.json','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/criticality_pattern_probe.py','lab/process/criticality-pattern-preregistration.json']
 return {'id':'criticality-pattern-2026-12-12','outcome':'ESTABLISHED','scope':'Fixed frozen printed coefficients, fixed forcing versus c>0 homothety; formal epsilon hierarchy only','checks':checks,'exact_assertions':len(checks),'fixed_spatial_poles':rows,'fixed_forcing_pole':'1/12','scaled_generating_mass':'K=12c','scaled_forcing_probe_pole':'h*=1/K','scaled_source_slope':'c^3*(1805120/403)','scaled_response_slope':'-c^2*(451280/1209)','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},'proof_boundary':'Native projection and slope are reused certificates; full-space claims use their owned resolvent theorem, not determinant multiplicity alone. Exact monomial homogeneity is a written operator proof. No W2/D2, nonlinear remainder or physical criticality claim.'}
if __name__=='__main__':
 d=build()
 if '--verify' in sys.argv:assert json.loads(OUT.read_text())==d
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',d['exact_assertions'])
