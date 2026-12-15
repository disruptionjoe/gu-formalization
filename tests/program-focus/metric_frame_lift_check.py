"""Reference coordinate algebra only; no GU state, gauge or free-fall result."""
import sympy as s
v=s.Matrix(s.symbols('v1:4',real=True)); eta=s.diag(-1,1,1,1)
B=s.eye(4)
for i in range(3): B[i+1,0]=v[i]
g=B.T*eta*B
expected=s.eye(4); expected[0,0]=-1+(v.T*v)[0]
for i in range(3): expected[0,i+1]=expected[i+1,0]=v[i]
assert s.simplify(g-expected)==s.zeros(4)
assert s.simplify(g.det())==-1
D=s.zeros(4)
for i in range(3): D[i+1,0]=-v[i]
lift=-D.T*eta-eta*D
z=s.symbols('z')
assert s.diff(g.subs({v[i]:z*v[i] for i in range(3)}),z).subs(z,0)==lift
assert lift.trace()==0
assert s.trace(eta*lift)==0
# Lorentz boost and compact tilt rotation are different matrices from the shear.
Y=s.zeros(4);Y[0,1]=Y[1,0]=1
X=s.zeros(4);X[0,1]=-1;X[1,0]=1
assert Y.T*eta+eta*Y==s.zeros(4)
assert X.T*eta+eta*X!=s.zeros(4)
assert D*D==s.zeros(4)  # shear exponential is I+sD, not a periodic tilt loop
# Time-dependent coordinate translation: x=x'+a(t), acceleration in Christoffel.
t=s.symbols('t',real=True);a=s.Function('a')(t);w=s.diff(a,t)
g2=s.Matrix([[-1+w*w,w],[w,1]]);inv=g2.inv();coords=[t,s.symbols('x')]
Gamma=lambda k,i,j:s.simplify(sum(inv[k,l]*(s.diff(g2[l,j],coords[i])+s.diff(g2[l,i],coords[j])-s.diff(g2[i,j],coords[l]))/2 for l in range(2)))
assert Gamma(1,0,0)==s.diff(a,t,2)
assert all(Gamma(k,i,j)==0 for k in range(2) for i in range(2) for j in range(2) if (k,i,j)!=(1,0,0))
# Planted mistakes: wrong cross-term sign and omission of quadratic g00.
assert (g-expected.subs({v[i]:-v[i] for i in range(3)}))!=s.zeros(4)
wrong=expected.copy();wrong[0,0]=-1
assert g-wrong!=s.zeros(4)
print('PASS shear metric, natural-lift sign, Lorentz/compact/shear distinction, accelerated coordinate Christoffel, two planted errors')
