"""Exact no-common-positive-form certificate on the owned rank768 quotient.
SPECULATIVE coefficient class. No SDP, norm choice or on-shell transfer.
"""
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
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT};tree=ast.parse(src.read_text())
 exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];I=n['qI']
 def unpack(A):return {(i,j):{m:F(c)for m,c in v}for i,j,v in A}
 def pack(A):return [[i,j,[[m,str(c)]for m,c in sorted(v.items())]]for(i,j),v in sorted(A.items())]
 def flat(A):return {(i,j,m):c for(i,j),v in A.items()for m,c in v.items()}
 old=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text())
 ck('owned closure dependencies',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in old['sha256'].items()))
 R=unpack(old['R']);Z=unpack(old['natural_readout']);N=unpack(old['natural_N']);C=unpack(old['natural_C']);Id={(i,i):I for i in range(6)}
 ambientN=n['qinv'](n['qraw'](6));ambientC=n['C45'];Jr={(p,j):I for j,p in enumerate(old['pivot_columns'])};T=comp(Z,Jr)
 ck('six native spinor pivots',comp(R,Jr)==Id and old['joint_dimension']==768)
 ck('natural and normalized quotient identical',comp(T,R)==Z)
 # Exact inverse inherited by Gaussian row witness, plus two-sided replay.
 p=ROOT/'tests/program-focus/lc_predictive_merge_probe.py';env={'qm':n['qm'],'qs':n['qs'],'qa':n['qa'],'I':I};tr=ast.parse(p.read_text())
 exec(compile(ast.Module(body=[x for x in tr.body if isinstance(x,ast.FunctionDef)and x.name in ['rows','mat','lm','sub','inverse_blade','insert']],type_ignores=[]),str(p),'exec'),env)
 b=[]
 for i,row in enumerate(env['rows'](Z,6)):ck('natural independent row '+str(i),env['insert'](b,row,{i:I}))
 H=env['mat']([h for _,_,h in b]);ck('natural two-sided coordinate inverse',comp(H,T)==Id and comp(T,H)==Id)
 ck('native N intertwiner',comp(N,Z)==comp(Z,ambientN))
 ck('native C intertwiner',comp(C,Z)==comp(Z,ambientC))
 ck('joint N basis conjugation',N==comp(comp(T,unpack(old['joint_N'])),H))
 ck('joint C basis conjugation',C==comp(comp(T,unpack(old['joint_C'])),H))
 N2=comp(N,N);C2=comp(C,C);C4=comp(C2,C2)
 ck('N exact square positive one-half',N2==scale(Id,F(1,2)))
 # Minimal polynomial by exact scalar Krylov elimination in faithful Clifford algebra.
 def minpoly(A):
  basis=[];P=Id
  for deg in range(25):
   v=flat(P);h={deg:F(1)}
   for pivot,b,tr in basis:
    q=v.get(pivot,0)
    if q:
     for k,a in b.items():v[k]=v.get(k,0)-q*a
     v={k:a for k,a in v.items()if a}
     for k,a in tr.items():h[k]=h.get(k,0)-q*a
     h={k:a for k,a in h.items()if a}
   if not v:return h,len(basis)
   pivot=min(v);q=v[pivot];basis.append((pivot,{k:a/q for k,a in v.items()},{k:a/q for k,a in h.items()}));P=comp(P,A)
  raise AssertionError('spectral cap')
 mp,degree=minpoly(C)
 # (x²-1/8)(x²+1/8)(x⁴-49x²/288+1/64)
 expected={8:F(1),6:F(-49,288),2:F(49,18432),0:F(-1,4096)}
 ck('C minimal polynomial factorization',degree==8 and mp==expected)
 plus=add(scale(C2,8),Id);quartic=add(add(scale(C4,576),scale(C2,-98)),scale(Id,9))
 P=scale(comp(plus,quartic),F(2,23))
 ck('real-square projector nonzero',bool(P))
 ck('real-square projector idempotent',comp(P,P)==P)
 ck('C square on projector is plus one-eighth',comp(C2,P)==scale(P,F(1,8)))
 ck('C commutes with projector',comp(C,P)==comp(P,C))
 trace=128*sum(P.get((i,i),{}).get(0,0)for i in range(6))
 ck('projector exact rank256',trace==256)
 cp=comp(C,P);ck('trace C on projector zero',sum(cp.get((i,i),{}).get(0,0)for i in range(6))==0)
 ck('planted imaginary-square sign rejected',comp(C2,P)!=scale(P,F(-1,8)))
 ck('planted wrong normalization rejected',comp(scale(P,2),scale(P,2))!=scale(P,2))
 # An eigenvector of C with nonzero real eigenvalue must have zero quadratic norm in any
 # C-skew Hermitian G. The C² projector proves impossibility without radicals:
 # ||Cv||_G² = -<v,C²v>_G = -(1/8)||v||_G² <0 for v in im P nonzero.
 # Spectral sign convention control: N²>0 is allowed because evolution is -iN.
 ck('N self-adjoint and C skew-adjoint equations differ',N2!=scale(Id,F(-1,2)))
 import lc_conserved_merge_probe as inherited
 control=inherited.run();ck('owned N-only positive control replays',control==json.loads((ROOT/'lab/process/lc-conserved-merge-certificates.json').read_text()))
 deps=['tests/program-focus/compact_invariant_state_probe.py','lab/process/lc-connection-merge-certificates.json','lab/process/lc-conserved-merge-certificates.json','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/lc_predictive_merge_probe.py','tests/program-focus/lc_conserved_merge_probe.py','lab/process/lc-merge-positive-preregistration-2026-12-19.json']
 return dict(outcome='RULED OUT',claim='No common strictly positive Hermitian metric for all -i B_N-lambda B_C on this rank768 frozen quotient; B_C alone obstructs it.',scope='SPECULATIVE coefficient result; costs unnecessary to exclusion, individual fixed-lambda full generator not classified, no native D2 domain claim.',check_count=len(checks),checks=checks,C_minimal_polynomial={str(k):str(v)for k,v in sorted(mp.items())},spectral_obstruction='C² P=P/8; P²=P; rank P=256; C restricted to imP has real eigenvalues +/-1/sqrt8, each multiplicity128.',projector=pack(P),C_projector=pack(cp),projector_rank=int(trace),old_positive_control_checks=control.get('check_count'),solver_used=False,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/lc-merge-positive-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'exact checks; obstruction rank',out['projector_rank'],'solver',out['solver_used'])
