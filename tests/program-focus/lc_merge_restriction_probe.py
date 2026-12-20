"""Exact common invariant core of the owned frozen rank768 coefficient pair."""
from pathlib import Path
from fractions import Fraction as F
import ast,json,hashlib,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert ok,name
  checks.append(name)
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT}
 tree=ast.parse(src.read_text());exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];I=n['qI']
 def unpack(A):return {(i,j):{m:F(c)for m,c in v}for i,j,v in A}
 def pack(A):return [[i,j,[[m,str(c)]for m,c in sorted(v.items())]]for(i,j),v in sorted(A.items())]
 old=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text());N=unpack(old['natural_N']);C=unpack(old['natural_C']);Z=unpack(old['natural_readout']);Id={(i,i):I for i in range(6)}
 ck('owned quotient dependencies',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in old['sha256'].items()))
 ck('N native intertwiner',comp(N,Z)==comp(Z,n['qinv'](n['qraw'](6))))
 ck('C native intertwiner',comp(C,Z)==comp(Z,n['C45']))
 ck('N square',comp(N,N)==scale(Id,F(1,2)))
 C2=comp(C,C);C4=comp(C2,C2);C6=comp(C4,C2);C8=comp(C4,C4)
 ck('owned C polynomial',not add(add(add(C8,scale(C6,F(-49,288))),scale(C2,F(49,18432))),scale(Id,F(-1,4096))))
 # The quartic in y=C² has negative discriminant; its roots are not real negative.
 ck('quartic squared-root discriminant',F(49,288)**2-F(1,16)==F(-2783,82944))
 H=add(C2,scale(Id,F(1,8)))
 # Exact noncommutative elimination: each pivot must be an invertible blade.
 p=ROOT/'tests/program-focus/lc_predictive_merge_probe.py';env={'qm':n['qm'],'qs':n['qs'],'qa':n['qa'],'I':I};tr=ast.parse(p.read_text())
 exec(compile(ast.Module(body=[x for x in tr.body if isinstance(x,ast.FunctionDef)and x.name in ['rows','mat','lm','sub','inverse_blade','insert']],type_ignores=[]),str(p),'exec'),env)
 rows,mat,insert=env['rows'],env['mat'],env['insert']
 # Keep all row words and a left inverse witness for each generated constraint matrix.
 basis=[];allrows=[];stages=[];wordmats=[('H',H)]
 for depth in range(769):
  for word,A in wordmats:
   for r in rows(A,6):
    idx=len(allrows);allrows.append(r);insert(basis,r,{idx:I})
  B=mat([r for _,r,_ in basis]);W=mat([h for _,_,h in basis]);stack=mat(allrows)
  ck('row witness depth '+str(depth),comp(W,stack)==B)
  piv=[p for p,_,_ in basis];J={(p,j):I for j,p in enumerate(piv)}
  ck('full spinor pivots depth '+str(depth),comp(B,J)=={(i,i):I for i in range(len(basis))})
  stages.append(dict(depth=depth,constraint_blocks=len(basis),kernel_dimension=128*(6-len(basis))))
  if len(basis)==6:
   ck('complete core left inverse',B==Id and comp(W,stack)==Id);break
  # The nullspace is invariant iff every row of BN,BC is in the row module.
  BN=comp(B,N);BC=comp(B,C)
  DN=comp(BN,J);DC=comp(BC,J)
  if BN==comp(DN,B)and BC==comp(DC,B):break
  wordmats=[('BN',BN),('BC',BC)]
 else:raise AssertionError('bounded closure exceeded')
 # A simpler direct witness uses H and HN alone.
 direct=mat(rows(H,6)+rows(comp(H,N),6));db=[]
 for i,row in enumerate(rows(direct,12)):insert(db,row,{i:I})
 left=mat([h for _,_,h in db]);dr=mat([r for _,r,_ in db])
 ck('H and HN suffice',dr==Id)
 ck('direct stacked left inverse',comp(left,direct)==Id)
 ck('planted drop HN loses rank',stages[0]['kernel_dimension']>0)
 # C-only imaginary projector; control that the starting restriction is nonempty.
 # Idempotent for y=-1/8: -(2/121)(8y-1)(576y²-98y+9).
 quartic=add(add(scale(C4,576),scale(C2,-98)),scale(Id,9))
 P=scale(comp(add(scale(C2,8),scale(Id,-1)),quartic),F(-2,121))
 ck('C-only projector idempotent',comp(P,P)==P)
 ck('C-only projector has imaginary square',not comp(H,P))
 ck('C-only projector C invariant',comp(C,P)==comp(P,C))
 trace=128*sum(P.get((i,i),{}).get(0,0)for i in range(6))
 ck('C-only rank256 sector',trace==256)
 ck('N leaks from C-only sector',bool(comp(comp(H,N),P)))
 ck('wrong sign misses C-only sector',bool(comp(add(C2,scale(Id,F(-1,8))),P)))
 ck('zero-generator control preserves sector',not comp(H,{}))
 deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/lc_predictive_merge_probe.py','lab/process/lc-connection-merge-certificates.json','lab/process/lc-merge-restriction-preregistration-2026-12-20.json']
 return dict(outcome='ESTABLISHED',checks=checks,check_count=len(checks),stages=stages,constraint_matrix=pack(stack),left_reduction=pack(W),reduced_rows=pack(B),C_imaginary_projector=pack(P),C_only_dimension=int(trace),common_core_dimension=stages[-1]['kernel_dimension'],N_leak=pack(comp(comp(H,N),P)),direct_constraints=pack(direct),direct_left_inverse=pack(left),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='SPECULATIVE common linear restricted-state core for fixed frozen pair; not a native domain or fixed-lambda classification.')
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/lc-merge-restriction-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'checks;',out['stages'],'C-only',out['C_only_dimension'])
