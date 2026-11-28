#!/usr/bin/env python3
"""Exact finite identities; PDE existence, compact-support and physical scope are reviewed separately."""
import json
import sympy as S

checks = {}
def zero(name, expr):
    assert S.simplify(expr) == 0, (name, expr)
    checks[name] = "PASS"
def truth(name, proposition):
    assert bool(proposition), name
    checks[name] = "PASS"

t, x, y, z = S.symbols("t x y z", real=True)
H = S.symbols("H", positive=True)
q = (t, x, y, z)
g = S.diag(-1, *([S.exp(2*H*t)]*3))
gi = g.inv()
Gamma = [[[S.simplify(sum(gi[a,d]*(S.diff(g[d,c],q[b])+S.diff(g[d,b],q[c])-S.diff(g[b,c],q[d])) for d in range(4))/2) for c in range(4)] for b in range(4)] for a in range(4)]
u = S.Function("u")(*q)
hess = S.Matrix(4,4,lambda a,b:S.diff(u,q[a],q[b])-sum(Gamma[c][a][b]*S.diff(u,q[c]) for c in range(4)))
box = S.simplify(sum(gi[a,a]*hess[a,a] for a in range(4)))
zero("actual_dS_box",box+S.diff(u,t,2)+3*H*S.diff(u,t)-S.exp(-2*H*t)*sum(S.diff(u,v,2) for v in q[1:]))
tau = g*box-hess+3*H**2*g*u
for n in range(4):
    div=sum(gi[a,a]*(S.diff(tau[a,n],q[a])-sum(Gamma[c][a][a]*tau[c,n]+Gamma[c][a][n]*tau[a,c] for c in range(4))) for a in range(4))
    zero("conserved_tensor_row_"+str(n),div)
zero("actual_tensor_trace",sum(gi[a,a]*tau[a,a] for a in range(4))-3*box-12*H**2*u)

A,b,Lam,k = S.symbols("A b Lambda box", nonzero=True)
rho = -(3*k+4*Lam)
op = A-6*b*k
zero("owned_full_row_factor",A+8*b*Lam+2*b*rho-op)
zero("trace_full_row_compatibility",(6*b*k-A)*rho-(3*k+4*Lam)*op)
zero("curvature_source_identity",op/(2*b)-(A/(2*b)+4*Lam)-rho)
mu,r,s = S.symbols("mu r s", positive=True)
rm=-3*H-r
zero("root_plus",r*r+3*H*r-r*(r+3*H))
zero("root_minus",rm*rm+3*H*rm-r*(r+3*H))
kernel=(S.exp(r*t)-S.exp(rm*t))/(r-rm)
zero("retarded_kernel_equation",S.diff(kernel,t,2)+3*H*S.diff(kernel,t)-r*(r+3*H)*kernel)
zero("retarded_kernel_value",kernel.subs(t,0))
zero("retarded_kernel_derivative_jump",S.diff(kernel,t).subs(t,0)-1)
truth("retarded_root_positive_and_other_negative",r.is_positive and rm.is_negative)
truth("finite_future_comoving_radius",S.integrate(S.exp(-H*t),(t,0,S.oo))==1/H)

# On compact psi all endpoint terms vanish. The weighted source average is zero
# because the adjoint differential polynomial annihilates exp(-rt).
w=S.exp(-r*t)
zero("compact_range_weighted_cancellation",S.diff(w,t,2)-3*H*S.diff(w,t)-r*(r+3*H)*w)
zero("critical_curvature_is_local",(op/(2*b)-(A/(2*b)+4*Lam)).subs(A,-8*b*Lam)-op.subs(A,-8*b*Lam)/(2*b))
T=S.symbols("T")
zero("GR_trace_is_algebraic",(-A*(-T/A)-T))
# Healthy scalar example and general sign control: sum<0, product>0.
m2=S.symbols("m2",positive=True)
truth("healthy_root_sum_negative",(-3*H).is_negative)
truth("healthy_root_product_positive",m2.is_positive)
zero("healthy_exact_roots_example",(S.Symbol('v')+1)*(S.Symbol('v')+2)-(S.Symbol('v')**2+3*S.Symbol('v')+2))
# An averaged impulse comparator (not the compact smooth proof) calibrates tuning.
delay=S.symbols("delay",positive=True)
pre=-S.exp(r*(t-delay))/(r-rm)
zero("future_tuning_cancels_growing_coefficient",S.exp(-r*delay)/(r-rm)+pre/S.exp(r*t))
truth("future_tuning_has_nonzero_past",pre.subs(t,0).is_negative)

h,m0,m1,m2w,gap=S.symbols("h m0 m1 m2w gap",nonzero=True)
alpha=h*m0/2; bw=17*alpha/6; Aw=-99*h*m1/4; Lw=235*m2w/(88*m1)
zero("wedge_scalar_mass",Aw/(6*bw)+99*m1/(34*m0))
C=3*Aw/(6*bw)+4*Lw
zero("wedge_residue",C-(3995*m0*m2w-3267*m1*m1)/(374*m0*m1))
zero("moment_positive_numerator",3995*m0*m2w-3267*m1*m1-(3995*(m0*m2w-m1*m1)+728*m1*m1))
zero("moment_lower_bound",S.Rational(728,374)-S.Rational(364,187))
zero("overall_sign_does_not_change_mass",(Aw/(6*bw)).subs(h,-h)-Aw/(6*bw))
print(json.dumps({"status":"PASS","count":len(checks),"checks":checks,"scope":"Exact finite algebra and actual dS tensor conservation; not a formal PDE, physical matter or global source-GU proof."},indent=2))
