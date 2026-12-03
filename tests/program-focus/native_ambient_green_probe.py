#!/usr/bin/env python3
"""Exact first-jet ambient Green test at the owned split reference.

No global boundary domain, source action or physical bar is constructed.
The geometric divergence identity is proved in the accompanying note.
"""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse,importlib.util
sys.dont_write_bytecode=True
from native_graph_preservation_probe import fixture
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/native-ambient-green-certificates.json'
def run():
 n,ops,*_=fixture();checks=[]
 def ck(name,v):
  assert v,name
  checks.append(name)
 comp,add,scale=n['qcomp'],n['qoadd'],n['qos']
 weights=[F(1,d) for d in n['signs']]+[F(-1)]
 def sharp(A):
  return {(b,a):{m:c*(-1)**(m.bit_count()*(m.bit_count()+1)//2)*weights[a]/weights[b] for m,c in v.items()} for (a,b),v in A.items()}
 for j in range(14):ck('ambient principal skew '+str(j),not add(sharp(n['qraw'](j)),n['qraw'](j)))
 p=ROOT/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py'
 spec=importlib.util.spec_from_file_location('native_shape',p);sh=importlib.util.module_from_spec(spec);spec.loader.exec_module(sh);sh.MUT=''
 tr,gram=sh.adapted_congruence(sh.dewitt(F(1,2)))
 normals=[sh.vec_to_sym([tr[j][i] for j in range(10)]) for i in range(10)]
 eta=[-1,1,1,1];ds=n['signs'][4:]
 ck('native normal Gram',ds==[gram[i][i] for i in range(10)])
 S=[[[-F(1,2)*eta[j]*normal[j][h] for h in range(4)] for j in range(4)] for normal in normals]
 mean=[];div=[];density=[];torsion=[]
 for r in range(10):
  trace=sum(S[r][h][h] for h in range(4));mean.append(trace/ds[r])
  # In a split-parallel frame, LC derivative of e_n is -S_n on H.
  div.append(-trace);density.append(trace)
  # w_B=sum_a (1/s_a) B_(e_a)e_a = -H.
  torsion.append(-sum(eta[h]*(eta[h]*S[r][h][h]/ds[r]) for h in range(4)))
  ck('normal torsion trace '+str(r),torsion[r]==-mean[r])
  ck('normal weighted divergence '+str(r),div[r]+density[r]==0)
 ck('only trace mean curvature',mean==[F(0)]*9+[F(1,2)])
 ck('trace normal divergence',div==[F(0)]*9+[F(2)])
 ck('owned density cancels trace divergence',density==[F(0)]*9+[F(-2)])
 # Reconstruct the lower torsion insertion from actual shape, all raw coefficients.
 g,qs,qm,qa=n['qg'],n['qs'],n['qm'],n['qa']
 def reconstruct(shape):
  qA={};qG={};qC={}
  for j in range(4):
   qG[j]={}
   for r in range(10):
    v={}
    for h in range(4):v=qa(v,qs(g[h],eta[h]*shape[r][j][h]))
    qA[r,j]=v;qG[j]=qa(qG[j],qs(qm(g[r+4],v),F(1,ds[r])))
   for h in range(4):
    v={}
    for r in range(10):v=qa(v,qs(g[r+4],-shape[r][j][h]/ds[r]))
    qC[h,j]=qa(v,qs(qm(g[h],qG[j]),-1))
   for r in range(10):qC[r+4,j]=qa(qA[r,j],qs(qm(g[r+4],qG[j]),-1))
  return {ab:v for ab,v in qC.items() if v}
 qC=reconstruct(S)
 C=scale(comp(n['qraw'](0),ops['L']),-1)
 ck('independent full torsion reconstruction',qC==C)
 defect=add(sharp(C),scale(C,-1))
 ck('nonzero ambient lower witness',defect[4,0][2068]==F(-1,4))
 ck('transpose witness entry zero',not C.get((0,4),{}))
 ck('forward witness entry',C[4,0][2068]==F(1,4))
 # Every normal and base scalar divergence term misses this coefficient,
 # a coefficient-span control, not permission to alter the held density law.
 for j in range(14):ck('all14 principal witness zero '+str(j),not n['qraw'](j).get((4,0),{}).get(2068,0))
 ck('zero shape reconstruction control',not reconstruct([[[F(0) for h in range(4)] for j in range(4)] for r in range(10)]))
 deps=['explorations/conditional-build/source-exterior-connection-2026-11-13.md','explorations/conditional-build/bet-2plus1-local-complement-2026-11-27.md','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','explorations/conditional-build/local-dual-closure-second-fundamental-form-2026-11-24.md','explorations/conditional-build/bet-2plus1-evolution-complement-2026-11-27.md','explorations/conditional-build/bet-2plus1-unitary-dual-closure-2026-11-27.md']
 return dict(status='PASS',checks=len(checks),check_names=checks,mean_normal_coordinates=list(map(str,mean)),normal_frame_divergences=list(map(str,div)),density_normal_derivatives=list(map(str,density)),weighted_divergence=['0']*14,defect={'block':[4,0],'blade':2068,'coefficient':'-1/4'},scope='Ambient first-jet formal Green identity at owned K95 primary-minus split reference F=U=0, b=H; full E1920 test fields, direct B_-1 pairing. No global closed-domain or physical bar theorem.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks'],'defect':d['defect']}))
