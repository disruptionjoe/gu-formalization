"""Exact dictionary checks for the owned scalar toy, not a native GU result.
No files written; no change of base metric, state, or admission domain.
"""
import sympy as s

k, ell, mass2 = s.symbols('k ell mass2', real=True)
checks = []
def check(name, condition):
    assert condition, name
    checks.append(name)

omega2 = k*k-ell*ell
inferred_mass2 = s.expand(omega2-k*k)
check('mass identity', inferred_mass2 == -ell*ell)
check('zero transverse mode massless', inferred_mass2.subs(ell,0)==0)
check('owned (2,1) admitted', omega2.subs({k:2,ell:1})==3)
check('owned (2,1) negative mass squared', inferred_mass2.subs({k:2,ell:1})==-1)
check('spatial-extra-direction control reverses sign', s.expand((k*k+ell*ell)-k*k)==ell*ell)
t,x=s.symbols('t x',real=True)
r=s.cos(s.sqrt(3)*t)*s.cos(2*x)
boxr=s.diff(r,t,2)-s.diff(r,x,2)
check('direct section equation is negative mass KG', s.simplify(boxr-r)==0)
check('planted positive-mass assignment rejected', s.simplify(boxr+r)!=0)
alpha=s.Rational(1,2)
line_omega2=s.factor(omega2.subs(ell,alpha*k))
check('autonomous line changes speed', line_omega2==s.Rational(3,4)*k*k)
line_mass2=s.expand(line_omega2-k*k)
check('line mass depends on momentum', line_mass2.subs(k,2)==-1 and line_mass2.subs(k,4)==-4)
c=s.symbols('c',nonnegative=True)
check('fixed frequency differs from fixed mass', s.diff(c-k*k,k)==-2*k)
# The owner's two real solutions have the same section value and velocity,
# but this only tests the two-jet readout, not an algebraic time-slice axiom.
r1=s.cos(2*t)*s.cos(2*x)
check('owned section Cauchy data agree', s.simplify((r1-r).subs(t,0))==0 and s.diff(r1-r,t).subs(t,0)==0)
check('owned acceleration mismatch persists', s.simplify(s.diff(r1-r,t,2).subs(t,0)+s.cos(2*x))==0)
print(f'{len(checks)} exact dictionary/reuse checks PASS')
print('M^2=-ell^2 relative to original base; no positive-mass GFF identification of full admitted toy')
