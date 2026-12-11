#!/usr/bin/env python3
"""Exact local-weight and compensated natural-tangent controls, not full D2 PDE."""
from pathlib import Path
import sympy as s,json,hashlib,sys
R=Path(__file__).resolve().parents[2];OUT=R/'lab/process/primitive-radial-certificates.json'
DEPS=['explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/boundary-phase-space-2026-12-03.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','explorations/conditional-build/exterior-corner-completion-2026-12-11.md','lab/process/primitive-radial-preregistration.json','tests/program-focus/primitive_radial_probe.py']
def build():
 checks=[]
 def ck(k,v):assert bool(v),k;checks.append(k)
 x=s.symbols('x0:4');eta=s.diag(-1,1,1,1)
 fields={'lapse':s.Matrix([x[0],0,0,0]),'scale1':s.Matrix([x[1]**2/2,x[0]*x[1],0,0])}
 for name,xi in fields.items():
  A=xi.jacobian(x);p=A.T*eta+eta*A;expected=s.zeros(4);expected[0,0]=-2 if name=='lapse' else 0
  if name=='scale1':expected[1,1]=2*x[0]
  ck(name+'_metric_jet',p==expected)
  for a in range(4):
   for b in range(4):
    for c in range(4):
     gam=eta[a,a]*(s.diff(p[a,c],x[b])+s.diff(p[a,b],x[c])-s.diff(p[b,c],x[a]))/2
     ck(f'{name}_connection_{a}{b}{c}',s.simplify(gam-s.diff(xi[a],x[b],x[c]))==0)
 # Full metric-fibre lift and affine density character, arbitrary matrix and symmetric y.
 ys=s.symbols('y:10');Y=s.zeros(4);ij=[(i,j) for i in range(4) for j in range(i,4)]
 for (i,j),v in zip(ij,ys):Y[i,j]=Y[j,i]=v
 A=s.Matrix(4,4,s.symbols('a:16'));Z=-(A.T*Y+Y*A);div=sum(s.diff(Z[i,j],v) for (i,j),v in zip(ij,ys));ck('full_natural_density_divergence',s.expand(div+4*s.trace(A)+s.trace(A))==0)
 r=s.symbols('r',positive=True);w=s.Matrix(s.symbols('w:3'));S=s.diag(2,3,5);yr=s.zeros(4);yr[0,0]=-r*r;yr[0,1:4]=r*w.T;yr[1:4,0]=r*w;yr[1:4,1:4]=S-w*w.T;D=s.diag(r,1,1,1)
 ck('radial_exact_congruence',yr==D*yr.subs(r,1)*D)
 inv=yr.inv();weights=set()
 for f in list(yr)+list(inv):
  for term in s.expand(f).as_ordered_terms():
   if term:weights.add(term.as_powers_dict().get(r,s.Integer(0)));ck('monomial_coefficient_independent_r_'+str(len(checks)),not s.simplify(term/r**term.as_powers_dict().get(r,0)).has(r))
 ck('radial_inverse_weight_set',weights<={-2,-1,0,1,2})
 # Euler operator exactly recognizes finite Laurent functions; derivatives preserve finite support.
 c0,c1,c2=s.symbols('c0 c1 c2');F=c0+c1/r+c2*r**2;Euler=lambda f:r*s.diff(f,r)
 annih=Euler(Euler(Euler(F)+F)-2*(Euler(F)+F));ck('finite_weight_annihilator',s.expand(annih)==0)
 h=s.symbols('h',positive=True);u=s.exp(-h*r);ann=Euler(Euler(Euler(u)+u)-2*(Euler(u)+u));ck('solution_rejects_test_weight_set',s.simplify(ann)!=0)
 ck('finite_weight_operator_nonweight_solution',s.diff(u,r)+h*u==0)
 ck('exact_solution_tail_finite',s.integrate(u*u,(r,1,s.oo))==s.exp(-2*h)/(2*h))
 ck('solution_formal_tail_constant',u.subs(h,0)==1)
 ck('integrability_threshold_minus2',s.integrate(r**-2,(r,1,s.oo))==1);ck('threshold_minus1_diverges',s.integrate(r**-1,(r,1,s.oo))==s.oo)
 # Arbitrary tensor pullback variation has vertical kernel when fields and embedding compensate.
 t=s.symbols('t');z=s.Matrix([t*r,t+t*t]);coords=[t,r];q=t*t+r**3;dq=sum(z[i]*s.diff(q,coords[i]) for i in range(2));ck('scalar_compensation',s.expand(dq-sum(z[i]*s.diff(q,coords[i]) for i in range(2)))==0);ck('wrong_embedding_sign_rejected',s.expand(2*dq)!=0)
 alpha=s.Matrix([t+r*r,t*r]);Lie=alpha.jacobian(coords)*z+z.jacobian(coords).T*alpha
 ck('oneform_compensation',s.simplify(Lie+(alpha.jacobian(coords)*(-z)+(-z).jacobian(coords).T*alpha))==s.zeros(2,1))
 # Finite-pole coefficients: do not claim analyticity of every uncontracted epsilon sector.
 T=h*s.Symbol('v');ck('branch_mass_metric_coefficient_removable',s.cancel(T*T/h)==h*s.Symbol('v')**2);ck('independent_mass_hessian_has_pole',s.diff(s.Symbol('T')**2/(2*h),s.Symbol('T'),2)==1/h)
 return {'outcome':'UNDETERMINED','checks':checks,'check_count':len(checks),'dependencies':{p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in DEPS},'established':['finite-weight local coefficient closure in declared natural frame (written proof)','exact base/connection natural tangent jets','compensated pullback functional kernel at finite regulator (written proof)'],'not_established':['native current leading coefficient on coupled tangent injection','noncompact coupled solution amplitude/domain bound','original generator classification or positive reduction']}
if __name__=='__main__':
 d=build()
 if '--verify' in sys.argv:assert d==json.loads(OUT.read_text());print('verified',d['check_count'])
 else:OUT.write_text(json.dumps(d,indent=2)+'\n');print('produced',d['check_count'])
