"""Finite exact controls for one-map formal correction; analytic theorem is in owner."""
from pathlib import Path
import argparse,json,hashlib
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-nonlinear-domain-certificates.json'
def run():
 checks=[]
 def ck(n,v):
  assert bool(v),n
  checks.append(n)
 t,h,vol=s.symbols('tau h vol',nonzero=True);x,y=s.symbols('x y');r1,r2=s.symbols('r1 r2')
 Q=s.Matrix([[2,1],[0,3]]);r=s.Matrix([r1,r2]);D=vol*Q/h;lift=-h*(vol*Q).inv()*r
 ck('boundary response retains h and volume',s.simplify(D*lift+r)==s.zeros(2,1))
 ck('dropping h changes response',s.simplify(D*(-(vol*Q).inv()*r)+r/h)==s.zeros(2,1))
 ck('dropping volume changes response',s.simplify(D*(-h*Q.inv()*r)+vol*r)==s.zeros(2,1))
 # Exact nonlinear map with a prescribed free kernel variable; its formal repair is unique.
 # Residual F(x,y)=x+y²+xy; x(t)=-t²/(1+t), y=t.
 coeff={};poly=s.Integer(0)
 for n in range(2,9):
  old=poly;res=s.expand(poly+t*t+poly*t);rn=res.coeff(t,n);coeff[n]=-rn;poly+=coeff[n]*t**n
  ck('triangular repair order'+str(n),all(s.expand(poly+t*t+poly*t).coeff(t,k)==0 for k in range(n+1)))
  ck('prior data unchanged order'+str(n),all(s.expand(poly-old).coeff(t,k)==0 for k in range(n)))
 ck('same sequence matches analytic example',s.expand(poly-s.series(-t*t/(1+t),t,0,9).removeO())==0)
 # Noncommuting matrix product catches missing previous repairs in cubic composition.
 A=s.Matrix([[0,1],[0,0]]);B=s.Matrix([[0,0],[1,0]]);C=s.diag(1,2)
 X=t*A+t*t*B+t**3*C
 cubic=(X*X*X).applyfunc(s.expand)
 ck('ordered cubic cross terms',cubic.applyfunc(lambda z:z.coeff(t,4))==A*A*B+A*B*A+B*A*A)
 ck('noncommuting order matters',A*B!=B*A)
 # Finite harmonic support and parity from adding signed elementary weights.
 weights={0}
 for n in range(1,9):
  weights={q+e for q in weights for e in [-1,1]}
  assert weights==set(range(-n,n+1,2))
 ck('finite harmonic support and parity',True)
 lam=s.symbols('lambda');ck('positive derivative kills zero character',all((lam**k).subs(lam,0)==0 for k in range(1,5)))
 # Analytic map alone does not make a formal input converge.
 n=s.symbols('n',integer=True,positive=True)
 ck('factorial ratio diverges',s.simplify(s.factorial(n+1)/s.factorial(n))==n+1)
 ck('geometric coefficients have bounded ratio',s.simplify(3**(n+1)/3**n)==3)
 # Reconstruction need not recover all auxiliary data.
 R=s.Matrix([[1,0]]);ck('auxiliary kernel blocks necessity inference',R*s.Matrix([0,1])==s.zeros(1,1))
 # Submultiplicative weight induction control w(j)<=w1^j.
 c=s.symbols('c',positive=True);ck('weight exponent induction',s.simplify(c**n*c-c**(n+1))==0)
 ck('superexponential exceeds fixed exponential',s.limit((n*n-n*s.log(c))/n,n,s.oo)==s.oo)
 paths=['explorations/conditional-build/d2-common-harmonics-2026-12-21.md','explorations/conditional-build/d2-right-multiplier-2026-12-21.md','explorations/conditional-build/d2-higher-compatibility-2026-12-21.md','lab/process/d2-nonlinear-domain-preregistration-2026-12-21.json']
 return dict(id='d2-nonlinear-domain-2026-12-21',checks=checks,check_count=len(checks),scalar_repair_coefficients={str(k):str(v)for k,v in coeff.items()},dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},limits='Finite exact control systems, not native coefficients. Uniform nonlinear CK, analytic parameter choice and infinite formal recursion rely on written proof/review. No native convergence certificate.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();d=run()
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d
 print(json.dumps({'check_count':d['check_count'],'scalar_repair_coefficients':d['scalar_repair_coefficients']}))
