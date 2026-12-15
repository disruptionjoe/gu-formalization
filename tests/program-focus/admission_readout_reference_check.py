"""Exact reference identities for a documentary assessment, not a new field model."""
import sympy as s

def osc(values):
    A=s.diag(*[s.Matrix([[0,1],[-lam,0]]) for lam in values])
    O=s.zeros(1,2*len(values))
    for j in range(len(values)): O[0,2*j]=1
    return A,O

for values in ([1],[0],[1,4],[0,1,4],[1,1,4],[0,0,1,4]):
    A,O=osc(values); n=len(set(values)); I=s.eye(A.rows)
    obs=s.Matrix.vstack(*[O*A**j for j in range(2*n)])
    assert obs.rank()==2*n
    poly=I
    for lam in set(values): poly=poly*(A*A+lam*I)
    assert O*poly==s.zeros(1,A.rows)
    assert s.Matrix.vstack(obs,O*A**(2*n)).rank()==2*n
    for omit in set(values):
        wrong=I
        for lam in set(values)-{omit}: wrong=wrong*(A*A+lam*I)
        assert O*wrong!=s.zeros(1,A.rows)  # planted omitted-frequency factor
# Even one positive frequency has a non-invariant value-only kernel.
A,O=osc([1]);w=s.Matrix([0,1]);assert O*w==s.zeros(1,1) and O*A*w!=s.zeros(1,1)
# Two modes of the same squared frequency close their Cauchy pair; unequal do not.
for values,closed in [([1,1],True),([1,4],False),([0,0],True),([0,1],False)]:
    A,O=osc(values);R=s.Matrix.vstack(O,O*A);J=s.zeros(4,2);J[0,0]=1;J[1,1]=1
    assert R*J==s.eye(2)
    Q=s.eye(4)-J*R
    assert (R*A*Q==s.zeros(2,4))==closed
for k in range(1,13):
    strict={k*k-m*m for m in range(-k+1,k)}
    closed={k*k-m*m for m in range(-k,k+1)}
    assert len(strict)==k and len(closed)==k+1 and 0 not in strict and 0 in closed
# Zero frequency has a linear solution: a simple zero in the time polynomial fails.
A,O=osc([0]);assert O*A!=s.zeros(1,2) and O*A*A==s.zeros(1,2)
# Exact scalar block memory with A=[[0,1],[1,0]], O=(1,0), J=(1,0)^T.
t,z,y0,h0=s.symbols('t z y0 h0',real=True)
y=y0*s.cosh(t)+h0*s.sinh(t)
assert s.simplify(s.diff(y,t)-h0-s.integrate(y.subs(t,z),(z,0,t)))==0
assert s.diff(y,t).subs(t,0)==h0  # removing hidden forcing wrongly fixes this to zero
# Matrix quotient can be autonomous with multiple observable eigenvalues.
N=s.diag(1,2,3);O=s.Matrix([[1,0,0],[0,1,0]]);J=O.T;Q=s.eye(3)-J*O
assert O*N*Q==s.zeros(2,3)
assert set((O*N*J).eigenvals())=={1,2}
print('PASS finite spectral/Vandermonde identities, zero and repeated modes, kernel distinction, torus counts, hidden memory forcing, matrix quotient control')
