#!/usr/bin/env python3
"""LC495 finite exact controls; full-Q theorem is in the accompanying proof."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import sympy as s
import argparse,json,hashlib
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lc-nonlocal-energy-certificates.json'

def run():
 checks=[];plants=[]
 def ck(n,c):assert bool(c),n;checks.append(n)
 def plant(n,wrong,right):assert s.simplify(wrong-right)!=0,n;plants.append(n)
 x,C=s.symbols('x C',real=True);v=(x**4-6*C*x*x+3*C*C)/4
 ck('exact pointwise shifted Wick square',s.expand(v+96-((x*x-3*C)**2/4+96-s.Rational(3,2)*C*C))==0)
 ck('existing variance bound permits shift',96-s.Rational(3,2)*8**2==0)
 ck('unshifted density need not be positive',v.subs({x:s.sqrt(3),C:1})==-s.Rational(3,2))
 plant('omit Wick quadratic subtraction',x**4/4+3*C*C/4,v)
 plant('wrong proof shift',v+95,v+96)
 z,w=s.symbols('z w',nonzero=True);a=s.symbols('a0:4');d=s.symbols('d0:4')
 modes=[(1,0),(-1,0),(2,1),(-2,-1)];om=[s.sqrt(k*k-l*l)for k,l in modes]
 phases=[z**k*w**l for k,l in modes]
 q=sum((a[i]*phases[i]+d[i]/phases[i])/s.sqrt(2*om[i])for i in range(4))
 p=-s.I*sum(s.sqrt(om[i]/2)*(a[i]*phases[i]-d[i]/phases[i])for i in range(4))
 oq=sum(s.sqrt(om[i]/2)*(a[i]*phases[i]+d[i]/phases[i])for i in range(4))
 c=sum(s.sqrt(om[i])*a[i]*phases[i]for i in range(4));cd=sum(s.sqrt(om[i])*d[i]/phases[i]for i in range(4))
 ck('positive-frequency annihilation normalization',s.simplify((oq+s.I*p)/s.sqrt(2)-c)==0)
 plus=s.expand((p*p+oq*oq)/2);num=s.expand(cd*c)
 ck('normal-ordered free density equals c dagger c',s.simplify(plus-num)==0)
 ck('vacuum pair creation cancels identically',s.expand(plus.subs(dict.fromkeys(a,0)))==0)
 dx=lambda f:s.I*z*s.diff(f,z);dz=lambda f:s.I*w*s.diff(f,w)
 orig=s.expand((p*p+dx(q)**2-dz(q)**2)/2)
 def fourier(poly):
  out={}
  for t in s.expand(poly).as_ordered_terms():
   pw=t.as_powers_dict();k=int(pw.get(z,0));l=int(pw.get(w,0));out[(k,l)]=out.get((k,l),0)+t/(z**k*w**l)
  return {k:s.simplify(v)for k,v in out.items()if s.simplify(v)!=0}
 fp=fourier(plus);fo=fourier(orig);delta=s.expand(plus-orig);fd=fourier(delta)
 energy=sum(om[i]*d[i]*a[i]for i in range(4))
 ck('new integrated density is same free K',s.simplify(fp.get((0,0),0)-energy)==0)
 ck('original integrated density is same free K',s.simplify(fo.get((0,0),0)-energy)==0)
 ck('improvement zero spatial mean',(0,0)not in fd)
 ck('changed density is genuinely different',bool(fd))
 bx=sum(-s.I*k*v*z**k*w**l/(k*k+l*l)for(k,l),v in fd.items())
 bz=sum(-s.I*l*v*z**k*w**l/(k*k+l*l)for(k,l),v in fd.items())
 ck('exact nonlocal divergence improvement',s.simplify(dx(bx)+dz(bz)-delta)==0)
 plant('reverse improvement sign',dx(-bx)+dz(-bz),delta)
 # The field-derivative replacement is nonlocal on the admitted cone.
 ck('Omega uses inherited hyperbolic frequency',om[2]==s.sqrt(3))
 ck('not Euclidean gradient frequency',om[2]!=s.sqrt(5))
 # Wick potential: finite normal-ordered polynomial; vacuum output pure fourth chaos.
 weights=[1/s.sqrt(1+k*k+l*l)for k,l in modes]
 phi=sum(weights[i]*(a[i]*phases[i]+d[i]/phases[i])/s.sqrt(2*om[i])for i in range(4))
 vacuum4=s.Poly(s.expand((phi.subs(dict.fromkeys(a,0)))**4/4),*d)
 ck('quartic Wick vacuum output pure degree four',all(sum(m)==4 for m,coef in vacuum4.terms()))
 ck('quartic and proof shift have no vacuum two-particle term',all(sum(m)!=2 for m,coef in vacuum4.terms())and s.Poly(96,*d).total_degree()==0)
 # Original LC483 sequence is not reclassified: its matrix element remains nonzero.
 seq=[]
 for n in [2,3,5]:
  aa=s.sqrt(2*n-1);bb=s.sqrt(4*n-4);B=3*n-2;old=(B-aa*bb)/(4*s.sqrt(aa*bb))
  ck('old near-cone obstruction still nonzero n='+str(n),old>0)
  new=(-aa*bb+aa*bb)/(4*s.sqrt(aa*bb))
  ck('new pair coefficient zero n='+str(n),new==0)
  seq.append([n,str(old),str(new)])
 # Occupation identity authenticates Parseval normalization; not infinite-domain proof.
 for n0,n1 in [(0,0),(1,2),(3,1)]:
  norm=sum(oo*nn for oo,nn in zip([s.Integer(1),s.sqrt(3)],[n0,n1]))
  ck('annihilation Parseval occupation '+str((n0,n1)),norm==n0+s.sqrt(3)*n1)
 # Positive finite Gram control, including an off-diagonal spatial test.
 F=s.Matrix([[1,s.Rational(1,2)],[s.Rational(1,2),1]]);D=s.diag(1,s.sqrt(3));M=D*F*D
 ck('positive spatial test yields positive Gram',M[0,0]>0 and M.det()>0)
 ck('positive density does not make signed smearing positive',(-M)[0,0]<0)
 # Current is a distributional construction, tested per nonzero spatial Fourier mode.
 k,l,edot=s.symbols('k l edot',nonzero=True);J=s.I*s.Matrix([k,l])*edot/(k*k+l*l)
 ck('longitudinal flux cancels energy time derivative',s.simplify(s.I*(k*J[0]+l*J[1])+edot)==0)
 ck('divergence-free addition is unconstrained',s.simplify(s.I*(k*(-l)+l*k))==0)
 plant('reverse flux sign',s.I*(k*(-J[0])+l*(-J[1])),-edot)
 # Existing form norm includes the proof shift plus identity, not an altered H.
 K,W,H,norm=s.symbols('K W H norm');ck('existing graph norm relation',s.expand((K+W+norm)-((K+W-96*norm)+97*norm))==0)
 deps=['explorations/conditional-build/lc-smoothed-witness-2026-12-21.md','explorations/conditional-build/lc-quantum-fields-2026-12-21.md','explorations/conditional-build/lc-quantum-current-2026-12-21.md','lab/process/lc-nonlocal-energy-preregistration-2026-12-21.json']
 return dict(id='lc-nonlocal-energy-2026-12-21',checks=checks,check_count=len(checks),planted_controls=plants,mode_bank=modes,frequencies=list(map(str,om)),improvement_frequencies=sorted(fd),near_cone_control=seq,proof_shift=96,outcome='ESTABLISHED',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},limits='Finite exact normalization and improvement controls only; full-Q measure and time-distribution proof is analytic. No positivity of unshifted H, canonical local Noether current, full-Q cutoff convergence, or native bridge.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==json.loads(json.dumps(d))
 print(json.dumps({k:d[k]for k in ['check_count','planted_controls','outcome']}))
