#!/usr/bin/env python3
"""OA2 exact coefficient visibility; finite-field ranks are lower bounds only."""
from pathlib import Path
from fractions import Fraction as Rat
import argparse,hashlib,json,sys
sys.dont_write_bytecode=True
import numpy as np
from sympy import QQ_I
from dirac_dressed_quotient_probe import native,exact_entries
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/oa2-detectability-certificates.json'

def residue(q,p=97):
 q=QQ_I.convert(q)
 def rr(x):return int(x.numerator)*pow(int(x.denominator)%p,-1,p)%p
 return (rr(q.x)+22*rr(q.y))%p

def matrix(op,rows,cols):
 A=np.zeros((rows*128,cols*128),dtype=np.int64);rad={1:1,2:14,3:10,6:43}
 for (i,j),val in exact_entries(op,[-1,1,1,1,2,2,2,2,6,12,-2,-2,-2,-4]).items():
  A[i,j]=sum(residue(c)*rad[d]for d,c in val.items())%97
 return A

def rank97(A):
 A=A.copy()%97;r=0;pivots=[]
 for c in range(A.shape[1]):
  hits=np.flatnonzero(A[r:,c])
  if not len(hits):continue
  j=r+int(hits[0]);A[[r,j]]=A[[j,r]];A[r]=A[r]*pow(int(A[r,c]),-1,97)%97
  A[r+1:]=(A[r+1:]-A[r+1:,c,None]*A[r,None,:])%97
  pivots.append(c);r+=1
  if r==A.shape[0]:break
 return {'lower_rank':r,'pivot_columns':pivots}

def build():
 checks=[]
 def ck(name,b):assert b,name;checks.append(name)
 n,red,F8,O8,ops=native(ROOT);co,ad,sc=n['qcomp'],n['qoadd'],n['qos'];I,g,qs,qm=n['qI'],n['qg'],n['qs'],n['qm']
 def complexscale(A,c):return {ij:{m:QQ_I.convert(v)*QQ_I.convert(c)for m,v in z.items()}for ij,z in A.items()}
 Oall=dict(n['Fop']);Jall={(0,0):qs(g[0],Rat(1,3))}
 for row,a in enumerate(range(4,14),1):Oall.update({(row,b):v for (_,b),v in n['FN'][a].items()})
 for col,b in enumerate(range(4,14),1):
  for a in range(4,14):
   v=qs(qm(g[a],qm(g[b],g[0])),Rat(1,48))
   if a==b:v=n['qa'](v,qs(g[0],Rat(-n['signs'][a],6)))
   if v:Jall[a,col]=v
 W={(0,0):qs(g[0],Rat(5,3)),(14,0):I};W.update({(a,0):qs(g[a],Rat(-1,12))for a in range(4,14)})
 M=dict(Oall);M[11,14]=I;J=dict(Jall);J.update({(a,11):v for(a,_),v in W.items()})
 HH={(a,a-1):I for a in [1,2,3]};HH.update({(0,a-1):qs(qm(g[0],g[a]),-1)for a in [1,2,3]})
 ck('M right inverse',co(M,J)=={(i,i):I for i in range(12)})
 ck('horizontal gamma-traceless injection invisible M',not co(M,HH))
 ck('allnormal kernel W',not co(Oall,W))
 ident={(j,j):I for j in range(15)};ex={(a-1,a):I for a in [1,2,3]}
 HK=dict(HH);HK.update({(a,3):v for(a,_),v in W.items()});ex4=dict(ex);ex4[3,14]=I
 ck('M kernel exact complement',ad(ident,sc(co(J,M),-1))==co(HH,ex))
 ck('H left inverse',co(ex,HH)=={(j,j):I for j in range(3)})
 ck('Oall right inverse',co(Oall,Jall)=={(j,j):I for j in range(11)})
 ck('Oall kernel exact complement',ad(ident,sc(co(Jall,Oall),-1))==co(HK,ex4))
 ck('HK left inverse',co(ex4,HK)=={(j,j):I for j in range(4)})
 ck('finite field roots',22*22%97==96 and 14*14%97==2 and 10*10%97==3 and 43*43%97==6 and 14*10%97==43)
 ranks={}
 for k in [1,-1]:
  A=ad(ops['L'],complexscale(ops['N1'],-QQ_I.imag_unit*k))
  D=complexscale({(0,0):qm(g[0],g[1])},-QQ_I.imag_unit*k)
  ck('native F intertwining '+str(k),co(n['Fop'],A)==co(D,n['Fop']))
  R=co(co(M,A),HH)
  ranks['M_first_jet_kernel_k'+str(k)]=rank97(matrix(R,12,3))
  ck('M first jet injective on exact kernel '+str(k),ranks['M_first_jet_kernel_k'+str(k)]['lower_rank']==384)
  print('M first kernel',k,ranks['M_first_jet_kernel_k'+str(k)]['lower_rank'],flush=True)
  # Work only on the exact kernel for all-normal jet.
  HK=dict(HH);HK.update({(a,3):v for(a,_),v in W.items()})
  ro=co(co(Oall,A),HK)
  ranks['Oall_first_jet_kernel_k'+str(k)]=rank97(matrix(ro,11,4))
  ck('Oall first jet injective on exact kernel '+str(k),ranks['Oall_first_jet_kernel_k'+str(k)]['lower_rank']==512)
  print('Oall first kernel',k,ranks['Oall_first_jet_kernel_k'+str(k)]['lower_rank'],flush=True)
 N=n['qinv'](n['qraw'](13));ident={(j,j):I for j in range(15)}
 ck('principal normal13 square',co(N,N)==sc(ident,Rat(-1,4)))
 for name,R,dim in [('F',n['Fop'],1),('qplus',n['qplus'],2),('qminus',n['qminus'],2),('O',n['O'],3)]:
  RN=co(R,N);stack=dict(R);stack.update({(a+dim,b):v for(a,b),v in RN.items()})
  ranks['principal_'+name]=rank97(matrix(stack,2*dim,15).T)
  print('principal',name,ranks['principal_'+name]['lower_rank'],flush=True)
 ranks['principal_M_kernel']=rank97(matrix(co(co(M,N),HH),12,3))
 HK=dict(HH);HK.update({(a,3):v for(a,_),v in W.items()})
 ranks['principal_Oall_kernel']=rank97(matrix(co(co(Oall,N),HK),11,4))
 ck('principal Oall kernel invariant exact',not co(co(Oall,N),HK))
 ck('principal M increment has only nu row',all(a==11 for a,b in co(co(M,N),HH)))
 ck('principal M increment rank128',ranks['principal_M_kernel']['lower_rank']==128)
 ck('principal F stack full row rank',ranks['principal_F']['lower_rank']==256)
 print('principal M/Oall extra',ranks['principal_M_kernel']['lower_rank'],ranks['principal_Oall_kernel']['lower_rank'],flush=True)
 old=json.loads((ROOT/'lab/process/dirac-threshold-memory-certificates.json').read_text());ck('owned threshold certificate PASS',old['status']=='PASS')
 for path,h in old['provenance'].items():ck('inherited custody '+path,hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h)
 john=json.loads((ROOT/'lab/process/john-view-transfer-certificates.json').read_text());ck('John inherited PASS',john['status']=='PASS')
 ck('John probe custody',hashlib.sha256((ROOT/'tests/program-focus/john_view_transfer_probe.py').read_bytes()).hexdigest()==john['probe_sha256'])
 for path,h in john['dependencies'].items():ck('John custody '+path,hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h)
 deps=['tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/john_view_transfer_probe.py','lab/process/dirac-threshold-memory-certificates.json','lab/process/john-view-transfer-certificates.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'finite_field':{'p':97,'i':22,'sqrt2':14,'sqrt3':10,'sqrt6':43,'rank_scope':'Nonzero minors give exact characteristic-zero lower bounds; upper ranks need exact witnesses.'},'ranks':ranks,'scope':'Coefficient-level principal/control/free completed maps, not physical detectors or a selected state domain.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build();enc=json.dumps(d,indent=2)+'\n'
 if a.verify:assert OUT.read_text()==enc,'certificate drift'
 else:OUT.write_text(enc)
 print('PASS',d['checks'],'exact checks',flush=True)
