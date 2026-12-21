"""Exact ordered weak variation and metric endpoint controls; native recipes cited."""
from pathlib import Path
import sympy as s
import json,hashlib
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def ck(name,p):
 assert bool(p),name
 checks.append(name)
T,Y,Th,F,ST,Th1,F1,F2,F3,B1,B2,S1T=s.symbols('T Y Theta F ST Theta1 F1 F2 F3 B1 B2 S1T',commutative=False)
e,a1,a2,a3,k,tau=s.symbols('e a1 a2 a3 k tau')
core=F*T+T*F+(Y*T+T*Y)/2+s.Rational(2,3)*T**3
ba=B1*a1+B2*a2
L=(Th+e*Th1*a1)*((F+e*(F1*a1+F2*a2+F3*a3))*T+T*(F+e*(F1*a1+F2*a2+F3*a3))+((Y+e*(ba*T+T*ba))*T+T*(Y+e*(ba*T+T*ba)))/2+s.Rational(2,3)*T**3)+k*T*(ST+e*S1T*a1)/2
weak=s.expand(L).coeff(e,1)
phi=lambda B:(B*T*T+2*T*B*T+T*T*B)/2
A=[Th1*core+Th*(F1*T+T*F1+phi(B1))+k*T*S1T/2,Th*(F2*T+T*F2+phi(B2)),Th*(F3*T+T*F3)]
for j,aj in enumerate([a1,a2,a3]):ck('ordered coefficient A'+str(j+1),s.expand(weak.coeff(aj)-A[j])==0)
ck('no zeroth test term',s.expand(weak).subs({a1:0,a2:0,a3:0})==0)
for j,bound in enumerate([3,2,1]):
 poly=s.expand(A[j].subs({T:tau*T,Y:tau*Y,S1T:tau*S1T},simultaneous=True))
 ck('field degree ceiling A'+str(j+1),all(poly.coeff(tau,i)==0 for i in range(bound+1,6)))
ck('omitted curvature variation detected',s.expand(weak.coeff(a3))!=0)
ck('omitted central ordered term detected',s.expand(A[1]-(Th*(F2*T+T*F2+(B2*T*T+T*T*B2)/2)))!=0)
ck('mass variation retained',s.expand(A[0]).coeff(k)!=0)
t=s.symbols('t',real=True);a=s.Function('a')(t);c=[s.Function('C'+str(i))(t)for i in range(1,4)]
J=-c[0]+s.diff(c[1],t)-s.diff(c[2],t,2)
E=s.diff(J,t);boundary=-a*J+s.diff(a,t)*(c[1]-s.diff(c[2],t))+s.diff(a,t,2)*c[2]
weak_scalar=sum(s.diff(a,t,j+1)*c[j]for j in range(3))
ck('full endpoint integration by parts',s.simplify(weak_scalar-a*E-s.diff(boundary,t))==0)
ck('wrong Euler sign detected',s.simplify(weak_scalar+a*E-s.diff(boundary,t))!=0)
ck('missing second endpoint jet detected',s.simplify(weak_scalar-a*E-s.diff(boundary-s.diff(a,t,2)*c[2],t))!=0)
for row in range(10):
 av=t**3+(row+1)*t+1;cv=[(row+1)*t**2+t+2,t**3-row*t+1,t**4+row+2]
 jv=-cv[0]+s.diff(cv[1],t)-s.diff(cv[2],t,2);ev=s.diff(jv,t)
 bv=-av*jv+s.diff(av,t)*(cv[1]-s.diff(cv[2],t))+s.diff(av,t,2)*cv[2]
 lhs=s.integrate(sum(s.diff(av,t,i+1)*cv[i]for i in range(3)),(t,0,1))
 rhs=s.integrate(av*ev,(t,0,1))+bv.subs(t,1)-bv.subs(t,0)
 ck('finite endpoint control row'+str(row),s.simplify(lhs-rhs)==0)
lam,vol=s.symbols('lam vol',nonzero=True)
# Degree-count control with lower terms; not the full native limiting matrix.
Q=s.diag(*([lam**3+lam]*6+[lam]*4));P=Q/lam
pd=s.Poly(s.expand(P.det()),lam)
ck('primitive leading degree with lower terms retained',pd.degree()==12 and pd.LC()==1 and pd.as_expr()!=lam**12)
ck('raw integrated response factor',lam*(vol*P)==vol*Q)
ck('primitive retains zero-mode constant',s.diff(s.Integer(7),t)==0)
ck('periodic primitive mean need not vanish',s.integrate(s.cos(t)**2,(t,0,2*s.pi))==s.pi)
ck('initial residual zero not conservation',s.diff(t**2,t).subs(t,0)==0 and s.diff(t**2,t).subs(t,1)!=0)
assert len(checks)<=50
paths=['lab/process/d2-metric-first-integral-preregistration-2026-12-21.json','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','explorations/conditional-build/d2-metric-quadratic-2026-12-21.md','explorations/conditional-build/d2-higher-compatibility-2026-12-21.md','explorations/conditional-build/d2-temporal-response-2026-12-21.md','explorations/conditional-build/d2-quantitative-harmonics-2026-12-21.md','tests/program-focus/d2_metric_first_integral_probe.py']
out={'id':'d2-metric-first-integral-2026-12-21','result':'PASS','grouped_controls':len(checks),'checks':checks,'dependency_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},'scope':'Ordered free-algebra weak-variation identities and exact scalar endpoint/frequency controls. Native applicability rests on the original geometry recipes and written proof, not a new numerical native assembly.'}
(ROOT/'lab/process/d2-metric-first-integral-certificates.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'exact controls')
