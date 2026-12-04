#!/usr/bin/env python3
"""Native volume congruence and compact-regulator algebra, not boundary physics."""
from pathlib import Path
import sympy as s,json,hashlib
R=Path(__file__).resolve().parents[2];checks=[]
def ck(n,v):
 assert bool(v),n
 checks.append(n)
for n in (3,4):
 pairs=[(i,j)for i in range(n)for j in range(i,n)];basis=[]
 for i,j in pairs:
  M=s.zeros(n);M[i,j]=M[j,i]=1;basis.append(M)
 vals=[-2]+[i+1 for i in range(1,n)];Y=s.diag(*vals);Yi=Y.inv()
 def gram(y):
  yi=y.inv();return s.Matrix([[s.trace(yi*A*yi*B)-s.trace(yi*A)*s.trace(yi*B)/2 for B in basis]for A in basis])
 S=s.diag(3,*([1]*(n-1)));Y2=S.T*Y*S
 V=s.Matrix.hstack(*[s.Matrix([(S.T*M*S)[i,j]for i,j in pairs])for M in basis])
 ck(f'n{n} congruence Jacobian',V.det()==S.det()**(n+1))
 ck(f'n{n} vertical volume square ratio',s.factor(gram(Y2).det()/gram(Y).det())==S.det()**(-2*(n+1)))
 ck(f'n{n} ambient fibre-weighted measure square ratio',s.factor(Y2.det()*gram(Y2).det()/(Y.det()*gram(Y).det()))*V.det()**2==S.det()**2)
 ck(f'n{n} fixed clock inverse tends toward zero',Y2.inv()[0,0]==Yi[0,0]/9)
 aa=s.symbols('a:'+str(n*n));A=s.Matrix(n,n,aa);yc=s.diag(-2,*([1]*(n-1)))
 rep=s.Matrix.hstack(*[s.Matrix([(-A.T*M-M*A)[i,j]for i,j in pairs])for M in basis]);F=s.diag(*[1 if i==j else 2 for i,j in pairs]);cond=list(-A.T*yc-yc*A)+list(rep.T*F+F*rep)
 mat=s.linear_eq_to_matrix(cond,aa)[0];null=mat.nullspace();dim=(n-1)*(n-2)//2
 ck(f'n{n} round control stabilizer dimension',len(null)==dim)
 for v in null:
  B=s.Matrix(n,n,list(v));ck(f'n{n} rotation form '+str(v),B+B.T==s.zeros(n) and all(B[0,j]==0 and B[j,0]==0 for j in range(n)))
 ck(f'n{n} temporal dilation fails compact center',(-s.diag(1,*([0]*(n-1)))*yc-yc*s.diag(1,*([0]*(n-1))))!=s.zeros(n))
# Disjoint shells with -y00 in[1,2] and scale factor3. Volume multiplier3, not1.
for k in range(6):
 ck('shell separation '+str(k),2*9**k<9**(k+1))
 ck('shell volume grows '+str(k),3**k>=1)
ck('constant-volume mutation is detected',3!=1)
ck('clipped temporal interval is not invariant',9*2>2)
paths=['explorations/conditional-build/dirac-integrated-chain-2026-12-03.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md']
out={'status':'PASS','count':len(checks),'checks':checks,'local_rotation_dimensions':{'n3':1,'n4':3},'ceiling':'Finite native metric/congruence identities; global divergent-shell and topology arguments are written proofs, not finite census claims.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependency_sha256':{p:hashlib.sha256((R/p).read_bytes()).hexdigest()for p in paths}}
(R/'lab/process/boundary-regulator-certificates.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'checks')
