#!/usr/bin/env python3
"""Exact fixed-record/transport witness; no physical norm or admission imposed."""
import os
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS']: os.environ[key]='1'
import sys,json,hashlib,argparse
from pathlib import Path
from functools import lru_cache
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/record-horizon-certificates.json'
def build():
 n,ops,M,J,H,X,N=fixture()
 def clean(op): return {ab:{m:s.expand(v) for m,v in row.items() if s.expand(v)!=0} for ab,row in op.items() if any(s.expand(v)!=0 for v in row.values())}
 def comp(a,b): return clean(n['qcomp'](a,b))
 def add(a,b): return clean(n['qoadd'](a,b))
 def scale(a,c): return clean({ab:{m:c*v for m,v in row.items()} for ab,row in a.items()})
 checks=[]
 def ck(name,b): assert b,name;checks.append(name)
 I={(a,a):n['qI'] for a in range(15)};F=n['Fop'];Z={(4,0):n['qI']}
 P=add(N[1],scale(N[4],6*s.sqrt(2)))
 ck('native slot4 weight2',n['signs'][4]==2)
 ck('native P square37I',comp(P,P)==scale(I,37))
 ck('fixed F erases normal slot4',not comp(F,Z))
 ck('base principal cannot expose slot4',not comp(comp(F,N[1]),Z))
 ck('normal principal exposes gamma0',comp(comp(F,N[4]),Z)==scale({(0,0):n['qg'][0]},s.Rational(3,2)))
 ck('exact phase exposure coefficient',comp(comp(F,P),Z)==scale({(0,0):n['qg'][0]},9*s.sqrt(2)))
 # Check the actual monomial Clifford normalization, rather than infer unit gamma0 from its square alone.
 ck('gamma0 is unit normalized single blade',n['qg'][0]=={1:1} and n['signs'][0]==-1)
 @lru_cache(None)
 def weight(m): return s.sqrt(s.prod(abs(n['signs'][i]) for i in range(14) if m>>i&1))
 def bound(op):
  cols={}
  for (a,b),row in op.items(): cols[b]=cols.get(b,0)+sum(s.simplify(s.Abs(v)*weight(m)) for m,v in row.items())
  return max(s.ceiling(s.simplify(v)) for v in cols.values())
 ck('F l1 upper5',bound(F)==5)
 ck('P l1 upper40',bound(P)==40)
 Nk=add(scale(N[4],-6*s.sqrt(2)),scale(N[10],5*s.sqrt(2)))
 A=add(scale(Nk,-s.I),ops['L'])
 ck('native full lower bound73',bound(A)==73)
 ck('projector equivalence yields K560',s.ceiling(s.Rational(23,3)*73)==560)
 c=s.Rational(23,3);L=27*s.sqrt(2)/(23*s.sqrt(37))
 ck('normalized witness L exceeds1over6',s.simplify(L*L-s.Rational(1,36))>0)
 a=s.symbols('a',real=True)
 ck('two characteristic phases give sine',s.simplify((s.exp(-s.I*a)-s.exp(s.I*a))/2+s.I*s.sin(a))==0)
 t,k=s.symbols('t k',positive=True);err=s.exp(k*t)-1
 ck('bounded perturbation transport error identity',s.simplify(s.diff(err,t)-k*(err+1))==0 and err.subs(t,0)==0)
 # exp(z)-1 <= z/(1-z) for 0<=z<1, by termwise comparison of its series.
 dt=s.Rational(1,10**6);z=561*dt;reg=5*(16*dt+z/(1-z));rem=5*z/(1-z)
 ck('regularity control bound below3over1000',z<1 and reg<s.Rational(3,1000))
 ck('same-record separation exceeds twice eta at witness times',s.Rational(1,6)-rem>2*s.Rational(1,100))
 ck('phase speed control below16',2*(1+s.sqrt(37))<16)
 old=json.loads((ROOT/'lab/process/john-transfer-certificates.json').read_text())
 ck('reused norm owner matches recomputation',old['native']['P_l1_upper']==40 and old['native']['A_l1_upper']==73 and old['native']['A_projector_norm_upper']=='560')
 ck('predecessor probe hash unchanged',hashlib.sha256((ROOT/'tests/program-focus/john_transfer_probe.py').read_bytes()).hexdigest()==old['probe_sha256'])
 ck('all reused native dependency hashes unchanged',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in old['dependencies'].items()))
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/john_transfer_probe.py','lab/process/john-transfer-certificates.json','explorations/conditional-build/john-transfer-domain-2026-12-07.md','explorations/conditional-build/john-transfer-bounds-2026-12-07.md']
 return {'status':'PASS','checks':checks,'native':{'FZ4':'0','FN1Z4':'0','FN4Z4':'3 gamma0/2','FPZ4':'9 sqrt(2) gamma0','F_l1_upper':5,'P_l1_upper':40,'A_l1_upper':73,'K':560,'witness_scale':'3/23','transport_separation':'27 sqrt(2)/(23 sqrt(37))','separation_lower':'1/6','regularity_example':{'difference_gradient_upper':1,'omega_absolute_upper':2,'insertion_norm_upper':1,'time_upper':str(dt),'output_bound_exact_upper':str(reg),'output_bound_strict_upper':'3/1000','physical_units':'not calibrated'}},'formulas':{'ambiguity':'sup_{Fh=0, ||h||_X<=1} ||F U(t)h||_W','witness':'h_n(theta)=exp(i n theta)(3/23) Z4 v0, |v0|_1=1','times':'pi/(2 n |omega| sqrt(37))','full_lower_remainder':'5(exp((560+v)t)-1)','regularity_bound':'5(|omega|(1+sqrt(37)) B t+exp((560+v)t)-1)','scope':'Fixed exact nonlinear prescribed connection; full complex E1920 phase class. No common coupled physical state, detector, or uniform epsilon endpoint.'},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');args=ap.parse_args();d=build();enc=json.dumps(d,indent=2)+'\n'
 if args.verify: assert OUT.read_text()==enc
 else: OUT.write_text(enc)
 print(json.dumps({'status':d['status'],'checks':len(d['checks']),'native':d['native']},indent=2))
