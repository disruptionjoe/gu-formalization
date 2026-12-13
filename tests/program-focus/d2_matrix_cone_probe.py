#!/usr/bin/env python3
"""Exact frozen orbit cone controls for the D2 leading metric coefficient."""
import sys
sys.dont_write_bytecode=True
import argparse,hashlib,json,itertools
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-matrix-cone-certificates.json'
PAIRS=[(i,j)for i in range(3)for j in range(i,3)]
BASIS=[]
for i,j in PAIRS:
 p=s.zeros(3);p[i,j]=p[j,i]=1;BASIS.append(p)
D=s.diag(*[1 if i==j else 2 for i,j in PAIRS]);tv=s.Matrix([1 if i==j else 0 for i,j in PAIRS])
Y=[s.diag(-2,1,1,1),s.diag(-4,s.Rational(1,4),1,1),s.Matrix([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]])]
def coeff(y):
 yi=y.inv();oms=[]
 for p in BASIS:
  row=[]
  for i in range(3):
   R=s.zeros(4)
   for j in range(3):R[0,j+1]=R[j+1,0]=p[j,i]/2
   row.append(R.T*y+y*R)
  oms.append(row)
 def K(u,v):return s.trace(yi*u*yi*v)-s.trace(yi*u)*s.trace(yi*v)/2
 return s.Matrix(6,6,lambda a,b:sum((yi[0,0]*yi[i+1,j+1]-yi[0,j+1]*yi[i+1,0])*K(oms[a][i],oms[b][j])for i in range(3)for j in range(3)))
def rep(O):return s.Matrix.hstack(*[s.Matrix([(O.T*p*O)[i,j]for i,j in PAIRS])for p in BASIS])
def rotations():
 out={}
 for q in itertools.product([-1,0,1],repeat=4):
  if not any(q):continue
  a,b,c,d=map(s.Integer,q);n=a*a+b*b+c*c+d*d
  O=s.Matrix([[a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c)],[2*(b*c+a*d),a*a-b*b+c*c-d*d,2*(c*d-a*b)],[2*(b*d-a*c),2*(c*d+a*b),a*a-b*b-c*c+d*d]])/n
  out[tuple(O)]=O
 return list(out.values())
def run():
 checks=[];plants=[]
 def ck(n,v):
  assert bool(v),n
  checks.append(n)
 mats=[coeff(y)for y in Y];avs=[];pars=[]
 for j,(y,M)in enumerate(zip(Y,mats)):
  ck('metric signature '+str(j),sum(n for x,n in y.eigenvals().items()if x<0)==1)
  ck('symmetric coefficient '+str(j),M==M.T)
  trace=sum(M[i,i]/D[i,i]for i in range(6));v=(tv.T*M*tv)[0];al=(3*trace-v)/15;be=(2*v-trace)/15;pars.append([al,be]);avs.append(al*D+be*tv*tv.T)
 ck('isotropic first metric',mats[0]==D/8)
 ck('tilted negative semidefinite exact form',mats[2]==s.diag(-2,-1,-1,0,0,0))
 ck('tilt average from sphere second and fourth moments',pars[2]==[-s.Rational(7,15),-s.Rational(1,15)])
 A=s.Matrix([[pars[0][0],pars[1][0]],[pars[0][1],pars[1][1]]]);weights=A.inv()*-s.Matrix(pars[2]);ck('strictly positive averaging weights',all(z>0 for z in weights))
 ck('positive orbit-average balance',weights[0]*avs[0]+weights[1]*avs[1]+avs[2]==s.zeros(6))
 rots=rotations();ck('frozen rational rotations proper',all(O.T*O==s.eye(3)and O.det()==1 for O in rots))
 vectors=[];labels=[]
 for j,M in enumerate(mats):
  for k,O in enumerate(rots):
   C=rep(O);Mrot=C.T*M*C;vectors.append(s.Matrix([Mrot[a,b]for a in range(6)for b in range(a,6)]));labels.append([j,k])
 # Select a deterministic exact independent column set, not a physical frame selection.
 stack=s.Matrix.hstack(*vectors);_,piv=stack.rref();rank=len(piv);minor=stack[:,list(piv)]
 ck('fixed finite rotation span is13 not full21',rank==13)
 rowpiv=list(minor.T.rref()[1]);minor=minor[rowpiv,:]
 ck('span minor nonzero',minor.det()!=0)
 # Full continuous orbit span: exact Lie derivatives, not extra sampled rotations.
 labs=[(a,b)for a in range(6)for b in range(a,6)]
 def vec(M):return s.Matrix([M[a,b]for a,b in labs])
 def unvec(v):
  M=s.zeros(6)
  for z,(a,b)in zip(v,labs):M[a,b]=M[b,a]=z
  return M
 Ls=[]
 for a,b in [(0,1),(0,2),(1,2)]:
  J=s.zeros(3);J[a,b]=1;J[b,a]=-1
  Ls.append(s.Matrix.hstack(*[s.Matrix([(J.T*P+P*J)[i,j]for i,j in PAIRS])for P in BASIS]))
 S=s.Matrix.hstack(*[vec(M)for M in mats]);paths=[[j]for j in range(3)];dims=[S.cols]
 for depth in range(21):
  more=[vec(L.T*unvec(S[:,i])+unvec(S[:,i])*L)for i in range(S.cols)for L in Ls]
  labels2=paths+[paths[i]+[a]for i in range(S.cols)for a in range(3)]
  T=s.Matrix.hstack(S,*more);piv2=list(T.rref()[1]);Sn=T[:,piv2]
  if Sn.cols==S.cols:break
  S=Sn;paths=[labels2[i]for i in piv2];dims.append(S.cols)
 ck('full continuous orbit Lie span is21',S.cols==21)
 ck('Lie span determinant nonzero',S.det()!=0)
 ck('Lie span grows within matrix dimension',dims==[3,7,12,16,21])
 # Native covariance at every frozen metric for one nontrivial frozen rotation.
 O=next(O for O in rots if any(abs(v)not in [0,1]for v in O));C=rep(O)
 for j,y in enumerate(Y):
  L=s.diag(1,O);ck('native rotation covariance '+str(j),coeff(L*y*L.T)==C.T*mats[j]*C)
 # Orthogonal average coefficients follow from invariant trace and scalar channel.
 for j,M in enumerate(mats):
  al,be=pars[j];ck('average scalar invariant '+str(j),(tv.T*M*tv)[0]==3*al+9*be)
  ck('average operator trace invariant '+str(j),sum(M[i,i]/D[i,i]for i in range(6))==6*al+3*be)
 def plant(n,a,b):
  assert a!=b,n
  plants.append(n)
 plant('drop tilted inverse-metric cross contraction',mats[2],s.zeros(6))
 plant('replace full Lie span with finite rotation span',S.cols,rank)
 plant('omit anisotropic orbit from positive balance',weights[0]*avs[0]+avs[2],s.zeros(6))
 plant('confuse Frobenius trace with coordinate trace',sum(mats[1][i,i]for i in range(6)),sum(mats[1][i,i]/D[i,i]for i in range(6)))
 deps=['explorations/conditional-build/d2-metric-fourth-2026-12-13.md','explorations/conditional-build/d2-fibre-moment-2026-12-13.md','lab/process/d2-matrix-cone-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'planted_false_premise_controls':plants,'basis':[list(x)for x in PAIRS],'B_matrices':[[[str(v)for v in M.row(i)]for i in range(6)]for M in mats],'rotation_average_alpha_beta':[[str(v)for v in row]for row in pars],'positive_balance_weights':[str(v)for v in weights]+['1'],'rotation_count':len(rots),'rotations':[[[str(v)for v in O.row(i)]for i in range(3)]for O in rots],'span_rank':rank,'span_pivot_labels':[labels[i]for i in piv],'span_minor_determinant':str(minor.det()),'finite_span_minor_row_indices':rowpiv,'Lie_dimensions':dims,'Lie_span_paths':paths,'Lie_span_determinant':str(S.det()),'Lie_generators':[[[str(z)for z in L.row(i)]for i in range(6)]for L in Ls],'limits':['B coefficient; q1=-39/2 B has the identical separator issue.','Haar average is proof-only, not native fibre measure or regulator.','No zero integrated matrix or physical instability/state inference.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==z,'certificate mismatch'
 print(json.dumps({k:z[k]for k in ['status','checks','rotation_average_alpha_beta','positive_balance_weights','rotation_count','span_rank','Lie_dimensions','Lie_span_determinant']}))
