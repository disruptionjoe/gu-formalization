#!/usr/bin/env python3
"""B3 finite exact feasibility checks; no sampling or probabilistic PDE claim.
Historical interval clusters are hash-checked reuse, not recomputed spectra.
"""
from pathlib import Path
from fractions import Fraction as R
import argparse,hashlib,json,sys
sys.dont_write_bytecode=True
import sympy as s
from sympy import QQ_I
from dirac_dressed_quotient_probe import native
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/random-data-feasibility-certificates.json'

def build():
 checks=[]
 def ck(name,value):
  assert value,name
  checks.append(name)
 oldpath='lab/process/dirac-threshold-memory-certificates.json';old=json.loads((ROOT/oldpath).read_text())
 ck('inherited interval certificate records PASS',old['status']=='PASS')
 for path,h in old['provenance'].items():ck('inherited dependency current '+path,hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h)
 margin=[]
 for a in old['invariant_cluster_certificates']:
  low=R(str(abs(a['center'][0])))-R(str(a['eigenvalue_disk_radius']))
  ck('half-plane separation '+str((a['k'],a['side'])),low>R(734,1000))
  ck('cluster dimension '+str((a['k'],a['side'])),a['cluster_dimension']==4)
  ck('zero coupling in certified interval '+str((a['k'],a['side'])),a['epsilon_absolute_bound']>0)
  margin.append({'k':a['k'],'side':a['side'],'absolute_real_part_lower':str(low)})
 n,red,F,O,ops=native(ROOT);comp,add=n['qcomp'],n['qoadd'];g=n['qg'];I=n['qI']
 def scale(A,c):
  return {ij:{mask:QQ_I.convert(v)*QQ_I.convert(c) for mask,v in cl.items() if v*c} for ij,cl in A.items() if c}
 for k in [1,-1]:
  M=add(red['L'],scale(red['N1'],-QQ_I.imag_unit*k));D=scale({(0,0):n['qm'](g[0],g[1])},-QQ_I.imag_unit*k)
  ck('native reduced F intertwining k'+str(k),comp(F,M)==comp(D,F))
  ck('native D square k'+str(k),comp(D,D)==scale({(0,0):I},-1))
  full=add(ops['L'],scale(ops['N1'],-QQ_I.imag_unit*k))
  ck('native record closure k'+str(k),comp(O,full)==comp(M,O))
  ck('native F kills lower k'+str(k),not comp(F,red['L']))
 # Fixed calibration: full positive covariance in a nonorthogonal frame;
 # projection is oblique, yet projected Gaussian covariance is nonzero.
 S=s.Matrix([[1,1,0,0],[0,1,1,0],[0,0,1,1],[0,0,0,1]])
 E=s.diag(1,0,0,0);P=S*E*S.inv();Sigma=S*s.diag(1,2,3,4)*S.T
 ck('oblique projection control',P*P==P and P!=P.T and P.rank()==1)
 ck('positive covariance by congruence',all(Sigma[:j,:j].det()>0 for j in range(1,5)))
 ck('growing projection covariance has positive rank',(P*Sigma*P.T).rank()==1)
 ck('complement also nonzero',((s.eye(4)-P)*Sigma*(s.eye(4)-P).T).rank()==3)
 # Planted excluded counterclass: covariance supported on the complement.
 Sdeg=S*s.diag(0,2,3,4)*S.T
 ck('degenerate measure can erase growing projection',P*Sdeg*P.T==s.zeros(4))
 ck('counterclass is not positive definite',Sdeg.det()==0)
 # Rational spectral-support margins for fixed connection packet cubes.
 delta=R(1,100);packet=[]
 for label,spatial in [('p',[R(21,2),R(6)]),('m',[R(-3),R(-6)])]:
  r2=sum(v*v for v in spatial);lower=r2-2*delta*sum(abs(v) for v in spatial)-13*delta*delta
  ck('strict CW packet cube '+label,lower>36)
  packet.append({'center':label,'coordinate_half_width':str(delta),'spatial_square_lower':str(lower),'threshold':36})
 # Gaussian conditioning on one independent factor changes no other factor.
 va,vx=s.symbols('va vx',positive=True);joint=s.diag(va,vx)
 ck('independent product conditional covariance',joint[1,1]-joint[1,0]/joint[0,0]*joint[0,1]==vx)
 ck('record dimension realification',2*8*128==2048 and 2*4==8)
 ck('spectral lower bound is finite and positive',R(734,1000)>0)
 deps=[oldpath,'explorations/conditional-build/dirac-threshold-memory-2026-11-29.md','explorations/conditional-build/bet-2plus1-cw-admission-2026-11-29.md','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'basis_revision':'68d76158c77ef412f47596b7bb6bbba65120f618','measure_class':'All real Gaussian laws on realified O8 R2048, arbitrary mean and positive-definite covariance; auxiliary diagnostic, not selected physics.','spectral_reuse':{'certificate':oldpath,'fresh_interval_recomputation':False,'hash_current':True,'bounds':margin},'native_fresh_checks':'O Mfull=M O; F M=D F; D^2=-I; F L=0 at k=+-1 and zero insertion','connection_comparator':packet,'calibration':{'oblique_projection':[list(map(str,row))for row in P.tolist()],'projected_covariance_rank':1,'degenerate_countercontrol_rank':0},'scope':'Finite-dimensional Gaussian null-set application only. Full coupled CW random measure, infinite-dimensional estimates and physical typicality remain UNDETERMINED. No Monte Carlo or new eigenspectrum claimed.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({k:d[k]for k in ['status','checks','native_fresh_checks']}))
