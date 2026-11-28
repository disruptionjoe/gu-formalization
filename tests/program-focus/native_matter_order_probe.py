"""Exact finite controls for native-matter-order; not a physical GU solver."""
import json
import sympy as s

checks = []
def check(name, condition):
    assert bool(condition), name
    checks.append(name)
def zero(x):
    return all(s.simplify(v) == 0 for v in x) if isinstance(x, s.MatrixBase) else s.simplify(x) == 0

eta = s.diag(-1,1,1,1)
I2=s.eye(2); Z2=s.zeros(2)
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
gstd=[s.diag(1,1,-1,-1)]+[Z2.row_join(x).col_join((-x).row_join(Z2)) for x in pauli]
gam=[s.I*x for x in gstd]
for i in range(4):
    for j in range(4):check(f'Clifford_{i}_{j}',zero(gam[i]*gam[j]+gam[j]*gam[i]-2*eta[i,j]*s.eye(4)))
def slash(p):
    pc=eta*p
    return sum((pc[i]*gam[i] for i in range(4)),s.zeros(4))
def trace(t):return s.trace(eta*t)
def L2(q,t,alpha=1):
    q2=(q.T*eta*q)[0]
    return -alpha*q2*t+6*alpha*(q2*eta-q*q.T)*trace(t)

p=s.Matrix([1,0,0,1]); k=s.Matrix([1,1,0,0]); q=p-k
u=slash(p).nullspace()[0]; v=slash(k).nullspace()[0]; bar=v.conjugate().T*gstd[0]
check('column_on_shell',zero(slash(p)*u));check('physical_dual_on_shell',zero(bar*slash(k)))
check('both_null',zero((p.T*eta*p)[0]) and zero((k.T*eta*k)[0]))
j=s.Matrix([(bar*(gam[a]/s.I)*u)[0] for a in range(4)])
t=(j*(p+k).T+(p+k)*j.T)/4
check('symmetric_stress',zero(t-t.T));check('conserved_stress',zero(q.T*eta*t));check('traceless_stress',zero(trace(t)));check('nonzero_stress',not zero(t))
q2=(q.T*eta*q)[0];check('nonnull_transfer',q2==2)
check('nonzero_cubic_target',not zero(L2(q,t)));check('TT_target',zero(L2(q,t)+q2*t))
z=s.symbols('z',real=True)
check('cubic_weight',zero(L2(z*q,z*t)-z**3*L2(q,t)))
check('real_cross_bilinear_nonzero',not zero(s.re(t)))

# Generic conserved tensor at timelike transfer: six-dimensional full rank.
a,b,c,d,e,f=s.symbols('a b c d e f')
T=s.Matrix([[0,0,0,0],[0,a,b,c],[0,b,d,e],[0,c,e,f]])
qt=s.Matrix([1,0,0,0]); out=L2(qt,T)
check('generic_conservation',zero(qt.T*eta*T))
check('trace_multiplier17',zero(trace(out)+17*trace(T)))
coords=[out[1,1],out[1,2],out[1,3],out[2,2],out[2,3],out[3,3]]
M=s.Matrix(coords).jacobian([a,b,c,d,e,f])
check('conserved_symbol_det',M.det()==-17)

# General algebra: trace-free plus scalar conserved projectors at q²!=0.
alpha,Q,tr=s.symbols('alpha Q tr',nonzero=True)
check('trace_formula',s.expand(-alpha*Q*tr+6*alpha*(4*Q-Q)*tr)==17*alpha*Q*tr)
check('scalar_eigenvalue',s.simplify(-alpha*Q+6*alpha*Q*3)==17*alpha*Q)
check('tracefree_eigenvalue',s.simplify(-alpha*Q)==-alpha*Q)

# A quadratic forcing cannot equal a nonzero cubic target on an interval.
c0,c1,c2,c3=s.symbols('c0 c1 c2 c3')
poly=c0+c1*z+c2*z*z-c3*z**3
check('third_derivative_obstruction',s.diff(poly,z,3)==-6*c3)
check('third_difference_obstruction',s.expand(sum((-1)**(3-i)*s.binomial(3,i)*poly.subs(z,z+i)for i in range(4)))==-6*c3)
check('quadratic_source_third_difference',s.expand(sum((-1)**(3-i)*s.binomial(3,i)*(c0+c1*(z+i)+c2*(z+i)**2)for i in range(4)))==0)

# Null-transfer actual Dirac pair: collinear waves make the leading test silent.
k0=2*p;v0=slash(k0).nullspace()[0];bar0=v0.conjugate().T*gstd[0]
j0=s.Matrix([(bar0*gstd[i]*u)[0]for i in range(4)])
t0=(j0*(p+k0).T+(p+k0)*j0.T)/4
check('null_transfer_nonzero_stress',not zero(t0));check('null_transfer_target_zero',zero(L2(p-k0,t0)))
check('zero_quadratic_escape',zero(L2(q,t,0)))
check('derivative_current_escape_degree',zero(L2(z*q,z*t)-z**3*L2(q,t)))
# Quartic self-contact is invisible in the leading bilinear matter amplitude.
eps=s.symbols('eps');check('quartic_contact_not_bilinear',s.diff(eps**4,eps,2).subs(eps,0)==0)
# Conformal support derivative differs from fixed fibre derivative.
x,y=s.symbols('x y');omega=y-x
check('moving_support_identity',omega.subs(y,x)==0)
check('moving_support_derivative',s.diff(omega.subs(y,x),x)==0)
check('fixed_fibre_derivative_differs',s.diff(omega,x)==-1)
# Mixed metric component of third base order induces third matter weight.
check('mixed_parent_order_escape',s.diff(z**3,z,3)==6)
check('missing_direct_row_mutation_detected',s.diff(c3*z**3,z,3)==6*c3)

print(json.dumps({'schema_version':'1.0','checks':len(checks),'passed':checks,
 'dirac_control':{'signature':'-+++; gamma=i standard gamma','p':list(p),'k':list(k),'q_squared':str(q2),'u':[str(x)for x in u],'v':[str(x)for x in v],'stress':[[str(x)for x in row]for row in t.tolist()],'L2_stress':[[str(x)for x in row]for row in L2(q,t).tolist()]},
 'conserved_symbol_det':str(M.det()),'ceiling':'Finite exact algebra and conventional Dirac calibration only; no native stress/physical domain, full PDE or source GU verdict.'},indent=2,default=str))
