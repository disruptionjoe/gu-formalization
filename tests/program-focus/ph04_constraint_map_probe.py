"""Exact known controls for PH04; no native CW-to-ADM map is assumed."""
from pathlib import Path
import json
import sympy as s
eta=s.diag(-1,1,1,1)
def E(i,j):
 a=s.zeros(4);a[i,j]=1;a[j,i]=1;return a
def G(h,k):return s.trace(eta*h*eta*k)-s.trace(eta*h)*s.trace(eta*k)/2
checks=[]
def check(name,ok):
 assert ok,name
 checks.append(name)
shift=[E(0,i)for i in range(1,4)]
tracefree=[s.diag(3,1,1,1),s.diag(0,1,-1,0),s.diag(0,1,1,-2),E(1,2),E(1,3),E(2,3)]
basis=shift+[eta]+tracefree
B=s.Matrix([[G(h,k)for k in basis]for h in basis])
check('K95 adapted Gram',B==s.diag(-2,-2,-2,-4,12,2,6,2,2,2))
check('basis spans Sym2 R4',s.Matrix.hstack(*[s.Matrix(h).reshape(16,1)for h in basis]).rank()==10)
check('trace conformal norm',G(eta,eta)==-4)
check('traceless orthogonality',all(s.trace(eta*h)==0 and G(eta,h)==0 for h in shift+tracefree))
check('K95 inertia',(sum(int(bool(x>0)) for x in B.diagonal()),sum(int(bool(x<0)) for x in B.diagonal()))==(6,4))
check('relative sign K77 fibre inertia',(sum(int(bool(x>0)) for x in (-B).diagonal()),sum(int(bool(x<0)) for x in (-B).diagonal()))==(4,6))
check('lapse coordinate norm positive',G(E(0,0),E(0,0))==s.Rational(1,2))
check('lapse not trace orthogonal',G(eta,E(0,0))==1)
k=s.symbols('k',real=True,nonzero=True)
h=s.symbols('h11 h22 h33 h12 h13 h23');p=s.symbols('p11 p22 p33 p12 p13 p23')
H=k*k*(h[1]+h[2]);mom=[-2*s.I*k*p[i]for i in [0,3,4]]
C=s.Matrix([H]+mom).jacobian(h+p)
check('flat ADM constraint rank',C.rank()==4)
check('flat ADM kernel dimension',len(C.nullspace())==8)
TT=s.Matrix([0,1,-1,0,0,0]+[0]*6)
check('nonzero TT geometry admitted',C*TT==s.zeros(4,1))
conf=s.Matrix([1,1,1,0,0,0]+[0]*6)
check('spatial conformal control is constrained',C*conf==s.Matrix([2*k*k,0,0,0]))
pi=s.Matrix([0]*6+[1,0,0,0,0,0])
check('momentum matters independently of metric',C*pi==s.Matrix([0,-2*s.I*k,0,0]))
check('zero geometry and momentum admitted',C*s.zeros(12,1)==s.zeros(4,1))
# Geometric tangent data alone cannot distinguish these two canonical datasets.
check('same metric distinct ADM admission',pi[:6]==[0]*6 and C*pi!=s.zeros(4,1))
print(json.dumps({'status':'PASS','checks':checks,'count':len(checks),'K95_fibre_gram':str(B.diagonal()),'relative_flip_fibre_gram':str((-B).diagonal()),'ADM_constraint_symbol':str(C),'scope':'Known fibre/ADM controls only; no CW-to-canonical bridge, no K77 dynamics port.'},indent=2))
