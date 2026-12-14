#!/usr/bin/env python3
"""Exact coefficient controls; native dimensions rely on the owned onto O theorem."""
from pathlib import Path
import sympy as s
import json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lc-quotient-merge-certificates.json'
def run():
 checks=[]
 def ck(n,b):
  assert bool(b),n
  checks.append(n)
 def zero(M):return M.applyfunc(s.simplify)==s.zeros(*M.shape)
 a,b,c,d,u,v,w,z=s.symbols('a b c d u v w z',real=True)
 hp=s.Matrix([[a,u+s.I*v],[u-s.I*v,b]])
 hm=s.Matrix([[c,w+s.I*z],[w-s.I*z,d]])
 qp=s.Matrix([[1,0,0],[0,1,0]]);qm=s.Matrix([[1,0,0],[0,0,1]])
 diff=qp.T*hp*qp-qm.T*hm*qm
 sol=s.linsolve(list(diff),(c,b,d,u,v,w,z))
 ck('identical pullback classification',sol==s.FiniteSet((a,0,0,0,0,0,0)))
 ck('rank bound control', (qp.T*s.diag(1,0)*qp).rank()==1)
 # Owned quotient-coordinate transformation is invertible: (f,a,b)->(f,a+b,a-b).
 L=s.Matrix([[1,0,0],[0,1,1],[0,1,-1]])
 ck('joint coordinate adapter invertible',L.det()==-2)
 ck('plus adapter',qp*L==s.Matrix([[1,0,0],[0,1,1]]))
 ck('minus adapter',qm*L==s.Matrix([[1,0,0],[0,1,-1]]))
 cases=[('zero',s.zeros(1)),('half',s.Matrix([[s.Rational(1,2)]])),('imaginary_half',s.Matrix([[s.I/2]])),('nonnormal',s.Matrix([[0,s.Rational(1,2)],[0,0]]))]
 results=[]
 for name,K in cases:
  n=K.rows;I=s.eye(n);Z=s.zeros(n)
  C=s.BlockMatrix([[I,Z,Z],[Z,I,K],[Z,K.H,I]]).as_explicit()
  defect=I-K.H*K
  ck(name+' strict contraction',all(defect[:i,:i].det()>0 for i in range(1,n+1)))
  G=C.inv();P=s.BlockMatrix([[I,Z,Z],[Z,Z,I],[Z,I,Z]]).as_explicit()
  ck(name+' Hermitian covariance',C==C.H)
  ck(name+' inverse',C*G==s.eye(3*n))
  Qp=s.BlockMatrix([[I,Z,Z],[Z,I,Z]]).as_explicit();Qm=s.BlockMatrix([[I,Z,Z],[Z,Z,I]]).as_explicit()
  for tag,Q in [('plus',Qp),('minus',Qm)]:
   ck(name+' '+tag+' covariance normalization',Q*C*Q.H==s.eye(2*n))
   R=C*Q.H
   ck(name+' '+tag+' minimizer feasibility',Q*R==s.eye(2*n))
   ck(name+' '+tag+' minimum metric',zero(R.H*G*R-s.eye(2*n)))
   N=s.Matrix.hstack(*Q.nullspace())
   ck(name+' '+tag+' minimizing orthogonality',zero(N.H*G*R))
  ck(name+' phase criterion',zero(P.H*G*P-G)==(K==K.H))
  results.append({'case':name,'dimension':3*n,'covariance_determinant':str(C.det()),'phase_invariant':K==K.H})
 boundary=s.Matrix([[1,0,0],[0,1,1],[0,1,1]])
 ck('singular endpoint not inverted',boundary.det()==0 and boundary.rank()==2)
 Gsum=qp.T*qp+qm.T*qm
 ck('sum metric duplicates shared F',Gsum==s.diag(2,1,1))
 for tag,Q in [('plus',qp),('minus',qm)]:
  induced=(Q*Gsum.inv()*Q.H).inv()
  ck(tag+' sum quotient mismatch',induced==s.diag(2,1) and induced!=s.eye(2))
 C0=s.eye(3);Ch=s.Matrix([[1,0,0],[0,1,s.Rational(1,2)],[0,s.Rational(1,2),1]])
 ck('phase symmetry does not select a metric',C0!=Ch and C0.inv()!=Ch.inv())
 W=s.Matrix([[0,s.Rational(1,4),-s.Rational(1,4)]])
 ck('owned response quotient cost changes', (W*C0*W.T).inv()==s.Matrix([[8]]) and (W*Ch*W.T).inv()==s.Matrix([[16]]))
 # Wrong-operation countercontrols, fixed before computation.
 wrong={'restriction_equals_quotient':Ch.inv()[:2,:2]==s.eye(2),'every_complex_contraction_phase_invariant':results[2]['phase_invariant'],'singular_boundary_is_strictly_positive':boundary.det()>0,'sum_preserves_unit_views':(qp*Gsum.inv()*qp.T).inv()==s.eye(2)}
 ck('all four planted wrong implications rejected',not any(wrong.values()))
 owners=['explorations/conditional-build/joint-view-cover-2026-11-29.md','explorations/conditional-build/lc-positive-merge-2026-12-13.md','explorations/conditional-build/boundary-steelmen-2026-12-14.md','explorations/conditional-build/moving-view-current-2026-11-29.md','lab/process/lc-quotient-merge-preregistration-2026-12-14.json']
 return {'basis_revision':'e9628d3abfae17a38e43aa27eced401e03c8e7f3','scope':'Exact finite scalar/block controls of general written proofs; native complex ranks use cited OJ=I, not rebuilt 1920 matrices.','checks':checks,'check_count':len(checks),'controls':results,'planted_false_implications':{k:bool(v)for k,v in wrong.items()},'native_complex_dimensions':{'ambient':1920,'joint_quotient':384,'view':256,'common_pullback_max_rank':128,'joint_hidden_kernel':1536},'owner_hashes':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in owners}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();v=run();out=json.dumps(v,indent=2)+'\n'
 if a.write:OUT.write_text(out)
 if a.verify:assert OUT.read_text()==out,'certificate drift'
 print('PASS',v['check_count'],'exact checks; four false-implication controls rejected')
