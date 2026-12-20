#!/usr/bin/env python3
"""Exact algebra controls for full finite-cutoff form proof; no occupation truncation."""
import argparse,hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-full-cutoff-certificates.json'
def build():
 checks=[]
 def check(name,v):
  assert bool(v),name
  checks.append(name)
 q,C,r,x,y,theta=s.symbols('q C r x y theta',real=True)
 wick=(q**4-6*C*q*q+3*C*C)/4
 check('Wick square completion',s.expand(wick+s.Rational(3,2)*C*C-(q*q-3*C)**2/4)==0)
 check('planted positive-Wick inference rejected',wick.subs({q:s.sqrt(3),C:1})==-s.Rational(3,2))
 field=s.sqrt(2)*(x*s.cos(theta)+y*s.sin(theta))
 avg=lambda v:s.simplify(s.integrate(s.expand_trig(v),(theta,0,2*s.pi))/(2*s.pi))
 check('M1 real-field quadratic normalization',avg(field**2)==x*x+y*y)
 check('M1 real-field quartic normalization',s.expand(avg(field**4)-s.Rational(3,2)*(x*x+y*y)**2)==0)
 V=s.Rational(3,8)*r**2-s.Rational(3,2)*r+s.Rational(3,4)
 check('M1 Wick potential',s.expand(avg((field**4-6*field**2+3)/4)-V.subs(r,x*x+y*y))==0)
 expect=lambda p:sum(c*s.factorial(k[0]) for k,c in s.Poly(s.expand(p),r).terms())
 check('vacuum mean exactly zero',expect(V)==0)
 check('vacuum source norm matches owned g4',expect(V**2)==s.Rational(9,16))
 check('M1 stronger radial potential bound',s.expand(V+s.Rational(3,4)-s.Rational(3,8)*(r-2)**2)==0)
 gauss=s.exp(-(x*x+y*y)/2)
 Hgauss=-(s.diff(gauss,x,2)+s.diff(gauss,y,2))/2+(s.Rational(3,8)*(x*x+y*y)**2-x*x-y*y-s.Rational(1,4))*gauss
 check('full M1 differential operator on vacuum',s.simplify(Hgauss-V.subs(r,x*x+y*y)*gauss)==0)
 for k in (1,2,3,4):
  check(f'mode count k{k}',len(range(-k+1,k))==2*k-1)
  check(f'frequency lower comparison k{k}',all(k*k-l*l>=k*(k-abs(l)) for l in range(-k+1,k)))
 # Finite algebra control of an arbitrary full-block identity, not a physical cutoff.
 A=s.Matrix([[2,1],[1,3]]);g=s.Matrix([1,2]);H=s.zeros(3);H[1:,1:]=A;H[1:,0]=g;H[0,1:]=g.T
 v=(A-s.I*s.eye(2)).inv()*g;sig=(g.T*v)[0];B=s.simplify((v.conjugate().T*v)[0]);a=s.simplify(1/(-s.I-sig));R=(H-s.I*s.eye(3)).inv();vac=s.Matrix([1,0,0]);u=R*vac
 check('full block vacuum resolvent',s.simplify(u-a*s.Matrix([1,-v[0],-v[1]]))==s.zeros(3,1))
 check('source norm equals imaginary self-energy',s.simplify(s.im(sig)-B)==0)
 check('full response norm retains hidden weight',s.simplify((u.conjugate().T*u)[0]-s.conjugate(a)*a*(1+B))==0)
 check('imaginary resolvent identity',s.simplify((u.conjugate().T*u)[0]-s.im(a))==0)
 check('vacuum response upper bound',s.simplify(s.conjugate(a)*a*(1+B))<=1/(1+B))
 check('planted hidden-weight omission rejected',s.simplify((u.conjugate().T*u)[0]-s.conjugate(a)*a)!=0)
 deps=['explorations/conditional-build/lc-wick-domain-2026-12-15.md','explorations/conditional-build/lc-four-particle-2026-12-18.md','explorations/conditional-build/lc-channel-return-2026-12-19.md','lab/process/lc-full-cutoff-preregistration-2026-12-19.json']
 return dict(id='lc-full-cutoff-2026-12-19',checks_passed=len(checks),checks=checks,owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},M1_potential=str(V),M1_vacuum_source_norm_squared='9/16',class_covered='All occupation sectors at finite momentum cutoff; native transfer and infinite limit UNDETERMINED',proof_ceiling='Infinite-dimensional form construction in owner proof, not certified by finite block controls')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=build();assert a.write or a.verify
 if a.write:OUT.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(d['checks_passed'],'exact full-cutoff controls PASS')
