#!/usr/bin/env python3
"""Exact kernel/typing controls; numerical feedback is explicitly a scout."""
import os
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[key]='1'
from pathlib import Path
import sys,json,argparse
sys.dont_write_bytecode=True
import sympy as s
import full_john_packet_probe as f
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/selection-rule-certificates.json'
def clean(A):return {ab:{m:s.expand(v)for m,v in row.items()if s.expand(v)!=0}for ab,row in A.items()if any(s.expand(v)!=0 for v in row.values())}
def sub(A,B):
 z={ab:dict(row)for ab,row in A.items()}
 for ab,row in B.items():
  q=z.setdefault(ab,{})
  for m,v in row.items():q[m]=q.get(m,0)-v
 return clean(z)
def exact():
 n,A,B,V=f.inputs();comp=n['qcomp'];K={(6,0):{1<<6:s.Integer(-1)},(7,0):{1<<7:s.Integer(1)}};J={(0,7):{1<<7:s.Rational(1,2)}};checks=[]
 def ck(name,b):assert b,name;checks.append(name)
 ck('JK1',comp(J,K)=={(0,0):{0:s.Integer(1)}})
 old=json.loads((ROOT/'lab/process/full-john-packet-certificates.json').read_text())['closure']
 for sg in [1,-1]:
  ck('exact native vertex annihilation '+str(sg),not clean(comp(V[sg],K)))
  ck('reused modular rank lowerbound '+str(sg),old['reachability'][str(sg)]['rank']==1792)
 AK=clean(comp(A,K));D=clean(comp(J,AK));ck('kernel invariant',not sub(AK,comp(K,D)));ck('kernel purely oscillatory',clean(comp(D,D))=={(0,0):{0:s.Integer(-11)}})
 # Independently check scalar Clifford square using signs, no matrix product.
 coeff=[(17,3*s.sqrt(2)*s.I),(1025,5*s.sqrt(2)*s.I/2)];sq=0
 for mask,c in coeff:
  ids=[a for a in range(14)if mask>>a&1];sgn=(-1)**(len(ids)*(len(ids)-1)//2)
  for a in ids:sgn*=n['signs'][a]
  sq+=sgn*c*c
 ck('independent scalar square',s.expand(sq)==-11)
 ck('D coefficients',D=={(0,0):dict(coeff)})
 # H_s K=0 follows from invariantkernel and owned spectral separation.
 for name,g in old['gcds'].items():ck('reused Sylvester disjointness '+name,g==[1])
 return {'status':'PASS','checks':checks,'kernel':{'dimension_complex':128,'rank_V_complex':1792,'K':{'slot6':'-gamma6','slot7':'gamma7','other_slots':'0'},'D':str(D),'D_squared':'-11 I','H_plus_K':'0 (Sylvester uniqueness)','H_minus_K':'0 (Sylvester uniqueness)','G2_K':'0 (exact forced formula)'},'consequences':{'growing_input_to_H':'ESTABLISHED for every growing eigenvector, both harmonics','G2_growing_sector':'UNDETERMINED: implicit operator not numerically certified','joint_positive_selection':'UNDETERMINED: common algebra/state/boundary/history realization not supplied'}}
def music():
 # Explicit actualconnection phasepair only; no guessed temporal frequencyforinputk.
 p=s.Matrix([1,1,6]);eta=s.diag(-1,1,1);V=p.row_join(-p);B=s.Matrix([[0,1],[-1,3]]);G=V.T*eta*V;delta=B.T*G*B-G
 assert G==s.Matrix([[36,-36],[-36,36]]) and delta!=s.zeros(2)
 return {'actual_pair':'p=(1,1,6), -p in coordinates0,1,4','rank':V.rank(),'Gram':[[int(x) for x in row] for row in G.tolist()],'index_map':[[int(x) for x in row] for row in B.tolist()],'Gram_defect':[[int(x) for x in row] for row in delta.tolist()],'outcome':'RULED OUT: this fixed index map on this phasepair; MG1-MG5 remain UNDETERMINED comparators','transport':'U(t0,t1)U(t1,t0)=I on one invertible history; no supplied observer-parameter loop connection'}
def numeric():
 import numpy as np
 from scipy.linalg import solve_sylvester,eigvals
 from scipy.sparse import csr_matrix
 from scipy.sparse.csgraph import connected_components
 n,A,B,V=f.inputs();ops={'A':A,'Bp':B[1],'Bm':B[-1],'Vp':V[1],'Vm':V[-1]};ens={k:f.spin_entries(v,n['signs'])for k,v in ops.items()};mat={k:f.dense(v)for k,v in ens.items()};pat=np.zeros((1920,1920),np.int8)
 for key in ['A','Bp','Bm']:
  for i,j in ens[key]:pat[i,j]=1
 nc,labels=connected_components(csr_matrix(pat),directed=False);ids=[np.flatnonzero(labels==j)for j in range(nc)];assert nc==2 and all(len(v)==960 for v in ids)
 hs={};res={}
 for sign,bn,vn in [(1,'Bp','Vp'),(-1,'Bm','Vm')]:
  H=np.zeros((1920,1920),complex);rr=[]
  for rows in ids:
   for cols in ids:
    AA=mat['A'][np.ix_(cols,cols)];BB=mat[bn][np.ix_(rows,rows)]-1j*sign*np.eye(960);BB=np.asarray(BB,complex);VV=mat[vn][np.ix_(rows,cols)];h=solve_sylvester(-BB,AA,VV);H[np.ix_(rows,cols)]=h;rr.append(float(np.linalg.norm(h@AA-BB@h-VV,np.inf)))
  hs[sign]=H;res[str(sign)]=rr;print('numeric Sylvester',sign,rr,flush=True)
 G=mat['Vp']@hs[-1]+mat['Vm']@hs[1]
 out={'status':'UNCERTIFIED_SCOUT','residual_inf':res,'G2_inf':float(np.linalg.norm(G,np.inf)),'spectra':{}}
 # Fixed beforehand in packet addendum: epsilon0,.01,.1; reduced secondorder generator only.
 for eps in [0,.01,.1]:
  ev=eigvals(mat['A']+eps*eps*G);out['spectra'][str(eps)]={'max_Re':float(ev.real.max()),'min_Re':float(ev.real.min())};print(eps,out['spectra'][str(eps)],flush=True)
 # This approximate value is not an exact spectral-change conclusion.
 scratch=ROOT/'_local/selection';scratch.mkdir(parents=True,exist_ok=True);np.savez(scratch/'feedback-scout.npz',A=mat['A'],G2=G)
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--stage',choices=['exact','music','numeric'],default='exact');p.add_argument('--verify',action='store_true');a=p.parse_args();r=globals()[a.stage]();r=json.loads(json.dumps(r));d=json.loads(OUT.read_text())if OUT.exists()else{}
 if a.verify:assert d[a.stage]==r
 else:d[a.stage]=r;OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(a.stage,r if a.stage!='numeric'else 'SCOUT ONLY')
