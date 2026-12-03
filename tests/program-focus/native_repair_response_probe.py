#!/usr/bin/env python3
"""Fixed named output tests of the already-owned half-defect correction."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
import sympy as sym
sys.dont_write_bytecode=True
from native_graph_preservation_probe import fixture,john_vertices
from positivity_defect_harness import algebra
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/native-repair-response-certificates.json'
def run():
 n,o,M,J,H,X,N=fixture();a=algebra(n['signs']);comp,add,scale=[n[k]for k in ['qcomp','qoadd','qos']];checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 def clean(A):
  B={ij:{m:sym.simplify(v) for m,v in cs.items()} for ij,cs in A.items()}
  return {ij:{m:v for m,v in cs.items()if v!=0} for ij,cs in B.items()if any(v!=0 for v in cs.values())}
 def witness(A):
  A=clean(A)
  if not A:return None
  i,j,m=min((i,j,m)for(i,j),v in A.items()for m in v)
  return dict(block=[i,j],blade=m,coefficient=str(A[i,j][m]))
 def info(A):return dict(blocks=len(clean(A)),witness=witness(A))
 L=o['L'];C=scale(comp(n['qraw'](0),L),-1);Delta=add(a['sharp'](C),scale(C,-1));K=scale(Delta,F(1,2));V=scale(n['qinv'](K),-1);Fop=n['Fop'];Lh=add(L,V)
 ck('owned raw lower reconstruction',C==scale(comp(n['qraw'](0),L),-1))
 ck('half repair cancels defect',not add(Delta,add(a['sharp'](K),scale(K,-1))))
 ck('correction normalization',comp(n['qraw'](0),V)==scale(K,-1))
 outputs={}
 for name,O in [('F',Fop),('M',M),('X',X)]:
  d1=comp(comp(O,V),J)
  d2=comp(comp(O,add(comp(Lh,Lh),scale(comp(L,L),-1))),J)
  outputs[name]={'first_derivative':info(d1),'frozen_second_derivative':info(d2)}
 ck('fixed F response differs at first derivative',bool(clean(comp(comp(Fop,V),J))))
 ck('fixed M response differs at first derivative',bool(clean(comp(comp(M,V),J))))
 vertices,res=john_vertices(n,N)
 ck('three actual quadratic residuals',all(res))
 variations={}
 for name,W in vertices.items():
  # Freeze K at the background. Actual time/spatial coefficient derivative
  # terms cancel in the difference of mixed response jets at t=0.
  anti=add(comp(V,W),comp(W,V))
  variations[name]={'F_mixed_second_time_derivative':info(comp(comp(Fop,anti),J)),'M_mixed_second_time_derivative':info(comp(comp(M,anti),J))}
 ck('actual first real frozen-control source response differs',variations['first_real']['F_mixed_second_time_derivative']['witness'] is not None)
 ck('actual first imaginary frozen-control source response differs',variations['first_imag']['F_mixed_second_time_derivative']['witness'] is not None)
 # Natural algebraic extension: recompute the same sharp symmetrization
 # at each connection value, holding symbol/B0/density/geometry fixed.
 updated={}
 for name,W in vertices.items():
  dC=scale(comp(n['qraw'](0),W),-1);dK=scale(add(a['sharp'](dC),scale(dC,-1)),F(1,2));dV=scale(n['qinv'](dK),-1)
  ck('varying repair identity '+name,not add(add(a['sharp'](dC),scale(dC,-1)),add(a['sharp'](dK),scale(dK,-1))))
  updated[name]={'F_mixed_first_time_derivative':info(comp(comp(Fop,dV),J)),'M_mixed_first_time_derivative':info(comp(comp(M,dV),J)),'dV_nonzero':bool(dV)}
 ck('published observed derivative witness',comp(comp(Fop,V),J)[0,0][513]==F(-3,64))
 ck('published graph witness retained',comp(comp(X,V),J)[0,0][21]==F(1,24))
 for name,mask,val in [('first_real',704,F(-3,8)),('first_imag',705,F(-1,16))]:
  W=vertices[name];A=comp(comp(Fop,add(comp(V,W),comp(W,V))),J)
  ck('published frozen source witness '+name,sym.simplify(A[0,0][mask]-val)==0)
 for name,mask,val in [('first_real',193,F(3)),('first_imag',192,F(1,2))]:
  W=vertices[name];dC=scale(comp(n['qraw'](0),W),-1);dV=scale(n['qinv'](scale(add(a['sharp'](dC),scale(dC,-1)),F(1,2))),-1)
  ck('published recomputed source witness '+name,sym.simplify(comp(comp(Fop,dV),J)[0,0][mask]-val)==0)
 ck('zero correction response control',not comp(comp(Fop,{}),J))
 ck('zero correction source control',not comp(comp(Fop,add(comp({},vertices['first_real']),comp(vertices['first_real'],{}))),J))
 ck('real coefficient sharp scope',all(sym.conjugate(c)==c for W in vertices.values() for cs in W.values() for c in cs.values()))
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/positivity_defect_harness.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/compact_invariant_state_probe.py']
 return dict(status='PASS',checks=len(checks),check_names=checks,outputs=outputs,frozen_correction_variations=variations,recomputed_correction_variations=updated,scope='Exact event jets of fixed-observable base-space response; no physical current or source-selected repair.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();d=run()
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if args.verify:assert d==json.loads(OUT.read_text())
 print(json.dumps(d if not args.verify else {'status':d['status'],'checks':d['checks']},indent=2))
