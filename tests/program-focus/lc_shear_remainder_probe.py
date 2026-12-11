#!/usr/bin/env python3
"""Exact conditional margin identities; does not estimate a native remainder."""
import argparse,json,hashlib
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-shear-remainder-certificates.json'
def calculate():
 h,u,v,H,Hd,eta,j,a,r,K=s.symbols('h u v H Hd eta j a r K',real=True)
 w=s.symbols('w',real=True);rho=s.symbols('rho',real=True)
 checks=[]
 def check(name,e):
  assert e, name
  checks.append(name)
 mass=68*h*h-2*H*H-Hd
 wd=s.expand(-3*H*v+mass*u+j/a**3+rho-6*h*v)
 target=-(3*H+6*h)*w+(mass-6*h*(3*H+6*h))*u+j/a**3+rho
 check('full w equation',s.expand(wd.subs(v,w+6*h*u)-target)==0)
 margin=s.expand(mass-6*h*(3*H+6*h))
 check('margin expression',s.expand(margin-(32*h*h-18*h*H-2*H*H-Hd))==0)
 check('decreasing in H on positive rectangle',s.diff(margin,H)==-18*h-4*H)
 minmargin=s.factor(margin.subs({H:4*h/3,Hd:0}))
 check('native rectangle minimum',minmargin==s.Rational(40,9)*h*h)
 bad=s.factor((minmargin*u-eta*(h*v+h*h*u)).subs(v,6*h*u))
 check('relative residual boundary',s.expand(bad-h*h*u*(s.Rational(40,9)-7*eta))==0)
 threshold=s.solve(bad,eta)[0]
 check('eta threshold',threshold==s.Rational(40,63))
 check('interior adverse residual lower bound',s.expand((target.subs(rho,-eta*(h*v+h*h*u)).subs(v,w+6*h*u)) - (-(3*H+(6+eta)*h)*w+(margin-7*eta*h*h)*u+j/a**3))==0)
 check('quadratic residual effective eta',s.expand(K*h*h*r*(u+v/h)-(K*r)*(h*v+h*h*u))==0)
 check('radius threshold',s.solve(s.Rational(40,9)-7*K*r,r)[0]==s.Rational(40,63)/K)
 check('control below threshold',bad.subs({h:1,u:1,eta:s.Rational(1,2)})==s.Rational(17,18))
 check('control above threshold outward',bad.subs({h:1,u:1,eta:1})==s.Rational(-23,9))
 check('threshold tangent',bad.subs(eta,threshold)==0)
 t,T,ui=s.symbols('t T ui',positive=True)
 growth=ui*s.exp(6*h*(t-T))
 check('growth comparison derivative',s.diff(growth,t)==6*h*growth)
 check('loose exit time equality',s.simplify(growth.subs(t,T+s.log(r/ui)/(6*h))-r)==0)
 check('u boundary inward', (w+6*h*u).subs(u,0)==w)
 source=ROOT/'lab/process/cosmology-roll-tensor-certificates.json'
 return {'schema_version':1,'id':'lc-shear-remainder-2026-12-10','basis_commit':'ec64fcf5c14ee83462fa048d80d7e3427c046887','preregistration_commit':'89cc8233f','owner_certificate_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'outcome':'ESTABLISHED','scope':'Conditional relative-remainder cone certificate on leading4D upper-roll rectangle; no native14D remainder estimate','eta_strict_sufficient':'40/63','quadratic_radius_strict_sufficient':'40/(63 K)','loose_exit_bound':'(6 Hi)^(-1) log(r/u(T))','controls':{'eta=1/2':'17/18','eta=1':'-23/9'},'checks':checks,'exact_assertions':len(checks),'native_remainder_bound':'UNDETERMINED'}
def main():
 p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');args=p.parse_args();d=calculate()
 if args.verify: assert d==json.loads(OUT.read_text()),'certificate mismatch'
 else: OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(json.dumps({'outcome':d['outcome'],'exact_assertions':d['exact_assertions'],'verify':args.verify}))
if __name__=='__main__':main()
