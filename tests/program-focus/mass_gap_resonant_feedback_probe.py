#!/usr/bin/env python3
"""Exact first feedback of the owned H1+H1->A1 resonance, no quantum-gap claim."""
from pathlib import Path
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/mass-gap-resonant-feedback-certificates.json'
def build():
 e=engine(D);xp={0:s.Rational(27,2),4:s.Rational(21,2),5:s.Integer(6)};xm={0:s.Integer(-9),4:s.Integer(-3),5:s.Integer(-6)}
 plus=lambda a,b:{j:s.simplify(a.get(j,0)+b.get(j,0))for j in set(a)|set(b)if a.get(j,0)+b.get(j,0)}
 neg=lambda a:{j:-v for j,v in a.items()}
 xo=plus(xp,xm);xl=plus(xp,xo);xr=plus(xm,xo)
 P=lambda k,v:e.Phi(e.wedge({(1<<i,0):s.I*a for i,a in k.items()if a},v))
 B=lambda u,v:e.Phi(add(e.wedge(u,v),e.wedge(v,u)))
 cj=lambda v:{k:s.conjugate(a)for k,a in v.items()}
 q=lambda k:sum(D[j]*v*v for j,v in k.items())
 checks=[]
 def ck(n,v):assert v,n;checks.append(n)
 sp={(2,4):s.Integer(1),(4,2):s.Integer(1)}
 sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
 up=add(scale(12,sp),scale(-1,P(xp,sp)));um=add(scale(12,sm),scale(-1,P(xm,sm)))
 for n,k,u in [('plus',xp,up),('minus',xm,um)]:ck('old kernel '+n,not add(scale(12,u),P(k,u)))
 x=s.Symbol('x');cyclic={}
 def proj(k,F,label):
  if not F:return {}
  vs=[F]
  for j in range(1,16):
   vs.append(P(k,vs[-1]));keys=sorted(set().union(*(set(v)for v in vs)));M=s.Matrix([[v.get(a,0)for v in vs]for a in keys]);null=M.nullspace()
   if null:
    rel=null[0]/null[0][-1];m=s.factor(sum(rel[i]*x**i for i in range(j+1)));break
  else:raise RuntimeError('no cyclic polynomial')
  ck('minimal cyclic relation '+label,M*rel==s.zeros(len(keys),1) and M[:,:j].rank()==j)
  cyclic[label]=str(m)
  if m.subs(x,-12)!=0:return {}
  h=s.div(m,x+12,x)[0];ck('simple minus12 root '+label,h.subs(x,-12)!=0)
  R={}
  for i in range(j):R=add(R,scale(s.expand(h).coeff(x,i)/h.subs(x,-12),vs[i]))
  ck('projected kernel '+label,not add(scale(12,R),P(k,R)))
  return R
 R=proj(xo,B(up,um),'forward');ck('forward normalization',R[1,4]==270);uo=scale(s.Rational(1,270),R)
 Rp=proj(xp,B(uo,cj(um)),'return_plus');Rm=proj(xm,B(uo,cj(up)),'return_minus')
 Rl=proj(xl,B(up,uo),'extra_left');Rr=proj(xr,B(um,uo),'extra_right')
 ck('plus return parallel',not add(Rp,scale(-s.Rational(2,3),up)))
 ck('minus rank2',s.Matrix([[um.get(k,0),Rm.get(k,0)]for k in sorted(set(um)|set(Rm))]).rank()==2)
 minor=um.get((1,2),0)*Rm.get((16,2),0)-um.get((16,2),0)*Rm.get((1,2),0)
 ck('minus minor witness',minor==-288)
 ck('new left residue witness',Rl[16,2]==s.Rational(416,5))
 ck('new right residue witness',Rr[2,20]==-s.Rational(36,5)*s.I)
 vectors={'p':up,'m':um,'o':uo,'left':Rl,'right':Rr};ks={'p':xp,'m':xm,'o':xo,'left':xl,'right':xr}
 for n,k in ks.items():
  ck('nonnull square '+n,q(k)==(-36 if n in ['p','m'] else 36))
  ck('strict common CW '+n,sum(D[j]*v*v for j,v in k.items()if j!=0)>36)
  ck('nonzero temporal root '+n,k[0]!=0)
  at=e.Phi(e.wedge({(1,0):s.Integer(1)},vectors[n]));pa=proj(k,at,'time_'+n)
  ck('descriptor time normalization '+n,not add(pa,scale(s.I*12*k[0]/q(k),vectors[n])))
  ck('conjugate kernel '+n,not add(scale(12,cj(vectors[n])),P(neg(k),cj(vectors[n]))))
 # Unique unordered pairs among six signed modes: no omitted cancellation.
 signed={'p':xp,'m':xm,'o':xo,'-p':neg(xp),'-m':neg(xm),'-o':neg(xo)};names=list(signed)
 expected={'p':{frozenset(['o','-m'])},'m':{frozenset(['o','-p'])},'o':{frozenset(['p','m'])},'left':{frozenset(['p','o'])},'right':{frozenset(['m','o'])}}
 for n,k in ks.items():
  got={frozenset([a,b])for i,a in enumerate(names)for b in names[i:]if plus(signed[a],signed[b])==k}
  ck('unique resonant input pair '+n,got==expected[n])
 # Shell geometry persists along the old resonant triad manifold.
 a,b,c=s.symbols('a b c');ck('general next shell identity',s.expand((4*a+b+4*c)-(2*(a+b+2*c)+2*a-b))==0)
 ck('both extra shells forced by old triad',4*(-36)+(-36)+4*54==36)
 ck('output slow coefficient',s.simplify(-s.I*q(xo)/(12*xo[0])*270)==-180*s.I)
 ck('plus slow coefficient',s.simplify(-s.I*q(xp)/(12*xp[0])*s.Rational(2,3))==4*s.I/27)
 ck('minus slow coefficient',-s.I*q(xm)/(12*xm[0])==-s.I/3)
 ck('new left second slow derivative',(-s.I/6)*(-180*s.I)==-30)
 ck('new right second slow derivative',(2*s.I/3)*(-180*s.I)==120)
 ck('new minus second slow derivative',(-s.I/3)*(-180*s.I)==-60)
 serial=lambda v:[[*k,str(a)]for k,a in sorted(v.items())]
 deps=['tests/program-focus/massgap_resonant_return_probe.py','lab/process/massgap-resonant-return-certificates.json','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md']
 return dict(status='PASS',checks=len(checks),check_names=checks,covectors={n:{str(j):str(v)for j,v in k.items()}for n,k in ks.items()},cyclic_polynomials=cyclic,output_normalization='Rout=270 uo; uo[1,4]=1',projected_forces={n:serial(v)for n,v in [('forward',R),('return_plus',Rp),('return_minus',Rm),('extra_left',Rl),('extra_right',Rr)]},minus_minor=str(minor),slow_time_second_derivatives={'minus_new_polarization':'-60 |a|^2 b Rm','extra_left':'-30 a^2 b Rl','extra_right':'120 a b^2 Rr'},scope='Leading resonant character/envelope algebra only; no full nonlinear packet estimate, conserved positive energy, irreversible leak or physical quantum gap.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks'],'minus_minor':d['minus_minor'],'new_frequencies':[d['covectors']['left'],d['covectors']['right']]}))
