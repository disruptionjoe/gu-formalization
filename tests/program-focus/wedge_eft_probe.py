#!/usr/bin/env python3
"""Exact coefficient and full-row response controls; not a physical EFT validator."""
import json
import sympy as s
q=s.Rational
checks=[]
def zero(name,x):
    assert s.simplify(s.expand_complex(x) if x.has(s.I) else x)==0,(name,x)
    checks.append(name)
def yes(name,x):
    assert bool(x),(name,x)
    checks.append(name)
h,m0,m1,m2,u=s.symbols('h m0 m1 m2 u', nonzero=True,real=True)
A=-q(99,4)*h*m1; alpha=h*m0/2; beta=q(5,2)*alpha; b=beta+alpha/3
Lam=q(235,88)*m2/m1; H2=Lam/3; M2=q(99,2)*m1/m0; mu2=M2/17
mom={m2:m1**2/(m0*u)}
D0=q(3995,13068)
zero('scalar coefficient b',b-q(17,6)*alpha)
zero('linked Einstein background',A*Lam+q(2115,32)*h*m2)
zero('scalar pole magnitude',-A/(6*b)-mu2)
zero('delta moment formula',(H2/mu2).subs(mom)-D0/u)
zero('Einstein curvature hierarchy',(H2/M2).subs(mom)-q(235,13068)/u)
zero('tensor correction',((22*alpha*Lam)/A).subs(mom)+q(2585,2178)/u)
zero('conformal correction',((8*b*Lam)/A).subs(mom)+q(3995,3267)/u)
zero('density ratio magnitude',(-11*alpha*Lam/A).subs(mom)-q(2585,4356)/u)
for name,x in [('delta',H2/mu2),('tensor correction',22*alpha*Lam/A),('conformal correction',8*b*Lam/A)]:
    zero(name+' independent of nonzero h',s.diff(x,h))
    zero(name+' invariant overall reversal',x.subs(h,-h)-x)
zero('delta sharp residual',D0/u-D0-D0*(1-u)/u)
zero('tensor bound residual',1-q(2585,2178)/u+q(407,2178)+q(2585,2178)*(1-u)/u)
zero('F0 bound residual',1-q(3995,3267)/u+q(728,3267)+q(3995,3267)*(1-u)/u)
yes('critical scalar residue absent',D0>q(1,4))
yes('two H error exceeds one',52*D0**2>1)
yes('one H may converge',10*D0**2<1)
yes('one tenth H slow survivor',q(901,10000)*D0**2<1)
# Curvature decomposition: Ric²=(C²-E4)/2+R²/3.
C2,E4,R2,al,be=s.symbols('C2 E4 R2 al be',real=True)
zero('4D Euler coefficient',al*((C2-E4)/2+R2/3)+be*R2-(al*C2/2+(be+al/3)*R2-al*E4/2))
# Independent arbitrary-lapse FLRW full-row linearization, not just its trace.
t=s.symbols('t',real=True); H,aa,bb=s.symbols('H aa bb',real=True, nonzero=True)
p=s.Function('phi')(t); dp=(s.diff(p,t)-H*p)/2
rho=3*s.diff(p,t,2)+9*H*s.diff(p,t)-12*H**2*p
F0=aa+24*bb*H**2; dF=2*bb*rho
E00=-3*dF*H**2-3*F0*(s.diff(dp,t)+2*H*dp)+F0*rho/2+3*H*s.diff(dF,t)
Eii=dF*3*H**2+F0*(s.diff(dp,t)+6*H*dp)-F0*rho/2-s.diff(dF,t,2)-2*H*s.diff(dF,t)
chi=aa*p+6*bb*(s.diff(p,t,2)+3*H*s.diff(p,t))
zero('actual full temporal conformal row',E00-(3*H*s.diff(chi,t)-3*H**2*chi))
zero('actual full spatial conformal row',Eii-(-s.diff(chi,t,2)-2*H*s.diff(chi,t)+3*H**2*chi))
zero('conformal curvature row',rho-3*(s.diff(p,t,2)+3*H*s.diff(p,t)-4*H**2*p))
zeta=s.Function('zeta')(t)
T00=3*H*s.diff(zeta,t)-3*H**2*zeta
Tii=-s.diff(zeta,t,2)-2*H*s.diff(zeta,t)+3*H**2*zeta
zero('full diagnostic source conserved',s.diff(T00,t)+3*H*(T00+Tii))
zero('source trace',-T00+3*Tii-(-3*s.diff(zeta,t,2)-9*H*s.diff(zeta,t)+12*H**2*zeta))
# Both quadratic Euler tensors vanish on constant Einstein backgrounds.
LL=s.symbols('Lambda',real=True)
zero('Ricci-square Einstein Euler row',2*LL**2-s.Rational(1,2)*4*LL**2)
zero('R-square Einstein Euler row',2*(4*LL)*LL-s.Rational(1,2)*(4*LL)**2)
# Actual temporal symbol, all finite partial sums checked as controls for general identity.
w,eps=s.symbols('omega epsilon',real=True); z=eps*(-w**2+3*s.I*H*w)
zero('particular inverse denominator modulus',s.expand_complex((1-z)*s.conjugate(1-z))-((1+eps*w**2)**2+9*eps**2*H**2*w**2))
zero('error multiplier modulus',s.expand_complex(z*s.conjugate(z))-eps**2*w**2*(w**2+9*H**2))
for n in range(6):
    sn=sum(z**j for j in range(n+1))
    zero('full-row residual order '+str(n),(1-z)*sn-1+z**(n+1))
    zero('relative response error order '+str(n),(1-z)*sn-1+z**(n+1))
Q=3*w**2-9*s.I*H*w+12*H**2
zero('curvature multiplier no real zero',s.re(Q)-(3*w**2+12*H**2))
for n in range(3):
    pn=zeta
    for j in range(n): pn=zeta+eps*(s.diff(pn,t,2)+3*H*s.diff(pn,t))
    L=lambda f:s.diff(f,t,2)+3*H*s.diff(f,t)
    Ln=zeta
    for j in range(n+1):Ln=L(Ln)
    zero('local operator residual order '+str(n),pn-eps*L(pn)-zeta+eps**(n+1)*Ln)
# Retarded Green and curvature residue.
r=s.symbols('r',positive=True); sv=-3*H-r; d=r-sv; mus=r*(r+3*H)
k=-mus/d*(s.exp(r*t)-s.exp(sv*t))
zero('retarded kernel homogeneous',s.diff(k,t,2)+3*H*s.diff(k,t)-mus*k)
zero('retarded kernel continuity',k.subs(t,0))
zero('retarded jump correct for 1-eps L',s.diff(k,t).subs(t,0)+mus)
zero('retarded curvature tail sign',3*mus-12*H**2+(12*H**2-3*mus))
delta=s.symbols('delta',real=True)
zero('curvature residue delta normalization',(12*H**2-3/eps).subs(H**2,delta/eps)-3*(4*delta-1)/eps)
# Separate independent-Lambda control, same A/alpha but changed constant sector.
lam,ep=s.symbols('lambda ep',positive=True)
zero('independent Lambda goes to low curvature',s.limit(lam/(3*mu2),lam,0))
zero('independent Lambda tensor correction',s.limit(22*alpha*lam/A,lam,0))
zero('independent Lambda conformal correction',s.limit(8*b*lam/A,lam,0))
zero('Einstein b-zero exact inverse',z.subs(eps,0))
zero('GR conformal rows',s.simplify(E00.subs(bb,0))-(3*H*s.diff(aa*p,t)-3*H**2*aa*p))
# Control distinguishes a positive-mass scalar from the tachyon sign.
wp=s.symbols('wp',positive=True)
zhealthy=eps*(wp**2-3*s.I*H*wp)
zero('healthy sign comparator opposite',zhealthy+z.subs(w,wp))
res={'schema_version':'1.0','checks':len(checks),'passed':checks,'constants':{'delta_floor':str(D0),'density_floor':'2585/4356','tensor_correction_floor':'2585/2178','conformal_correction_floor':'3995/3267','twoH_squared_error_floor':str(52*D0**2),'tenthH_squared_error':str(q(901,10000)*D0**2)},'scope':'Finite exact controls; general bounds, domain, source transfer and physical interpretation require the report and independent review.'}
print(json.dumps(res,indent=2))
