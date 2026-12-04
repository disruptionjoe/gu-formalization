#!/usr/bin/env python3
"""Owned homogeneous model: directed-interval residual and bootstrap certificate.
Auxiliary coordinate max norm, not physical energy or a14D error bound.
"""
from pathlib import Path
import argparse,json,math
import sympy as s
import mpmath as mp
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/cosmology-validity-certificates.json'
def run():
 mp.iv.dps=60;t,e,psi,v,H,ell=s.symbols('t e psi v H ell',real=True);r=s.sqrt(3)
 V=s.Rational(27,8)+s.Rational(21,4)*s.exp(-psi/r)-s.Rational(21,8)*s.exp(-2*psi/r)
 f=s.Matrix([v,-3*H*v-s.diff(V,psi),-v*v/4,H]);z=s.Matrix([psi,v,H,ell])
 p2=r*(-s.Rational(7,18)*s.exp(t)+s.Rational(7,16)*s.exp(t/2)-s.Rational(7,144)*s.exp(-7*t/2))
 app=s.Matrix([e*s.exp(t/2)+e*e*p2,e*s.exp(t/2)/2+e*e*s.diff(p2,t),1-e*e*s.exp(t)/16,t-e*e*(s.exp(t)-1)/16])
 resid=app.diff(t)-f.subs(dict(zip(z,app)),simultaneous=True);checks=[]
 for i,R in enumerate(resid):
  for j in range(3):assert s.simplify(s.diff(R,e,j).subs(e,0))==0;checks.append('residual Taylor '+str((i,j)))
 hinit=s.sqrt((e*e/8+V.subs(psi,e))/6);initerr=hinit-(1-e*e/16)
 for j in range(3):assert s.simplify(s.diff(initerr,e,j).subs(e,0))==0;checks.append('initial Taylor '+str(j))
 assert s.simplify(V.subs(psi,0))==6 and s.simplify(s.diff(V,psi,2).subs(psi,0))==-s.Rational(7,4)
 assert s.simplify(p2.subs(t,0))==0 and s.simplify(s.diff(p2,t).subs(t,0))==0
 def iv(expr,env):
  if expr in env:return env[expr]
  if expr.is_Rational:return mp.iv.mpf(int(expr.p))/int(expr.q)
  if expr.is_Add:return sum((iv(a,env)for a in expr.args),mp.iv.mpf(0))
  if expr.is_Mul:
   x=mp.iv.mpf(1)
   for a in expr.args:x*=iv(a,env)
   return x
  if expr.is_Pow:
   a,b=expr.args
   if b.is_Integer:return iv(a,env)**int(b)
   return iv(a,env)**iv(b,env)
  if expr.func==s.exp:return mp.iv.exp(iv(expr.args[0],env))
  raise ValueError(expr)
 def ceilabs(x):return math.ceil(math.nextafter(float(abs(x).b),math.inf))
 eps=mp.iv.mpf(1)/1000;ten=mp.iv.mpf(1)/10;env={t:mp.iv.mpf([0,1])/4,e:mp.iv.mpf([-1,1])/1000}
 # Each scalar is analytic on this fixed tube, including the positive H root.
 C=max(ceilabs(iv(s.diff(R,e,3),env)/6)for R in resid)
 C0=ceilabs(iv(s.diff(initerr,e,3),{e:env[e]})/6)
 tube={psi:mp.iv.mpf([-1,1])/10,v:mp.iv.mpf([-1,1])/10,H:mp.iv.mpf([9,11])/10,ell:mp.iv.mpf([-1,1])}
 J=f.jacobian(z);L=max(math.ceil(math.nextafter(float(sum((abs(iv(J[i,j],tube))for j in range(4)),mp.iv.mpf(0)).b),math.inf))for i in range(4))
 # A-priori bound E(t)<= (C0+C*t) exp(L*t) |epsilon|³.
 expbound=math.ceil(math.nextafter(float(mp.iv.exp(mp.iv.mpf(L)/4).b),math.inf));K=s.Rational(expbound)*(C0+s.Rational(C,4))
 appbounds=[ceilabs(1000*iv(expr,env))for expr in [app[0],app[1],app[2]-1,app[3]]]
 margins=[s.Rational(1,10)-s.Rational(appbounds[j],1000)for j in range(3)]+[1-s.Rational(appbounds[3],1000)]
 error=K/s.Integer(1000)**3;assert error<min(margins),'bootstrap insufficient'
 second_order=bool(K/s.Integer(1000)<=1)
 # Check conserved Friedmann constraint for the full ODE, not just expansion.
 constraint=6*H*H-v*v/2-V
 assert s.simplify((s.Matrix([s.diff(constraint,a)for a in z]).T*f)[0])==0
 checks.append('full Friedmann constraint conserved')
 return {'status':'PASS','checks':checks,'class':'fixed owned leading homogeneous R+Ricci²/R² reduction, Einstein variables, g1/2 F0=H0=P=1','potential':str(V),'approximation':[str(a)for a in app],'bounds':{'residual_C':C,'initial_C0':C0,'Lipschitz_L':L,'exp_L_over4_upper_integer':expbound,'K':str(K),'error_bound':'K*abs(epsilon)^3 for 0<=t<=1/4, |epsilon|<=1/1000','max_error':str(error),'tube_margin_lower':list(map(str,margins)),'error_le_epsilon_squared':second_order},'scope':'No full14D remainder, physical normalization or tensor error theorem; no new action.'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');a=p.parse_args();out=run();enc=json.dumps(out,indent=2)+'\n'
 if a.verify:assert OUT.read_text()==enc
 else:OUT.write_text(enc)
 print(json.dumps(out['bounds']))
