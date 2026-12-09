#!/usr/bin/env python3
"""Fixed owned John kernel: exact native propagation and interaction leakage."""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
ROOT=Path(__file__).resolve().parents[2]
def clean(A):return {ab:{m:s.expand(v) for m,v in row.items() if s.expand(v)!=0} for ab,row in A.items() if any(s.expand(v)!=0 for v in row.values())}
def scale(c,A):return clean({ab:{m:c*v for m,v in row.items()} for ab,row in A.items()})
def serial(A):return {str(ab):{str(m):str(v) for m,v in row.items()} for ab,row in sorted(A.items())}
def run():
 n,ops,M,J0,H,X,N=fixture();comp=n['qcomp'];add=n['qoadd'];checks=[]
 def ck(name,b):assert b,name;checks.append(name)
 K={(6,0):{64:s.Integer(-1)},(7,0):{128:s.Integer(1)}};J={(0,7):{128:s.Rational(1,2)}}
 I={(0,0):{0:s.Integer(1)}}
 ck('JK identity',comp(J,K)==I)
 def leakage(A):
  AK=clean(comp(A,K));return clean(add(AK,scale(-1,comp(K,comp(J,AK)))))
 leaks={str(a):leakage(N[a]) for a in range(1,14)};leaks['L']=leakage(ops['L'])
 ck('only directions6,7 leak', [a for a,v in leaks.items() if v]==['6','7'])
 ck('full lower annihilates K',not clean(comp(ops['L'],K)))
 k6,k7=s.symbols('k6 k7',real=True)
 W=clean(add(scale(s.sqrt(2)*k6,leaks['6']),scale(s.sqrt(2)*k7,leaks['7'])))
 w0={(0,0):W[0,0]}
 ck('slot0 exact leakage',w0=={(0,0):{64:s.sqrt(2)*k6/24,128:-s.sqrt(2)*k7/24}})
 ck('slot0 square positive away from origin',clean(comp(w0,w0))=={(0,0):{0:(k6**2+k7**2)/144}})
 R={str(a):clean(comp(J,comp(N[a],K))) for a in range(1,14)}
 for a in range(1,14):
  if a in [6,7]:continue
  expected={(0,0):n['qs'](n['qm'](n['qg'][0],n['qg'][a]),s.Rational(1,n['signs'][a]))}
  ck('compressed principal formula '+str(a),R[str(a)]==expected)
  ck('reduced principal square '+str(a),clean(comp(R[str(a)],R[str(a)]))==scale(s.Rational(1,n['signs'][a]),I))
 ck('K is F invisible',not clean(comp(n['Fop'],K)))
 print('FREE exact: only6,7 leak; lower0; negative reduced squares remain',flush=True)
 A=add(scale(6*s.sqrt(2)*s.I,N[4]),scale(-5*s.sqrt(2)*s.I,N[10]));A=add(A,ops['L']);D=clean(comp(J,comp(A,K)))
 ck('previous fixed momentum invariant',not leakage(A));ck('previous D squared minus11',clean(comp(D,D))==scale(-11,I))
 vs,res=john_vertices(n,N)
 for i,b in enumerate(res):ck('actual quadratic residual '+str(i),b)
 rows={}
 for name,V in vs.items():
  VK=clean(comp(V,K));leak=leakage(V)
  rows[name]={'annihilates':not VK,'preserves':not leak,'VK':serial(VK),'leak':serial(leak),'FVK':serial(clean(comp(n['Fop'],VK))),'reduced':serial(clean(comp(J,VK)))}
  ck('actual vertex preserves K '+name,not leak)
  ck('actual vertex F response zero '+name,not clean(comp(n['Fop'],VK)))
  ck('first annihilates or quadratic acts '+name,(not VK) if name.startswith('first') else bool(VK))
 # Reuse the previously frozen mode and native adapter definitions without importing
 # the executable probe, which would regenerate its certificate as an import effect.
 from printed_equation_jets_symbol_probe import engine
 from cw_fullsystem_domain_probe import D as metric,add as fa,scale as fs
 e=engine(metric);seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
 def P(f,T):return e.Phi(e.wedge({(1<<i,0):s.I*v for i,v in f.items() if v},T))
 def vertex(T):
  roots=[s.sqrt(abs(d)) for d in n['signs']];rho={}
  for (form,blade),v in T.items():
   ck('oneform adapter '+str((form,blade)),form.bit_count()==1)
   a=form.bit_length()-1;rho.setdefault(a,{})[blade]=s.simplify(v*roots[a]/s.prod(roots[b] for b in range(14) if blade>>b&1))
  out={}
  for a,v in rho.items():out=add(out,scale(-1,comp(N[a],{(j,j):v for j in range(15)})))
  return clean(out)
 for j,xi in enumerate([{0:1,1:1,2:2,10:2,4:6},{0:1,1:1,2:-2,10:2,4:-6}]):
  T=fa(fs(12,seed),fs(-1,P(xi,seed)))
  ck('fresh supportmode residual '+str(j),not fa(fs(12,T),P(xi,T)))
  for sign in [1,-1]:
   V=vertex(T if sign==1 else {z:s.conjugate(v) for z,v in T.items()})
   ck('fresh signed supportmode annihilates K '+str((j,sign)),not clean(comp(V,K)))
 # Independent scalar Clifford check of the decisive square (no qcomp).
 ck('independent leakage scalar square',s.expand((s.sqrt(2)*k6/24)**2*2+(-s.sqrt(2)*k7/24)**2*2)==(k6**2+k7**2)/144)
 print('VERTICES: all preserve, first annihilate, quadratic act',flush=True)
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/selection_rule_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_record_transfer_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py']
 return {'status':'PASS','checks':checks,'free_leakage':{a:serial(v) for a,v in leaks.items()},'vertices':rows,'compressed_principals':{a:serial(v) for a,v in R.items()},'slot0_symbol':serial(w0),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
 d=run();p=ROOT/'lab/process/kernel-preservation-certificates.json'
 if '--verify' in sys.argv:assert json.loads(p.read_text())==d
 else:p.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',len(d['checks']))
