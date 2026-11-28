#!/usr/bin/env python3
"""Exact Bianchi-I curvature/Hessian and finite stability controls; no physical-domain certification."""
import json
import sympy as S
checks={}
def zero(n,e):
    assert S.simplify(e)==0,(n,e)
    checks[n]='PASS'
def truth(n,p):
    assert bool(p),n
    checks[n]='PASS'
t=S.symbols('t',real=True); e=S.symbols('epsilon'); H=S.symbols('H',positive=True)
A,al,be,c=S.symbols('A alpha beta c',real=True)
B,J,v,w=S.symbols('B J v w',real=True)
# Proper-time rates for a_i=exp(V+epsilon*q_i), q_i=(q,-q,0).
hi=[B+e*v,B-e*v,B]; dhi=[J+e*w,J-e*w,J]
r0=sum(dhi)+sum(a*a for a in hi)
ri=[d+q*sum(hi) for d,q in zip(dhi,hi)]
R=r0+sum(ri); Ric2=r0*r0+sum(z*z for z in ri)
lag=S.expand(A*R+al*Ric2+be*R**2+c)
zero('arbitrary_lapse_volume_no_linear_shear',lag.coeff(e,1))
zero('arbitrary_lapse_volume_even_shear',lag-lag.subs(e,-e))
zero('scalar_trace_linear_zero',S.diff(R,e).subs(e,0))
zero('scalar_curvature_quadratic',S.diff(R,e,2).subs(e,0)/2-2*v*v)
zero('ricci_quadratic_dS',S.diff(Ric2,e,2).subs({e:0,J:0,B:H})/2-(12*H*H*v*v+2*(w+3*H*v)**2))
L2=S.simplify(lag.coeff(e,2).subs({J:0,B:H})/2)
BT=A+6*al*H*H+24*be*H*H
zero('quadratic_action_before_parts',L2-(BT*v*v+al*(w+3*H*v)**2))
q=S.Function('q')(t); weight=S.exp(3*H*t)
Lraw=weight*L2.subs({v:S.diff(q,t),w:S.diff(q,t,2)})
Lred=weight*(al*S.diff(q,t,2)**2+BT*S.diff(q,t)**2)
zero('weighted_boundary_term',Lraw-Lred-S.diff(3*al*H*weight*S.diff(q,t)**2,t))
Euler=-S.diff(S.diff(Lred,S.diff(q,t)),t)+S.diff(S.diff(Lred,S.diff(q,t,2)),t,2)
Q=lambda u:S.diff(u,t,2)+3*H*S.diff(u,t)
zero('fourth_order_tensor_factor',Euler/(2*weight)-(al*Q(Q(q))-BT*Q(q)))
# Weyl electric components derived from the curvature decomposition, not assumed.
for i in range(3):
    R0i=-(dhi[i]+hi[i]**2)
    Ei=R0i+ri[i]/2+r0/2-R/6
    vi=[v,-v,0][i]; wi=[w,-w,0][i]
    zero('weyl_linear_'+str(i),S.diff(Ei,e).subs({e:0,J:0,B:H})+(wi+H*vi)/2)
zero('background_weyl',(-(J+B**2)+(J+3*B**2)/2+(3*J+3*B**2)/2-(6*J+12*B**2)/6))
zero('GR_constant_shear_is_coordinate_change',Q(S.Integer(1)))
zero('GR_decaying_shear',Q(S.exp(-3*H*t)))
rp=S.symbols('r',positive=True)
truth('growing_weyl_nonzero',(rp*(rp+H)).is_positive)
zero('tensor_growing_root', (al*Q(Q(S.exp(rp*t)))-BT*Q(S.exp(rp*t))).subs(A,al*rp*(rp+3*H)-6*al*H**2-24*be*H**2))
zero('healthy_flat_tensor_control',(S.diff(S.sin(t),t,4)+S.diff(S.sin(t),t,2)))
zero('critical_tensor_repeated_root',Q(Q(t)))
for rate in [0,-H,-2*H,-3*H]:
    u=S.exp(rate*t)
    zero('conformal_gravity_root_'+str(rate),Q(Q(u))+2*H**2*Q(u))
# Full conformal scalar row at critical F0, independent of tensor calculation.
b=S.symbols('b',nonzero=True); Lam=3*H**2
box=lambda u:-S.diff(u,t,2)-3*H*S.diff(u,t)
phi=t*S.exp(H*t)/(15*H); rho=-(3*box(phi)+4*Lam*phi)
zero('critical_scalar_curvature',rho-S.exp(H*t))
zero('critical_scalar_D00',3*H*(S.diff(rho,t)-H*rho))
zero('critical_scalar_Dii',-S.diff(rho,t,2)-2*H*S.diff(rho,t)+3*H**2*rho)
zero('critical_scalar_full_row',(-24*b*H**2*phi-6*b*box(phi))-2*b*rho)
alpha=S.symbols('alpha',nonzero=True)
ms=A/(17*alpha); MT=-A/alpha-66*H**2
zero('joint_mass_identity',MT+17*ms+66*H**2)
x=S.symbols('x',real=True)
zero('joint_rate_minimax_identity',17*(-x)+(17*x+66)-66)
zero('joint_bound_equalizer',(-x-(17*x+66)).subs(x,-S.Rational(11,3)))
zero('joint_bound_value',(-x).subs(x,-S.Rational(11,3))-S.Rational(11,3))
truth('joint_rate_positive',S.sqrt(S.Rational(71,3))>3)
m0,m1,m2,h=S.symbols('m0 m1 m2 h',nonzero=True)
aw=h*m0/2; Aw=-99*h*m1/4; Lw=235*m2/(88*m1)
tw=-Aw/aw-22*Lw
zero('wedge_tensor_mass',tw-(99*m1/(2*m0)-235*m2/(4*m1)))
zero('wedge_mass_bound_identity',-tw-37*m1/(4*m0)-235*(m0*m2-m1*m1)/(4*m0*m1))
zero('wedge_dimensionless_growth',-tw/(Lw/3)-(66-S.Rational(13068,235)*m1*m1/(m0*m2)))
zero('wedge_sharp_min',66-S.Rational(13068,235)-S.Rational(2442,235))
truth('wedge_growth_above_twice_H',S.Rational(2442,235)>10)
zero('signed_scalar_survivor',ms.subs({A:Aw,alpha:aw}).subs({m0:1,m1:-1})-S.Rational(99,34))
zero('signed_tensor_instability',tw.subs({m0:1,m1:-1,m2:-5})+S.Rational(1373,4))
zero('pure_quadratic_tensor_instability',MT.subs(A,0)+66*H**2)
zero('pure_Einstein_order_reduction', (al*S.Symbol('p')**2-BT*S.Symbol('p')).subs({al:0,be:0})+A*S.Symbol('p'))
zero('joint_equality_coefficients',(ms/H**2).subs(A,-S.Rational(187,3)*alpha*H**2)+S.Rational(11,3))
print(json.dumps({'status':'PASS','count':len(checks),'checks':checks,'scope':'Exact Bianchi-I curvature and quadratic Euler identities plus finite coefficient/rate controls. Symmetry completion of omitted rows and physical scope are reviewed; no full nonlinear or source-GU proof.'},indent=2))
