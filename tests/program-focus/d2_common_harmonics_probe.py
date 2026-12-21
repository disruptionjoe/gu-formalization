"""Exact finite controls for the common-domain harmonic argument, not a CK formalization."""
from pathlib import Path
import argparse,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-common-harmonics-certificates.json'
def run():
 checks=[]
 def ck(n,c):
  assert bool(c),n
  checks.append(n)
 old=json.loads((ROOT/'lab/process/d2-temporal-response-certificates.json').read_text())
 M=s.Matrix([[s.Rational(v)for v in row]for row in old['matrix']]);minor=M.extract(old['minor_rows'],old['pivot_columns'])
 det=minor.det();ck('replay owned ten-column minor',det==s.Rational(2652950875,262144))
 ck('same rho-normal seed columns',all(x[0]==0 for x in old['pivot_labels']))
 z,w=s.symbols('z w',real=True);j=s.symbols('j',positive=True,integer=True)
 weighted=s.diag(*([z**3]*6+[z]*4))*minor
 ck('mixed row degrees give22',s.expand(weighted.det()-det*z**22)==0)
 ck('imaginary harmonic leading coefficient',s.expand((s.I*j*w)**22+j**22*w**22)==0)
 ck('no zero-frequency determinant inference',weighted.subs(z,0).det()==0)
 for n in [1,2,3,7]:ck('nonzero harmonic rescaling '+str(n),(s.I*n)**22==-n**22)
 # Normalized fixed-ball substitution in one dimension, independently integrated.
 y,R=s.symbols('y R',real=True);poly=1+2*y+3*y*y+5*y**4
 raw=s.integrate(poly,(y,-R,R))/(2*R);pull=s.integrate(poly.subs(y,R*z),(z,-1,1))/2
 ck('fixed-domain normalized pullback',s.simplify(raw-pull)==0)
 ck('normalized radius limit',s.limit(raw,R,0)==poly.subs(y,0))
 a,b=s.symbols('a b',real=True);ck('complex modulus real analytic',s.expand((a+s.I*b)*(a-s.I*b))==a*a+b*b)
 Q=s.Matrix([[2,1],[0,3]]);vec=s.Matrix([a,b]);ck('finite response right inverse',Q*(Q.inv()*vec)==vec)
 ck('correction sign',vec+Q*(-Q.inv()*vec)==s.zeros(2,1))
 vol=s.symbols('vol',positive=True)
 ck('raw integrated inverse retains volume',s.simplify((vol*Q)*((vol*Q).inv()*vec)-vec)==s.zeros(2,1))
 ck('omitted volume changes residual',s.simplify((vol*Q)*(Q.inv()*vec)-vol*vec)==s.zeros(2,1) and vol*vec!=vec)
 # Small forward map can have a disastrously large inverse.
 for n in [1,2,4]:
  q=s.exp(-n*n);ck('small inverse multiplier '+str(n),s.simplify(q*s.exp(n*n))==1)
 ck('analytic residual becomes growing correction',s.simplify(s.exp(j*j)*s.exp(-j)-s.exp(j*j-j))==0)
 ck('separate domains can shrink',s.limit(1/j,j,s.oo)==0)
 # Uncountably many nontrivial analytic functions can have zeros covering all parameters.
 p,t=s.symbols('p t');ck('uncountable exclusion countercontrol',(p-t).subs(t,p)==0 and s.diff(p-t,p)==1)
 # A finite exceptional set per harmonic is insufficient without countable Baire/analytic typing.
 ck('harmonic root pullback',(j*w-1).subs(w,1/j)==0)
 paths=['explorations/conditional-build/d2-temporal-response-2026-12-21.md','lab/process/d2-temporal-response-certificates.json','explorations/conditional-build/d2-right-multiplier-2026-12-21.md','lab/process/d2-common-harmonics-preregistration-2026-12-21.json']
 return dict(id='d2-common-harmonics-2026-12-21',checks=checks,check_count=len(checks),inherited_minor=str(det),harmonic_degree=22,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},limits='Exact finite algebraic controls only; common CK domain, analytic dependence and Baire require written proof and review. No inverse bounds or nonlinear solution.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();d=run()
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d
 print(json.dumps({'check_count':d['check_count'],'inherited_minor':d['inherited_minor'],'harmonic_degree':d['harmonic_degree']}))
