#!/usr/bin/env python3
"""Exact finite controls; continuum Fourier theorem is proved in the note."""
from pathlib import Path
import hashlib,json,sys
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def check(name, condition):
    if not bool(condition): raise AssertionError(name)
    checks.append(name)
# First-jet moments for uniform measure on a centered box, normalized to mass1.
# This is a finite moment fixture, NOT a C-infinity amplitude certificate.
h=s.Rational(1,100)
for d in (8,13):
    c=s.zeros(d,1); c[0]=10
    G=s.zeros(d+1);G[0,0]=1
    G[0,1:]=c.T;G[1:,0]=c;G[1:,1:]=c*c.T+h*h*s.eye(d)/3
    check(f'd{d} exact first moment rank',G.rank()==d+1)
    check(f'd{d} determinant',G.det()==(h*h/3)**d)
    J=s.diag(1,*([s.I]*d))*G
    check(f'd{d} complex first jet rank',J.rank()==d+1)
    check(f'd{d} right inverse',J*J.inv()==s.eye(d+1))
    # Signature-motivated 8D fixture; native reciprocal weights in 13D only.
    weights=([1,1,1,s.Rational(1,2),s.Rational(1,2),-s.Rational(1,2),-s.Rational(1,2),-s.Rational(1,4)] if d==8 else [1,1,1,s.Rational(1,2),s.Rational(1,2),s.Rational(1,2),s.Rational(1,2),s.Rational(1,6),s.Rational(1,12),-s.Rational(1,2),-s.Rational(1,2),-s.Rational(1,2),-s.Rational(1,4)])
    lower=(10-h)**2-sum(abs(w)*h*h for w in weights if w<0)
    check(f'd{d} box inside positive principal cone',lower>0)
    # Zero-width one coordinate: some first jet no longer free.
    Gthin=G.copy();Gthin[d,d]=c[d-1]**2
    check(f'd{d} thin support loses rank',Gthin.rank()==d)
# Second-order one-dimensional moments: all degrees0,1,2.
M=s.Matrix(3,3,lambda i,j:0 if (i+j)%2 else s.Rational(1,i+j+1))
check('second order moment rank',M.det()==s.Rational(4,135))
check('shrinking nonzero bandwidth retains moment determinant',s.diag(1,h,h*h).det()**2*M.det()>0)
# Polarization and discrete-frequency controls.
k=s.symbols('k',real=True)
P=s.Matrix([1,k])
check('polarized first derivative annihilator',(s.Matrix([[-k,1]])*P)[0]==0)
check('variable polarization spans values',s.Matrix.hstack(P.subs(k,1),P.subs(k,2)).det()!=0)
check('fixed polarization lacks second component',(s.Matrix([[0,1]])*s.Matrix([1,0]))[0]==0)
check('single frequency cannot span first jets',s.Matrix([1,s.I, -1]).rank()==1)
# Fixed positive nonlocal control.
a,b,r,rho=s.symbols('a b r rho',real=True)
N1=s.diag(1,-1);N2=s.Matrix([[0,1],[-1,0]]);N=a*N1+b*N2
check('negative square',N2*N2==-s.eye(2))
check('positive square',N1*N1==s.eye(2))
check('cross anticommutator',N1*N2+N2*N1==s.zeros(2))
check('cone square',N*N==(a*a-b*b)*s.eye(2))
G=s.Matrix([[1,r],[r,1]])
check('frequency symmetrizer',(G*N-N.T*G).subs(b,r*a)==s.zeros(2))
check('metric eigenvalues',G.eigenvals()=={1-r:1,1+r:1})
check('generator conserves G',(s.conjugate(s.I)*N.T*G+G*s.I*N).subs(b,r*a)==s.zeros(2))
check('conjugate pair has same metric',(G.subs(r,b/a)).subs({a:-a,b:-b},simultaneous=True)==G.subs(r,b/a))
x,y=s.symbols('x y',real=True)
form=(s.Matrix([[x,y]])*G*s.Matrix([x,y]))[0]
check('norm lower bound decomposition',s.expand(form-(1-rho)*(x*x+y*y)-((rho+r)*(x+y)**2+(rho-r)*(x-y)**2)/2)==0)
H11,H12,H22=s.symbols('H11 H12 H22',real=True);H=s.Matrix([[H11,H12],[H12,H22]])
check('local negative square forces zero trace',(H*N2-N2.T*H)[0,1]==H11+H22)
check('constant form cannot pass both',(H*N1-N1.T*H)[0,1]==-2*H12)
# Independent rational arithmetic check, not the SymPy path.
from fractions import Fraction as F
check('independent box variance',F(1,100)**2/F(3)==F(1,30000))
check('independent control cone margin',F(10)-F(1,100)>F(9))
owners=['lab/process/coupled-local-tangency-certificates.json','explorations/conditional-build/coupled-local-tangency-2026-12-08.md','explorations/conditional-build/local-positive-descent-2026-12-03.md']
result={'schema_version':1,'checks':checks,'count':len(checks),'status':'exact finite controls passed','scope':'Written Fourier/jet theorem and inherited native squares are not certified by finite samples. Box moments are finite algebra fixtures, not smooth physical states.','inherited_hashes':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in owners}}
out=ROOT/'lab/process/admission-local-jets-certificates.json'
if '--verify' in sys.argv:
    assert json.loads(out.read_text())==result,'certificate drift'
else:out.write_text(json.dumps(result,indent=2)+'\n')
print(f'{len(checks)} exact checks pass')
