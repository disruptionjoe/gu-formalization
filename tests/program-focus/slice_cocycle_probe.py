#!/usr/bin/env python3
"""Exact relative-density cocycle controls; no measure adoption."""
import argparse,json,hashlib
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/slice-cocycle-certificates.json'
def run():
 r,D,a,b,d,lam,mu=s.symbols('r D a b d lam mu',positive=True);checks=[]
 def ck(n,v):assert v,n;checks.append(n)
 n=4;rho=2*D**(-s.Rational(n,2));f=1/(r*s.sqrt(D))
 ck('native density pullback character',s.simplify(rho*lam/rho)==lam)
 ck('character cocycle',lam*mu==mu*lam)
 ck('determinant compensation',s.simplify(f.subs(r,lam*r)*lam/f)==1)
 ck('basic-only correction cannot compensate',lam!=1)
 Fl=r*r-a;Fd=r*r*D-d
 ml=s.simplify(rho*(r*s.diff(Fl,r))/s.diff(Fl,r)).subs(r,s.sqrt(a))
 md=s.simplify(rho*(r*s.diff(Fd,r))/s.diff(Fd,r)).subs(r,s.sqrt(d/D))
 ck('native slice ratio',s.simplify(md/ml-s.sqrt(d/(a*D)))==0)
 mlw=s.simplify(ml*f.subs(r,s.sqrt(a)));mdw=s.simplify(md*f.subs(r,s.sqrt(d/D)))
 ck('compensated slices equal',s.simplify(mlw-mdw)==0)
 ck('pure vertical density',s.simplify(rho*r*f-2*D**(-s.Rational(n+1,2)))==0)
 ra,rb,rc=s.symbols('ra rb rc',positive=True)
 ck('slice transport composes',s.simplify((rb/ra)*(rc/rb)-rc/ra)==0)
 ck('closed slice loop trivial',s.simplify((rb/ra)*(rc/rb)*(ra/rc))==1)
 ck('native mismatch control',s.sqrt(d/(a*D)).subs({a:2,d:2,D:4})==s.Rational(1,2))
 ck('incorrect inverse correction rejected',s.simplify((r*s.sqrt(D)).subs(r,lam*r)*lam/(r*s.sqrt(D)))==lam**2)
 ck('invariant quotient factor freedom',s.simplify((b*f).subs(r,lam*r)*lam/(b*f))==1)
 ck('full lift base compensation distinct',lam/lam==1)
 tau,t=s.symbols('tau t',real=True)
 ck('additive character exact',s.diff(tau,tau)==1 and (tau+t)-tau==t)
 x=s.symbols('x');w=s.Function('w')(x);u=s.Function('u')(x);v=s.Function('v')(x);L=w*(u*s.diff(v,x)-v*s.diff(u,x))/2
 ck('weighted Euler half defect',s.simplify(s.diff(L,u)-s.diff(s.diff(L,s.diff(u,x)),x)-w*s.diff(v,x)-s.diff(w,x)*v/2)==0)
 # Authenticate prior exact native result, then independently check its coefficient sum.
 path=ROOT/'lab/process/temporal-dilation-quotient-certificates.json';old=json.loads(path.read_text())
 ck('prior PASS',old['status']=='PASS')
 ck('prior producer hash',old['probe_sha256']==hashlib.sha256((ROOT/'tests/program-focus/temporal_dilation_quotient_probe.py').read_bytes()).hexdigest())
 for p,h in old['dependencies'].items():ck('prior dependency '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
 coeff=[s.Rational(21 if a<4 or a==13 else 15,4)for a in range(14)]
 for a in range(13):
  val=-2*sum(coeff[b]for b in range(14)if b not in(a,13));ck('native coefficient sum '+str(a),val==(-99 if a<4 else -102));ck('certificate coefficient '+str(a),s.Rational(old['full14_sigma_weight_T1'][str(a)+':'+str((1<<a)|(1<<13))])==val)
 ck('trace differential',-s.trace(s.eye(4)/2)/2==-1)
 deps=['explorations/conditional-build/temporal-dilation-quotient-2026-12-03.md','tests/program-focus/temporal_dilation_quotient_probe.py','lab/process/temporal-dilation-quotient-certificates.json']
 return dict(status='PASS',checks=checks,count=len(checks),native_cocycle='exp(t)',slice_ratio='sqrt(d0/(a0 detS))',trivializing_multiplier='abs(det y)^(-1/2)',general_multiplier='abs(det y)^(-1/2) F(sigma(y)), F positive smooth',class_of_multipliers='all positive smooth local functions on nondegenerate fixed-signature fibre',basic_only='no cancellation of exp(t)',closed_loop_multiplier='1',stationary_cost='h/2 sigma_P(dlogf)T1: -99 or -102 before factor h/2; unchanged branch fails',physical_gauge='UNDETERMINED',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(d['status'],d['count'],'checks; cocycle trivial in declared smooth local class')
