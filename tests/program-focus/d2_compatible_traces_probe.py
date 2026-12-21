#!/usr/bin/env python3
"""Exact finite regularizer/jet controls; native theorem is the written proof."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import sympy as S
import json,hashlib,argparse
from math import comb
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-compatible-traces-certificates.json'
def run():
 checks=[]
 def ck(n,b):assert bool(b),n;checks.append(n)
 def zero(v):return all(S.simplify(x)==0 for x in v)
 s,z,k,h=S.symbols('s z k h',nonzero=True);I=S.eye(3)
 def curl(w):return S.Matrix([S.diff(w[2],z),-S.diff(w[2],s),S.diff(w[1],s)-S.diff(w[0],z)])
 def lap(w):return w.diff(s,2)+w.diff(z,2)
 def L(w):return curl(w)+k*w
 def M(w):return curl(curl(w))-k*curl(w)+k*k*w+lap(w)
 w=S.Matrix([s**3*z+z*z,s*s+z**3,s*z*z+s**4])
 ck('curl polynomial annihilator',zero(curl(curl(curl(w)))+lap(curl(w))))
 ck('right regularizer',zero(L(M(w))-k*(lap(w)+k*k*w)))
 ck('left regularizer',zero(M(L(w))-k*(lap(w)+k*k*w)))
 pn=S.Matrix([[0,0,0],[0,0,-1],[0,1,0]])
 ck('nonnull kernel semisimple',pn.rank()==(pn*pn).rank()==2)
 ck('highest regularizer kernel projection',pn*pn+I==S.diag(1,0,0))
 ck('zero sandwich tangential symbol',(pn*pn+I)*S.Matrix([[0,0,1],[0,0,0],[-1,0,0]])*(pn*pn+I)==S.zeros(3))
 # Nonlinear curl equation with N(w,w)=(w1²,w2²,w3²).
 def N(w):return w.applyfunc(lambda x:x*x)
 kap=S.Rational(2);c=S.Rational(1,10);a=S.Rational(1,20)
 w0=S.Matrix([c,a*z*z,-(kap*c+c*c)*z])
 def flow(v):
  q,u,vv=v
  return S.Matrix([-S.diff(kap*u+u*u,z)/(kap+2*q),S.diff(q,z)-kap*vv-vv*vv,kap*u+u*u])
 w1=flow(w0);tau=S.symbols('tau');w2=flow(w0+tau*w1).diff(tau).subs(tau,0).applyfunc(S.simplify)
 W=w0+s*w1+s*s*w2/2
 E=(L(W)+N(W)).subs(k,kap)
 ck('nonlinear compatible zero residual trace',zero(E.subs(s,0)))
 ck('nonlinear compatible first residual jet',zero(E.diff(s).subs(s,0)))
 ck('nonlinear regularized trace equation',zero(M(E).subs(k,kap).subs(s,0)))
 # An arbitrary second jet is not a compatibility substitute.
 bad=(L(w0+s*w1)+N(w0+s*w1)).subs(k,kap)
 ck('missing highest matched jet detected',not zero(bad.diff(s).subs(s,0)))
 q=S.symbols('q');high=k*I+S.diag(1,0,0)*S.diag(2*q,0,0)
 ck('nonlinear highest coefficient determinant',S.factor(high.det())==k*k*(k+2*q))
 ck('nonlinear highest coefficient invertible at origin',high.subs(q,0)==k*I)
 e=S.Matrix([0,S.cos(k*s),-S.sin(k*s)])
 ck('left equation alone admits spurious residual',zero(M(L(e))) and not zero(L(e)))
 ck('spurious residual initial jet is nonzero',not zero(L(e).subs(s,0)))
 # Variable-coefficient noncommuting matrix differential operators.
 R=S.Matrix([[1,0,0],[s,1,0],[0,0,1]]);A=R*pn*R.inv()
 B=S.Matrix([[0,1,0],[0,0,1],[1,0,0]])
 def clean(o):return {j:v.applyfunc(S.simplify)for j,v in o.items()if not zero(v)}
 def add(*ops):
  o={}
  for op in ops:
   for j,v in op.items():o[j]=o.get(j,S.zeros(3))+v
  return clean(o)
 def scale(a,o):return clean({j:a*v for j,v in o.items()})
 def comp(u,v):
  out={}
  for i,a in u.items():
   for j,b in v.items():
    for r in range(i+1):
     n=i-r+j;out[n]=out.get(n,S.zeros(3))+comb(i,r)*a*b.diff(s,r)
  return clean(out)
 def act(o,v):return sum((a*v.diff(s,j)for j,a in o.items()),S.zeros(3,1))
 D={1:A};box={2:I};MO=add(comp(D,D),scale(-k,D),{0:k*k*I},box);LO=add(D,{0:k*I+h*B});LM=comp(LO,MO);ML=comp(MO,LO)
 ck('variable principal annihilator',zero(A**3+A))
 ck('both order-three terms cancel',max(LM)==2 and max(ML)==2)
 ck('right highest small-h scalar',zero((h*LM[2].subs(k,1/h)).applyfunc(lambda x:S.limit(x,h,0))-I))
 ck('left highest small-h scalar',zero((h*ML[2].subs(k,1/h)).applyfunc(lambda x:S.limit(x,h,0))-I))
 ck('left-right order-two commutator independent of kappa',zero((ML[2]-LM[2]).diff(k)))
 ck('commutator genuinely nonzero',not zero(ML[2]-LM[2]))
 test=S.Matrix([s**4,s**3+1,s*s])
 ck('Leibniz composition right',zero(act(LM,test)-act(LO,act(MO,test))))
 ck('Leibniz composition left',zero(act(ML,test)-act(MO,act(LO,test))))
 ck('dropping coefficient derivative changes square',not zero(comp(D,D).get(1,S.zeros(3))))
 ck('noncommuting lower term retained',not zero((A*A+I)*B-B*(A*A+I)))
 files=['explorations/conditional-build/d2-right-multiplier-2026-12-21.md','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','explorations/conditional-build/d2-reduced-symbol-2026-12-16.md','lab/process/d2-compatible-traces-preregistration-2026-12-21.json']
 return dict(id='d2-compatible-traces-2026-12-21',checks=checks,check_count=len(checks),nonlinear_control={'initial':[str(x)for x in w0],'first_jet':[str(x)for x in w1],'second_jet':[str(x)for x in w2]},variable_control={'LM_high':str(LM[2]),'ML_high':str(ML[2])},dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in files},outcome='ESTABLISHED',limits='Finite controls authenticate algebra and finite jets; native analytic extension uses the written projector/polynomial/CK proof. No full coupled metric or physical domain result.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d
 print(json.dumps({'checks':d['check_count'],'outcome':d['outcome']}))
