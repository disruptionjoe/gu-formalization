#!/usr/bin/env python3
"""First moving-kernel jet for owned independent-dual principal currents."""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture
ROOT=Path(__file__).resolve().parents[2]
def build():
 n,ops,_,_,_,_,N=fixture();comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];O,J,I=n['O'],n['J'],n['qI'];L=ops['L'];P=add({(i,i):I for i in range(15)},scale(comp(J,O),-1));checks=[]
 def ck(k,v):assert bool(v),k;checks.append(k)
 def ser(A):return [[i,j,[[m,str(s.simplify(c))] for m,c in sorted(cl.items())]] for (i,j),cl in sorted(A.items())]
 def digest(A):return hashlib.sha256(json.dumps(ser(A),sort_keys=True).encode()).hexdigest()
 ck('OP=0',not comp(O,P));ck('P squared',comp(P,P)==P)
 results={}
 maps={'time':{(i,i):I for i in range(15)},**{'N'+str(a):N[a] for a in range(1,6)}}
 for name,A in maps.items():
  zeroth=comp(comp(O,A),P);ck('initial descent '+name,not zeroth)
  comm=add(comp(A,L),scale(comp(L,A),-1));jet=comp(comp(O,comm),P)
  # Independent expansion of O exp(-tL) A exp(tL) P at t=0.
  direct=add(comp(comp(comp(O,A),L),P),scale(comp(comp(comp(O,L),A),P),-1))
  ck('product derivative '+name,jet==direct)
  results[name]={'jet_zero':not jet,'blocks':len(jet),'jet_sha256':digest(jet),'first_block':ser(jet)[:1]}
  print(name,results[name],flush=True)
 ck('time density remains descended',results['time']['jet_zero'])
 for a in range(1,6):ck('nonzero native spatial jet N'+str(a),not results['N'+str(a)]['jet_zero'])
 g=n['qg'];G=n['qs'](n['qm'](g[4],g[5]),s.Rational(1,4));C4=comp(N[4],{(j,j):G for j in range(15)})
 ck('old compact C4 initial descent',not comp(comp(O,C4),P))
 ck('old compact C4 moving leak control',bool(comp(comp(O,add(comp(C4,L),scale(comp(L,C4),-1))),P)))
 # Two exact small-matrix controls: a moving autonomous record need not retain its old current.
 t=s.symbols('t');Ot=s.Matrix([[1,0]]);Pt=s.diag(0,1);Lt=s.Matrix([[0,1],[0,0]]);At=s.diag(2,3);Ut=s.eye(2)+t*Lt;Qt=Ot*(s.eye(2)-t*Lt)
 ck('toy transported evolution',Qt.diff(t)+Qt*Lt==s.zeros(1,2))
 ck('toy current leak',Qt*At*Ut*Pt==s.Matrix([[0,-t]]))
 ck('toy changed insertion restores descent',Qt*(Ut*At*(s.eye(2)-t*Lt))*Ut*Pt==s.zeros(1,2))
 ck('toy commuting control',Qt*s.eye(2)*Ut*Pt==s.zeros(1,2))
 deps=['tests/program-focus/lc_moving_flux_probe.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_admission_defects_probe.py','tests/program-focus/john_view_transfer_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','lab/process/lc-record-current-certificates.json','lab/process/lc-moving-flux-preregistration.json']
 return {'outcome':'ESTABLISHED' if any(not results['N'+str(a)]['jet_zero'] for a in range(1,4)) else 'RULED OUT','checks':checks,'native':results,'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'scope':'First moving jet of unchanged coefficient currents; no physical observer, positive norm or full PDE claim.'}
if __name__=='__main__':
 d=build();p=ROOT/'lab/process/lc-moving-flux-certificates.json'
 if '--verify' in sys.argv:assert json.loads(p.read_text())==d
 else:p.write_text(json.dumps(d,indent=2)+'\n')
 print(d['outcome'],len(d['checks']))
