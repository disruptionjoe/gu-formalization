#!/usr/bin/env python3
"""Exact controls for D2 branch-relative exterior normalization.
No global phase-space, constraint rank or physical-state test is claimed.
"""
from pathlib import Path
import json,hashlib,sys
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-exterior-certificates.json'
OWNERS=['explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','explorations/conditional-build/boundary-regulator-2026-12-03.md','explorations/conditional-build/slice-cocycle-2026-12-11.md','explorations/conditional-build/d2-boundary-realization-2026-12-11.md','lab/process/d2-exterior-preregistration.json','tests/program-focus/d2_exterior_probe.py']
def digest(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build():
 checks={}
 def ck(k,v):assert bool(v),k;checks[k]=True
 def zero(x):return s.simplify(x)==0
 for n in (3,4):
  ij=[(i,j) for i in range(n) for j in range(i,n)];ys=s.symbols('y:'+str(len(ij)));Y=s.zeros(n)
  for (i,j),y in zip(ij,ys):Y[i,j]=Y[j,i]=y
  A=s.Matrix(n,n,s.symbols('a:'+str(n*n)));Z=-(A.T*Y+Y*A)
  div=sum(s.diff(Z[i,j],y) for (i,j),y in zip(ij,ys));tr=s.trace(A)
  ck(f'n{n}_vertical_coordinate_divergence',zero(div+(n+1)*tr))
  # Independent determinant directional derivative at a non-diagonal exact Lorentz matrix.
  P=s.eye(n)
  for i in range(n-1):P[i,i+1]=s.Rational(i+1,3)
  Y0=P.T*s.diag(-2,*range(1,n))*P;Z0=-(A.T*Y0+Y0*A)
  determinant_derivative=s.trace(Y0.adjugate()*Z0)
  ck(f'n{n}_determinant_direction',zero(determinant_derivative+2*tr*Y0.det()))
  density_log=-s.Rational(n,2)*(-2*tr)
  ck(f'n{n}_weighted_fibre_divergence',zero(div+density_log+tr))
  xs=s.Matrix(s.symbols('x:'+str(n)));xi=A*xs;base_div=sum(s.diff(xi[i],xs[i]) for i in range(n));ck(f'n{n}_full_lift_volume_invariant',zero(div+density_log+base_div))
  ck(f'n{n}_omitting_base_Jacobian_rejected',not zero(div+density_log))
 # Independent exact congruence Jacobian for diagonal temporal scaling.
 q=s.symbols('q',positive=True)
 for n in (3,4):
  powers=[2 if (i,j)==(0,0) else (1 if i==0 else 0) for i in range(n) for j in range(i,n)]
  jac=s.prod(q**p for p in powers);weight=(q**2)**(-s.Rational(n,2));ck(f'n{n}_native_character',zero(jac*weight-q));ck(f'n{n}_complete_lift_Jacobian',zero(jac*weight/q-1))
 eigs=[s.Rational(1,4)]*5+[s.Rational(-5,4)]*9;R=sum(eigs);ric2=sum(x*x for x in eigs);J2=-(ric2+s.Rational(5,2)*R*R)
 ck('native_scalar_minus10',R==-10);ck('native_Jsquare',J2==-s.Rational(2115,8));ck('native_action_leading',-J2/2==s.Rational(2115,16))
 ck('Einstein_eigenvalue_independent_sum',sum((x-R/2)**2 for x in eigs)==-J2)
 # Triangular ambient lift: general block identity, with exact nontrivial sample.
 H=s.diag(-2,1);K=s.diag(3,-5,7);C=s.Matrix([[1,2],[-3,4],[5,6]]);T=s.eye(5);T[2:5,0:2]=-C;G=T.T*s.diag(H,K)*T
 ck('lift_det_one',T.det()==1);ck('density_independent_of_lift',G.det()==H.det()*K.det())
 u=s.symbols('u');Ct=C*u;Tt=s.eye(5);Tt[2:5,0:2]=-Ct;Gt=Tt.T*s.diag(H,K)*Tt
 ck('first_metric_jet_density_derivative_zero',s.diff(Gt.det(),u)==0);ck('second_metric_jet_density_derivative_zero',s.diff(Gt.det(),u,2)==0)
 # Scalar density subtraction: fixed field variation and distinct multiplicative control.
 f,fp,ell=s.symbols('f fp ell');L=fp**2/2+f**2/2
 ck('constant_subtraction_field_variation',s.diff(L-ell,f)==s.diff(L,f));ck('constant_subtraction_momentum',s.diff(L-ell,fp)==s.diff(L,fp))
 ck('field_dependent_subtraction_rejected',s.diff(L-ell*f,f)!=s.diff(L,f));ck('multiplicative_weight_not_subtraction',s.diff(s.exp(f)*L,fp)!=s.diff(L,fp))
 # Exact orbit chart: mu=rho dt wedge dr times spectator measure.
 t,r,a,b,rho,r1,r2=s.symbols('t r a b rho r1 r2',real=True)
 X=s.Matrix([s.exp(b)*t+a,s.exp(-b)*r]);Jac=X.jacobian([t,r]);ck('embedding_volume_Jacobian',s.simplify(Jac.det())==1)
 Tvec=s.Matrix([1,0]);D=s.Matrix([t,-r]);bracket=D.jacobian([t,r])*Tvec-Tvec.jacobian([t,r])*D
 ck('translation_dilation_bracket',bracket==Tvec);ck('dilation_full_divergence_zero',s.diff(D[0],t)+s.diff(D[1],r)==0);ck('dilation_fibre_divergence_minus1',s.diff(D[1],r)==-1)
 # Pullback i_(partial_a X)mu to t=0: rho exp(-b) dr; b variation has zero dt component there.
 theta_a=ell*rho*s.exp(-b)*(r2-r1);theta_b=s.Integer(0);omega_ab=s.diff(theta_b,a)-s.diff(theta_a,b)
 for param,expected in ((a,theta_a),(b,theta_b)):
  pullback=rho*s.Matrix.hstack(X.diff(param),X.diff(r)).det().subs(t,0)
  ck('derived_pullback_'+str(param),zero(ell*s.integrate(pullback,(r,r1,r2))-expected))
 ck('embedding_corner_curl',zero(omega_ab-theta_a));ck('relative_normalization_corner_shift',zero(-omega_ab+(-ell*rho*s.exp(-b)*(r2-r1))*-1))
 ck('corner_is_not_fieldspace_exact',not zero(omega_ab))
 # Independent Stokes evaluation i_T i_D(dt wedge dr)=r.
 ck('corner_Stokes',zero(s.integrate(s.diff(ell*rho*r,r),(r,r1,r2))-ell*rho*(r2-r1)))
 chi_b=s.Matrix([t-a,-r]);ck('Maurer_Cartan_sign',s.diff(chi_b,a)==-Tvec)
 ck('commuting_translation_curl_zero',s.diff(s.Integer(1),a)-s.diff(s.Integer(0),b)==0)
 ck('wrong_corner_sign_rejected',not zero(omega_ab+theta_a))
 # Finite shells: positive-volume disjoint copies grow; this exact sum supports written limit proof.
 N=8;ck('geometric_shell_sum',sum(2**k for k in range(N))==2**N-1)
 # The observed/basic field depends on x only, so no automatic radial decay.
 p=s.Function('p')(t);ck('basic_metric_no_fibre_decay',s.diff(p,r)==0)
 return {'checks':checks,'check_count':len(checks),'dependencies':{p:digest(p) for p in OWNERS},'native_leading_scalar':'2115/16','native_fibre_character':'q','full_lift_volume_character':'1','corner_probe':{'map':'t_prime=exp(b)*t+a, r_prime=exp(-b)*r','theta_background':'ell*rho*exp(-b)*(r2-r1)*da','omega_background_ab':'ell*rho*exp(-b)*(r2-r1)','relative_shift_ab':'-ell*rho*exp(-b)*(r2-r1)','scope':'kinematic moving-embedding potential convention; not full D2 presymplectic current or generator classification'},'overall':'UNDETERMINED','ceiling':'Native branch extension and normalization/corner identities only. Noncompact perturbation convergence, full primitive brackets and reduced signature not supplied.'}
if __name__=='__main__':
 d=build()
 if '--verify' in sys.argv:assert d==json.loads(OUT.read_text());print('verified',d['check_count'],'exact checks')
 else:OUT.write_text(json.dumps(d,indent=2)+'\n');print('produced',d['check_count'],'exact checks')
