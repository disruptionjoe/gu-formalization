#!/usr/bin/env python3
"""B476 exact same-action spatial compensation; no finite-h inverse claim."""
import sys
sys.dont_write_bytecode=True
import json,hashlib,argparse,itertools
from pathlib import Path
import sympy as s
import d2_longitudinal_metric_probe as old
ROOT=Path(__file__).resolve().parents[2]

def run():
 checks=[];prior=json.loads((ROOT/'lab/process/d2-longitudinal-metric-certificates.json').read_text())
 assert prior['producer_sha256']==hashlib.sha256((ROOT/'tests/program-focus/d2_longitudinal_metric_probe.py').read_bytes()).hexdigest()
 for p,h in prior['dependencies'].items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h
 checks.append('authenticated B474 producer and dependencies')
 # Diagonal signs act on covariant base and fibre tensors by the same congruence.
 chars=[]
 for i,j in old.PAIRS:
  chars.append(tuple(((-1 if i==axis else 1)*(-1 if j==axis else 1)) for axis in (1,2,3)))
 diagonal=[0,4,7,9];off=[1,2,3,5,6,8]
 assert all(chars[i]==(1,1,1) for i in diagonal)
 assert len({chars[i] for i in off})==6 and all(chars[i]!=(1,1,1) for i in off)
 for signs in itertools.product((-1,1),repeat=3):
  L=s.diag(1,*signs)
  assert L.T*old.Y*L==old.Y and L.T*old.eta*L==old.eta
  for idx,(i,j) in enumerate(old.PAIRS):assert L.T*old.H[idx]*L==L[i,i]*L[j,j]*old.H[idx]
 checks.append('all eight spatial reflections preserve both backgrounds and split characters')
 A=s.zeros(10)
 for i in range(10):
  for j in range(4):A[i,j]=s.Rational(prior['matrix'][i][j])
 for j in (4,7,9):A[0,j]=A[j,0]
 calculated=[]
 def value(i,j):
  f,sc,R,G=old.geometry(old.H[i],old.H[j])
  assert f[0]==s.Rational(2115,16) and sc[0]==-10
  assert (R-s.eye(14)/4)*(R+5*s.eye(14)/4)==s.zeros(14)
  calculated.append([i,j,str(f[3])]);print('coefficient',i,j,f[3],flush=True)
  return f[3]
 for k,i in enumerate((4,7,9)):
  for j in (4,7,9)[k:]:A[i,j]=A[j,i]=value(i,j)
 for i in (5,6,8):A[i,i]=value(i,i)
 checks.append('nine new spatial coefficients with inherited coordinate-curvature controls')
 for i,j in [(7,4),(9,7),(0,4)]:assert value(i,j)==A[i,j]
 checks.append('three reversed-pair reciprocity controls including the lapse row')
 for i,j in [(1,4),(5,7)]:assert value(i,j)==0
 checks.append('two forbidden-character curvature coefficients vanish')
 assert A==A.T
 for i in range(10):
  for j in range(10):
   if chars[i]!=chars[j]:assert A[i,j]==0
 checks.append('full ten-slot symmetry and character support')
 S=A[4:10,4:10];b=A[4:10,0];out={'spatial_rank':S.rank(),'augmented_rank':S.row_join(-b).rank(),'spatial_determinant':str(S.det())}
 if S.det()!=0:
  c=-S.inv()*b;p=s.Matrix([1,0,0,0]+list(c));res=A*p
  assert res[4:10,0]==s.zeros(6,1)
  assert res[0]==A[0,0]-(b.T*S.inv()*b)[0]
  assert all(res[i]==0 for i in (1,2,3))
  # Verify solve without relying on the inverse expression and its symmetry.
  assert S*c==-b and A*s.Matrix(p)==res
  out.update(compensation=[str(x)for x in c],full_residual=[str(x)for x in res],schur_residual=str(res[0]))
  checks.append('exact six-row compensation and all four retained rows')
  # Wrong sign cannot cancel a nonzero input.
  if b!=s.zeros(6,1):assert S*(-c)+b!=s.zeros(6,1)
  checks.append('compensation-sign planted error detected')
 else:out['compensation']='UNDETERMINED; singular spatial block, ranks retained'
 deps=['tests/program-focus/d2_longitudinal_metric_probe.py','lab/process/d2-longitudinal-metric-certificates.json','lab/process/d2-spatial-compensation-preregistration-2026-12-21.json']
 return dict(id='d2-spatial-compensation-2026-12-21',producer_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},checks=checks,check_count=len(checks),calculated=calculated,matrix=[[str(A[i,j])for j in range(10)]for i in range(10)],result=out,point=[-1,4,9,16],frequency=1,scope='Leading regular-small-h fixed-frequency coefficient; no actual finite-h inverse, solution or propagation claim.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();d=run();out=ROOT/'lab/process/d2-spatial-compensation-certificates.json'
 if args.write:out.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(out.read_text())==d
 print(json.dumps({'check_count':d['check_count'],'result':d['result']}))
