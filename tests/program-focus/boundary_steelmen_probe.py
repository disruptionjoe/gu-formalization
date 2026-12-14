#!/usr/bin/env python3
"""Exact finite controls; native ranks use the cited onto O/right-inverse theorem."""
from pathlib import Path
import argparse, hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
CERT=ROOT/'lab/process/boundary-steelmen-certificates.json'
def run():
 checks=[]
 def check(name,condition):
  assert bool(condition),name
  checks.append(name)
 A=s.Matrix([[0,0,1,0]])
 T=s.Matrix([[1,0,0,0],[0,1,0,0],[1,1,0,0],[1,-1,0,0]])
 K=s.Matrix.hstack(*A.nullspace());B=T*K
 W=s.Matrix([[-1,-1,1,0],[-1,1,0,1]])
 check('bulk kernel',A*K==s.zeros(1,3))
 check('boundary image rank two',B.rank()==2)
 check('complete annihilator',W*B==s.zeros(2,3) and W.rank()==2)
 check('ambiguity dimension one',s.Matrix.vstack(A,T).rank()==3)
 b=s.Matrix([0,0,0,1])
 check('incomplete residual accepts', (W*b)[0]==0)
 check('complete residual rejects',W*b==s.Matrix([0,1]))
 check('rejected boundary has no extension',s.Matrix.vstack(A,T).row_join(s.Matrix([0,*b])).rank()==4)
 z=s.Matrix([2,3,0,7]);check('extendible boundary', W*T*z==s.zeros(2,1))
 R=s.Matrix([[0,-1],[1,0]]);I=s.eye(2);J=s.Matrix([[0,1],[-1,0]])
 graph_form=s.diag(-J,J)
 loops=[]
 for name,last,expected in [('minus',I,0),('identity',-I,2)]:
  edges=[R,R,last]
  for i,U in enumerate(edges):
   check(name+' symplectic '+str(i),U.T*J*U==J)
   G=s.Matrix.vstack(I,U)
   check(name+' Lagrangian graph '+str(i),G.T*graph_form*G==s.zeros(2) and G.rank()==2)
  H=last*R*R
  C=s.zeros(6)
  for i,U in enumerate(edges):
   C[2*i:2*i+2,2*i:2*i+2]=-U
   C[2*i:2*i+2,2*((i+1)%3):2*((i+1)%3)+2]=I
  check(name+' fixed-space dimension',2-(H-I).rank()==expected)
  check(name+' full constraint dimension',6-C.rank()==expected)
  P=s.Matrix([[1,2],[0,1]])
  check(name+' conjugation invariant', (P*H*P.inv()-I).rank()==(H-I).rank())
  loops.append({'name':name,'holonomy':list(H),'global_dimension':expected,'constraint_rank':C.rank()})
 check('minus loop H0 and H1 both zero',(-I-I).rank()==2)
 # Same identity-holonomy compatible space, separately supplied indefinite form.
 G=s.diag(1,-1);check('compatibility does not choose form sign',G.det()<0)
 # Finite split model demonstrates identities for arbitrary right inverse, not physical dynamics.
 O=s.Matrix([[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0]])
 Q=s.Matrix([[1,0,0],[0,1,0],[0,0,1],[1,2,3],[0,1,4]])
 D=s.diag(1,1,-1);S=s.eye(5)+Q*(D-s.eye(3))*O
 plus=s.Matrix([[1,0,0],[0,1,1]]);minus=s.Matrix([[1,0,0],[0,1,-1]])
 check('right inverse',O*Q==s.eye(3))
 check('involution',S*S==s.eye(5))
 check('readout transport',O*S==D*O)
 check('q swap',plus*O*S==minus*O)
 check('auxiliary form preserved',S.T*O.T*O*S==O.T*O)
 check('ambient Euclidean form need not preserved',S.T*S!=s.eye(5))
 N=s.Matrix.hstack(*(plus*O).nullspace())
 check('new visible rank per spinor', (plus*O*S*N).rank()==1)
 check('joint hidden kernel unchanged',S*s.Matrix.hstack(*O.nullspace())==s.Matrix.hstack(*O.nullspace()))
 check('native tensor counts',128*O.rank()==384 and 128*(plus*O).rank()==256 and 128*(plus*O*S*N).rank()==128 and 1920-128*O.rank()==1536)
 owners=['explorations/conditional-build/joint-view-cover-2026-11-29.md','explorations/conditional-build/record-interference-2026-12-03.md','lab/process/boundary-steelmen-preregistration-2026-12-14.json']
 return {'basis':'cced70a5294032bb42b3c44ab484091a2c1e85b6','preregistration_commit':'498b1302c','scope':'Exact finite controls plus tensor rank extraction conditional on cited native OJ=I; not a rebuilt 1920 matrix or native dynamical test.','checks':checks,'check_count':len(checks),'extension':{'image_rank':2,'complete_residual_rank':2,'filling_ambiguity':1},'loops':loops,'native_coefficient':{'field':'complex','q_plus_rank':256,'joint_rank':384,'joint_kernel_dimension':1536,'newly_visible_rank_on_q_plus_kernel':128},'owner_hashes':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in owners}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();value=run();data=json.dumps(value,indent=2,default=int)+'\n'
 if a.write:CERT.write_text(data)
 if a.verify:assert CERT.read_text()==data,'certificate drift'
 print('PASS',value['check_count'],'exact checks')
