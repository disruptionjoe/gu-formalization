"""Exact T3 comparator checks; no native evolution or physical quotient claim.
Run with the repository's SymPy dependency. No files are written.
"""
import sympy as s

pairs = [(i, j) for i in range(4) for j in range(i, 4)]
basis = []
for i, j in pairs:
    h = s.zeros(4)
    h[i, j] = h[j, i] = 1
    basis.append(h)

def vec(h):
    return s.Matrix([h[i, j] for i, j in pairs])

def gram(g, alpha=s.Rational(1, 2)):
    inv = g.inv()
    return s.Matrix(10, 10, lambda i, j:
        s.trace(inv*basis[i]*inv*basis[j])
        - alpha*s.trace(inv*basis[i])*s.trace(inv*basis[j]))

def gauge(k):
    return s.Matrix.hstack(*[vec(k*e.T+e*k.T) for e in s.eye(4).columnspace()])

checks = []
def check(name, condition):
    assert condition, name
    checks.append(name)

eta = s.diag(-1, 1, 1, 1)
k = s.Matrix(s.symbols('k0:4', real=True))
a = s.symbols('alpha', real=True)
B = gauge(k)
q = (k.T*eta*k)[0]
expected = 2*q*eta+(2-4*a)*(eta*k)*(eta*k).T
check('symbolic trace coefficient identity', s.simplify(B.T*gram(eta,a)*B-expected)==s.zeros(4))
G = gram(eta)
check('ambient inertia 6,4', sum(v for ev,v in G.eigenvals().items() if ev>0)==6 and sum(v for ev,v in G.eigenvals().items() if ev<0)==4)
nullk = s.Matrix([1,1,0,0]); N = gauge(nullk)
check('nonzero null gauge image rank four', N.rank()==4)
check('null plane is totally null', N.T*G*N==s.zeros(4))
P = s.Matrix.hstack(*(N.T*G).nullspace())
check('orthogonal complement dimension six', P.cols==6)
h1 = s.diag(0,0,1,-1); h2 = s.zeros(4); h2[2,3]=h2[3,2]=1
Q = s.Matrix.hstack(vec(h1),vec(h2))
check('transverse representatives orthogonal to gauge', N.T*G*Q==s.zeros(4,2))
check('quotient representatives positive', Q.T*G*Q==2*s.eye(2))
check('gauge plus representatives span complement', s.Matrix.hstack(N,Q).rank()==6)
check('complement restricted radical dimension four', (P.T*G*P).rank()==2)
check('planted missing trace reversal rejected', N.T*gram(eta,0)*N!=s.zeros(4))
check('planted off-cone nullity rejected', gauge(s.Matrix([1,0,0,0])).T*G*gauge(s.Matrix([1,0,0,0]))!=s.zeros(4))
w = nullk; y = eta+w*w.T/16; dt = s.Matrix([1,0,0,0]); By = gauge(dt)
check('inherited deformation covector eta-null', (w.T*eta*w)[0]==0)
qy = (dt.T*y.inv()*dt)[0]
check('inherited test clock is nonnull', qy==-s.Rational(17,16))
check('same metric gauge Gram identity', By.T*gram(y)*By==2*qy*y.inv())
check('inherited clock gauge plane nondegenerate', (By.T*gram(y)*By).rank()==4)
check('conformal tangent is not fibre-null', (vec(eta).T*G*vec(eta))[0]==-4)
check('opposite base convention same fibre Gram', gram(-eta)==G)
print(f'{len(checks)} exact comparator checks PASS')
print('null quotient signature=(2,0); inherited dt norm=-17/16; native physical quotient UNDETERMINED')
