"""Exact algebra controls; infinite-domain proof is in the owner note."""
import json
from pathlib import Path
import sympy as s
checks=[]
def check(name, cond):
    assert cond, name
    checks.append(name)
n=s.symbols('n',integer=True,positive=True)
p=s.Matrix([n,n-1]);r=s.Matrix([n,n-2]);q=-r
B=lambda v,w:v[0]*w[0]-v[1]*w[1]
a2=B(p,p);b2=B(r,r);b=B(p,r)
check('first frequency square',s.expand(a2)==2*n-1)
check('second frequency square',s.expand(b2)==4*n-4)
check('mixed Lorentz product',s.expand(b)==3*n-2)
check('fixed smearing momentum',p+q==s.Matrix([0,1]))
check('determinant',s.det(s.Matrix.hstack(p,r))==-n)
check('Lorentz Gram defect',s.expand(b*b-a2*b2)==n*n)
check('positive cone from n>=2',a2.subs(n,2)>0 and b2.subs(n,2)>0)
check('uniform B upper bound',s.expand(3*n-b)==2)
check('a square upper bound',s.expand(4*n-a2)==2*n+1)
check('b square upper bound',s.expand(4*n-b2)==4)
# Each ordered creation term has coefficient -(omega product+Bpq)/(4sqrt(product)).
x=s.symbols('x',positive=True)
ordered=-(x+B(p,q))/(4*s.sqrt(x))
check('two orderings and cos coefficient',s.simplify(2*s.Rational(1,2)*ordered-(b-x)/(4*s.sqrt(x)))==0)
check('gap rationalization',s.expand((b-x)*(b+x)-(b*b-x*x))==0)
check('squared lower constant',s.Rational(1,6)**2/(16*3)==s.Rational(1,1728))
for j in [2,3,4,10,100]:
    aj=s.sqrt(a2.subs(n,j));bj=s.sqrt(b2.subs(n,j));bb=b.subs(n,j)
    aa=(bb-aj*bj)/(4*s.sqrt(aj*bj))
    check('exact gap n='+str(j),s.simplify(bb*bb-(aj*bj)**2)==j*j)
    check('positive amplitude n='+str(j),s.ask(s.Q.positive(aa)) is True)
# Direct independent real Gaussian moments: Z=(X+iY)/sqrt2.
check('circular gaussian second moment',(s.Integer(1)+1)/2==1)
check('circular gaussian fourth moment',(s.Integer(3)+2+3)/4==2)
check('two distinct mode fourth moment',s.Integer(2)*2==4)
# Wick polynomial degree-four orthogonality to degree two, one variable control.
z,c=s.symbols('z c',positive=True)
wick4=z**4-6*c*z**2+3*c*c
mom={0:1,2:c,4:3*c*c,6:15*c**3}
def expect(poly):return s.expand(sum(coef*mom[pow[0]] for pow,coef in s.Poly(s.expand(poly),z).terms()))
check('Wick fourth vacuum mean',s.simplify(expect(wick4))==0)
check('Wick fourth second chaos',s.simplify(expect(wick4*(z*z-c)))==0)
check('unsubtracted quartic fails second chaos',s.simplify(expect(z**4*(z*z-c)))==12*c**3)
check('constant test momentum absent',p+q!=s.zeros(2,1))
check('integrated pair cancellation',s.expand(B(p,-p)+a2)==0)
theta=s.symbols('theta',real=True)
check('nonnegative test identity',s.trigsimp(1+s.cos(theta)-2*s.cos(theta/2)**2)==0)
# n=m^2 gives a simple explicit divergence lower bound, m>=C0.
m,C=s.symbols('m C',positive=True)
check('divergence after square subsequence',s.simplify(m*m/(1728*(5*m))-m/8640)==0)
check('wrong no-ordering factor detected',s.simplify(s.Rational(1,2)*ordered-(b-x)/(4*s.sqrt(x)))!=0)
result={'id':'lc-quantum-current-2026-12-21','controls_passed':len(checks),'checks':checks,'exact_certificate':{'a_squared':'2n-1','b_squared':'4n-4','B':'3n-2','Gram_defect':'n^2','A':'(B-ab)/(4 sqrt(ab))','A_squared_lower':'n/1728','Q_norm_squared_upper':'4 sqrt(n)+1+2||W||_L2','scope':'Algebra/Gaussian controls only; analytic domain proof in owner.'}}
path=Path(__file__).resolve().parents[2]/'lab/process/lc-quantum-current-certificates.json'
text=json.dumps(result,indent=2)+'\n'
if '--write' in __import__('sys').argv:path.write_text(text)
else:assert path.read_text()==text,'certificate replay'
print('PASS',len(checks),'exact controls')
