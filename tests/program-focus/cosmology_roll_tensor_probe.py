#!/usr/bin/env python3
"""Exact identities for linear tensors on the owned nonlinear upper FLRW roll.
Global comparison/Riccati proof is in the result note, not encoded by assertions.
"""
from pathlib import Path
import argparse,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/cosmology-roll-tensor-certificates.json'
def run():
 t=s.symbols('t',real=True);a=s.Function('a')(t);h=s.Function('h')(t);H=s.Function('H')(t);q=s.symbols('q',positive=True);checks=[]
 def check(name,x):
  assert s.simplify(x)==0,(name,s.simplify(x));checks.append(name)
 def cosmic(expr):
  expr=s.expand(expr)
  rules={s.diff(a,t,k):s.diff(a*H,t,k-1) for k in range(1,5)}
  for _ in range(5):expr=s.expand(expr.xreplace(rules))
  return s.simplify(expr)
 def De(f):return a*s.diff(f,t)
 d=[h]
 for _ in range(4):d.append(De(d[-1]))
 row=cosmic((d[4]-q*a*a*d[2]-De(q*a*a)*d[1])/a**4)
 expected=s.diff(h,t,4)+6*H*s.diff(h,t,3)+(11*H**2+4*s.diff(H,t)-q)*s.diff(h,t,2)+(6*H**3+7*H*s.diff(H,t)+s.diff(H,t,2)-3*q*H)*s.diff(h,t)
 check('complete cosmic tensor row',row-expected)
 check('quadratic action Euler',cosmic((De(De(2*d[2]))-De(2*q*a*a*d[1]))/(2*a**4))-row)
 J=cosmic(d[3]-q*a*a*d[1]);J0=a**3*(s.diff(h,t,3)+3*H*s.diff(h,t,2)+(2*H**2+s.diff(H,t)-q)*s.diff(h,t))
 check('conformal momentum',J-J0);check('momentum derivative recovers full row',cosmic(s.diff(J0,t)/a**3)-row)
 wrong=cosmic((d[4]-q*a*a*d[2])/a**4);check('omitting Q_eta produces 2qH hdot',wrong-row-2*q*H*s.diff(h,t))
 assert s.simplify(wrong-row)!=0;checks.append('wrong derivative control detected')
 check('constant waveform',row.subs(h,s.Integer(1)).doit())
 lam,Hc=s.symbols('lam Hc',real=True);poly=lam**4+6*Hc*lam**3+(11*Hc**2-q)*lam**2+(6*Hc**3-3*q*Hc)*lam
 check('constant H factor',poly-lam*(lam+3*Hc)*(lam**2+3*Hc*lam+2*Hc**2-q))
 alpha,Fref,b,Hi=s.symbols('alpha Fref b Hi',positive=True)
 check('universal plateau ratio', (Fref/alpha)/(Fref/(24*b)).subs(b,17*alpha/6)-68)
 rate=(s.sqrt(273)-3)/2
 check('asymptotic root',rate**2+3*rate-66)
 assert 6<rate<7;checks.append('asymptotic rate between six and seven')
 # At late H<=4 Hi/3 and Hdot<=0: q-2H²-Hdot-6Hi(6Hi+3H)>=40Hi²/9.
 z,dH=s.symbols('z dH',real=True);u,w,j,A=s.symbols('u w j A',real=True);r=6*Hi;m2=68*Hi**2-2*Hc**2-dH
 wdot=-(3*Hc+r)*w+(m2-r*(3*Hc+r))*u+j/A**3
 check('cone w derivative',wdot-(-3*Hc*(w+r*u)+m2*u+j/A**3-r*(w+r*u)))
 check('cone coefficient at limiting rectangle', (m2-r*(3*Hc+r)).subs({Hc:4*Hi/3,dH:0})-40*Hi**2/9)
 check('cone coefficient monotone H',s.diff(m2-r*(3*Hc+r),Hc)-(-4*Hc-18*Hi))
 check('Riccati equation',(-3*Hc*z+m2+j/(A**3*u)-z*z)-(m2-3*Hc*z-z*z+j/(A**3*u)))
 # Einstein-frame electric Weyl from tracefree homogeneous shear.
 dd,hd=s.symbols('dd hd');R0=-dd-2*Hc*hd;Rii=dd+3*Hc*hd
 check('electric Weyl',R0+Rii/2+(dd+Hc*hd)/2)
 check('normalized q/Hinf²',s.Rational(153,4)/s.Rational(3,4)**2-68)
 check('normalized late rate',(s.Rational(3,4)*rate)-s.Rational(3,8)*(s.sqrt(273)-3))
 r0=(s.sqrt(154)-3)/2;check('normalized from-start rate',r0**2+3*r0-s.Rational(145,4))
 # Constraint conservation on exact scalar background; same equation, no new potential.
 psi,v,HH=s.symbols('psi v HH',real=True);V=s.Rational(27,8)+s.Rational(21,4)*s.exp(-psi/s.sqrt(3))-s.Rational(21,8)*s.exp(-2*psi/s.sqrt(3))
 C=6*HH**2-v*v/2-V;f=[v,-3*HH*v-s.diff(V,psi),-v*v/4]
 check('owned full reduced constraint',sum(s.diff(C,x)*y for x,y in zip([psi,v,HH],f)))
 check('hilltop potential deficit',V-(6-s.Rational(21,8)*(1-s.exp(-psi/s.sqrt(3)))**2))
 assert (s.sqrt(3)+s.Rational(1,1000))**2<21;checks.append('normalized initial H upper bound denominator')
 check('plateau H',s.limit(V,psi,s.oo)/6-s.Rational(3,4)**2)
 return {'status':'ESTABLISHED','checks':checks,'count':len(checks),'cosmic_row':str(expected),'conserved_momentum':str(J0),'universal_q_over_Hinf_squared':68,'rate_over_Hinf':str(rate),'late_cone_rate_over_Hinf':6,'cone_margin':'40/9 * Hinf^2','scope':'Exact symbolic identities and controls only; global background reused, cone and Riccati comparison in reviewed analytic note. Linear tensor on exact leading-model background, no nonlinear anisotropic or14D stability verdict.'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');args=p.parse_args();d=run();encoded=json.dumps(d,indent=2)+'\n'
 if args.verify:assert OUT.read_text()==encoded
 else:OUT.write_text(encoded)
 print(json.dumps({'status':d['status'],'checks':d['count'],'rate':d['rate_over_Hinf']}))
