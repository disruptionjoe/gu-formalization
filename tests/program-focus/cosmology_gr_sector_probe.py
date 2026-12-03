#!/usr/bin/env python3
"""Exact right-division of the owned tensor row; no physical state selection."""
from pathlib import Path
import sympy as s,json,hashlib,argparse
R=Path(__file__).resolve().parents[2];OUT=R/'lab/process/cosmology-gr-sector-certificates.json'
def run():
 checks=[]
 def ck(n,b):
  assert b,n
  checks.append(n)
 t,k=s.symbols('t k',real=True);p=s.Function('p')(t);Q=s.Function('Q')(t);h=s.Function('h')(t)
 E=2*s.diff(p,t)-p**2;F=s.diff(p,t,2)-p*s.diff(p,t)-p*Q+s.diff(Q,t)
 B=s.diff(h,t,2)+p*s.diff(h,t)+k*k*h
 L=s.diff(h,t,4)+(2*k*k-Q)*s.diff(h,t,2)-s.diff(Q,t)*s.diff(h,t)+(k**4-Q*k*k)*h
 factor=s.diff(B,t,2)-p*s.diff(B,t)+(k*k-Q-E)*B
 rem=E*k*k*h+(E*p-F)*s.diff(h,t)
 ck('exact monic right division',s.expand(L-factor-rem)==0)
 ck('F reduces to Qprime minus pQ under E=0',s.expand(F.subs(s.diff(p,t,2),p**3/2).subs(s.diff(p,t),p**2/2)-(s.diff(Q,t)-p*Q))==0)
 # Exact GR-sector initial embedding into h,hprime,hsecond,hthird.
 hp=s.symbols('hp');J=s.Matrix([[1,0],[0,1],[-k*k,-p],[p*k*k,p*p-s.diff(p,t)-k*k]])
 A=s.Matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[-k**4+Q*k*k,s.diff(Q,t),-2*k*k+Q,0]])
 G=s.Matrix([[0,1],[-k*k,-p]])
 D=(A*J-s.diff(J,t)-J*G).applyfunc(s.simplify)
 ck('graph tangency defect exact',all(s.simplify(x)==0 for x in D-s.Matrix([[0,0],[0,0],[0,0],[-E*k*k,F-E*p]])))
 ck('metric waveform retained',s.Matrix([[1,0,0,0],[0,1,0,0]])*J==s.eye(2))
 c,q=s.symbols('c q',real=True)
 def sub(expr,pp,qq):return s.simplify(expr.subs({p:pp,Q:qq}).doit())
 ck('constant p=0 constant Q admitted',sub(E,0,q)==0 and sub(F,0,q)==0)
 ck('de Sitter family admitted',sub(E,-2/(t-c),q/(t-c)**2)==0 and sub(F,-2/(t-c),q/(t-c)**2)==0)
 ck('ordinary matter scale a proportional t squared not automatically admitted',sub(E,4/t,q)==-24/t**2)
 ck('rolling Q with p=0 defect exposed',sub(F,0,t)==1)
 ck('constant Q and p nonzero not sufficient',sub(E,-2/(t-c),q)==0 and sub(F,-2/(t-c),q)==2*q/(t-c))
 ck('k zero exception retained',s.simplify((E*k*k).subs(k,0))==0)
 # Planted omission of Qprime must be detected for rolling Q.
 ck('missing Qprime countercontrol',s.expand((L+s.diff(Q,t)*s.diff(h,t))-factor-rem)==s.diff(Q,t)*s.diff(h,t))
 # New part: mode-independent mass term, broadband exact inclusion.
 r=s.Function('r')(t)
 Bm=B+r*h;v=-Q-E-r
 factor_m=s.diff(Bm,t,2)-p*s.diff(Bm,t)+(k*k+v)*Bm
 T=s.diff(p,t,2)+2*s.diff(r,t)-p*s.diff(p,t)-p*r+v*p+s.diff(Q,t)
 V=s.diff(r,t,2)-p*s.diff(r,t)+v*r
 ck('massive right division',s.expand(L-factor_m-(E*k*k-V)*h+T*s.diff(h,t))==0)
 Tc=2*s.diff(r,t)-2*p*r-p*Q+s.diff(Q,t)
 Vc=s.diff(r,t,2)-p*s.diff(r,t)-(Q+r)*r
 ck('massive remainder under E zero',s.simplify(T.subs(s.diff(p,t,2),p**3/2).subs(s.diff(p,t),p**2/2)-Tc)==0 and s.simplify(V.subs(s.diff(p,t),p**2/2)-Vc)==0)
 Z=2*r+Q
 ck('combined potential transport',s.expand(s.diff(Z,t)-p*Z-Tc)==0)
 control={p:0,Q:12/t**2,r:-6/t**2}
 ck('nonconstant Q massive coefficient survivor',all(s.simplify(x.subs(control).doit())==0 for x in [E,Tc,Vc]))
 ck('same Q fails old massless class',s.simplify(F.subs(control).doit())==-24/t**3)
 c=s.symbols('c')
 ck('constant friction zero reduced potential equation',s.simplify(Vc.subs({p:0,r:c-Q/2}).doit()-(-s.diff(Q,t,2)/2-c*c+Q*Q/4))==0)
 k1,k2,ee,vv=s.symbols('k1 k2 ee vv')
 ck('two distinct squared frequencies isolate E',s.expand((ee*k1*k1-vv)-(ee*k2*k2-vv)-ee*(k1*k1-k2*k2))==0)
 deps=['explorations/conditional-build/bet-cosmology-canonical-rule-2026-11-28.md','explorations/conditional-build/bet-cosmology-uniform-envelope-2026-12-01.md','explorations/conditional-build/bet-cosmology-tensor-envelope-2026-11-29.md']
 return dict(status='PASS',checks=len(checks),check_names=checks,criterion='Broadband B=D2+pD+k2+r: 2pprime=p2; 2(rprime-pr)=pQ-Qprime; rsecond-prprime-(Q+r)r=0. Old r0 criterion is reuse.',scope='Exact coefficient identities. Smooth-ODE kernel equivalence separately reviewed; no physical reduction or branch selection.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={x:hashlib.sha256((R/x).read_bytes()).hexdigest()for x in deps})
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');a.add_argument('--verify',action='store_true');o=a.parse_args();d=run()
 if o.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if o.verify:assert d==json.loads(OUT.read_text())
 print(json.dumps({'status':d['status'],'checks':d['checks']}))
