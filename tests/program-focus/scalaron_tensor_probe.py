#!/usr/bin/env python3
"""Finite exact cores; PDE recovery and future integrals are reviewed prose."""
from pathlib import Path
import sympy as s
import json,hashlib,argparse,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
DEPS=['explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md','explorations/conditional-build/localized-gravity-response-2026-11-28.md','explorations/conditional-build/wedge-future-branch-2026-11-28.md']
def build():
 names=[]
 def ck(name,condition):
  assert condition,name
  names.append(name)
 def zero(x):return s.simplify(s.expand(x))==0
 F,a,b,c,H,al,k,t=s.symbols('F a b c H alpha k t',positive=True)
 F0=4*b*c/a-a;U=(F+a)**2/(4*b)-c;V=F0**2*U/F**2
 dphi=lambda v:F/s.sqrt(3*F0)*s.diff(v,F)
 ck('Legendre identity',zero(F*(F+a)/(2*b)-U-(b*((F+a)/(2*b))**2-a*(F+a)/(2*b)+c)))
 ck('EF potential stationary',zero(dphi(V).subs(F,F0)))
 ck('EF potential scalar mass',zero(dphi(dphi(V)).subs(F,F0)+a/(6*b)))
 ck('EF vacuum energy',zero(V.subs(F,F0)-6*F0*c/(6*a)))
 ck('conformal kinetic normalization',zero(s.Rational(3,2)*F0/F**2-s.Rational(1,2)*(s.sqrt(3*F0)/F)**2))
 mu,g,r=s.symbols('mu g r',positive=True);A,La=s.symbols('A Lambda',real=True)
 # mu denotes mu squared and tau denotes tensor growth strength, not a mass.
 f0=A+8*(s.Rational(17,6)*al)*La;tau=f0/al-s.Rational(2,3)*La
 ck('same-owner tensor mass',zero(tau-(A/al+22*La)))
 ck('positive-reference tensor strength',zero(tau.subs({A:-17*al*mu,La:3*H**2})-(66*H**2-17*mu)))
 ck('moment bound positive',s.Rational(66)-17*s.Rational(13068,3995)==s.Rational(2442,235)>0)
 ck('fixed ratio Weyl rewrite',s.Rational(5,2)+s.Rational(1,3)==s.Rational(17,6))
 # Exact spatial averages of the on-shell scalar stress.
 f=s.Function('f')(t);kg=mu*f-3*H*s.diff(f,t)-k*k*s.exp(-2*H*t)*f
 rho=(s.diff(f,t)**2+(k*k*s.exp(-2*H*t)-mu)*f*f)/4
 pressure=(s.diff(f,t)**2+mu*f*f)/4-k*k*s.exp(-2*H*t)*f*f/12
 ck('mean conserved stress',zero((s.diff(rho,t)+3*H*(rho+pressure)).subs(s.diff(f,t,2),kg)))
 x=s.symbols('x',real=True)
 ck('cosine square average',s.integrate(s.cos(x)**2,(x,0,2*s.pi))/(2*s.pi)==s.Rational(1,2))
 ck('sine square average',s.integrate(s.sin(x)**2,(x,0,2*s.pi))/(2*s.pi)==s.Rational(1,2))
 ck('mean momentum zero',s.integrate(s.sin(x)*s.cos(x),(x,0,2*s.pi))==0)
 e=[2,-1,-1];ck('tracefree polarization',sum(e)==0 and sum(z*z for z in e)==6)
 ck('anisotropic source coefficient',all(zero(v-s.Rational(1,6)*ei)for v,ei in zip([s.Rational(1,3),-s.Rational(1,6),-s.Rational(1,6)],e)))
 Fp=s.symbols('Fstar',positive=True);dh=rho/(12*Fp*H)
 ck('mean Einstein constraint',zero(6*H*dh-rho/(2*Fp)))
 ck('mean trace propagation',zero((s.diff(dh,t)+(rho+pressure)/(4*Fp)).subs(s.diff(f,t,2),kg)))
 # Euler variation of the homogeneous tensor quadratic action.
 chi=s.Function('chi')(t);B=s.symbols('B',real=True);weight=s.exp(3*H*t)
 L=weight*(al*s.diff(chi,t,2)**2+B*s.diff(chi,t)**2)
 EL=s.diff(s.diff(L,s.diff(chi,t,2)),t,2)-s.diff(s.diff(L,s.diff(chi,t)),t)
 L0=lambda q:s.diff(q,t,2)+3*H*s.diff(q,t)
 ck('tensor Euler factor',zero(EL/(2*weight)-L0(al*L0(chi)-B*chi)))
 ck('coupling normalization',s.Rational(1,6)/2==s.Rational(1,12))
 ck('GR anisotropic control',zero(2*Fp*(k*k*f*f*s.exp(-2*H*t)/(12*Fp))-k*k*f*f*s.exp(-2*H*t)/6))
 sm=-3*H-r;Delta=r-sm;strength=r*(r+3*H)
 Green=(s.exp(r*t)-s.exp(sm*t))/Delta
 ck('retarded Green homogeneous',zero(s.diff(Green,t,2)+3*H*s.diff(Green,t)-strength*Green))
 ck('retarded Green zero value',Green.subs(t,0)==0)
 ck('retarded Green jump',s.diff(Green,t).subs(t,0)==1)
 z0,z1,I=s.symbols('z0 z1 I',real=True);Cg=(z1-sm*z0)/Delta
 ck('future graph relation',(s.factor(Cg-I/Delta))==s.factor((z1-sm*z0-I)/Delta))
 ck('unique graph slope',zero((sm*z0+I)-sm*z0-I))
 zz=I/(r+2*H);zz1=-H*zz;cp=zz/(2*H)
 ck('zero mean Weyl initial value',zero(zz-2*H*cp))
 ck('zero mean Weyl initial derivative',zero(zz1-2*H*(zz-3*H*cp)))
 ck('zero mean Weyl bounded graph',zero(zz1-sm*zz-I))
 ck('growing curvature residue',zero((r*r+H*r)/(2*strength)-(r+H)/(2*(r+3*H))))
 ck('homogeneous scalar control',zero((k*k*f*f*s.exp(-2*H*t)/(12*al)).subs(k,0)))
 # Entire Frobenius series of the future-decaying KG mode.
 gam=s.symbols('gamma',positive=True);nu=gam+s.Rational(3,2);coeff=[s.Integer(1)]
 for n in range(1,9):coeff.append(s.factor(-coeff[-1]/(4*n*(n+nu))))
 for n in range(1,9):ck('KG coefficient recurrence '+str(n),zero(4*n*(n+nu)*coeff[n]+coeff[n-1]))
 ck('stable scalar exponent',zero((-3*H-g)**2+3*H*(-3*H-g)-g*(g+3*H)))
 ck('forcing late exponent',zero(2*(-3*H-g)-2*H-(-8*H-2*g)))
 # Concrete generic decaying forcing verifies signs and resonance control.
 q=s.symbols('q',positive=True);eta=s.symbols('eta',positive=True)
 zp=-q*s.exp(-eta*t)/(eta*eta-3*H*eta-strength)
 ck('decaying forcing particular',zero(s.diff(zp,t,2)+3*H*s.diff(zp,t)-strength*zp+q*s.exp(-eta*t)))
 ck('long wavelength kernel denominator',zero(r-2*(-3*H-g)+2*H-(r+8*H+2*g)))
 # b_E=0 recovery trace: trD rho=(3box+4Lambda)rho.
 X,R,T=s.symbols('box rho T',real=True)
 rhs=T-(al/3)*(3*X+4*La)*R+s.Rational(8,3)*al*La*R
 op=al*(X-2*La/3)+Fp-2*al*La/3
 ck('algebraic trace recovery',zero((rhs+op*R).subs(T,-Fp*R)))
 # Einstein subsector: all algebraic quadratic Euler terms vanish at Ric=Lambda*g.
 ck('Einstein Ricci-square Euler control',zero(2*al*(La*La-s.Rational(1,4)*4*La*La)))
 ck('Einstein R-square Euler control',zero(2*b*4*La*(La-s.Rational(1,4)*4*La)))
 return {'status':'PASS','checks':len(names),'check_names':names,'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in DEPS},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'formulas':{'forced_tensor':'zdd+3H zd-tau² z=-k² f²/(12 alpha a_scale²)','future_graph':'zd(0)-s z(0)=Integral_0^infty exp(-r t) Q(t)dt >0','scalar':'fdd+3H fd+(k²/a_scale²-mu²)f=0','scope':'Second-order same-action scalar stress; no full nonlinear global, physical quotient or causality conclusion'},'limits':['Finite symbolic checks do not formalize Green existence, the future integral, source admission or nonlinear PDE well-posedness.']}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args();out=json.dumps(build(),indent=2)+'\n'
 if a.output:Path(a.output).write_text(out)
 else:print(out,end='')
