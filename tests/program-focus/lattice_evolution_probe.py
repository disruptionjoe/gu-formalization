#!/usr/bin/env python3
"""Exact temporal projectors for the owned printed connection lattice.
Reuses the native full-symbol identity; does not rebuild a dense full carrier.
"""
import sys,json,hashlib,argparse
from pathlib import Path
from fractions import Fraction as F
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lattice-evolution-certificates.json'
def build():
 A=[1,12,22,30,36,40,42]+list(range(-1,-13,-1));beta=[s.Rational(36,a) for a in A];x,z,r=s.symbols('x z r');checks=[]
 def ck(name,b):assert b,name;checks.append(name)
 f=s.Poly(s.prod(x+b for b in beta),x);ee=[]
 ck('nineteen distinct nonzero masses',len(set(beta))==19 and 0 not in beta)
 for j,b in enumerate(beta):
  den=s.prod(c-b for i,c in enumerate(beta) if i!=j)
  e=s.Poly(s.prod(x+c for i,c in enumerate(beta) if i!=j)/den,x);ee.append(e)
  ck('projector values '+str(A[j]),all(e.eval(-c)==(i==j) for i,c in enumerate(beta)))
  ck('branch annihilation '+str(A[j]),((s.Poly(x+b,x)*e).rem(f)).is_zero)
 ck('projectors sum to identity',(sum(ee,s.Poly(0,x))-s.Poly(1,x)).is_zero)
 ck('squarefree scalar polynomial',s.gcd(f,f.diff()).degree()==0)
 # Distinct beta and nonzero r²+beta imply38 distinct temporal roots.
 ck('nonzero lattice root margin',min(45+b for b in beta)==9)
 ck('homogeneous growth max6',max(-b for b in beta if b<0)==36)
 ck('uniform inverse frequency bound2',min(abs(b) for b in beta)==s.Rational(6,7) and s.Rational(6,7)>s.Rational(1,4))
 # Degree40 native identity evaluated at P=-12 gives exactly nonzero constant times f(D²+r²).
 y=s.symbols('y');native=s.Poly(144*s.prod(144+4*a*y for a in A),y);fac=144*s.prod(4*a for a in A)
 ck('native scalar consequence degree38',(native-s.Poly(f.as_expr().subs(x,y)*fac,y)).is_zero)
 ck('temporal degree38',s.Poly(f.as_expr().subs(x,z*z+r*r),z).degree()==38)
 # Sum-of-coefficient majorant after shift x=D²+r². Bound by products, no sign cancellation needed.
 constants=[s.prod((1+abs(c))/abs(c-b) for i,c in enumerate(beta) if i!=j) for j,b in enumerate(beta)]
 C=2*sum(constants)
 # Independent Fraction reconstruction of the exact rational majorant.
 bf=[F(36,a) for a in A];Cf=F(0)
 for j,b in enumerate(bf):
  t=F(1)
  for i,c in enumerate(bf):
   if i!=j:t*= (1+abs(c))/abs(c-b)
  Cf+=2*t
 ck('independent Fraction majorant matches',s.Rational(Cf.numerator,Cf.denominator)==C)
 for j in [0,6,7,18]:
  for rr in [0,45,180]:
   co=s.Poly(ee[j].as_expr().subs(x,z+rr),z)
   ck('shifted coefficient bound '+str((j,rr)),sum(abs(c) for c in co.all_coeffs())<=constants[j]*(1+rr)**18)
 # Known-answer countermodels prevent dropping constraints or repeated roots.
 t=s.symbols('t',real=True);v=t*s.exp(s.I*t);L=lambda w:s.diff(w,t,2)+w
 ck('repeated roots retain Jordan growth',s.simplify(L(L(v)))==0 and s.simplify(L(v))!=0)
 wrong=s.exp(-s.I*t)
 ck('scalar consequence alone insufficient',s.simplify(L(wrong))==0 and s.simplify(s.diff(wrong,t)-s.I*wrong)!=0)
 ck('two branch amplitude reconstruction',s.simplify((s.Symbol('q')+s.Symbol('v')/s.Symbol('lam'))/2+(s.Symbol('q')-s.Symbol('v')/s.Symbol('lam'))/2-s.Symbol('q'))==0)
 old=json.loads((ROOT/'lab/process/growth-certification-certificates.json').read_text())['lattice']
 ck('owned lattice constants match',old['minimum_nonzero_r_squared']==45 and old['growth_bound']==6 and [row['a'] for row in old['dispersion']]==A)
 deps=['explorations/conditional-build/bet-mass-gap-lattice-growth-2026-12-05.md','lab/process/growth-certification-certificates.json','explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md','lab/process/printed-equation-jets-symbol-certificates.json','tests/program-focus/printed_equation_jets_symbol_probe.py','explorations/conditional-build/bet-mass-gap-resonant-complement-2026-12-04.md']
 return {'status':'PASS','checks':checks,'a':A,'beta':[str(b) for b in beta],'degree_in_time':38,'projector_degree_in_time':36,'jet_order':37,'jet_spatial_weight':'(1+r²)^18','jet_majorant_C':str(C),'growth_bound':6,'formulas':{'scalar_consequence':'product_a(Dt²+r²+36/a) u=0','projector':'E_a(x)=product_(b!=a)(x+beta_b)/(beta_b-beta_a), x=Dt²+r²','branch_data':'b_a+/-=(u_a(0)+/-dot(u_a)(0)/lambda_a)/2; lambda_a²=-r²-beta_a','native_constraint':'(12I+P(lambda_a dt+i k))b_a+=0; (12I+P(-lambda_a dt+i k))b_a-=0','norm':'sum_(k,a,sign) coefficient_l1(b_ka_sign)','group_bound':'exp(6 abs(t)); nonzero spatial labels isometric','jet_bound':'branch_norm(k)<=C(1+r²)^18 sum_(j=0..37) coefficient_l1(Dt^j u(0,k))'},'scope':'Homogeneous linear frozen complex printed connection only; no nonlinear source lift, raw-trace equivalence, physical norm or quantum mass gap. Native full-symbol theorem reused, not freshly recomputed.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build();txt=json.dumps(d,indent=2)+'\n'
 if a.verify:assert OUT.read_text()==txt
 else:OUT.write_text(txt)
 print(json.dumps({'status':d['status'],'checks':len(d['checks']),'jet_order':d['jet_order'],'jet_majorant_C':d['jet_majorant_C'],'growth_bound':6},indent=2))
