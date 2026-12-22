"""Exact controls accompanying the written bounded-index harmonic inverse proof."""
from pathlib import Path
import argparse,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 z,l=s.symbols('z lambda');q=s.symbols('q',positive=True);m=s.symbols('m',integer=True,positive=True)
 f=1+2*z+3*z**2+4*z**3+5*z**4
 ck('normalized derivative jet coefficient',(s.diff(f,z,3)/s.factorial(3)).subs(z,0)==4)
 ck('jet derivative includes next factorial factor',all(s.simplify(s.diff(s.diff(f,z,k)/s.factorial(k),z)-(k+1)*s.diff(f,z,k+1)/s.factorial(k+1))==0 for k in range(4)))
 ck('normal family geometric majorant',s.simplify(sum(q**k for k in range(6))-(1-q**6)/(1-q))==0)
 ck('uniform disk cover squared radius',s.Rational(1,4)**2+s.Rational(1,4)**2<s.Rational(1,2)**2)
 a=s.Rational(1,10);b=s.Rational(1,5);poly=(z-a)**2*(z+b)
 ck('factorization retains multiplicity',s.expand(s.factor(poly)-(z-a)**2*(z+b))==0)
 ck('center modulus factors exactly',abs(poly.subs(z,0))==a*a*b)
 ck('minimum zero distance power is valid',abs(poly.subs(z,0))>=a**3)
 x=s.symbols('x',positive=True)
 ck('wrong zero exponent fails near multiple zero',s.limit(x**3/x**2,x,0)==0)
 ck('dropping zero-neighborhood factor fails',poly.subs(z,a)==0)
 j,eps,v=s.symbols('j epsilon v',positive=True)
 ck('imaginary sample distance scales by j',s.expand((j*(v+eps/j)-j*v)**2)==eps**2)
 ck('interval width includes inverse harmonic factor',s.simplify((v+eps/j)-(v-eps/j))==2*eps/j)
 count=(1+j)**2
 ck('quadratic-count algebra',s.expand((count/j)*j)==1+2*j+j*j)
 geom=q/(1-q)
 ck('summable j qj formula',s.simplify(q*s.diff(geom,q)-q/(1-q)**2)==0)
 tail=q**m*(m-(m-1)*q)/(1-q)**2
 ck('bad-set tail recursion exact',s.simplify(tail-tail.subs(m,m+1)-m*q**m)==0)
 ck('tail tends to zero at a fixed geometric ratio',s.limit(tail.subs(q,s.Rational(1,2)),m,s.oo)==0)
 ck('particular clock can hit every zero',all(s.sinh(s.pi*s.I*k)==0 for k in range(1,7)))
 ck('one quadratic-irrational sample differs from integer four',s.simplify((s.sqrt(2)*3)**2-4**2)==2)
 ck('quadratic irrational distance identity',s.simplify((s.sqrt(2)*j-v)*(s.sqrt(2)*j+v)-(2*j*j-v*v))==0)
 # Matrix controls: determinant nonvanishing alone says nothing quantitative.
 A=s.Matrix([[1,l,l*l],[0,1,l],[l,0,1]])
 ck('adjugate two-sided inverse identity',s.simplify(A*A.adjugate()-A.det()*s.eye(3))==s.zeros(3) and s.simplify(A.adjugate()*A-A.det()*s.eye(3))==s.zeros(3))
 volume=s.symbols('volume',positive=True)
 ck('raw output inverse uses reciprocal volume',s.simplify((volume*A).inv()-A.inv()/volume)==s.zeros(3))
 ck('determinant volume power is dimension',s.expand((volume*A).det()-volume**3*A.det())==0)
 ck('wrong extra normalization rejected',s.simplify((volume*A)*(volume*A.inv())-s.eye(3))!=s.zeros(3))
 small=s.symbols('small',positive=True)
 ck('unit determinant does not bound inverse',s.diag(small,1/small).det()==1 and s.diag(small,1/small).inv()[0,0]==1/small)
 # Existing finite lift only adds rational growth once poles are avoided.
 J=s.Matrix([[1+l,1],[0,2-l]])
 ck('lift poles form finite set',s.solve(J.det(),l)==[-1,2])
 ck('lift inverse rational',all(v.is_rational_function(l)for v in J.inv()))
 ck('harmonic lift inversion is not automatic',J.subs(l,2).det()==0)
 h=s.symbols('h',positive=True)
 ck('old extra h changes the right inverse',s.simplify(h*A*A.inv()-s.eye(3))!=s.zeros(3))
 # Explicit analytic coefficient margin and failure of same-space inference.
 beta,T,omega,sigma=s.symbols('beta T omega sigma',positive=True)
 ck('frequency width margin accounts for character',s.simplify(s.exp((beta+omega*T)*j)*s.exp(-sigma*j)-s.exp(-(sigma-beta-omega*T)*j))==0)
 ck('positive margin absorbs polynomial growth',s.limit((1+j)**3*s.exp(-eps*j),j,s.oo)==0)
 ck('zero margin leaves polynomial loss',s.limit((1+j)**3,j,s.oo)==s.oo)
 ck('smaller input width does not bound correction',s.limit(s.exp(eps*j),j,s.oo)==s.oo)
 n=s.symbols('n',integer=True,positive=True);c=s.symbols('c',positive=True)
 exponent=n*(n+1)/2-1
 ck('repeated exponential inverse cost accumulates quadratically',s.simplify(exponent-exponent.subs(n,n-1))==n)
 ck('countercontrol first coefficient normalized',exponent.subs(n,1)==0)
 ck('countercontrol has zero amplitude radius',s.limit(exponent/n,n,s.oo)==s.oo)
 ck('nonzero harmonics omit a possible zero-mode root',(l*s.exp(l)).subs(l,0)==0)
 ck('real polynomial response has paired conjugate harmonics',s.simplify(s.conjugate(A.subs(l,s.I*j))-A.subs(l,-s.I*j))==s.zeros(3))
 deps=['lab/process/d2-harmonic-inverse-preregistration-2026-12-21.json','explorations/conditional-build/d2-radial-closure-2026-12-21.md','lab/process/d2-radial-closure-certificates.json','explorations/conditional-build/d2-tensor-response-2026-12-21.md','explorations/conditional-build/d2-tensor-lift-2026-12-21.md','explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md','explorations/conditional-build/d2-common-harmonics-2026-12-21.md']
 ck('B490 premise certificate exists and matches result',json.loads((ROOT/'lab/process/d2-radial-closure-certificates.json').read_text())['outcome']=='ESTABLISHED')
 assert len(checks)<=40
 return dict(id='d2-harmonic-inverse-2026-12-21',outcome='ESTABLISHED',check_count=len(checks),checks=checks,scope='Exact controls for the written complex-analysis and native-lift proof; no numerical native inverse constants, spectral sampling or nonlinear convergence.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();d=run();p=ROOT/'lab/process/d2-harmonic-inverse-certificates.json'
 if args.write:p.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(p.read_text())==d,'certificate drift'
 print(json.dumps({k:d[k]for k in ['outcome','check_count']}))
