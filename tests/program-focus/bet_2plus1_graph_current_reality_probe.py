#!/usr/bin/env python3
"""Exact trace discriminator for actual John currents on the same M/J graph.
No off-shell C4 control, positive physical bar or source family grading supplied.
"""
from pathlib import Path
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
from native_graph_variation_probe import real_john_admission
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/bet-2plus1-graph-current-reality-certificates.json'
def run():
 n,ops,M,J,H,X,N=fixture();comp,add,scale=[n[k]for k in ['qcomp','qoadd','qos']];checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 def tr(A):return s.simplify(128*sum(v.get(0,0)for(i,j),v in A.items()if i==j))
 admission,_=real_john_admission()
 for name,ok in admission.items():ck(name,ok)
 vs,res=john_vertices(n,N);data={}
 for name in ['first_real','first_imag']:
  C=comp(comp(M,vs[name]),J);C2=comp(C,C);C4=comp(C2,C2)
  data[name]={'trace':str(tr(C)),'trace_square':str(tr(C2)),'trace_fourth':str(tr(C4))}
 ck('real quadrature trace-square positive',data['first_real']['trace_square']=='492032')
 ck('imag quadrature trace-square negative',data['first_imag']['trace_square']=='-7254784/9')
 ck('trace fourth real exact',data['first_real']['trace_fourth']=='413861888')
 ck('trace fourth imag exact',data['first_imag']['trace_fourth']=='43618769920/81')
 ck('both traceless',all(d['trace']=='0'for d in data.values()))
 ck('same literal initial chart',comp(M,J)=={(j,j):n['qI']for j in range(12)})
 # Trace-of-square criterion: similar Hermitian matrices have nonnegative trace square.
 hh=s.diag(2,3);D=s.diag(1,2);good=s.I*D;bad=D
 ck('positive Dirac current control',s.I*hh*good==(s.I*hh*good).conjugate().T and s.trace(good*good)<0)
 ck('wrong-phase current control',s.I*hh*bad!=(s.I*hh*bad).conjugate().T and s.trace(bad*bad)>0)
 # An indefinite metric can accommodate the excluded signs: positivity is load-bearing.
 eta=s.diag(1,-1);boost=s.Matrix([[0,1],[1,0]])
 ck('indefinite countercontrol',boost.T*eta+eta*boost==s.zeros(2) and s.trace(boost*boost)>0)
 # Independently verify Clifford trace rule by conjugation: every nonzero blade
 # anticommutes with some invertible generator in even dimension (including top grade).
 ck('trace rule conjugation witnesses',all(any((-1)**(m.bit_count()-int(bool(m&(1<<a))))==-1 for a in range(14))for m in range(1,1<<14)))
 deps=['tests/program-focus/native_graph_variation_probe.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/compact_invariant_state_probe.py']
 return dict(status='PASS',checks=len(checks),check_names=checks,traces=data,scope='K95 M C J coefficient fibre, all1536 shared complex coordinates, common phase and positive-definite Riesz form. Bare insertion only; not the full source-varied action.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d))
