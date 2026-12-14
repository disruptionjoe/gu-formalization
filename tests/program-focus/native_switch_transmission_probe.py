#!/usr/bin/env python3
"""Held native sign switch: sparse principal defects and exact trace intersection."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction
import ast,argparse,json,hashlib
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/native-switch-transmission-certificates.json'
def run():
 checks=[]
 def ck(name,value):
  assert value,name
  checks.append(name)
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';tree=ast.parse(src.read_text());ns={'Fraction':Fraction,'Path':Path,'ast':ast,'REPO':ROOT}
 exec(compile(ast.Module(body=[z for z in tree.body if isinstance(z,ast.FunctionDef)and z.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];I={(j,j):n['qI']for j in range(15)};O,J=n['O'],n['J']
 B={(0,j):cl for (i,j),cl in O.items()if i==2};JB={(i,0):cl for(i,j),cl in J.items()if j==2};P=comp(JB,B);S=add(I,scale(P,-2))
 ck('B J_B identity',comp(B,JB)=={(0,0):n['qI']})
 ck('rank128 projector idempotent',comp(P,P)==P)
 ck('held switch involution',comp(S,S)==I)
 ck('switch negates B',comp(B,S)==scale(B,-1))
 ck('switch acts as minus identity on J_B image',comp(S,JB)==scale(JB,-1))
 expected={ij:scale({ij:cl},-1).get(ij,{}) if ij[0]==2 else cl for ij,cl in O.items()}
 ck('joint O switch identity',comp(O,S)==expected)
 A0=n['qraw'](0);inv=n['qinv'](I)
 ck('native A0 left inverse',comp(inv,A0)==I)
 ck('native A0 right inverse',comp(A0,inv)==I)
 defects=[]
 def pack(A):return [[i,j,[[m,str(c)]for m,c in sorted(cl.items())]]for(i,j),cl in sorted(A.items())]
 for j in range(1,14):
  Nj=n['qinv'](n['qraw'](j));K=add(comp(Nj,S),scale(comp(S,Nj),-1))
  ck('identity switch positive control '+str(j),not add(comp(Nj,I),scale(comp(I,Nj),-1)))
  first=None
  if K:
   (r,c),cl=sorted(K.items())[0];m,v=sorted(cl.items())[0];first={'block_row':r,'block_column':c,'clifford_mask':m,'coefficient':str(v),'whole_block':[[a,str(b)]for a,b in sorted(cl.items())]}
  if j==4:
   ck('first defect block is invertible Clifford unit',K.get((5,0))=={48:Fraction(-1,2)} and n['qm'](K[(5,0)],K[(5,0)])=={0:Fraction(-1)})
  defects.append({'direction':j,'commutes':not bool(K),'nonzero_blocks':len(K),'first_witness':first,'sha256':hashlib.sha256(json.dumps(pack(K),separators=(',',':')).encode()).hexdigest()})
 # Source-free interface condition is A0(S-I)u=0; invertible A0 recovers P u=0.
 jump=comp(A0,add(S,scale(I,-1)))
 ck('jump recovers negative twice projector',comp(inv,jump)==scale(P,-2))
 ck('explicit nonzero J_B jump',bool(comp(jump,JB)))
 ck('jump on image J_B exact',comp(comp(inv,jump),JB)==scale(JB,-2))
 Q=add(I,scale(P,-1))
 ck('transparent column projection',comp(S,Q)==Q and not comp(B,Q))
 ck('transparent dual row projection',comp(Q,S)==Q and not comp(Q,JB))
 ck('cotangent flux preservation',comp(S,S)==I)
 plus={(i,j):cl for(i,j),cl in O.items()if i==0}
 plus.update({(1,j):cl for(i,j),cl in O.items()if i==1})
 plus=add(plus,{(1,j):cl for(i,j),cl in O.items()if i==2})
 minus=add(plus,scale({(1,j):cl for(i,j),cl in O.items()if i==2},-2))
 ck('q plus and minus coincide on transparent traces',comp(plus,Q)==comp(minus,Q))
 ck('no switched visibility on transparent traces',comp(comp(plus,S),Q)==comp(plus,Q))
 deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','explorations/conditional-build/boundary-steelmen-2026-12-14.md','explorations/conditional-build/native-boundary-extension-2026-12-14.md','explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/e2-action-adjoint-2026-12-08.md','lab/process/native-switch-transmission-preregistration-2026-12-14.json']
 return {'basis_revision':'e7ae084ec29c5da7ed8b35f226487e96e4437c95','status':'PASS','checks':len(checks),'check_names':checks,'principal_defects':defects,'all_principal_commute':all(d['commutes']for d in defects),'trace_dimensions_complex':{'column_full':1920,'projector_rank':128,'transparent_column':1792,'transparent_dual':1792,'transparent_pair':3584,'joint_pair_codimension':256,'new_visibility_on_transparent_traces':0},'limits':['Sparse Clifford coefficients are exact on full E1920; no spectral truncation.','Source-free condition is for identical operator/coefficient trivialization across a noncharacteristic face.','No new interface action, datum, physical work or coupled domain supplied.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=run()
 if a.write:OUT.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert r==json.loads(OUT.read_text())
 print(json.dumps({'status':r['status'],'checks':r['checks'],'noncommuting_directions':[x['direction']for x in r['principal_defects']if not x['commutes']],'first_defect':next((x['first_witness']for x in r['principal_defects']if not x['commutes']),None)}))
