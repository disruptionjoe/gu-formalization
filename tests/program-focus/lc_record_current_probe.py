#!/usr/bin/env python3
"""Exact action-current descent on fixed O384. No physical state is selected."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-record-current-certificates.json'
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 def simp(A):
  return {ij:{m:s.simplify(c)for m,c in cl.items()if s.simplify(c)!=0}for ij,cl in A.items()if any(s.simplify(c)!=0 for c in cl.values())}
 def canonical(A):return [[i,j,[[m,str(s.simplify(c))]for m,c in sorted(cl.items())]]for(i,j),cl in sorted(simp(A).items())]
 def digest(A):return hashlib.sha256(json.dumps(canonical(A),sort_keys=True).encode()).hexdigest()
 # General cotangent pullback, real convention inherited from D2/E2.
 a,b,c,d,e,f=s.symbols('a b c d e f',real=True)
 u=s.Matrix([a+s.I*b,c+s.I*d]);eta=e+s.I*f;Otoy=s.Matrix([[1,2]]);rt=(Otoy*u)[0];pt=eta*Otoy
 ck('charge cotangent pullback',s.expand((pt*u)[0]-eta*rt)==0)
 for x in [a,b,c,d,e,f]:ck('canonical potential pullback '+str(x),s.expand(s.re((pt*u.diff(x))[0])-s.re(eta*s.diff(rt,x)))==0)
 n,ops,_,_,_,_,N=fixture();comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];I=n['qI'];O=n['O'];J=n['J'];IE={(j,j):I for j in range(15)};IV={(j,j):I for j in range(3)}
 ck('O384 right inverse',comp(O,J)==IV)
 P=add(IE,scale(comp(J,O),-1))
 ck('kernel projector OP0',not comp(O,P));ck('kernel projector square',comp(P,P)==P)
 # This W is the pre-existing joint-record witness, not chosen after results.
 g=n['qg'];W={(4,0):n['qs'](I,F(1,2)),(5,0):n['qs'](n['qm'](g[4],g[5]),F(-1,4))}
 ck('owned W has zero record',not comp(O,W))
 vertices,res=john_vertices(n,N)
 for i,ok in enumerate(res):ck('actual John quadratic equation '+str(i),ok)
 controls={}
 T=n['qs'](n['qm'](g[4],g[5]),F(1,4));diag={(j,j):T for j in range(15)}
 for j in [4,5,6]:controls['off_shell_C'+str(j)]=comp(N[j],diag)
 maps={'time_identity':IE,**{'flux_'+str(a):N[a]for a in range(1,14)},'full_lower':ops['L'],**vertices,**controls}
 records={}
 for name,A in maps.items():
  OA=simp(comp(O,A));K=simp(comp(OA,J));defect=simp(comp(OA,P));remainder=simp(add(OA,scale(comp(K,O),-1)))
  ck('factorization identity '+name,defect==remainder)
  witness=simp(comp(OA,W));ck('W projects to itself '+name,simp(comp(P,W))==W)
  entry={'descends':not defect,'defect_blocks':len(defect),'defect_sha256':digest(defect),'operator_sha256':digest(A),'compressed_sha256':digest(K),'owned_W_defect':canonical(witness)}
  if defect:
   ij=sorted(defect)[0];m=sorted(defect[ij])[0]
   entry['first_exact_witness']={'record_block':ij[0],'input_slot':ij[1],'clifford_mask':m,'coefficient':str(defect[ij][m]),'input':'(I-JO) applied to a spinor in the named input slot; O input=0; nonzero block has a nonzero matrix entry in the faithful complex Clifford representation'}
  records[name]=entry
 ck('known C4 preserved',records['off_shell_C4']['descends']);ck('known C5 preserved',records['off_shell_C5']['descends']);ck('known C6 not preserved',not records['off_shell_C6']['descends'])
 ck('known response witness',simp(comp(comp(n['d'],controls['off_shell_C6']),W))=={(0,0):n['qs'](g[6],F(3,16))})
 ck('time charge descends',records['time_identity']['descends'])
 ck('explicit normal flux witness',simp(comp(comp(n['Fop'],N[6]),W))=={(0,0):n['qs'](n['qm'](g[0],n['qm'](g[4],g[6])),F(3,4))})
 ck('explicit actual first real witness',simp(comp(comp(n['Fop'],vertices['first_real']),W))=={(0,0):n['qs'](n['qm'](g[0],n['qm'](g[4],n['qm'](g[6],g[7]))),-18)})
 # Algorithm controls: changing a decoder cannot repair hidden input response.
 Ot=s.Matrix([[1,0]]);Jt=Ot.T;At=s.Matrix([[0,1],[0,0]]);Pt=s.eye(2)-Jt*Ot
 ck('negative factorization control',Ot*At*Pt==s.Matrix([[0,1]]));ck('positive factorization control',Ot*s.diag(2,3)*Pt==s.zeros(1,2))
 deps=['tests/program-focus/lc_record_current_probe.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_admission_defects_probe.py','tests/program-focus/john_view_transfer_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/source_action_deep_geometry.py','lab/process/lc-record-current-preregistration.json','lab/process/d2-common-functional-certificates.json','explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/e2-action-adjoint-2026-12-08.md','Lean/GUFormalization/RecordCurrentDescent.lean']
 for p in deps:assert (ROOT/p).is_file(),p
 native=[v['descends']for k,v in records.items()if not k.startswith('off_shell_')]
 return {'status':'ESTABLISHED'if all(native)else'RULED OUT','scope':'Fixed O384 cotangent current descent only; physical admitted class UNDETERMINED','checks':len(checks),'check_names':checks,'dimensions_complex':{'carrier':1920,'record':384,'kernel':1536},'O_sha256':digest(O),'J_sha256':digest(J),'operators':records,'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
def main():
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();r=run()
 if a.write:OUT.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==r,'certificate drift'
 print(json.dumps({'status':r['status'],'checks':r['checks'],'descent':{k:v['descends']for k,v in r['operators'].items()}}))
if __name__=='__main__':main()
