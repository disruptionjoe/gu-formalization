#!/usr/bin/env python3
"""Reference connections and antiperiodic waves, not native D2 curvature."""
import sympy as s
x,y,t=s.symbols('x y t',real=True);n=s.symbols('n',integer=True)
checks=0

def eq(a,b):
    global checks
    if isinstance(a,list):assert a==b,(a,b)
    elif isinstance(a,s.MatrixBase):assert all(s.simplify(z)==0 for z in a-b),(a,b)
    else:assert s.simplify(a-b)==0,(a,b)
    checks+=1

N=s.Matrix([[0,1],[0,0]]);O=s.Matrix([[1,0]]);J=O.T;Q=s.eye(2)-J*O
Gx=N;Gy=s.zeros(2)
R=Gy.diff(x)-Gx.diff(y)+Gx*Gy-Gy*Gx
eq(R,s.zeros(2));eq(O*R*Q,s.zeros(1,2))
defect=(O.diff(x)-O*Gx)*Q
eq(defect,s.Matrix([[0,-1]]))
U=s.eye(2)-x*N;Ot=O*(s.eye(2)+x*N)
eq(U.diff(x),-Gx*U);eq(Ot*U,O)
eq(Ot.diff(x)-Ot*Gx,s.zeros(1,2))
# Descent gamma=(O Gamma-dO)J, with a reference onto moving readout.
gamma=(Ot*Gx-Ot.diff(x))*J
eq(Ot.diff(x)+gamma*Ot,Ot*Gx)
# Flat circle with real monodromy: local positive metric is not periodic.
G=s.diag(s.log(2),-s.log(2));M=s.diag(s.Rational(1,2),2)
h=s.diag(s.exp(2*x*s.log(2)),s.exp(-2*x*s.log(2)))
eq(h.diff(x),G.H*h+h*G)
eq(h.subs(x,1),s.diag(4,s.Rational(1,4)))
a,b,c,d=s.symbols('a b c d',real=True)
H=s.Matrix([[a,b+s.I*c],[b-s.I*c,d]])
res=M.H*H*M-H
eq(res,s.diag(-s.Rational(3,4)*a,3*d))
# Nontrivial -I preserves metric but has no nonzero fixed vector.
minus=-s.eye(2)
eq(minus.H*H*minus,H);eq((minus-s.eye(2)).det(),4)
eq((minus-s.eye(2)).nullspace(),[])
# Antiperiodic positive-norm waves on the flat line bundle with -1 transition.
k=n+s.Rational(1,2);psi=s.exp(s.I*k*(x-t))
eq(psi.diff(t)+psi.diff(x),0)
eq(s.expand_complex(s.exp(2*s.pi*s.I*k)),-1)
eq(s.conjugate(psi)*psi,1)
eq(s.integrate(s.conjugate(psi)*psi,(x,0,2*s.pi)),2*s.pi)
eq(s.I*psi.diff(t),-s.I*psi.diff(x))
eq(psi.diff(x),s.I*k*psi)
eq(s.integrate(s.conjugate(psi)*psi.diff(x)+s.conjugate(psi.diff(x))*psi,(x,0,2*s.pi)),0)
# False inference controls; all must fail.
claims=[defect==s.zeros(1,2),h.subs(x,1)==h.subs(x,0),
        (minus-s.eye(2)).det()==0,psi.diff(x)==0,
        s.simplify(psi.diff(t)+psi.diff(x))!=0]
assert not any(claims)
print(f'PASS {checks} exact reference checks; 5 false-inference controls rejected')
