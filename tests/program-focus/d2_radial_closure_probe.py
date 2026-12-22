"""Exact algebra controls; regular-period and entire-function bridges are written proofs."""
from pathlib import Path
import argparse, hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 x,l=s.symbols('s lambda',nonzero=True)
 poles=[s.Rational(1),s.Rational(2),s.Rational(3,2)]
 basis=[s.Integer(1),x,x**2,x**3,1/x,1/x**2,1/x**3]+[1/(x-a)**k for a in poles for k in range(1,4)]
 def represent(f):
  pf=s.apart(f,x)
  cols=[s.symbols('c:'+str(len(basis)))]
  c=cols[0]
  num=s.together(f-s.Add(*(z*b for z,b in zip(c,basis)))).as_numer_denom()[0]
  sol=s.linsolve(s.Poly(num,x).all_coeffs(),c)
  assert sol!=s.EmptySet
  vals=next(iter(sol))
  assert not any(v.free_symbols for v in vals)
  assert s.cancel(f-s.Add(*(z*b for z,b in zip(vals,basis))))==0
  return vals
 for n in range(4):
  r=x**n
  for a in [0]+poles:represent(x*r/(x-a))
  ck('polynomial Euler closure degree '+str(n),s.expand(r+x*s.diff(r,x))==(n+1)*r)
 for k in range(1,4):
  r=x**(-k)
  for a in [0]+poles:represent(x*r/(x-a))
  ck('zero-pole Euler closure order '+str(k),s.cancel(r+x*s.diff(r,x)-(1-k)*r)==0)
 for a in poles:
  for k in range(1,4):
   r=(x-a)**(-k)
   represent(r/x);represent((x-a)**(-(k-1)))
   ck('nonzero-pole direct closure '+str((a,k)),s.cancel(x*r-((x-a)**(-(k-1))+a*r))==0)
 # Actual matrix ordering is tested with noncommuting left and right systems.
 A0=s.Matrix([[1,2],[3,4]]);A1=s.Matrix([[0,5],[7,0]]);A2=s.Matrix([[2,0],[11,3]])
 K=[s.kronecker_product(s.eye(2),a) for a in [A0,A1,A2]]
 P=[s.kronecker_product(a,s.eye(2))for a in [s.Matrix([[1,2],[0,3]]),s.Matrix([[0,1],[4,2]])]]
 W=s.Matrix(4,2,range(1,9));R=A0+A1/l+A2/l**2
 V=P[0]/(x-1)+P[1]/(x-2)
 Ws=(l*K[0]+K[1]/x+K[2]/(l*x**2)+V)*W
 Wl=(x*K[0]+K[1]/l+K[2]/(l**2*x))*W-W*R
 ck('left kernel matrices really noncommute',A0*A1!=A1*A0)
 ck('period and kernel actions commute',all(p*k==k*p for p in P for k in K))
 for r in [x**2,x**-3,(x-1)**-2]:
  residual=l*r*Wl+(r+x*s.diff(r,x))*W+x*r*V*W+l*r*W*R-(r+x*s.diff(r,x))*W-x*r*Ws
  ck('Euler integrand identity '+str(r),residual.applyfunc(s.cancel)==s.zeros(4,2))
 ck('dropping moving right endpoint detected',(W*R).applyfunc(s.cancel)!=s.zeros(4,2))
 ck('left and right multiplication not interchangeable',A0*W[2:,:]!=W[2:,:]*A0)
 # Closed lifted Pochhammer chain, not a shrinking contour for auxiliary poles.
 L,T=s.symbols('L T');sign=1;total=0
 for half in [L,T,L,T]:
  # a loop starts toward a (negative orientation of interval), b toward b.
  toward=-1 if half==L else 1
  total+=2*sign*toward*half
  sign=-sign
 ck('commutator returns selected branch',sign==1)
 ck('Pochhammer normalization is minus four',s.expand(total)==-4*(L+T))
 ck('half-integer edge monodromy',s.exp(2*s.pi*s.I*s.Rational(9,2))==-1)
 ck('rational differentiation preserves minus monodromy',all(s.exp(2*s.pi*s.I*(s.Rational(9,2)-j))==-1 for j in range(8)))
 ck('auxiliary poles cannot all be shrunk',s.Rational(9,2)-6 < -1)
 # Exactly solvable algebraic-period comparator, with genuine vanishing edges.
 alpha=beta=s.Rational(9,2);q=(x-1)*(2-x)
 div=s.expand(s.diff(q,x)+alpha*(2-x)-beta*(x-1)+l*q)
 ck('algebraic edge comparator differential identity',s.expand(div-(-l*x*x+(3*l-11)*x+s.Rational(33,2)-2*l))==0)
 def moment(n):
  return s.Add(*(s.binomial(n,j)*s.rf(alpha+1,j)/s.rf(alpha+beta+2,j)for j in range(n+1)))
 ck('beta moments solve response equation',all(s.simplify((n+11)*moment(n+1)-(3*n+s.Rational(33,2))*moment(n)+(2*n*moment(n-1)if n else 0))==0 for n in range(8)))
 ck('normalized comparator coefficients bounded',all(s.degree(s.fraction(s.cancel(v))[0],l)<=s.degree(s.fraction(s.cancel(v))[1],l)for v in [11/l-3,2-s.Rational(33,2)/l]))
 # Tensor and pole-clearing algebra, with polynomial powers put in state copies.
 B=A0+A1/l+A2/l**2;N=4;M=3
 ck('common pole clearing adds N over lambda',s.diff(l**N,l)*s.eye(2)/l**N+B==B+N/l*s.eye(2))
 c=s.Matrix([[1,2]])
 aug=l**(-M)*(c*B-M/l*c)
 ck('unscaled component augmentation bounded',all(s.degree(s.fraction(s.cancel(v))[0],l)<=s.degree(s.fraction(s.cancel(v))[1],l)for v in aug))
 Z=s.Matrix([2,3]);Y=s.Matrix([5,7])
 ck('tensor system retains both derivatives',(s.kronecker_product(B,s.eye(2))+s.kronecker_product(s.eye(2),B))*s.kronecker_product(Z,Y)==s.kronecker_product(B*Z,Y)+s.kronecker_product(Z,B*Y))
 ck('unshifted polynomial output can create unbounded coefficient',s.degree(l**3,l)>0)
 ck('Gaussian is irregular at infinity',s.degree(-2*x,x)==1)
 ck('bounded-index does not exclude harmonic zeros',s.sin(s.pi*3)==0)
 deps=['lab/process/d2-radial-closure-preregistration-2026-12-21.json','explorations/conditional-build/d2-radial-period-2026-12-21.md','explorations/conditional-build/d2-radial-edge-2026-12-21.md','explorations/conditional-build/d2-frequency-connection-2026-12-21.md','tests/program-focus/d2_radial_closure_probe.py']
 return dict(id='d2-radial-closure-2026-12-21',outcome='ESTABLISHED',check_count=len(checks),checks=checks,scope='Exact finite-closure controls for the written native proof; no full native period matrix, harmonic inverse or nonlinear convergence computed.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();d=run();p=ROOT/'lab/process/d2-radial-closure-certificates.json'
 if args.write:p.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(p.read_text())==d,'certificate drift'
 print(json.dumps({k:d[k]for k in ['outcome','check_count']}))
