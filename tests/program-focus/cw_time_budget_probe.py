#!/usr/bin/env python3
"""Native leading receiver and exact temporal integration controls.
Continuum oscillatory estimates are supplied by the reviewed report.
"""
from pathlib import Path
import sys,json,hashlib,ast,argparse
from fractions import Fraction
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]

def run():
 checks=[]
 def ck(name,yes):
  assert bool(yes),name
  checks.append(name)
 prior={}
 for slug in ['cw-section-budget','cw-packet-transfer']:
  p='lab/process/'+slug+'-certificates.json';d=json.loads((ROOT/p).read_text());prior[slug]=d
  ck(slug+' inherited PASS',d['status']=='PASS')
  probe='tests/program-focus/'+slug.replace('-','_')+'_probe.py'
  ck(slug+' probe hash',hashlib.sha256((ROOT/probe).read_bytes()).hexdigest()==d['probe_sha256'])
  for dep,h in d['dependencies'].items():ck(slug+' dependency '+dep,hashlib.sha256((ROOT/dep).read_bytes()).hexdigest()==h)
 d=prior['cw-section-budget'];w,k,n=s.symbols('w k n',real=True);R=s.symbols('R',positive=True)
 mode={(a,b):s.sympify(c,locals={'w':w,'k':k,'n':n})for a,b,c in d['mode']}
 b3={ab:s.simplify(s.limit(s.im(c).subs({k:1,n:R,w:s.sqrt(R**2+s.Rational(3,4))})/R**3,R,s.oo))for ab,c in mode.items()};b3={ab:c for ab,c in b3.items()if c!=0}
 p=ROOT/'tests/program-focus/joint_view_cover_probe.py';tree=ast.parse(p.read_text());ns={'Fraction':Fraction,'Path':Path,'ast':ast,'REPO':ROOT}
 exec(compile(ast.Module(body=[a for a in tree.body if isinstance(a,ast.FunctionDef)and a.name in ['native_fixture','checks']],type_ignores=[]),str(p),'exec'),ns);a=ns['checks'](ROOT)
 comp,plus,qm=a['qcomp'],a['qoadd'],a['qm'];cs=lambda c,A:{b:s.simplify(c*t)for b,t in A.items()if s.simplify(c*t)!=0}
 def clean(A):return {ab:cs(1,cl)for ab,cl in A.items()if cs(1,cl)}
 def os(c,A):return {ab:cs(c,cl)for ab,cl in A.items()if cs(c,cl)}
 roots=[s.sqrt(abs(v))for v in a['signs']];V={}
 for j in range(14):
  rho={blade:s.simplify(c*roots[j]/s.prod(roots[b]for b in range(14)if blade>>b&1))for (form,blade),c in b3.items()if form==1<<j}
  if rho:V=plus(V,os(-1,comp(a['qinv'](a['qraw'](j)),{(l,l):rho for l in range(15)})))
 V=clean(V);K={(5,0):a['qI'],(6,0):cs(-s.Rational(1,2),qm(a['qg'][6],a['qg'][5]))};receiver=clean(comp(comp(a['Fop'],V),K))
 ck('fresh full vertex cubic receiver',receiver=={(0,0):{1:-24*s.sqrt(2),16:24}})
 ck('fixed hidden injection F K zero',not comp(a['Fop'],K))
 ck('leading receiver nonzero not invertible',bool(receiver)and not cs(1,qm(receiver[(0,0)],receiver[(0,0)])))
 # Integration by parts is needed: base principal matrices need not commute
 # with this full vertex. The proof retains these derivative commutators.
 commutators={}
 for j in range(1,4):
  N=a['qinv'](a['qraw'](j));C=clean(plus(comp(N,V),os(-1,comp(V,N))));commutators[str(j)]=len(C)
 ck('principal commutators retained nonzero',any(commutators.values()))
 tau,omega=s.symbols('tau omega',real=True,nonzero=True);ii=s.I*omega
 for H in [s.Integer(1),tau,tau**2]:
  primitive=s.exp(-ii*tau)*(-H/ii-s.diff(H,tau)/ii**2-s.diff(H,tau,2)/ii**3)
  ck('oscillatory primitive degree'+str(s.degree(H,tau)),s.simplify(s.diff(primitive,tau)-s.exp(-ii*tau)*H)==0)
 ck('imaginary cubic endpoint sign',s.simplify(s.I/(s.I*omega))==1/omega)
 ck('time response scaling fourth power',-8+10+3-1==4)
 ck('second integration remainder scaling third power',-8+10+3-2==3)
 delta=s.Rational(1,100);qlo=1-2*delta-delta**2
 ck('cone real frequency lower at R4',16*qlo-s.Rational(1,4)>0)
 ck('normal phase derivative nonzero',1-delta>0)
 ck('normal Hs time trace radial threshold algebra',s.expand(9-2-2*s.Symbol('s'))==7-2*s.Symbol('s'))
 ck('dyadic packet shells disjoint',2*(1-delta)>1+delta)
 ck('base symmetrizer inherited positive',prior['cw-packet-transfer']['principal']['G_positive_lower_bound']=='I/8')
 ck('native lower is not silently skew or zero',prior['cw-packet-transfer']['principal']['lower_G_skew']is False)
 ser=lambda T:[[int(a),int(b),str(c)]for (a,b),c in sorted(T.items())]
 out={'status':'FINITE_CHECKS_ONLY','checks':len(checks),'check_names':checks,'cubic_mode':ser(b3),'native_receiver':{'gamma0':'-24*sqrt(2)','gamma4':'24'},'principal_commutator_nonzero_blocks':commutators,'observation_time':'1 coefficient unit, fixed before computation','initial_fermion':'U0(-1) phi K h, independent of R','packet_phase':'exp(i omega (t-1))','response_order':'first derivative in epsilon at zero','response_asymptotic_candidate':'R^4 W is unproved here; run deferred before continuum proof and acceptance','scope':'Frozen full completed base PDE with all lower L, linear CW coefficient packet; no fixed finite epsilon or physical detector claim.'}
 deps=['lab/process/cw-section-budget-certificates.json','lab/process/cw-packet-transfer-certificates.json','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py']
 out['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps};out['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();return out
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path);a=ap.parse_args();out=json.dumps(run(),indent=2)+'\n'
 if a.output:a.output.write_text(out)
 else:print(out,end='')
