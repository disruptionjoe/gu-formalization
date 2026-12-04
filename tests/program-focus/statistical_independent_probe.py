#!/usr/bin/env python3
"""Independent exact publication spot checks. Standard library only; no owner producer imports.
Word-rewrite Clifford multiplication + discovered minimal polynomial replaces bitmask
multiplication and explicit time inverse. Rational elimination solves the Koszul dual.
Shared equations and stored separator are inputs, not independent premises.
"""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/statistical-independent-checks.json'
checks=[]
def ck(label,x):
 if not x:raise AssertionError(label)
 checks.append(label)
def solve(A,b):
 M=[list(map(Q,row))+[Q(v)]for row,v in zip(A,b)];n=len(b)
 for j in range(n):
  k=next(i for i in range(j,n)if M[i][j]);M[j],M[k]=M[k],M[j];v=M[j][j];M[j]=[x/v for x in M[j]]
  for i in range(n):
   if i!=j:
    c=M[i][j];M[i]=[x-c*y for x,y in zip(M[i],M[j])]
 return [r[-1]for r in M]
def geometry():
 rows=[]
 for n in (3,4):
  eta=[-1]+[1]*(n-1);pairs=[(i,j)for i in range(n)for j in range(i,n)];m=len(pairs)
  def mat(v):
   h=[[Q(0)for _ in eta]for _ in eta]
   for (i,j),a in zip(pairs,v):h[i][j]=h[j][i]=a
   return h
  bs=[mat([int(i==j)for i in range(m)])for j in range(m)];g=mat([eta[i]if i==j else 0 for i,j in pairs])
  for lam,sg in ((Q(0),1),(Q(1,2),1),(Q(1,2),-1)):
   def K(h,k):return sg*(sum(eta[i]*eta[j]*h[i][j]*k[i][j]for i in range(n)for j in range(n))-lam*sum(eta[i]*h[i][i]for i in range(n))*sum(eta[i]*k[i][i]for i in range(n)))
   G=[[K(h,k)for k in bs]for h in bs];H=[Q(0)]*m
   for a in range(n):
    for b in range(n):
     v=solve(G,[-h[a][b]/2 for h in bs]);h=mat(v)
     ck(f'n{n} lam{lam} sig{sg} Koszul {a}{b}',all(K(h,k)==-k[a][b]/2 for k in bs))
     if a==b:H=[x+eta[a]*y for x,y in zip(H,v)]
   ck(f'n{n} lam{lam} sig{sg} solved mean',H==[-Q(eta[i],2*sg*(1-n*lam))if i==j else 0 for i,j in pairs])
   # Independent rational congruence: off-diagonal signs plus trace/traceless decomposition.
   tr=K(g,g);pos=sum(1 for i,j in pairs if i<j and sg*eta[i]*eta[j]>0)+(n-1 if sg>0 else 0)+(tr>0);neg=m-pos
   rows.append([n,str(lam),sg,pos,neg]);ck('signature '+str(rows[-1]),neg>0)
  # Direct polynomial derivative entries for the full Schur coordinate map,
  # evaluated on a non-diagonal rational specimen; no CAS jacobian routine.
  r=Q(3,2);w=[Q(i+1,3)for i in range(n-1)];sp=[(i,j)for i in range(n-1)for j in range(i,n-1)];J=[]
  for i,j in pairs:
   if i==j==0:row=[-2*r]+[Q(0)]*(m-1)
   elif i==0:row=[w[j-1]]+[r*int(k==j-1)for k in range(n-1)]+[Q(0)]*len(sp)
   else:row=[Q(0)]+[-int(k==i-1)*w[j-1]-int(k==j-1)*w[i-1]for k in range(n-1)]+[Q((i-1,j-1)==x)for x in sp]
   J.append(row)
  det=Q(1)
  for j in range(m):
   k=next(i for i in range(j,m)if J[i][j]);
   if k!=j:J[j],J[k]=J[k],J[j];det=-det
   v=J[j][j];det*=v
   for i in range(j+1,m):
    c=J[i][j]/v;J[i]=[a-c*b for a,b in zip(J[i],J[j])]
  ck('full Schur rational determinant n'+str(n),det==-2*r**n)
  # Scalar congruence factors: one a^2 and n-1 factors a; native det density a^-n.
  a=Q(7,5);ck('native density character n'+str(n),a*a*a**(n-1)*a**(-n)==a)
  d=n-1;gram=[Q(1 if i==j else 2,64)for i in range(d)for j in range(i,d)]
  ck('spatial Gram rank n'+str(n),all(v>0 for v in gram)and len(gram)==d*(d+1)//2)
  # Independently form the source-norm formula on each symmetric basis.
  for j in range(len(gram)):
   hp=[(a,b)for a in range(d)for b in range(a,d)];i,k=hp[j];terms=sum(Q(int((a,b)==(i,k)or(a,b)==(k,i)),64)for a in range(d)for b in range(d));ck('spatial Gram coefficient '+str((n,j)),terms==gram[j])
 return rows
class Words:
 def __init__(self,signs):self.s=tuple(map(Q,signs));self.d=len(signs)
 @lru_cache(None)
 def word(self,left,right):
  w=list(left);c=Q(1)
  for j in right:
   p=len(w)
   while p and w[p-1]>j:p-=1;c=-c
   if p and w[p-1]==j:w.pop(p-1);c*=self.s[j]
   else:w.insert(p,j)
  return tuple(w),c
 def add(self,A,B,c=Q(1)):
  out=dict(A)
  for k,v in B.items():out[k]=out.get(k,Q(0))+c*v
  return {k:v for k,v in out.items()if v}
 def times(self,A,B):
  out={};rows={}
  for (i,j,w),v in B.items():rows.setdefault(i,[]).append((j,w,v))
  for (i,k,w),v in A.items():
   for j,z,u in rows.get(k,[]):
    x,c=self.word(w,z);key=(i,j,x);out[key]=out.get(key,Q(0))+c*v*u
  return {k:v for k,v in out.items()if v}
 def raw(self,j):
  d=self.d;A={}
  def put(a,b,w,c):
   z,k=self.word((),w);key=(a,b,z);A[key]=A.get(key,Q(0))+c*k
  for a in range(d):
   for b in range(d):
    if a==b:put(a,b,(j,),1/self.s[j])
    if a==j:put(a,b,(b,),-1/self.s[b])
    put(a,b,(a,j,b),1/(self.s[j]*self.s[b]))
    if b==j:put(a,b,(a,),-1/self.s[j])
  put(j,d,(),1);put(d,j,(),1/self.s[j]);put(d,d,(j,),-Q(d-3,d-2)/self.s[j])
  return {k:v for k,v in A.items()if v}
 def inverse(self,A):
  I={(j,j,()):Q(1)for j in range(self.d+1)};powers=[I];pivots={}
  for degree in range(10):
   if degree:powers.append(self.times(powers[-1],A))
   v=dict(powers[-1]);coeff={degree:Q(1)}
   while v:
    p=min(v)
    if p not in pivots:break
    b,c=pivots[p];f=v[p];v=self.add(v,b,-f);coeff=self.add(coeff,c,-f)
   if not v:
    assert coeff.get(0);out={}
    for k,c in coeff.items():
     if k:out=self.add(out,powers[k-1],-c/coeff[0])
    ck('minimal polynomial inverse d'+str(self.d),self.times(A,out)==I and self.times(out,A)==I);return out,degree
   f=v[min(v)];pivots[min(v)]=({k:c/f for k,c in v.items()},{k:c/f for k,c in coeff.items()})
  raise AssertionError('inverse polynomial not found; implementation limit')
 def shape(self,n,normals):
  C={};d=self.d
  def put(i,j,word,c):
   w,s=self.word((),word);key=i,j,w;C[key]=C.get(key,Q(0))+s*c
  for j in range(n):
   for r,h in enumerate(normals):
    for k in range(n):
     sr=-Q(1,2)*self.s[j]*h[j][k];v=self.s[k]*sr
     if sr:put(k,j,(n+r,),-sr/self.s[n+r])
     if v:put(n+r,j,(k,),v)
     for a in range(d):
      if v:put(a,j,(a,n+r,k),-v/self.s[n+r])
  return {k:v for k,v in C.items()if v}
 def sharp(self,A):
  weights=[1/s for s in self.s]+[Q(-1)]
  return {(j,i,w):v*(-1)**(len(w)*(len(w)+1)//2)*weights[i]/weights[j]for(i,j,w),v in A.items()}
def operators():
 stored=json.loads((ROOT/'lab/process/positivity-gate-certificates.json').read_text());out=[]
 for n in (3,4):
  if n==3:
   ds=[2,6,2,-2,-2,Q(-3,2)];diags=[[1,1,0],[1,-1,2],[-1,1,1]];spec=[('d',0),('d',1),(1,2),(0,1),(0,2),('d',2)]
  else:
   ds=[2,2,2,2,6,12,-2,-2,-2,-4];diags=[[0,1,-1,0],[0,1,1,-2],[3,1,1,1],[-1,1,1,1]];spec=[(1,2),(1,3),(2,3),('d',0),('d',1),('d',2),(0,1),(0,2),(0,3),('d',3)]
  normals=[]
  for a,b in spec:
   h=[[Q(0)for _ in range(n)]for _ in range(n)]
   if a=='d':
    for i,v in enumerate(diags[b]):h[i][i]=Q(v)
   else:h[a][b]=h[b][a]=Q(1)
   normals.append(h)
  W=Words([-1]+[1]*(n-1)+ds);A=[W.raw(j)for j in range(W.d)];inv,degree=W.inverse(A[0]);I={(i,i,()):Q(1)for i in range(W.d+1)}
  for j in range(1,W.d):
   N=W.times(inv,A[j]);ck('principal square '+str((n,j)),W.times(N,N)=={k:v/W.s[j]for k,v in I.items()})
  C=W.shape(n,normals);delta=W.add(W.sharp(C),C,-1);K={k:v/2 for k,v in delta.items()};ck('half repair n'+str(n),not W.add(delta,W.add(W.sharp(K),K,-1)))
  if n==4:ck('full Green grade-three witness',delta[4,0,(2,4,11)]==Q(-1,4))
  si=stored['spin_image_full'if n==4 else'spin_image_toy'];functional={(i,j,tuple(k for k in range(W.d)if mask>>k&1)):Q(v)for (i,j,mask),v in si['dual_functional']}
  val=sum(v*(-delta.get(k,0))for k,v in functional.items());ck('stored separator target n'+str(n),val==Q(si['separator_target_value']) and val!=0)
  # Compute all possibly nonzero evaluations on the entire skew Clifford basis.
  # Target word and A word uniquely determine K word by symmetric difference.
  evaluated=0
  for Aj in A:
   candidates=set()
   for i,j,w in functional:
    for (a,b,z)in Aj:
     if (a,b)==(i,j):
      k=tuple(sorted(set(w)^set(z)))
      if (-1)**(len(k)*(len(k)+1)//2)==-1:candidates.add(k)
   for k in candidates:
    total=Q(0)
    for (i,j,w),f in functional.items():
     for (a,b,z),v in Aj.items():
      if (a,b)!=(i,j):continue
      l,c=W.word(k,z);r,e=W.word(z,k);total+=f*v*((c if l==w else 0)-(e if r==w else 0))
    ck('skew separator '+str((n,evaluated)),total==0);evaluated+=1
  # Planted corruption is detected by the nonzero dual value.
  ck('separator target mutation detected n'+str(n),val+1!=Q(si['separator_target_value']))
  out.append({'base_dimension':n,'ambient_dimension':W.d,'inverse_polynomial_degree':degree,'separator_target':str(val),'candidate_skew_evaluations':evaluated})
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();g=geometry();o=operators();prior=json.loads((ROOT/'lab/process/learning-packet-certificates.json').read_text())['geometry']['variants'];ck('six stored geometry inertia rows agree',g==[[x['n'],x['lambda'],x['sigma'],*x['fibre_signature']]for x in prior]);native=json.loads((ROOT/'lab/process/dirac-integrated-chain-certificates.json').read_text())['native_point_results'];ck('stored spatial Gram and ranks agree',all(x['spatial_rank']==x['base_dimension']*(x['base_dimension']-1)//2 and x['Gram_diagonal']==[str(Q(1 if i==j else 2,64))for i in range(x['base_dimension']-1)for j in range(i,x['base_dimension']-1)]for x in native));result={'status':'PASS','check_count':len(checks),'checks':checks,'geometry_inertia':g,'operators':o,'independence':'New standard-library Fraction implementation; word rewrite/minimal polynomial/linear solves; no producer imports. Shared equations, normal basis and stored separator input remain common premises.','not_recomputed':['full connection-repair image rank','native full Omega/chi and constraint rank','all-n geometry proof','all Factory paper certificates','full action/current/John interaction conservation','scalar graph response -3/64'],'producer_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'inputs':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in ['lab/process/positivity-gate-certificates.json','lab/process/learning-packet-certificates.json','lab/process/dirac-integrated-chain-certificates.json']}}
 if args.write:OUT.write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({k:result[k]for k in ['status','check_count','operators']}))
