#!/usr/bin/env python3
"""Full W196 map action, with fixed labels and dilation-frame transport."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import argparse,hashlib,json
import sympy as s
from d2_native_lower_probe import NativePoint,PAIRS,BASIS,LABELS,add,scale,serial
ROOT=Path(__file__).resolve().parents[2]
ALL=[(i,j) for i in range(14) for j in range(14)]

def clean(d):return {k:v for k,v in d.items() if v}
def sparse(M):return tuple((i,j,F(M[i,j])) for i in range(14) for j in range(14) if M[i,j])
def mserial(m):return [[i,j,serial(v)] for (i,j),v in sorted(m.items()) if v]

class Transport:
 def __init__(self):
  self.p=p=NativePoint();self.fi=p.frame.inv();self.ks=[];self.bs=[];self.lifts=[]
  for a in range(14):
   A=s.zeros(4)
   if a>=4:
    U=p.U[a];A[0,0]=-U[0,0]/(2*p.y[0,0])
    for i in range(1,4):
     A[i,0]=-U[i,0]/p.y[i,i]
     for j in range(1,4):A[i,j]=-U[i,j]/(2*p.y[i,i])
   K=self.ambient(A);Gamma=s.Matrix(14,14,lambda c,b:p.gam(c,a,b))
   self.lifts.append(A);self.ks.append(K);self.bs.append(Gamma+K)
  self.isotropy=[]
  for i,j in [(1,2),(1,3),(2,3)]:
   A=s.zeros(4);A[i,j]=1/p.y[i,i];A[j,i]=-1/p.y[j,j]
   self.isotropy.append(self.ambient(A))
 def ambient(self,A):
  V=s.zeros(10)
  for j,U in enumerate(BASIS):
   T=-A.T*U-U*A
   for i,(a,b) in enumerate(PAIRS):V[i,j]=T[a,b]
  return self.fi*s.diag(A,V)*self.p.frame
 @staticmethod
 @lru_cache(None)
 def blade(B,M):
  out={};inds=[j for j in range(14) if M>>j&1]
  for pos,j in enumerate(inds):
   rest=M^(1<<j)
   for b,k,c in B:
    if k!=j or rest>>b&1:continue
    sign=(-1)**(pos+(rest&((1<<b)-1)).bit_count());N=rest|(1<<b)
    out[N]=out.get(N,F(0))+sign*c
  return tuple(clean(out).items())
 def output(self,B,v):
  B=sparse(B) if isinstance(B,s.MatrixBase) else B;out={}
  for (i,M),x in v.items():
   for a,b,c in B:
    if a==i:out[b,M]=out.get((b,M),F(0))-c*x
   for N,c in self.blade(B,M):out[i,N]=out.get((i,N),F(0))+c*x
  return clean(out)
 def derivative(self,m,B,K,omit_labels=False):
  B=sparse(B);K=sparse(K);out={}
  for i,j in ALL:
   parts=[self.output(B,m.get((i,j),{}))]
   if not omit_labels:
    parts += [scale(m.get((i,b),{}),-c) for b,k,c in K if k==j]
    parts += [scale(m.get((b,j),{}),c) for a,b,c in K if a==i]
   v=add(*parts)
   if v:out[i,j]=v
  return out
 def lower(self,m,omit_labels=False):
  out={}
  for a in range(14):
   dm=self.derivative(m,self.bs[a],self.ks[a],omit_labels)
   for ij,v in dm.items():out[ij]=add(out.get(ij,{}),self.p.act(a,v))
  return clean(out)
 def symbol(self,m,n):return clean({ij:self.p.P(n,v) for ij,v in m.items()})
 def invariant(self,m):return all(not self.derivative(m,K,K) for K in self.isotropy)

def run():
 tr=Transport();p=tr.p;checks=[]
 def ck(name,v):assert bool(v),name;checks.append(name)
 ck('all affine lifts reproduce native vertical directions',all(-A.T*p.y-p.y*A==p.U[a] for a,A in enumerate(tr.lifts)))
 ck('clock ray retained and dilation coefficient correct',all(all(A[0,j]==0 for j in range(1,4)) and 2*A[0,0]==p.n[a] for a,A in enumerate(tr.lifts)))
 ck('full adapted-frame lift metric identity',all(s.Matrix(14,14,lambda b,c:p.dg(a,b,c))+K.T*p.gram+p.gram*K==s.zeros(14) for a,K in enumerate(tr.ks)))
 ck('combined connection and orbit action is skew',all(B.T*p.gram+p.gram*B==s.zeros(14) for B in tr.bs))
 ck('isotropy generators skew',all(K.T*p.gram+p.gram*K==s.zeros(14) for K in tr.isotropy))
 ck('isotropy fixes normal',all(K.T*s.Matrix(p.n)==s.zeros(14,1) for K in tr.isotropy))
 ck('normal derivative includes dilation weight',all(p.hess(a,b)==p.n[a]*p.n[b]-sum(tr.bs[a][c,b]*p.n[c] for c in range(14)) for a in range(14) for b in range(14)))
 ident={(i,j):{(i,1<<j):F(1)} for i,j in ALL}
 ck('natural inclusion intertwines isotropy',tr.invariant(ident))
 # Canonical identification: label(i,j) is matrix E_ji.
 ck('fixed-label inclusion derivative matches all Koszul columns',all(tr.derivative(ident,tr.bs[a],tr.ks[a])==clean({(i,j):p.label_derivative(a,i,j) for i,j in ALL}) for a in range(14)))
 r=tr.symbol(tr.symbol(ident,p.n),p.n)
 ck('full W196 seed intertwines isotropy',tr.invariant(r))
 lower=tr.lower(r);print('full lower assembled',sum(map(len,lower.values())),flush=True)
 ck('full lower map remains equivariant',tr.invariant(lower))
 ck('full lower preserves real grades',all(M.bit_count()%4 in(1,2) for v in lower.values() for i,M in v))
 old=json.loads((ROOT/'lab/process/d2-native-lower-certificates.json').read_text())
 columns=[]
 for c in old['columns']:
  ij=tuple(c['label']);im={(a,M):F(v) for a,M,v in c['image']};g={(a,M):F(v) for a,M,v in c['geometric']}
  expected=add(g,scale(p.P(p.n,im),-2))
  ck('B496 full geometric replay with dilation weight '+str(ij),lower.get(ij,{})==expected)
  columns.append(dict(label=list(ij),lower=serial(lower.get(ij,{}))))
 ck('omitted right-label derivative detected',tr.lower(r,True)!=lower)
 ck('omitted dilation correction detected',any(lower.get(tuple(c['label']),{})!={(a,M):F(v) for a,M,v in c['geometric']} for c in old['columns']))
 # Operator formulas have no seed-span projection: apply again to its complete output.
 lower2=tr.lower(lower);print('second full lower assembled',sum(map(len,lower2.values())),flush=True)
 ck('second application remains equivariant',tr.invariant(lower2))
 ck('second application remains real',all(M.bit_count()%4 in(1,2) for v in lower2.values() for i,M in v))
 ck('operator linearity on two complete maps',tr.lower({ij:add(r.get(ij,{}),lower.get(ij,{})) for ij in ALL})=={ij:add(lower.get(ij,{}),lower2.get(ij,{})) for ij in ALL if add(lower.get(ij,{}),lower2.get(ij,{}))})
 # An isotropy change of lift cannot change derivatives on either full map.
 ck('all isotropy lift ambiguities cancel on two full maps',all(not tr.derivative(m,K,K) for K in tr.isotropy for m in (r,lower)))
 transposed={(j,i):v for (i,j),v in r.items()}
 ck('transposed label convention detected',not tr.invariant(transposed))
 ck('non-equivariant label control rejected',not tr.invariant({(0,4):r[0,4]}))
 deps=['lab/process/d2-label-transport-preregistration-2026-12-21.json','tests/program-focus/d2_native_lower_probe.py','lab/process/d2-native-lower-certificates.json','explorations/conditional-build/d2-frequency-connection-2026-12-21.md']
 return dict(id='d2-label-transport-2026-12-21',outcome='ESTABLISHED',checks=checks,check_count=len(checks),columns=columns,full_maps={'seed_support':sum(map(len,r.values())),'lower_support':sum(map(len,lower.values())),'second_lower_support':sum(map(len,lower2.values())),'seed':mserial(r),'lower':mserial(lower),'second_lower_digest':hashlib.sha256(json.dumps(mserial(lower2)).encode()).hexdigest()},lifts=[[[str(x) for x in row] for row in A.tolist()] for A in tr.lifts],scope='Full-domain formula with equivariant closure proved in owner note; exact complete-map controls and inherited seed-column regression. No complete descriptor inversion or nonlinear estimate.',dependencies={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in deps})

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();d=run();path=ROOT/'lab/process/d2-label-transport-certificates.json'
 if args.write:path.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(path.read_text())==d
 print(json.dumps({k:d[k] for k in ['outcome','check_count']}))
