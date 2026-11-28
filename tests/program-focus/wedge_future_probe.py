#!/usr/bin/env python3
"""Exact finite cores of the future-stable wedge FLRW result.
Stable-manifold existence, asymptotics and source custody are reviewed prose.
"""
from pathlib import Path
import sympy as s
import json,hashlib,argparse,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
DEPS=['explorations/conditional-build/wedge-observable-bridge-2026-11-28.md','explorations/conditional-build/bet-cosmology-nonlinear-roll-2026-11-28.md','explorations/conditional-build/wedge-causal-source-response-2026-11-28.md']
def build():
 checks=[]
 def ck(k,v):assert v,k;checks.append(k)
 def zero(x):return s.factor(x)==0
 H,F,v,d,r,a,b,c,k,P=s.symbols('H F v d r a b c k P',positive=True)
 F0=4*b*c/a-a;U=(F+a)**2/(4*b)-c;mu=a/(6*b)
 ode=s.Matrix([(F+a)/(12*b)-2*H**2,v,mu*(F-F0)-3*H*v+k*d/3,-3*H*d,-4*H*r]);state=[H,F,v,d,r]
 C=3*F*H**2-U/2+3*H*v-k*(d+r)
 lie=lambda f:sum(s.diff(f,x)*y for x,y in zip(state,ode))
 ck('full constraint propagation',zero(lie(C)+4*H*C))
 N=-2*P*ode[0]-d-s.Rational(4,3)*r;rho=3*P*H**2-d-r
 ck('residual DE conservation',zero(lie(rho)+3*H*N))
 h,g=s.symbols('h g',positive=True);aa=6*b*g*(g+3*h);cc=6*aa*h*h;ff=24*b*h*h-aa;lam=-3*h-g;mm=g*(g+3*h)
 ck('positive-F discriminant factor',s.factor(ff)==-6*b*(g-h)*(g+4*h))
 ck('scalar roots',zero(g*g+3*h*g-mm)and zero(lam*lam+3*h*lam-mm))
 ck('root separation',zero(g-lam-(3*h+2*g)))
 eq={a:aa,c:cc,H:h,F:ff,v:0,d:0,r:0}
 ck('full deSitter equilibrium',all(zero(x.subs(eq,simultaneous=True))for x in ode))
 ck('deSitter constraint',zero(C.subs(eq,simultaneous=True)))
 J=ode.jacobian(state).subs(eq,simultaneous=True)
 C1=s.Matrix([[s.diff(C,x).subs(eq,simultaneous=True)for x in state]])
 eig={'stable':(lam,s.Matrix([(h-lam)/(2*ff),1,lam,0,0])), 'unstable':(g,s.Matrix([(h-g)/(2*ff),1,g,0,0])), 'dust':(-3*h,s.Matrix([-k/(6*aa*h),-k/(3*mm),k*h/mm,1,0])), 'radiation':(-4*h,s.Matrix([k/(6*ff*h),0,0,0,1]))}
 for name,(z,V) in eig.items():
  ck(name+' full5row eigenvector',all(zero(x)for x in J*V-z*V))
  ck(name+' linear constraint',zero((C1*V)[0]))
 E=s.Matrix.hstack(*(V[1:,:]for z,V in eig.values()))
 ck('four independent constrained modes',zero(E.det()-(g-lam)))
 Nj=s.Matrix([[s.diff(N,x).subs(eq,simultaneous=True)for x in state]])
 Cs=-P*lam*(h-lam)/ff;Cm=1+P*k/aa;Cr=s.Rational(4,3)*(P*k/ff-1)
 for name,value in [('stable',Cs),('dust',-Cm),('radiation',Cr)]:ck(name+' DE coefficient',zero((Nj*eig[name][1])[0]-value))
 ck('stable coefficient positive factor',zero(Cs-P*(3*h+g)*(4*h+g)/ff))
 ck('dust H derivative positive',zero((-3*h)*eig['dust'][1][0]-k/(2*aa)))
 S,M,R=s.symbols('S M R',real=True)
 N1=Cs*S-Cm*M+Cr*R;Nd1=lam*Cs*S+3*h*Cm*M-4*h*Cr*R
 crossing=s.factor(Nd1.subs(S,(Cm*M-Cr*R)/Cs))
 ck('crossing derivative normal form',zero(crossing-(-g*Cm*M-(h-g)*Cr*R)))
 ck('critical crossing linear dust factor',zero(crossing.subs(P,ff/k)+g*(1+ff/aa)*M))
 # Exact radiation-only invariant family, H²=h²+k*r/(3F*).
 rad={F:ff,v:0,d:0,a:aa,c:cc}
 rr=s.symbols('rr',positive=True);hr=s.sqrt(h*h+k*rr/(3*ff));rad[H]=hr;rad[r]=rr
 ck('exact radiation constraint',zero(C.subs(rad,simultaneous=True)))
 ck('exact radiation F and v stationary',zero(ode[1].subs(rad,simultaneous=True))and zero(ode[2].subs(rad,simultaneous=True)))
 ck('exact radiation H evolution',zero(ode[0].subs(rad,simultaneous=True)+2*k*rr/(3*ff)))
 ck('radiation family tangency',zero(2*hr*ode[0].subs(rad,simultaneous=True)-k*(-4*hr*rr)/(3*ff)))
 ck('exact radiation residual N',zero(N.subs(rad,simultaneous=True)-Cr*rr))
 ck('critical radiation N zero',zero(N.subs(rad,simultaneous=True).subs(P,ff/k)))
 ck('critical radiation density constant',zero(rho.subs(rad,simultaneous=True).subs(P,ff/k)-3*ff*h*h/k))
 # Rational native-compatible point: b2,a21,c126,H1,g1/2,F27.
 native={b:2,h:1,g:s.Rational(1,2),k:1}
 ck('rational coefficient owner',(aa.subs(native),cc.subs(native),ff.subs(native))==(21,126,27))
 hh=s.Rational(24,17);m0=1;m1=s.Rational(119,198);m2=s.Rational(476,705)
 ck('native positive moments',m1*m1<m0*m2 and 99*hh*m1/4==21 and 17*hh*m0/12==2 and 2115*hh*m2/16==126)
 for pp in [1,27,54]:
  vals=dict(native);vals[P]=pp
  cm=Cm.subs(vals);cr=Cr.subs(vals);cs=Cs.subs(vals)
  ck('positive scalar and dust coefficients P'+str(pp),cs>0 and cm>0)
  ck('dust dominated downward P'+str(pp),crossing.subs(vals).subs({M:1,R:0})<0)
  ck('radiation sign regime P'+str(pp),s.sign(cr)==s.sign(pp-27))
 ck('subcritical radiation dominated upward',crossing.subs(native).subs({P:1,M:0,R:1})>0)
 # One linear profile has two transverse crossings; nonlinear persistence is prose.
 # e^(3t) N=-D+A exp(-t/2)-B exp(-t), choose D1,A3,B2.
 z=s.symbols('z',real=True);poly=-1+3*z-2*z*z
 ck('two simple linear crossings',zero(poly.subs(z,1))and zero(poly.subs(z,s.Rational(1,2)))and s.diff(poly,z).subs(z,1)==-1 and s.diff(poly,z).subs(z,s.Rational(1,2))==1)
 ck('crossing time orientations',(-s.Rational(1,2)*z*s.diff(poly,z)).subs(z,1)>0 and (-s.Rational(1,2)*z*s.diff(poly,z)).subs(z,s.Rational(1,2))<0)
 ck('not a growing-mode profile',zero((lam+3*h).subs(native)+s.Rational(1,2)))
 # Standard GR control with calibrated P: Hdot=-(d+4r/3)/(2P).
 ck('GR residual diagnostic zero',zero(-2*P*(-(d+s.Rational(4,3)*r)/(2*P))-d-s.Rational(4,3)*r))
 ck('finite-moment rate bound',s.Rational(13068,3995)<4)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'formulas':{'future_state_dimension':'4 constrained ->3 local stable; vacuum2->1','dust_ratio':'N_DE/rho_m -> -(1+P*kappa/a)','crossing':'Ndot at N0 = -g Cm rho_m -(H-g) Cr rho_r +O((rho_m+rho_r)^2)','critical':'P*kappa=F*: exact radiation family N0; positive dust crossing downward locally'},'dependencies':{x:hashlib.sha256((ROOT/x).read_bytes()).hexdigest()for x in DEPS},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'limits':['Finite algebra only; stable-manifold, asymptotic and crossing persistence arguments reviewed separately.','No physical state selector, CW-to-wedge bridge, current quotient, tensor stability or empirical fit.']}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--output');args=ap.parse_args();out=json.dumps(build(),indent=2)+'\n'
 if args.output:Path(args.output).write_text(out)
 else:print(out,end='')
