#!/usr/bin/env python3
"""Exact inherited native self-null seeds and principal-generated sources; no PDE claim."""
from pathlib import Path
import sys,json
sys.dont_write_bytecode=True
w=Path(__file__).resolve().parents[2];sys.path.insert(0,str(w/'tests/program-focus'))
from shiab_graded_derivation_probe import cmul,theta,prod,add,scale
eta=(-1,1,-1,1,1,1,-1,-1,-1,1,1,1,1,1);th=theta(14,eta);full=(1<<14)-1
old=json.loads((w/'lab/process/d2-clock-compatibility-certificates.json').read_text());cols=[{(a,M):v for a,M,v in old['native_columns'][i]}for i in old['independent_column_indices']]
def P(j,w):
 out={}
 for(b,M),v in w.items():
  if b==j:continue
  for a in range(14):
   if a in (b,j):continue
   c,g=cmul(1<<a,1<<j,eta);d,g=cmul(g,1<<b,eta);u,N=cmul(g,M,eta);uu,NN=cmul(M,g,eta)
   z=-eta[j]*eta[b]*c*d*(u+uu)*v
   if z:out[a,N]=out.get((a,N),0)+z
 return {k:v for k,v in out.items()if v}
def N3(w):
 W={(1<<a,M):v for(a,M),v in w.items()}
 raw=scale(add(prod(prod(th,W,eta),W,eta),prod(prod(W,W,eta),th,eta),scale(prod(prod(W,th,eta),W,eta),-1)),-2)
 return {( (full^f).bit_length()-1,M):v*eta[(full^f).bit_length()-1]*(-1)**((full^f).bit_length()-1)for(f,M),v in raw.items()}

import argparse,hashlib,itertools
checks=[]
def ck(name,value):
 assert bool(value),name
 checks.append(name)
tensor=json.loads((w/'lab/process/d2-quadratic-source-certificates.json').read_text())
pairs={(r['i'],r['j']):{(a,m):v for a,m,v in r['outputs']}for r in tensor['tensor']}
null=[]
for i,c in enumerate(cols):
 n=N3(c)
 ck('native diagonal tensor replay '+str(i),scale(n,2)==pairs.get((i,i),{}))
 if not n:null.append(i)
ck('complete coordinate null list',null==[3,4,5])
for i,j in itertools.combinations_with_replacement(null,2):
 b=add(N3(add(cols[i],cols[j])),scale(N3(cols[i]),-1),scale(N3(cols[j]),-1))
 ck('null subspace polarization '+str((i,j)),not b and not pairs.get((i,j),{}))
ck('three independent single-leg native seeds',cols[3]=={(2,3):2} and cols[4]=={(2,2):-2} and cols[5]=={(2,1):-2})
# Every ordered term contains the same exterior leg twice, independent of matrices.
ck('arbitrary single-leg sample self-null',not N3({(2,3):7,(2,2):-5,(2,1):11}))
transports=[]
for i in null:
 for j in (0,1):
  v=P(j,cols[i]);n=N3(v)
  ck('principal image primary-minus '+str((i,j)),bool(v) and all(m.bit_count()%4 in(1,2) for a,m in v))
  transports.append(dict(seed=i,principal=j,field=[[a,m,x]for(a,m),x in sorted(v.items())],three_N=[[a,m,x]for(a,m),x in sorted(n.items())]))
v=P(1,cols[4]);n=N3(v)
ck('principal-generated source exact witness',n[(0,1)]==3520 and n[(2,4)]==12672 and len(n)==14)
ck('linear-combination failure control',bool(N3(add(cols[4],v))))
ck('quadratic homogeneity',N3(scale(v,3))==scale(n,9))
ck('sign flip cannot erase quadratic source',N3(scale(v,-1))==n)
ck('distinct source convention retained',scale(n,2)!=n)
files=['lab/process/d2-clock-compatibility-certificates.json','lab/process/d2-quadratic-source-certificates.json','tests/program-focus/shiab_graded_derivation_probe.py','lab/process/d2-self-null-screen-preregistration-2026-12-21.json']
out=dict(id='d2-self-null-screen-2026-12-21',checks=checks,checks_passed=len(checks),coordinate_seed_count=len(cols),coordinate_null_indices=null,null_basis=[[[a,m,x]for(a,m),x in sorted(cols[i].items())]for i in null],principal_images=transports,search='33 coordinate candidates; no pair search or LP needed after exact witnesses',normalization='N3 is three times native N; inherited tensor is three times polarization B',scope='Initial-point real coefficient cone; principal images only, no actual lower-term-invariant or metric-preserving domain',owner_hashes={p:hashlib.sha256((w/p).read_bytes()).hexdigest()for p in files},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');a.add_argument('--verify',action='store_true');args=a.parse_args();assert args.write or args.verify
p=w/'lab/process/d2-self-null-screen-certificates.json'
if args.write:p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if args.verify:assert json.loads(p.read_text())==out
print(json.dumps({'checks_passed':len(checks),'coordinate_null_indices':null,'principal_source_component_3N':3520}))
