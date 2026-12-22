"""Exact algebraic controls; native analytic application is in the owner note."""
from pathlib import Path
import argparse, hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok), name
  checks.append(name)
 a,b=s.symbols('a b'); T,U,V,Th,Tha,ba,Sa,dT,dU,dV=s.symbols('T U V Theta Theta_a b_a S_a dT dU dV',commutative=False)
 def n(w):return -s.Rational(2,3)*(Th*w*w+w*w*Th-w*Th*w)
 bn=-s.Rational(2,3)*(Th*(U*V+V*U)+(U*V+V*U)*Th-U*Th*V-V*Th*U)
 ck('native full connection polarization retains order',s.expand(n(U+V)-n(U)-n(V)-bn)==0)
 ck('mixed derivative has no half factor',s.expand(n(a*U+b*V)).coeff(a,1).coeff(b,1)==s.expand(bn))
 ck('diagonal polarization is twice quadratic source',s.expand(bn.subs(V,U)-2*n(U))==0)
 ck('omitting sandwich term fails',s.expand(bn+s.Rational(2,3)*(Th*(U*V+V*U)+(U*V+V*U)*Th))!=0)
 kap=s.symbols('kappa'); w=T+a*U+b*V;dw=dT+a*dU+b*dV
 eg=Tha*((dw*w+w*dw)/2+s.Rational(2,3)*w*w*w)+Th*(ba*w*w+2*w*ba*w+w*w*ba)/2+kap*w*Sa*w/2
 def s2(v,dv):return Tha*((dv*v+v*dv)/2+s.Rational(2,3)*(T*v*v+v*T*v+v*v*T))+Th*(ba*v*v+2*v*ba*v+v*v*ba)/2+kap*v*Sa*v/2
 b2=s.expand(s2(U+V,dU+dV)-s2(U,dU)-s2(V,dV))
 ck('native direct metric mixed derivative',s.expand(eg).coeff(a,1).coeff(b,1)==b2)
 ck('direct metric self coefficient',s.expand(eg).coeff(a,2).coeff(b,0)==s.expand(s2(U,dU)))
 ck('all background positions retained',all(b2.coeff(word)!=0 for word in [Tha*T*U*V,Tha*U*T*V,Tha*U*V*T]))
 ck('Hodge mass variation retained',s.expand(b2).coeff(kap)!=0)
 ck('direct metric source has no derivative of background',not b2.has(dT))
 ck('direct source has no cubic mixed degree-two term without background',s.expand(b2.subs(T,0)).coeff(Tha*U*V)==0)
 H,D,C,kx,ky,Z=s.symbols('H D C kx ky Z');sol=a*kx+b*ky+a*b*Z
 mixed=s.expand(H*sol+D*sol**2/2+C*sol**3/6).coeff(a,1).coeff(b,1)
 ck('chain derivative includes forced and direct terms',s.expand(mixed-H*Z-D*kx*ky)==0)
 ck('omitting forced connection response changes chain derivative',s.expand(mixed-D*kx*ky)==H*Z)
 LL,Bforce=s.symbols('L Bforce',nonzero=True)
 ck('mixed forced equation sign',s.simplify(LL*(-Bforce/LL)+Bforce)==0)
 h,v=s.symbols('h v',nonzero=True);R=s.Matrix([[2,0,1],[0,3,1]]);B=s.Matrix([[1,0],[0,1],[0,0]]);Q=R*h*B/v;J=h*B*(v*Q).inv()
 ck('native h and volume normalization',s.simplify(R*J)==s.eye(2))
 ck('omitting h fails',s.simplify(R*(J/h))!=s.eye(2))
 ck('omitting volume fails',s.simplify(R*(v*J))!=s.eye(2))
 E=s.Matrix([[1,2,3],[4,5,6]]);DJ=-J*E*J
 ck('right inverse first derivative',s.simplify(E*J+R*DJ)==s.zeros(2))
 ck('data-space and output-space preconditioners have distinct domains',(J*E).shape==(3,3) and (E*J).shape==(2,2))
 z=s.symbols('z',nonzero=True)
 ck('first variation has neighboring harmonics',all(s.expand((z+1/z)*z**j)==z**(j+1)+z**(j-1) for j in range(-4,5)))
 ck('output derivative annihilates zero channel',s.expand(z*s.diff((z+1/z)/z,z)).coeff(z,0)==0)
 ck('field zero channel need not vanish',s.expand((z+1/z)/z).coeff(z,0)==1)
 ck('higher variation is not nearest-neighbor',s.expand((z+1/z)**2*z**3).coeff(z,5)==1)
 eps=s.symbols('eps');rr=s.symbols('r');FN=rr+eps**2
 ck('finite exact projected correction',FN.subs(rr,-eps**2)==0)
 ck('finite correction preserves first tangent',s.diff(-eps**2,eps).subs(eps,0)==0)
 ck('finite invertibility need not give uniform neighborhood',all((s.eye(N)+eps*s.diag(*range(1,N+1))).det().subs(eps,-s.Rational(1,N))==0 for N in range(1,6)))
 deps=['lab/process/d2-nonlinear-mixing-preregistration-2026-12-21.json','explorations/conditional-build/d2-quadratic-source-2026-12-21.md','explorations/conditional-build/d2-metric-quadratic-2026-12-21.md','explorations/conditional-build/d2-nonlinear-domain-2026-12-21.md','explorations/conditional-build/d2-quantitative-harmonics-2026-12-21.md','explorations/conditional-build/d2-linear-domain-2026-12-21.md','tests/program-focus/d2_nonlinear_mixing_probe.py']
 return dict(id='d2-nonlinear-mixing-2026-12-21',outcome='UNDETERMINED',check_count=len(checks),checks=checks,scope='Exact ordered algebra and finite inference controls, not numerical native integrated response or nonlinear convergence certification',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=run();p=ROOT/'lab/process/d2-nonlinear-mixing-certificates.json'
 if a.write:p.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert r==json.loads(p.read_text()),'certificate drift'
 print(json.dumps({k:r[k]for k in ['outcome','check_count']}))
