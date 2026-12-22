#!/usr/bin/env python3
"""Native real-seed covariant lower columns; not a closed descriptor matrix."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import argparse,json,hashlib
import sympy as s
import d2_temporal_response_probe as old
from d2_principal_order_probe import geometry,PAIRS,BASIS
prod,add,scale=old.prod,old.add,old.scale
ROOT=Path(__file__).resolve().parents[2]
FULL=(1<<14)-1
LABELS=[(0,4),(0,8),(0,9),(0,10),(1,8),(1,9),(1,10),(2,9),(2,10),(3,10),(0,0)]

def serial(a):return [[i,M,str(v)]for(i,M),v in sorted(a.items())if v]
def forms(a):return {(1<<i,M):v for(i,M),v in a.items()}
def unforms(a):
 assert all(f.bit_count()==1 for f,M in a)
 return {(f.bit_length()-1,M):v for(f,M),v in a.items()if v}

class NativePoint:
 def __init__(self):
  self.y=s.diag(-1,4,9,16);self.yi=self.y.inv();K,G=geometry(self.y)
  V=s.zeros(10)
  for j,vec in enumerate([(1,-1,0,0),(1,1,-2,0),(1,1,1,-3),(1,1,1,1)]):
   for i in range(4):V[PAIRS.index((i,i)),j]=self.y[i,i]*vec[i]
  for j,pair in enumerate([p for p in PAIRS if p[0]!=p[1]],4):V[PAIRS.index(pair),j]=1
  self.frame=s.diag(s.eye(4),V);self.gram=self.frame.T*G*self.frame
  assert self.gram.is_diagonal()
  self.metric=tuple(F(x)for x in self.gram.diagonal())
  self.U=[s.zeros(4)for _ in range(4)]+[sum((V[i,j]*BASIS[i]for i in range(10)),s.zeros(4))for j in range(10)]
  self.n=tuple(F(0)if a<4 else F((self.yi*self.U[a]*self.yi)[0,0])for a in range(14))
  self.th={}
  from itertools import combinations
  for inds in combinations(range(14),3):
   mask=sum(1<<i for i in inds);comp=FULL^mask;co=F(old.wedge(mask,comp)[0])
   for i in inds:co/=self.metric[i]
   self.th[comp,mask]=co
 @lru_cache(None)
 def dg(self,a,b,c):
  if a<4:return F(0)
  if b<4 and c<4:return F(self.U[a][b,c])
  if (b<4)!=(c<4):return F(0)
  z,A,B,C=self.yi,self.U[a],self.U[b],self.U[c]
  return F(-s.trace(z*A*z*B*z*C+z*B*z*A*z*C)+(s.trace(z*A*z*B)*s.trace(z*C)+s.trace(z*B)*s.trace(z*A*z*C))/2)
 @lru_cache(None)
 def gam(self,c,a,b):return (self.dg(a,b,c)+self.dg(b,a,c)-self.dg(c,a,b))/(2*self.metric[c])
 def hess(self,a,b):
  z=self.yi
  ordinary=-(z*self.U[a]*z*self.U[b]*z+z*self.U[b]*z*self.U[a]*z)[0,0]
  return F(ordinary)-sum(self.gam(c,a,b)*self.n[c]for c in range(14))
 @lru_cache(None)
 def cp(self,a,b):return old.cm(a,b,self.metric)
 def act(self,j,v):
  out={}
  for(b,M),x in v.items():
   if b==j:continue
   for a in range(14):
    if a in(b,j):continue
    co,g=self.cp(1<<a,1<<j);d,g=self.cp(g,1<<b);u,N=self.cp(g,M);uu,NN=self.cp(M,g);assert N==NN
    z=-co*d*(u+uu)*x/(self.metric[j]*self.metric[b])
    if z:out[a,N]=out.get((a,N),F(0))+z
  return {k:v for k,v in out.items()if v}
 def P(self,n,v):return add(*(scale(self.act(a,v),c)for a,c in enumerate(n)if c))
 def invstar(self,a):return {(FULL^f,c):v*self.metric[(FULL^f).bit_length()-1]*(-1)**((FULL^f).bit_length()-1)for(f,c),v in a.items()}
 def wedgeP(self,n,v):
  na=prod({(1<<a,0):x for a,x in enumerate(n)if x},forms(v),self.metric)
  return unforms(self.invstar(scale(add(prod(self.th,na,self.metric),prod(na,self.th,self.metric)),-1)))
 def label_derivative(self,a,i,j):
  return add({(b,1<<j):-self.gam(i,a,b)for b in range(14)if self.gam(i,a,b)}, {(i,1<<b):self.gam(b,a,j)for b in range(14)if self.gam(b,a,j)})
 def seed_column(self,i,j):
  v={(i,1<<j):F(1)};pv=self.P(self.n,v);r=self.P(self.n,pv)
  normal={};label={};derivatives=[]
  for a in range(14):
   hn=tuple(self.hess(a,b)for b in range(14))
   dn=add(self.P(hn,pv),self.P(self.n,self.P(hn,v)))
   dw=self.P(self.n,self.P(self.n,self.label_derivative(a,i,j)))
   derivatives.append(add(dn,dw));normal=add(normal,self.act(a,dn));label=add(label,self.act(a,dw))
  return r,add(normal,label),normal,label,derivatives
 def nonlin(self,t):
  t=forms(t);tt=prod(t,t,self.metric)
  raw=add(prod(self.th,tt,self.metric),prod(tt,self.th,self.metric),scale(prod(prod(t,self.th,self.metric),t,self.metric),-1))
  return unforms(self.invstar(scale(raw,-F(2,3))))
 def interaction(self,t,v):
  t,v=forms(t),forms(v);mix=add(prod(t,v,self.metric),prod(v,t,self.metric))
  raw=add(prod(self.th,mix,self.metric),prod(mix,self.th,self.metric),scale(prod(prod(t,self.th,self.metric),v,self.metric),-1),scale(prod(prod(v,self.th,self.metric),t,self.metric),-1))
  return unforms(self.invstar(scale(raw,-F(2,3))))

def run():
 p=NativePoint();checks=[]
 def ck(name,v):assert bool(v),name;checks.append(name)
 ck('native normal matches inherited point',list(p.n)==[0]*4+[-1]*4+[0]*6)
 ck('native normal squared norm',sum(p.n[i]**2/p.metric[i]for i in range(14))==F(1,2))
 ck('full Koszul metric compatibility',all(p.dg(a,b,c)==p.metric[c]*p.gam(c,a,b)+p.metric[b]*p.gam(b,a,c)for a in range(14)for b in range(14)for c in range(14)))
 ck('torsion free in constant coordinate frame',all(p.gam(c,a,b)==p.gam(c,b,a)for a in range(14)for b in range(14)for c in range(14)))
 ck('rho Hessian symmetric',all(p.hess(a,b)==p.hess(b,a)for a in range(14)for b in range(14)))
 ck('derivative of normal norm retained',all(2*sum(p.n[b]*p.hess(a,b)/p.metric[b]for b in range(14))==p.n[a]for a in range(14)))
 cols=[]
 for i,j in LABELS:
  r,g,gn,gl,ds=p.seed_column(i,j)
  ck('normal symbol full exterior replay '+str((i,j)),p.wedgeP(p.n,{(i,1<<j):F(1)})==p.P(p.n,{(i,1<<j):F(1)}))
  ck('lower column full exterior replay '+str((i,j)),add(*(p.wedgeP(tuple(F(k==a)for k in range(14)),ds[a])for a in range(14)))==g)
  radial=add(*(scale(ds[a],2*p.n[a]/p.metric[a])for a in range(14)if p.n[a]))
  tangent=add(g,scale(p.P(p.n,radial),-1))
  cols.append(dict(label=[i,j],image=serial(r),geometric=serial(g),normal_derivative=serial(gn),label_derivative=serial(gl),radial_derivative=serial(radial),tangential_lower=serial(tangent)))
  print('assembled native label',i,j,'image',len(r),'lower',len(g),flush=True)
 ck('radial vector differentiates rho to one',sum(2*p.n[a]**2/p.metric[a]for a in range(14))==1)
 ck('tangential symbol annihilates normal',all(p.n[b]-sum(p.n[a]*2*p.n[a]/p.metric[a]for a in range(14))*p.n[b]==0 for b in range(14)))
 ck('normal derivative omission detected',any(c['normal_derivative']for c in cols))
 ck('label derivative omission detected',any(c['label_derivative']for c in cols))
 ck('real primary minus grades preserved',all(M.bit_count()%4 in(1,2)for c in cols for a,M,v in c['geometric']))
 # Exact quadratic identity: no perturbative background approximation occurs here.
 backgrounds=[{(0,1):F(2),(4,1<<4):F(3)},{(1,3):F(5),(7,31):F(2)}]
 for k,T in enumerate(backgrounds):
  v={(0,1):F(3),(2,1<<4):F(2)}
  plus=p.nonlin(add(T,v));minus=p.nonlin(add(T,scale(v,-1)))
  ck('untruncated exact interaction polarization '+str(k),scale(add(plus,scale(minus,-1)),F(1,2))==p.interaction(T,v))
 ck('full interaction background linearity',p.interaction(add(*backgrounds),v)==add(*(p.interaction(T,v)for T in backgrounds)))
 ck('background term omission detected',bool(p.interaction(add(*backgrounds),v)))
 # Tensor identity: parallel identity endomorphism, unlike constant individual labels.
 ck('identity label covariant derivative zero',all(not add(*(p.label_derivative(a,i,i)for i in range(14)))for a in range(14)))
 deps=['lab/process/d2-native-lower-preregistration-2026-12-21.json','tests/program-focus/d2_temporal_response_probe.py','tests/program-focus/d2_principal_order_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-tensor-response-2026-12-21.md']
 return dict(id='d2-native-lower-2026-12-21',outcome='ESTABLISHED',checks=checks,check_count=len(checks),point=[-1,4,9,16],metric=list(map(str,p.metric)),columns=cols,scope='Exact geometric actions on natural P(d rho)^2 I_y seed fields. Interaction evaluator accepts a full supplied background; no finite-h background solved, invariant closure, full response or nonlinear estimate claimed.',dependencies={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in deps})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');a=ap.parse_args();d=run();path=ROOT/'lab/process/d2-native-lower-certificates.json'
 if a.write:path.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(path.read_text())==d
 print(json.dumps({k:d[k]for k in ['outcome','check_count']}))
