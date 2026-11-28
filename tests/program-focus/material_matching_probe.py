#!/usr/bin/env python3
"""Exact finite-body/current algebra. ODE positivity proof is reviewed prose."""
import argparse,json,hashlib
from pathlib import Path
import sympy as s
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--output',type=Path);a=p.parse_args();checks=[]
def zero(name,expr):
 assert s.simplify(expr)==0,(name,s.simplify(expr));checks.append(name)
def truth(name,b):
 assert bool(b),name;checks.append(name)
r,K,mu,A,al,be,lam,q=s.symbols('r K mu A al be lam q',nonzero=True,real=True)
f=1-K*r*r;weight=r*r*f
w=s.Function('w')(r);Q=s.Function('Q')(r)
zero('Wronskian identity',s.diff(weight*(w*s.diff(Q,r)-s.diff(w,r)*Q),r)-w*(s.diff(weight*s.diff(Q,r),r)+mu*r*r*Q)+Q*(s.diff(weight*s.diff(w,r),r)+mu*r*r*w))
def L(x):return s.cancel(s.diff(weight*s.diff(x,r),r)/(r*r))
zero('radial scalar box',L(Q)-f*s.diff(Q,r,2)-(2/r-4*K*r)*s.diff(Q,r))
bound=s.Rational(13068,3995)
zero('uniform radius squared',6/(6+bound)-s.Rational(3995,6173))
zero('half Hubble lower weight',1-bound/18-s.Rational(3269,3995))
truth('positive lower weight',s.Rational(3269,3995)>0)
for x in [s.Rational(0),s.Rational(1,16),s.Rational(1,4)]:
 truth('rational positivity control '+str(x),1-bound*x/(6*(1-x))>=s.Rational(3269,3995))
zero('constant-density conserved pressure',s.diff(s.sqrt(1-K*s.Symbol('R',real=True)**2)/s.sqrt(f)-1,r)+(s.sqrt(1-K*s.Symbol('R',real=True)**2)/s.sqrt(f))*(-K*r/f))
# Radial polynomial homogeneous controls, not positive-reference coefficient points.
for d,ww in [(0,s.Integer(1)),(10,1-s.Rational(5,3)*K*r*r),(28,1-s.Rational(14,3)*K*r*r+s.Rational(21,5)*K*K*r**4)]:
 zero('homogeneous polynomial '+str(d),L(ww)+d*K*ww)
 seed=(s.Rational(1,4)-r*r)**3
 dressed=(-d*K*seed-L(seed)) # A/(17alpha)=-dK
 zero('dressed boundary integral '+str(d),s.integrate((r*r*ww*dressed).subs(K,1),(r,0,s.Rational(1,2))))
 zero('seed boundary value '+str(d),seed.subs(r,s.Rational(1,2)))
 zero('seed boundary derivative '+str(d),s.diff(seed,r).subs(r,s.Rational(1,2)))
# Full covariant trace, trD=3box+12K. B=A+(6alpha+24beta)K.
z=s.symbols('z')
B=A+(6*al+24*be)*K
trace=B+al*(z-2*K)-(al+2*be)*(3*z+12*K)+8*al*K
zero('general covariant trace',trace-(A-2*(al+3*be)*z))
zero('wedge trace',trace.subs(be,s.Rational(5,2)*al)-(A-17*al*z))
# Flat static full rows, Delta=-q and U=-lambda rho/(2q).
rho=s.symbols('rho');U=-lam*rho/(2*q)
e00=-2*A*q*U+2*(al+2*be)*q*q*U-2*(al+4*be)*q*q*U
spatial=A*(U-U)-(al+4*be)*q*U+(3*al+8*be)*q*U
zero('full time contact row',e00-lam*(A+2*be*q)*rho)
zero('full spatial contact row',spatial+lam*(al+2*be)*rho)
zero('flat trace contact',-e00+2*q*spatial-lam*(-A-2*(al+3*be)*q)*rho)
zero('wedge time coefficient',(2*be).subs(be,s.Rational(5,2)*al)-5*al)
zero('wedge spatial coefficient',(al+2*be).subs(be,s.Rational(5,2)*al)-6*al)
truth('density-only mutation misses spatial row',s.simplify(spatial)!=0)
# Fourier transverse tensor enforces conservation for all wavevectors.
x=s.Matrix(s.symbols('x0:3'));M=(x.dot(x))*s.eye(3)-x*x.T
for i in range(3):zero('transverse stress '+str(i),(x.T*M)[i])
zero('transverse stress trace',s.trace(M)-2*x.dot(x))
# True exact flat healthy comparator and GR limit are different differential order.
zero('GR minimal source',e00.subs({al:0,be:0})-lam*A*rho)
zero('GR spatial source',spatial.subs({al:0,be:0}))
truth('minimal wedge source mutation fails',s.simplify((e00-lam*A*rho).subs(be,s.Rational(5,2)*al))!=0)
# Reciprocal polynomial toy: source AND detector; no GU adoption.
zero('double-dressing exchange',(A+al*q)**2/(q*(A+al*q))-(A/q+al))
# General finite block Schur/source/detector identity, independent rational controls.
for C in [s.Matrix([[2,1],[1,3]]),s.Matrix([[-2,1],[1,3]])]:
 G=s.Matrix([[1,2],[3,1]]);P=s.Matrix([[7,1],[1,8]]);H=P.row_join(G.T).col_join(G.row_join(C))
 j=s.Matrix([1,2,3,4]);rr=s.Matrix([2,-1,4,1]);ci=C.inv();he=P-G.T*ci*G
 je=j[:2,0]-G.T*ci*j[2:,0];re=rr[:2,0]-G.T*ci*rr[2:,0]
 zero('full Schur exchange '+str(C[0,0]),(rr.T*H.inv()*j)[0]-(re.T*he.inv()*je)[0]-(rr[2:,0].T*ci*j[2:,0])[0])
# Immutable dependencies used as provenance; hash equality is not fresh validation.
deps=['explorations/conditional-build/wedge-static-gravity-2026-11-28.md','explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md','lab/active-research/joe-directed/prediction-kickoff/matter-light-reciprocity-2026-10-27.md']
res={'status':'PASS','checks':len(checks),'check_names':checks,'exact_constants':{'mu2_over_K_max':'13068/3995','uniform_KR2_open_bound':'3995/6173','weight_lower_for_HR_le_half':'3269/3995'},'dependencies':[{'ref':x,'sha256':hashlib.sha256((a.repo/x).read_bytes()).hexdigest()}for x in deps],'ceiling':'Exact identities and rational controls, not formal ODE existence/positivity, native physical transfer or finite-distance force bound.'}
if a.output:a.output.write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({'status':res['status'],'checks':len(checks)}))
