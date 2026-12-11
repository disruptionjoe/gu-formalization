#!/usr/bin/env python3
"""Radial transgression and formal-order-h metric current controls only."""
from pathlib import Path
import sympy as s
import json,hashlib,sys
R=Path(__file__).resolve().parents[2];OUT=R/'lab/process/exterior-corner-completion-certificates.json'
DEPS=['explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/d2-exterior-normalization-2026-12-11.md','explorations/conditional-build/metric-quadratic-completion-2026-12-03.md','explorations/conditional-build/dilation-metric-concomitant-2026-12-03.md','lab/process/returning-exterior-preregistration.json','tests/program-focus/exterior_corner_completion_probe.py']
def build():
 c=[]
 def ck(k,v):assert bool(v),k;c.append(k)
 r,t,a,b,rho,ell=s.symbols('r t a b rho ell',real=True)
 # beta=-rho r dt, d beta = rho dt wedge dr.
 ck('primitive_density',-s.diff(-rho*r,r)==rho)
 X=s.Matrix([s.exp(b)*t+a,s.exp(-b)*r]);Ja=X.diff(a);Jb=X.diff(b);Jr=X.diff(r)
 theta=[ell*rho*s.Matrix.hstack(V,Jr).det().subs(t,0) for V in (Ja,Jb)]
 # i_chi beta at image = -rho r_prime chi^t; pullback and radial derivative.
 corner=[ell*s.diff((-rho*X[1]*V[0]).subs(t,0),r) for V in (Ja,Jb)]
 ck('translation_transgression_cancels',s.simplify(theta[0]+corner[0])==0)
 ck('dilation_transgression_cancels',s.simplify(theta[1]+corner[1])==0)
 ck('corner_curl_opposite',s.simplify((s.diff(theta[1],a)-s.diff(theta[0],b))+(s.diff(corner[1],a)-s.diff(corner[0],b)))==0)
 ck('omitted_corner_nonzero',s.simplify(s.diff(theta[1],a)-s.diff(theta[0],b))!=0)
 # Independent generic higher-derivative quadratic concomitant: total derivative orders4/6.
 # For any bilinear local monomial with each derivative order>=2, momenta contain >=2 jets.
 for order in (2,3):
  uj=s.symbols('u:'+str(2*order+1));vj=s.symbols('v:'+str(2*order+1));L=uj[order]**2/2
  def Dt(f):return sum(s.diff(f,x)*uj[i+1] for i,x in enumerate(uj[:-1]))
  theta=0
  for j in range(order):
   momentum=s.diff(L,uj[order])
   for k in range(order-1-j):momentum=-Dt(momentum)
   theta+=momentum*vj[j]
  # linearized coefficient form theta(u;v); omega(u,v)=theta(u;v)-theta(v;u)
  swapped=theta.xreplace(dict(zip(uj,vj))|dict(zip(vj,uj)));omega=theta-swapped
  jets={x:(1 if i==0 else 0) for i,x in enumerate(uj)}|{x:(1 if i==1 else 0) for i,x in enumerate(vj)}
  ck('higher_derivative_current_zero_order'+str(order),s.simplify(omega.subs(jets))==0)
 # Schur inverse for non-diagonal positive spatial matrix, with symbolic w and r.
 S=s.Matrix([[2,s.Rational(1,3),0],[s.Rational(1,3),1,s.Rational(1,4)],[0,s.Rational(1,4),s.Rational(3,2)]])
 w=s.Matrix(s.symbols('w:3'));Y=s.zeros(4);Y[0,0]=(w.T*S.inv()*w)[0]-1;Y[0,0]/=r*r
 Y[0,1:4]=(w.T*S.inv())/r;Y[1:4,0]=S.inv()*w/r;Y[1:4,1:4]=S.inv()
 y=s.zeros(4);y[0,0]=-r*r;y[0,1:4]=r*w.T;y[1:4,0]=r*w;y[1:4,1:4]=S-w*w.T
 ck('full_Schur_inverse',s.simplify(y*Y)==s.eye(4))
 h,c0,di,Rmax=s.symbols('h c0 di Rmax',positive=True);omega=99*h*rho*(di+(c0-1)/r**2)/4
 integ=s.integrate(omega,(r,2,Rmax));ck('tail_linear_coefficient',s.simplify(s.limit(integ/Rmax,Rmax,s.oo)-99*h*rho*di/4)==0)
 ck('spectator_S_positive_definite',all(S[:k,:k].det()>0 for k in (1,2,3)))
 ck('spectator_inverse_diagonal_margin',S.inv()[1,1]>s.Rational(1,2))
 ck('open_tube_lower_bound_arithmetic',s.Rational(1,2)-s.Rational(1,4)==s.Rational(1,4))
 # No uniform-limit inference: same divergent formal coefficient, finite exact radial integral.
 exact=h*s.exp(-h*r);ck('nonuniform_h_countercontrol',s.diff(exact,h).subs(h,0)==1 and s.integrate(exact,(r,0,s.oo))==1)
 return {'outcome':'UNDETERMINED','checks':c,'dependencies':{p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in DEPS},'corner':'existing subtraction admits zero-curl radial-chart transgression; not unique global corner law','formal_tail':'omega_h=99h rho/4*(Sinv_ii+(wTSinvw-1)/r^2); integral grows linearly','ceiling':'Full primitive finite-h current/remainder, on-shell tangent domain and global corner patching uncomputed; no phase-space exclusion'}
if __name__=='__main__':
 d=build()
 if '--verify' in sys.argv:assert d==json.loads(OUT.read_text());print('verified',len(d['checks']))
 else:OUT.write_text(json.dumps(d,indent=2)+'\n');print('produced',len(d['checks']))
