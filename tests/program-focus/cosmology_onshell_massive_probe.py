#!/usr/bin/env python3
"""Exact on-shell moment/stress compatibility; no new matter law."""
from pathlib import Path
import sympy as s, json, hashlib, argparse
R=Path(__file__).resolve().parents[2]
OUT=R/'lab/process/cosmology-onshell-massive-certificates.json'
def run():
 checks=[]
 def ck(n,x):
  assert s.simplify(x)==0,(n,s.simplify(x))
  checks.append(n)
 a,b,c,alpha,kappa,h,m0,m1,m2,z=s.symbols('a b c alpha kappa h m0 m1 m2 z',positive=True)
 H,F,v,rho,p=s.symbols('H F v rho p',real=True)
 Fs=4*b*c/a-a; U=(F+a)**2/(4*b)-c
 rows=[(F+a)/(12*b)-2*H**2,v,a*(F-Fs)/(6*b)-3*H*v+kappa*(rho-3*p)/3,-3*H*(rho+p),3*F*H**2-U/2+3*H*v-kappa*rho]
 Fr=s.symbols('Fr',positive=True)
 HE=s.sqrt(Fr/F)*(H+v/(2*F))
 dtE=s.sqrt(Fr/F)*(s.diff(HE,H)*rows[0]+s.diff(HE,F)*v+s.diff(HE,v)*rows[2])
 ck('Einstein frame rigidity from full background rows',dtE+Fr*kappa*(rho+p)/(2*F**2)+3*Fr*v*v/(4*F**3)+2*Fr*rows[4]/(3*F**2))
 vac={F:Fs,v:0,rho:0,p:0,H:s.sqrt(c/(6*a))}
 for i,row in enumerate(rows):ck('vacuum background row '+str(i),row.subs(vac))
 q=(Fs/(alpha*c/(6*a))).subs(b,17*alpha/6)
 ck('native de Sitter tensor coefficient',q-(68-6*a*a/(alpha*c)))
 native={a:99*h*m1/4,alpha:h*m0/2,c:2115*h*m2/16}
 ck('moment ratio', (a*a/(alpha*c)).subs(native)-s.Rational(2178,235)*m1*m1/(m0*m2))
 qz=68-s.Rational(13068,235)*z
 ck('lower bound identity',qz-s.Rational(2912,235)-s.Rational(13068,235)*(1-z))
 ck('strict gap',s.Rational(2912,235)-12-s.Rational(92,235))
 ck('forbidden target moment',qz.subs(z,s.Rational(3290,3267))-12)
 ck('target exceeds moment maximum',s.Rational(3290,3267)-1-s.Rational(23,3267))
 # Necessary extra vacuum stress; not an adopted matter source.
 rv=(c/2-3*a*a/(56*alpha))/kappa
 target={b:17*alpha/6,F:3*a/14,v:0,H:s.sqrt(a/(56*alpha)),rho:rv,p:-rv}
 for i,row in enumerate(rows):ck('added vacuum stress background row '+str(i),row.subs(target,simultaneous=True))
 ck('target tensor coefficient', (F/(alpha*H**2)).subs(target)-12)
 ck('vacuum stress moment expression',(2*kappa*rv/c).subs(native)-(1-s.Rational(3267,3290)*m1*m1/(m0*m2)))
 ck('vacuum stress lower gap',s.Rational(1,2)*(1-s.Rational(3267,3290))-s.Rational(23,6580))
 ck('free coefficient control',q.subs(c,3*a*a/(28*alpha))-12)
 # Omitting required stress leaves nonzero scalar and Hamiltonian residuals.
 nostress=dict(target);nostress.update({rho:0,p:0})
 ck('missing stress Hamiltonian witness',rows[4].subs(nostress,simultaneous=True)-kappa*rv)
 ck('missing stress scalar witness',rows[2].subs(nostress,simultaneous=True)+4*kappa*rv/3)
 # Inverse-square Q gives constant Einstein-frame conformal H / scale factor.
 t,q0,Fref=s.symbols('t q0 Fref',positive=True)
 ellE=s.sqrt(alpha*q0/Fref)/t
 HE=s.diff(ellE,t)/ellE**2
 ck('inverse square gives constant Einstein H',s.diff(HE,t))
 deps=['bet-cosmology-canonical-rule-2026-11-28.md','bet-cosmology-gr-sector-2026-12-03.md','bet-cosmology-nonlinear-roll-2026-11-28.md','wedge-matter-duration-2026-11-28.md','wedge-static-gravity-2026-11-28.md']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'q_min':'2912/235','q_target':'12','required_z':'3290/3267','required_kappa_rhoV':'c/2-3*a^2/(56*alpha)','scope':'Exact finite algebra. Positive-F NEC rigidity is reused from its owner; no full ODE or physics formalization.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((R/'explorations/conditional-build'/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();d=run()
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if args.verify:assert d==json.loads(OUT.read_text())
 print(json.dumps({'status':d['status'],'checks':d['checks']}))
