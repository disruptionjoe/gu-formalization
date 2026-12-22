#!/usr/bin/env python3
"""Exact controls for the fixed-model Weyl/form-domain proof; not a sampled theorem."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import sympy as s
import argparse,json,hashlib
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-quantum-fields-certificates.json'
def run():
 checks=[]
 def ck(n,v):assert bool(v),n;checks.append(n)
 x,g,C,z,p,w=s.symbols('x g C z p w',real=True)
 V=(x**4-6*C*x*x+3*C*C)/4
 expected=[V,-g*(x**3-3*C*x),s.Rational(3,2)*g*g*(x*x-C),-x*g**3,g**4/4]
 shift=s.Poly(s.expand(V.subs(x,x-z*g)),z)
 for j in range(5):ck('fixed Wick translation coefficient '+str(j),s.expand(shift.nth(j)-expected[j])==0)
 ck('Wick force includes subtraction',s.diff(V,x)==x**3-3*C*x)
 ck('square lower bound',s.expand(V+s.Rational(3,2)*C*C-(x*x-3*C)**2/4)==0)
 ck('quartic weight bound SOS',s.expand(2*(x*x-3*C)**2+18*C*C-x**4-(x*x-6*C)**2)==0)
 for j,e in enumerate([p*p/2,p*g,g*g/2]):ck('momentum phase free shift '+str(j),s.expand(((p+z*g)**2/2)).coeff(z,j)==e)
 ck('coordinate free shift',s.expand(w*w*(x-z*g)**2/2-w*w*x*x/2+z*w*w*x*g-z*z*w*w*g*g/2)==0)
 ck('cubic Young remainder',s.expand(3*x**4+g**4-4*x**3*g-(x-g)**2*(3*x*x+2*x*g+g*g))==0)
 ck('quadratic Young remainder',s.expand(x**4+g**4-2*x*x*g*g-(x*x-g*g)**2)==0)
 ck('linear Young remainder',s.expand(x**4+3*g**4-4*x*g**3-(x-g)**2*(x*x+2*x*g+3*g*g))==0)
 ck('Young quadratic factors positive',s.Matrix([[3,1],[1,1]]).det()>0 and s.Matrix([[1,1],[1,3]]).det()>0)
 def Q(f):return x*f
 def P(f):return -s.I*s.diff(f,x)
 def H(f):return -s.diff(f,x,2)/2+(w*w*x*x/2-w/2+V)*f
 for j,poly in enumerate([1,x,x**3+2*x+1]):
  f=poly*s.exp(-x*x/2)
  ck('Schwartz oscillator q equation '+str(j),s.simplify(s.I*(H(Q(f))-Q(H(f)))-P(f))==0)
  ck('Schwartz oscillator p equation '+str(j),s.simplify(s.I*(H(P(f))-P(H(f)))+(w*w*x+x**3-3*C*x)*f)==0)
  ck('Schwartz CCR '+str(j),s.simplify(Q(P(f))-P(Q(f))-s.I*f)==0)
 m,v=s.symbols('m v',real=True)
 expected_force=m**3+3*m*v-3*C*m
 ck('quantum mean need not close classically',s.expand(expected_force-(m**3-3*C*m))==3*m*v)
 A=s.diag(1,-1);B=s.Matrix([[0,1],[1,0]]);W=s.diag(s.exp(s.I*z),s.exp(-s.I*z));Hs=W.conjugate().T*B*W
 ck('bounded Weyl mixed identity',s.simplify(W*(Hs-B)-(B*W-W*B))==s.zeros(2))
 ck('conjugated form derivative sign',s.simplify(s.diff(Hs,z).subs(z,0)-s.I*(B*A-A*B))==s.zeros(2))
 ck('opposite commutator sign rejected',s.I*(B*A-A*B)!=-s.I*(B*A-A*B))
 t=s.symbols('t',real=True);U=s.cos(t)*s.eye(2)-s.I*s.sin(t)*B
 ck('finite unitary expectation differential',s.simplify(s.diff(U.conjugate().T*A*U,t)-U.conjugate().T*(s.I*(B*A-A*B))*U)==s.zeros(2))
 deps=['explorations/conditional-build/lc-smoothed-witness-2026-12-21.md','explorations/conditional-build/lc-smoothed-limit-2026-12-21.md','explorations/conditional-build/lc-smoothed-flow-2026-12-21.md','lab/process/lc-quantum-fields-preregistration-2026-12-21.json']
 return dict(id='lc-quantum-fields-2026-12-21',checks=checks,check_count=len(checks),weyl_potential_coefficients=list(map(str,expected)),producer_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},scope='Exact polynomial/oscillator/Weyl controls only. Infinite-mode full-Q domain and limit follow from the independently reviewed analytic proof; no operator core or local current inferred.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d
 print(json.dumps({'check_count':d['check_count'],'status':'PASS'}))
