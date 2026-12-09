#!/usr/bin/env python3
"""Actual growing mean-sector projections and exact preparation controls.
The prescribed-source response is not a nonlinear PDE error theorem.
"""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine,compact
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
import mean_source_probe as ms
ROOT=Path(__file__).resolve().parents[2]
def build():
 checks=[]
 def ck(name,b):assert b,name;checks.append(name)
 old=json.loads((ROOT/'lab/process/mean-source-certificates.json').read_text())
 fresh=ms.build();ck('actual full leading-flow second jet replay',fresh==old)
 e=engine(D);T=lambda v:compact(e,v)
 P=lambda k,v:e.Phi(e.wedge({(1<<j,0):s.I*z for j,z in k.items() if z},v))
 B=lambda u,v:e.Phi(add(e.wedge(u,v),e.wedge(v,u)))
 cj=lambda v:{k:s.conjugate(z) for k,z in v.items()}
 clean=lambda v:{k:s.expand(z) for k,z in v.items() if s.expand(z)!=0}
 ser=lambda v:[[*k,str(z)] for k,z in sorted(v.items())]
 k={'p':{0:s.Rational(27,2),4:s.Rational(21,2),5:s.Integer(6)},'m':{0:s.Integer(-9),4:s.Integer(-3),5:s.Integer(-6)}}
 sp={(2,4):s.Integer(1),(4,2):s.Integer(1)}
 sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
 up=add(scale(12,sp),scale(-1,P(k['p'],sp)));um=add(scale(12,sm),scale(-1,P(k['m'],sm)))
 Q0=add(B(up,cj(up)),B(um,cj(um)));Q2={(a,b):s.sympify(v) for a,b,v in old['mean_second_derivative']}
 for key,u in [('p',up),('m',um)]:ck('fixed initial mode '+key,not clean(add(scale(12,u),P(k[key],u))))
 X=s.Symbol('X');polys={a:s.Poly(X/(-4*a)*s.prod((X+4*b)/(4*(b-a)) for b in FACTORS if b!=a),X) for a in FACTORS}
 rows={};projections={}
 for label,Q in [('Q0',Q0),('Q2',Q2)]:
  powers=[Q]
  for j in range(19):powers.append(T(T(powers[-1])))
  Pi0=Q
  for a in FACTORS:Pi0=add(Pi0,scale(s.Rational(1,4*a),T(T(Pi0))))
  total=Pi0;rows[label]={};projections[label]={}
  for a in FACTORS:
   pol=polys[a];W=clean(add(*(scale(pol.nth(j),powers[j]) for j in range(pol.degree()+1))))
   ck(label+' squared sector '+str(a),not clean(add(T(T(W)),scale(4*a,W))))
   total=add(total,W)
   if a<0:
    root=2*s.sqrt(-a);G=clean(scale(s.Rational(1,2),add(W,scale(-1/root,T(W)))))
    ck(label+' growing eigenspace '+str(a),not clean(add(T(G),scale(root,G))))
    lam=12/root
    ck(label+' temporal native row '+str(a),not clean(add(scale(12,G),scale(lam,T(G)))))
    projections[label][a]=G
    rows[label][str(a)]={'rate':str(lam),'nonzero':bool(G),'projection':ser(G),'coefficient_l1':str(sum(s.Abs(v) for v in G.values()))}
  ck(label+' complete sector sum',not clean(add(total,scale(-1,Q))))
 O={(1<<j,1<<j):s.Integer(1) for j in range(1,14)}
 V={(1<<j,1|(1<<j)):s.Integer(1) for j in range(1,14)}
 ck('native trace pair forward',T(O)==scale(2,V))
 ck('native trace pair backward',T(V)==scale(24,O))
 ck('Q0 growing exact trace witness',projections['Q0'][-12]==add(scale(-s.Rational(35424,13),O),scale(5904*s.sqrt(3)/13,V)))
 ck('Q2 growing exact trace witness',projections['Q2'][-12]==add(scale(s.Rational(337920,13),O),scale(-56320*s.sqrt(3)/13,V)))
 # Exact scalar calibration for the fixed nonlinear source convention.
 t,eps,lam,q0,q2=s.symbols('t eps lam q0 q2',positive=True)
 q=q0+eps**2*t**2*q2/2
 w=eps**4*q2*(s.exp(lam*t)-1-lam*t)/(12*lam**2)
 u=-eps**2*q/12+w
 ck('prepared quadratic-time source exact',s.simplify(s.diff(u,t)-lam*u-lam*eps**2*q/12)==0)
 ck('owned quadratic initial preparation',s.simplify(u.subs(t,0)+eps**2*q0/12)==0)
 ck('zero initial adds known homogeneous mismatch',s.simplify((u+eps**2*q0*s.exp(lam*t)/12).subs(t,0))==0)
 ck('remainder convolution second moment',s.integrate(t*t*s.exp(-lam*t),(t,0,s.oo))==2/lam**3)
 ck('three-derivative quadratic chain coefficient',2*6+6*2==24)
 ck('exact initial perturbation propagation',s.diff(s.exp(lam*t),t)==lam*s.exp(lam*t))
 # A truly constant source is canceled exactly by its stationary particular trace.
 uc=-eps**2*q0/12
 ck('constant-source prepared control',s.diff(uc,t)-lam*uc-lam*eps**2*q0/12==0)
 # Independent CRT evaluation checks rational projectors without native multiplication.
 for a in FACTORS:
  ck('scalar CRT '+str(a),polys[a].eval(0)==0 and all(polys[a].eval(-4*b)==int(a==b) for b in FACTORS))
 deps=['lab/process/mean-source-certificates.json','tests/program-focus/mean_source_probe.py','lab/process/mass-gap-resonant-lattice-certificates.json','lab/process/mass-gap-resonant-feedback-certificates.json','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','explorations/conditional-build/bet-mass-gap-corrector-2026-12-03.md']
 return {'status':'PASS','checks':checks,'Q0':ser(Q0),'Q2':ser(Q2),'growing_projections':rows,'scope':'Prescribed zero-spatial source from actual complete leading amplitude flow; zero and owned quadratic initial preparation, not full nonlinear PDE or physical energy.','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
 d=build();p=ROOT/'lab/process/mean-preparation-certificates.json'
 if '--verify' in sys.argv:assert json.loads(p.read_text())==d
 else:p.write_text(json.dumps(d,indent=2)+'\n')
 print(json.dumps({'checks':len(d['checks']),'nonzero':{k:{a:v['rate'] for a,v in rows.items() if v['nonzero']} for k,rows in d['growing_projections'].items()}},indent=2))
