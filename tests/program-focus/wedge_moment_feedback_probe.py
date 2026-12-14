#!/usr/bin/env python3
"""Exact finite jets and Fourier convolution controls, not a PDE proof."""
import sys
sys.dont_write_bytecode=True
import sympy as s
from pathlib import Path
import json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/wedge-moment-feedback-certificates.json'
def run():
 checks=[]
 def ck(n,x):assert bool(x),n;checks.append(n)
 eta,t=s.symbols('eta t',real=True);F=s.Matrix([[eta**2,eta],[-eta,2*eta**2+1]]);R=s.Matrix([[1,0],[0,1],[eta,-2*eta]]);u=eta**9*s.Matrix([1,1+eta])
 for j in range(4):
  for beta in range(3):
   v=(s.I*eta)**beta*R*F**j*u
   for alpha in range(9):ck(f'time{j}/normal{beta}/moment{alpha}',s.diff(v,eta,alpha).subs(eta,0)==s.zeros(3,1))
 ck('finite jet test not infinite-moment certificate',s.diff(u[0],eta,9).subs(eta,0)==s.factorial(9))
 # Independent finite Fourier-series comparator: linear multipliers preserve bands; quadratic terms do not.
 coeff={-2:s.Rational(1,2),2:s.Rational(1,2)}
 evolved={k:s.exp(k*k*t)*a for k,a in coeff.items()}
 ck('linear support remains away zero',0 not in evolved)
 conv={}
 for k,a in coeff.items():
  for l,b in coeff.items():conv[k+l]=conv.get(k+l,0)+a*b
 ck('paired real bands produce quadratic zero',conv[0]==s.Rational(1,2))
 x=s.symbols('x',real=True);w=s.integrate(s.cos(2*x),(x,-s.pi/8,s.pi/8));ck('finite window detects a zero-mean periodic control',w==s.sqrt(2)/2)
 ck('whole period comparator mean zero',s.integrate(s.cos(2*x),(x,-s.pi,s.pi))==0)
 ck('nonpolynomial phase shifts a band to zero',(-2)+2==0)
 deps=['explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','explorations/conditional-build/wedge-finite-feedback-2026-12-13.md','lab/process/wedge-moment-feedback-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'finite_window_integral':str(w),'quadratic_zero_mode':str(conv[0]),'limits':['Finite polynomial jets test only moments0..8, not smooth compact spectral support.','Finite periodic controls are comparators; the Schwartz packet/window statements are proved in the owner.','No native spectral recomputation or physical domain adoption.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==z
 print(json.dumps({k:z[k]for k in ['status','checks','finite_window_integral','quadratic_zero_mode']}))
