#!/usr/bin/env python3
"""Standard finite gyroscopic and Lorentz-oscillator controls, not GU simulations."""
import sympy as s
l,g,O,w,f,a=s.symbols('lambda gamma Omega omega f omega0',real=True)
J=s.Matrix([[0,-1],[1,0]]); I=s.eye(2); Z=s.zeros(2)
A=Z.row_join(I).col_join(I.row_join(-2*O*J-g*I))
H=s.diag(-1,-1,1,1)
checks=[]
def ck(name,truth):
    assert truth,name
    checks.append(name)
p=s.expand(A.charpoly(l).as_expr())
# charpoly uses its own symbol assumptions: substitute by name.
p=p.subs(next(x for x in p.free_symbols if x.name=='lambda'),l)
expected=(l*l+g*l-1)**2+4*O*O*l*l
ck('characteristic polynomial',s.expand(p-expected)==0)
ck('energy derivative',s.simplify(A.T*H+H*A)==s.diag(0,0,-2*g,-2*g))
ck('indefinite energy',list(H.diagonal()).count(-1)==2 and list(H.diagonal()).count(1)==2)
p0=s.expand(p.subs({O:s.Rational(5,4),g:0}))
ck('distinct imaginary factorization',s.expand(p0-(l*l+4)*(l*l+s.Rational(1,4)))==0)
ck('removed gyroscope loses stability',s.expand(p.subs({O:0,g:0})-(l*l-1)**2)==0)
p1=s.Poly(p.subs({O:s.Rational(5,4),g:1}),l)
a4,a3,a2,a1,a0=p1.all_coeffs()
b1=s.cancel((a3*a2-a4*a1)/a3);c1=s.cancel((b1*a1-a3*a0)/b1)
col=[a4,a3,b1,c1,a0]
ck('exact Routh column',col==[1,2,s.Rational(25,4),-s.Rational(58,25),1])
ck('two Routh sign changes',sum(s.sign(x)!=s.sign(y) for x,y in zip(col,col[1:]))==2)
rate=-s.diff(p,g)/s.diff(p,l)
ck('slow pair damping sensitivity',s.simplify(rate.subs({O:s.Rational(5,4),g:0,l:s.I/2}))==s.Rational(1,3))
ck('fast pair damping sensitivity',s.simplify(rate.subs({O:s.Rational(5,4),g:0,l:2*s.I}))==-s.Rational(4,3))
ck('wrong energy sign rejected',s.simplify(A.subs(g,0).T+A.subs(g,0))!=s.zeros(4))
eps=1+f/(a*a-w*w)
b=s.factor(s.diff(w*eps,w))
ck('Brillouin derivative identity',s.simplify(b-(1+f*(a*a+w*w)/(a*a-w*w)**2))==0)
ck('negative constitutive coefficient',s.simplify(eps.subs({a:1,f:3,w:s.sqrt(2)}))==-2)
ck('positive dispersive coefficient',s.simplify(b.subs({a:1,f:3,w:s.sqrt(2)}))==10)
ck('nondispersive substitution rejected',s.simplify(b-eps)!=0)
ck('zero oscillator strength vacuum control',s.simplify(b.subs(f,0))==1)
print('PASS',len(checks),'exact reference checks')
