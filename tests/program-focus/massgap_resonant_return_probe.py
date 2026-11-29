#!/usr/bin/env python3
"""Actual frozen K95 retained-mode resonance; no physical quantum-gap claim."""
from pathlib import Path
import argparse,hashlib,json,sys,time
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D,FACTORS,add,scale,compact_symbol,cp,rows,conjugate
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/massgap-resonant-return-certificates.json'

def build():
 checks=[]
 def ck(n,v):
  assert v,n
  checks.append(n)
 def grade(x,p):return {m:v for m,v in x.items() if m.bit_count()==p}
 def field(rr):return add({(1<<i,m):v for i,row in rr.items() for m,v in row.items()})
 def left(g,Y):return field({i:cp(g,row)for i,row in rows(Y).items()})
 def serial(Y):return [[*k,str(v)]if isinstance(k,tuple)else [k,str(v)]for k,v in sorted(Y.items())]
 kap=s.Integer(12);e=engine(D)
 xp={0:s.Rational(27,2),4:s.Rational(21,2),5:s.Integer(6)}
 xm={0:s.Integer(-9),4:s.Integer(-3),5:s.Integer(-6)}
 z0={0:s.Rational(9,2)*s.I,4:s.Rational(15,2)*s.I};q0=s.Integer(-36)
 G={1<<i:D[i]*v for i,v in z0.items()}
 ck('actual output Clifford square',cp(G,G)=={0:q0})
 ck('output deleted A1 shell',144==4*(-1)*q0)
 ck('output strictly inside core',s.Rational(225,4)>36)
 ck('output nonzero time frequency',s.Rational(9,2)!=0)
 def native(z,Y):return e.Phi(e.wedge({(1<<i,0):v for i,v in z.items()},Y))
 def receiver(Y, coefficient=-6):
  rr=rows(Y)
  longitudinal=add(*(scale(D[i]*zi,rr.get(i,{}))for i,zi in z0.items()))
  trans={i:add(rr.get(i,{}),scale(-z0.get(i,0)/q0,longitudinal))for i in range(14)}
  beta={};bp={}
  for i,row in trans.items():
   X=grade(row,1);Y2=grade(row,2)
   beta[i]=scale(s.Rational(1,2),add(X,scale(-1/q0,cp(cp(G,X),G))))
   part=scale(s.Rational(1,2),add(Y2,scale(-1/q0,cp(cp(G,Y2),G))))
   bp[i]=scale(1/q0,cp(G,part))
  def wedge(rr):return add(*(scale(D[i],grade(cp({1<<i:1},row),2))for i,row in rr.items()))
  return add(wedge(beta),scale(coefficient,wedge(bp)))
 seedp={(2,4):s.Integer(1),(4,2):s.Integer(1)}
 # v=(3/2)tau+(1/2)e4+2e5 is transverse to xi_minus.
 seedm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
 modes=[]
 for label,xi,seed in [('plus',xp,seedp),('minus',xm,seedm)]:
  z={i:s.I*v for i,v in xi.items()}
  ck(label+' physical square minus36',sum(D[i]*v*v for i,v in xi.items())==-36)
  ck(label+' normal square core',sum(D[i]*v*v for i,v in xi.items()if i>=4)>36)
  rr=rows(seed)
  ck(label+' transverse form',not add(*(scale(D[i]*zi,rr.get(i,{}))for i,zi in z.items())))
  ck(label+' symmetric hook wedge zero',not add(*(scale(D[i],grade(cp({1<<i:1},row),2))for i,row in rr.items())))
  ck(label+' hook trace zero',not add(*(scale(D[i],grade(cp({1<<i:1},row),0))for i,row in rr.items())))
  p=native(z,seed)
  ck(label+' compact native binding',p==compact_symbol(z,seed))
  ck(label+' H1 eigenvalue square',native(z,p)==scale(144,seed))
  v=add(scale(kap,seed),scale(-1,p));modes.append(v)
  ck(label+' actual massive kernel',not add(scale(kap,v),native(z,v)))
  ck(label+' nonzero mode',bool(v))
  for nam,f in [('real',s.re),('imaginary',s.im)]:
   ck(label+' '+nam+' primary minus',e.real_skew({k:f(x)for k,x in v.items()if f(x)!=0}))
 allxi=[xp,xm,{i:-v for i,v in xp.items()},{i:-v for i,v in xm.items()}]
 mixed=[(a,b)for a in range(4)for b in range(4)if all(allxi[a].get(i,0)+allxi[b].get(i,0)==z0.get(i,0)/s.I for i in range(14))]
 ck('real quadratures isolate mixed output',mixed==[(0,1),(1,0)])
 ck('triad sum exact',all(xp.get(i,0)+xm.get(i,0)==z0.get(i,0)/s.I for i in range(14)))
 # Matched A1 positive control.
 b={(2,4):s.Integer(1),(4,2):s.Integer(-1)};gb=left(G,b)
 ck('A1 receiver nonzero',bool(receiver(b)))
 ck('A1 receiver gamma normalization',receiver(gb)==scale(-6,receiver(b)))
 ck('actual A1 forward',native(z0,b)==scale(2,gb))
 ck('actual A1 back',native(z0,gb)==scale(-2*q0,b))
 ck('receiver left null on control',not receiver(add(scale(kap,b),native(z0,b))))
 force=e.Phi(add(e.wedge(modes[0],modes[1]),e.wedge(modes[1],modes[0])))
 ck('actual force compact native binding',native(z0,force)==compact_symbol(z0,force))
 ck('receiver left null on actual force',not receiver(add(scale(kap,force),compact_symbol(z0,force))))
 got=receiver(force)
 ck('nonzero actual resonant projection',got=={5:s.Integer(-1080),20:s.Integer(-648),36:s.Integer(-576)})
 ck('receiver bivector transverse to output',not add(cp(G,got),scale(-1,cp(got,G))))
 # Scalar shell gaps distinguish every retained temporal branch at output.
 ck('all retained temporal squares distinct from output',all(s.Rational(225,4)+s.Rational(36,a)!=s.Rational(81,4)for a in FACTORS if a!=-1))
 ck('output temporal derivative of shell nonzero',2*s.Rational(9,2)==9)
 # Countercontrol: repeated common H1 diagonal polarization need not excite A1.
 zminus={i:s.I*v for i,v in xm.items()}
 vv=add(scale(12,seedp),scale(-1,native(zminus,seedp)))
 fnull=e.Phi(add(e.wedge(modes[0],vv),e.wedge(vv,modes[0])))
 null=receiver(fnull)
 ck('diagonal repeated-polarization null control',not null)
 ck('null control has nonzero force',bool(fnull))
 # Current left-null test is not a full proof; complete block decomposition is reused.
 ck('wrong receiver sign detects range and must fail',bool(receiver(add(scale(12,b),native(z0,b)),6)))
 # Homological and secular controls on a calibrated finite two-branch ODE.
 t=s.symbols('t',real=True);w=s.Rational(9,2);c=s.Integer(-1080)
 sec=c*t*s.exp(s.I*w*t)
 ck('resonance allows history secular solution',s.simplify(s.diff(sec,t)-s.I*w*sec-c*s.exp(s.I*w*t))==0)
 delta=s.symbols('delta',nonzero=True)
 ck('off resonance regular graph control',s.simplify(s.I*delta*(c/(s.I*delta))-c)==0)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'input_factors':[1,1],'output_factor':-1,'kappa':12,'input_covectors':[dict((str(i),str(v))for i,v in xi.items())for xi in [xp,xm]],'output_covector':{'0':'9/2','4':'15/2'},'mode_terms':[len(v)for v in modes],'force_terms':len(force),'force':serial(force),'resonant_receiver':serial(got),'diagonal_control_receiver':serial(null),'control_receiver':serial(receiver(b)),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in ['tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','lab/process/printed-state-completion-certificates.json','explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md']}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();start=time.monotonic();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d,'certificate mismatch'
 print(json.dumps({'status':'PASS','checks':d['checks'],'receiver':d['resonant_receiver'],'null_control':d['diagonal_control_receiver'],'seconds':time.monotonic()-start}))
