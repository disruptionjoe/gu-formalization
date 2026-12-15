#!/usr/bin/env python3
"""Exact merged-view native principal defects; no norm fitting or hull census."""
from pathlib import Path
from fractions import Fraction
import sys,ast,json,hashlib,argparse,copy
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lc-view-jets-certificates.json'
def pack(A):return [[i,j,[[m,str(c)]for m,c in sorted(cl.items())]]for(i,j),cl in sorted(A.items())]
def accept(a,b):assert a==b,'exact certificate mismatch'
def run():
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';tree=ast.parse(src.read_text());ns={'Fraction':Fraction,'Path':Path,'ast':ast,'REPO':ROOT}
 exec(compile(ast.Module(body=[z for z in tree.body if isinstance(z,ast.FunctionDef)and z.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];I={(j,j):n['qI']for j in range(15)};I3={(j,j):n['qI']for j in range(3)};O,J=n['O'],n['J'];Q=add(I,scale(comp(J,O),-1))
 assert comp(O,J)==I3 and comp(Q,Q)==Q and not comp(O,Q)
 assert comp(Q,J)=={} and add(Q,comp(J,O))==I
 inv=n['qinv'](I);A0=n['qraw'](0);assert comp(inv,A0)==I and comp(A0,inv)==I
 Ds=[];witness=None
 for j in range(1,14):
  N=n['qinv'](n['qraw'](j));D=comp(comp(O,N),Q)
  assert D==add(comp(O,N),scale(comp(comp(comp(O,N),J),O),-1))
  # Quotient representability iff defect zero; horizontal scalar identities are controls.
  info={'direction':j,'defect_zero':not bool(D),'nonzero_blocks':len(D),'defect':pack(D)}
  if D and witness is None:
   for (r,c),cl in sorted(D.items()):
    sq=n['qm'](cl,cl)
    if set(sq)=={0} and sq[0]!=0:
     E={(c,0):n['qI']};V=comp(Q,E);assert not comp(O,V)
     response=comp(comp(O,N),V);assert response[(r,0)]==cl
     witness={'direction':j,'output_row':r,'input_column':c,'kernel_lift':pack(V),'response':pack(response),'invertible_block':[[m,str(v)]for m,v in sorted(cl.items())],'square_scalar':str(sq[0]),'complex_response_rank_lower_bound':128};break
  Ds.append(info)
 deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/native_switch_transmission_probe.py','explorations/conditional-build/native-boundary-extension-2026-12-14.md','explorations/conditional-build/lc-quotient-merge-2026-12-14.md','lab/process/lc-view-jets-preregistration-2026-12-14.json']
 result={'basis_revision':json.loads((ROOT/deps[-1]).read_text())['basis_revision'],'outcome':'ESTABLISHED','directions':Ds,'witness':witness,'operator_scope':'Same native A0 inverse and Aj of D2 fixed-background matter; no full coupled reduction.','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 accept(result,result)
 for key in ['direction','defect_zero','nonzero_blocks']:
  bad=copy.deepcopy(result)
  if key=='defect_zero':bad['directions'][0][key]=not bad['directions'][0][key]
  else:bad['directions'][0][key]+=1
  try:accept(bad,result)
  except AssertionError:pass
  else:raise AssertionError('corruption escaped')
 return result
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=run()
 if a.write:OUT.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:accept(json.loads(OUT.read_text()),r);print('PASS exact replay and3 corruption controls')
 print(json.dumps({'zero_directions':[x['direction']for x in r['directions']if x['defect_zero']],'nonzero_directions':[x['direction']for x in r['directions']if not x['defect_zero']],'witness':r['witness']},indent=2))
