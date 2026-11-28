#!/usr/bin/env python3
"""Exact conditional wedge/fluid and common-reference controls; no physical fit."""
import json
import sympy as s
checks={}
def eq(name,x,y=0):
    assert s.simplify(x-y)==0,(name,s.factor(x-y));checks[name]=True
def yes(name,p):
    assert p is s.true or p is True,(name,p);checks[name]=True
H,F,v,a,b,c,k,P,rm,rr=s.symbols('H F v a b c k P rm rr',positive=True)
R=(F+a)/(2*b); f=b*R**2-a*R+c; U=R*F-f; D=4*b*c-a*a
hd=(F+a)/(12*b)-2*H*H;vd=a*(F-D/a)/(6*b)-3*H*v+k*rm/3
flow={H:hd,F:v,v:vd,rm:-3*H*rm,rr:-4*H*rr}
def dt(expr):return s.expand(sum(s.diff(expr,x)*dx for x,dx in flow.items()))
C=3*F*H**2-U/2+3*H*v-k*(rm+rr)
vs=s.solve(C,v)[0]
eq('constraint_propagates',dt(C),-4*H*C)
E00=-3*F*(hd+H**2)+f/2+3*H*v-k*(rm+rr)
Ei=F*(hd+3*H**2)-f/2-vd-2*H*v-k*rr/3
eq('independent_00',E00,C);eq('independent_spatial',Ei,C/3)
eq('metric_trace',-E00+3*Ei);eq('curvature_definition',R,6*(hd+2*H**2))
eq('solve_constraint',C.subs(v,vs));eq('radiation_trace',s.diff(vd,rr))
eq('radiation_constraint',s.diff(C,rr),-k)
wrong=dict(flow);wrong[v]=vd-2*k*rm/3
yes('wrong_trace_source_detected',s.simplify(sum(s.diff(C,x)*dx for x,dx in wrong.items())+4*H*C)!=0)
rde=3*P*H**2-rm-rr;pde=-P*(2*hd+3*H**2)-rr/3;N=-2*P*hd-rm-4*rr/3
eq('residual_sum',rde+pde,N);eq('residual_conservation',dt(rde)+3*H*N)
Om=rm/(3*P*H**2);Or=rr/(3*P*H**2);wk=-1-2*hd/(3*H**2)
eq('w_dictionary',N/rde,(1+wk-Om-s.Rational(4,3)*Or)/(1-Om-Or))
for ff,ww in [(4,-s.Rational(3,4)),(6,-s.Rational(5,4))]:
 sub={F:ff*a,rm:P*a/(3*b),rr:0,H:s.sqrt(a/(3*b))}
 eq('sign_w_'+str(ff),(N/rde-1).subs(sub),ww)
 yes('acceleration_'+str(ff),s.simplify((H**2+hd).subs(sub))>0)
 eq('sign_full_C_'+str(ff),C.subs(v,vs).subs(sub))
eps=s.symbols('eps',positive=True);Fc=24*b*H**2-a-6*b*rm/P;Delta=F-Fc
cross={F:6*b*(4-eps)*H**2-a,rm:eps*P*H**2,rr:0}
delta_dot=s.factor(dt(Delta).subs(v,vs).subs(cross,simultaneous=True))
Q=s.Rational(9,2)*b*eps**2*H**4+(3*a+k*eps*P)*H**2-c/2
eq('crossing_derivative',delta_dot,Q/(3*H));eq('crossing_N',N.subs(cross,simultaneous=True))
eq('crossing_acceleration',hd.subs(cross,simultaneous=True),-eps*H**2/2)
eq('crossing_density',rde.subs(cross,simultaneous=True),(3-eps)*P*H**2)
eq('N_delta_dust',N.subs(rr,0),-P*Delta/(6*b))
eq('boundary_negative_limit',Q.subs(eps,0).subs(H**2,a/(24*b)),-D/(8*b))
eq('near_dS_Q',Q.subs(eps,0),3*a*(H**2-c/(6*a)))
base={a:s.Rational(99,2),b:s.Rational(17,6),c:s.Rational(2115,8),P:1,k:1,eps:s.Rational(1,10)}
witnesses=[]
for h0,sgn in [(s.Rational(9,10),-1),(s.Integer(1),1)]:
 sub={**base,H:h0};d0=s.factor(delta_dot.subs(sub));f0=s.factor(cross[F].subs(sub));rho0=s.factor(cross[rm].subs(sub));de0=s.factor(((3-eps)*P*H**2).subs(sub));v0=s.factor(vs.subs(cross,simultaneous=True).subs(sub));state={**base,H:h0,F:f0,rm:rho0,rr:0,v:v0}
 yes('cross_F_'+str(h0),f0>0);yes('cross_density_'+str(h0),de0>0);yes('cross_slope_'+str(h0),sgn*d0>0)
 eq('cross_full_C_'+str(h0),C.subs(state));eq('cross_full_spatial_'+str(h0),Ei.subs(state))
 witnesses.append({'H':str(h0),'F':str(f0),'rho_m':str(rho0),'v':str(v0),'rho_DE':str(de0),'Delta_dot':str(d0),'w_dot':str(s.factor(-d0/(6*base[b]*de0)))})
# Einstein/dust/radiation control uses its own actual equations, not b->0 division.
Lam=s.symbols('Lam',positive=True);hdgr=-(rm+s.Rational(4,3)*rr)/(2*P)
eq('GR_no_phantom',-2*P*hdgr-rm-s.Rational(4,3)*rr)
eq('GR_density',rde.subs(H**2,(rm+rr)/ (3*P)+Lam/3),P*Lam)
Pd=s.symbols('Pdot');eq('variable_reference_residual',dt(rde)+s.diff(rde,P)*Pd+3*H*N,3*H**2*Pd)
t=s.symbols('t');sf=s.Function('scale')(t);o=s.Function('Omega')(t)
eq('conformal_clock_scale',s.diff(o*sf,t)/(o*sf)/o,(s.diff(sf,t)/sf+s.diff(o,t)/o)/o)
# Common horizontal two-form weighting, exact signed controls and profile obstruction.
x,m0,m1,m2=s.symbols('x m0 m1 m2',real=True);scale=s.symbols('scale',positive=True)
eq('horizontal_weight',scale**2/scale**2,1)
G=s.Matrix([[0,m1],[m1,m2]]);eq('profile_determinant',G.det(),-m1**2)
Z0=s.symbols('Z0',real=True);eq('polarized_gram_determinant',(Z0*G).det(),-Z0**2*m1**2)
eq('null_polarization_control',(Z0*G).subs(Z0,0).det())
eq('constant_null',G[0,0]);eq('constant_not_radical_pair',G[0,1],m1)
rho=s.symbols('rho');eq('bracket_scaling_defect',rho**2-rho,rho*(rho-1))
A,E=s.symbols('A E'); transformed_scaled=2*(A+E); transformed_connection=2*A+E
eq('scaled_connection_derivative_control',transformed_scaled-transformed_connection,E)
X=s.Matrix([[0,1],[0,0]]);Y=X.T;eq('nonabelian_scaling_entry',((rho*X)*(rho*Y)-(rho*Y)*(rho*X)-rho*(X*Y-Y*X))[0,0],rho**2-rho)
# lambda=-delta_1+delta_2: m0=0,m1=1,m2=3; Q(1,-1/3)<0,Q(0,1)>0.
weights=[-1,1];nodes=[s.Integer(1),s.Integer(2)];mom=[sum(w*n**j for w,n in zip(weights,nodes)) for j in range(3)]
eq('signed_m0',mom[0]);eq('signed_m1',mom[1],1);eq('signed_m2',mom[2],3)
G0=G.subs({m1:mom[1],m2:mom[2]});q=lambda x,y:(s.Matrix([x,y]).T*G0*s.Matrix([x,y]))[0]
yes('negative_profile',q(1,-s.Rational(1,3))<0);yes('positive_profile',q(0,1)>0)
yes('nonconstant_weight_survives',mom[2]!=0)
J=s.Matrix([[1,2],[0,1]]);eq('zero_form_redefinition',(J.T*(mom[0]*s.eye(2))*J)[0,0])
# Overall action sign cannot turn an indefinite two-profile Gram positive.
yes('negative_overall_retains_indefinite',(-G0).det()<0)
print(json.dumps({'schema_version':'1.0','checks':len(checks),'all_passed':True,'controls':checks,'crossing_witnesses':witnesses},sort_keys=True,indent=2))
