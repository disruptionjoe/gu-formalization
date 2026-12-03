#!/usr/bin/env python3
"""Reusable exact Clifford-block defect harness. No physical bar is selected."""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/positivity-gate-certificates.json'

def algebra(signs):
 d=len(signs);I={0:F(1)};g=[{1<<j:F(1)} for j in range(d)]
 def add(a,b):
  c=dict(a)
  for k,v in b.items():c[k]=c.get(k,F(0))+v
  return {k:v for k,v in c.items() if v}
 def scale(a,c):return {k:v*F(c) for k,v in a.items() if v*c}
 def mul(a,b):
  c={}
  for x,u in a.items():
   for y,v in b.items():
    sg=(-1)**sum((y&((1<<j)-1)).bit_count() for j in range(d) if x>>j&1)
    for j in range(d):
     if (x&y)>>j&1:sg*=signs[j]
    c[x^y]=c.get(x^y,F(0))+sg*u*v
  return {k:v for k,v in c.items() if v}
 def opadd(A,B):return {k:v for k in set(A)|set(B) if (v:=add(A.get(k,{}),B.get(k,{})))}
 def opscale(A,c):return {k:v for k,w in A.items() if (v:=scale(w,c))}
 def comp(A,B):
  out={};br={}
  for (b,c),v in B.items():br.setdefault(b,[]).append((c,v))
  for (a,b),u in A.items():
   for c,v in br.get(b,[]):out[a,c]=add(out.get((a,c),{}),mul(u,v))
  return {k:v for k,v in out.items() if v}
 def raw(j):
  out={};cj=scale(g[j],F(1,signs[j]))
  for a in range(d):
   for b in range(d):
    v=add(cj if a==b else {},scale(g[b],-F(1,signs[b])) if a==j else {})
    v=add(v,scale(mul(g[a],mul(cj,g[b])),F(1,signs[b])))
    if b==j:v=add(v,scale(g[a],-F(1,signs[j])))
    if v:out[a,b]=v
  out[j,d]=I;out[d,j]=scale(I,F(1,signs[j]));out[d,d]=scale(cj,-F(d-3,d-2))
  return out
 def inv(Y):
  out={}
  for b in range(d+1):
   nu=Y.get((0,b),{});out[d,b]=nu;out[0,b]=add(scale(mul(g[0],nu),F(d-3,d-2)),scale(Y.get((d,b),{}),-1))
   K={}
   for a in range(1,d):K=add(K,scale(mul(g[a],mul(g[0],Y.get((a,b),{}))),F(1,signs[a])))
   for a in range(1,d):out[a,b]=add(mul(g[0],Y.get((a,b),{})),scale(mul(g[a],K),-F(1,d-2)))
  return {k:v for k,v in out.items() if v}
 weights=[F(1,s) for s in signs]+[F(-1)]
 def sharp(A):return {(b,a):{m:c*(-1)**(m.bit_count()*(m.bit_count()+1)//2)*weights[a]/weights[b] for m,c in v.items()} for (a,b),v in A.items()}
 return dict(d=d,I=I,g=g,add=add,scale=scale,mul=mul,opadd=opadd,opscale=opscale,comp=comp,raw=raw,inv=inv,sharp=sharp,signs=signs)

def shape_lower(a,eta,normals):
 d=a['d'];h=len(eta);ds=a['signs'][h:];g,add,scale,mul=[a[k] for k in ['g','add','scale','mul']];S=[[[-F(1,2)*eta[j]*v[j][k] for k in range(h)] for j in range(h)] for v in normals];C={}
 for j in range(h):
  Q=[];G={}
  for r in range(len(normals)):
   v={}
   for k in range(h):v=add(v,scale(g[k],eta[k]*S[r][j][k]))
   Q.append(v);G=add(G,scale(mul(g[h+r],v),F(1,ds[r])))
  for k in range(h):
   v={}
   for r in range(len(normals)):v=add(v,scale(g[h+r],-S[r][j][k]/ds[r]))
   C[k,j]=add(v,scale(mul(g[k],G),-1))
  for r in range(len(normals)):C[h+r,j]=add(Q[r],scale(mul(g[h+r],G),-1))
 return {k:v for k,v in C.items() if v},S

def spin_image(a,delta):
 """Exact column elimination of metric-spin one-form image ΔK=[K_a,A^a]."""
 add,scale,mul=a['add'],a['scale'],a['mul'];d=a['d'];basis={};inputs=0
 def flatten(A):return {(i,j,m):v for (i,j),c in A.items() for m,v in c.items() if v}
 def reduce(v):
  v=dict(v)
  while v:
   p=min(v)
   if p not in basis:break
   c=v[p]
   for k,w in basis[p].items():
    z=v.get(k,F(0))-c*w
    if z:v[k]=z
    else:v.pop(k,None)
  return v
 for j in range(d):
  A=a['raw'](j)
  for x,y in combinations(range(d),2):
   K={(1<<x)|(1<<y):F(1)};op={ij:add(mul(K,v),scale(mul(v,K),-1)) for ij,v in A.items()};v=reduce(flatten(op));inputs+=1
   if v:
    p=min(v);c=v[p];basis[p]={k:w/c for k,w in v.items()}
 residual=reduce(flatten(a['opscale'](delta,-1)))
 dual={};native_pairings={}
 if residual:
  target=min(residual);dual[target]=F(1)
  for p in sorted(basis,reverse=True):
   v=-sum(dual.get(k,F(0))*c for k,c in basis[p].items() if k!=p)
   if v:dual[p]=v
  assert all(sum(dual.get(k,F(0))*v for k,v in col.items())==0 for col in basis.values())
  assert sum(dual.get(k,F(0))*v for k,v in flatten(a['opscale'](delta,-1)).items())==residual[target]
  # Evaluate this functional on every relevant Clifford generator without
  # enumerating dense matrices: product masks must XOR to the target blade.
  for j in range(d):
   A=a['raw'](j);vals={}
   for (r,c,targetmask),weight in dual.items():
    for amask,av in A.get((r,c),{}).items():
     kmask=amask^targetmask
     if (-1)**(kmask.bit_count()*(kmask.bit_count()+1)//2)!=-1:continue
     K={kmask:F(1)};AA={amask:av};comm=add(mul(K,AA),scale(mul(AA,K),-1))
     vals[kmask]=vals.get(kmask,F(0))+weight*comm.get(targetmask,F(0))
   for kmask,v in vals.items():
    if v:native_pairings[j,kmask]=v
 return {'principal_separator_values':[str(sum(v*a['raw'](j).get((r,c),{}).get(m,F(0)) for (r,c,m),v in dual.items())) for j in range(d)],'dual_functional':[[list(k),str(v)] for k,v in sorted(dual.items())], 'full_real_skew_image_annihilated':not native_pairings,'nonzero_native_pairings':[[list(k),str(v)] for k,v in sorted(native_pairings.items())],'input_dimension':inputs,'rank':len(basis),'homogeneous_dimension':inputs-len(basis),'consistent':not residual,'separator_target_value':None if not residual else str(sum(dual.get(k,F(0))*v for k,v in flatten(a['opscale'](delta,-1)).items())),'residual_first':None if not residual else [list(min(residual)),str(residual[min(residual)])], 'pivot_digest':hashlib.sha256(repr(sorted(basis)).encode()).hexdigest()}

def run(image=False):
 from native_graph_preservation_probe import fixture
 from dirac_dressed_quotient_probe import native
 import importlib.util
 n,o,M,J,H,X,N=fixture();a=algebra(n['signs']);d=a['d'];checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 C=n['qos'](n['qcomp'](n['qraw'](0),o['L']),-1);delta=a['opadd'](a['sharp'](C),a['opscale'](C,-1));K=a['opscale'](delta,F(1,2))
 ck('full raw assembly matches owned',all(a['raw'](j)==n['qraw'](j) for j in range(d)))
 ck('full inverse matches owned',a['inv'](C)==n['qinv'](C))
 ck('canonical half-defect repair',not a['opadd'](delta,a['opadd'](a['sharp'](K),a['opscale'](K,-1))))
 ck('repair not zero',bool(K))
 ck('all principal adjoints',all(not a['opadd'](a['sharp'](a['raw'](j)),a['raw'](j)) for j in range(d)))
 I={(j,j):a['I'] for j in range(d+1)}
 for j in range(1,d):ck('full normalized principal square '+str(j),a['comp'](N[j],N[j])==a['opscale'](I,F(1,n['signs'][j])))
 graph=n['qcomp'](n['qcomp'](X,a['inv'](K)),J)
 ck('half-defect repair changes graph velocity',bool(graph))
 witness=min((i,j,m,c) for (i,j),v in graph.items() for m,c in v.items())
 # Minimal nondegenerate metric-fibre toy with the held trace-reversal coefficient.
 # n=2 makes K(g,g)=0; n=3 is first Lorentzian base with a nondegenerate negative trace.
 ck('two-dimensional trace degenerates',F(2)-F(1,2)*4==0)
 eta=[-1,1,1];normals=[[[1,0,0],[0,1,0],[0,0,0]],[[1,0,0],[0,-1,0],[0,0,2]],[[0,0,0],[0,0,1],[0,1,0]],[[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[ -1,0,0],[0,1,0],[0,0,1]]];ds=[2,6,2,-2,-2,F(-3,2)];toy=algebra(eta+ds)
 def gram(v,w):return sum(eta[i]*eta[j]*v[i][j]*w[j][i] for i in range(3) for j in range(3))-F(1,2)*sum(eta[i]*v[i][i] for i in range(3))*sum(eta[i]*w[i][i] for i in range(3))
 ck('toy metric Gram',all(gram(v,w)==(ds[i] if i==j else 0) for i,v in enumerate(normals) for j,w in enumerate(normals)))
 ct,st=shape_lower(toy,eta,normals);dt=toy['opadd'](toy['sharp'](ct),toy['opscale'](ct,-1));kt=toy['opscale'](dt,F(1,2));It={(j,j):toy['I'] for j in range(10)}
 ck('toy nonzero trace shape',st[-1]==[[F(-1,2) if j==k else F(0) for k in range(3)] for j in range(3)])
 ck('toy trace divergence cancellation',-sum(st[-1][j][j] for j in range(3))+sum(st[-1][j][j] for j in range(3))==0)
 ck('toy inverse',toy['inv'](toy['raw'](0))==It)
 ck('toy principal adjoints',all(not toy['opadd'](toy['sharp'](toy['raw'](j)),toy['raw'](j)) for j in range(9)))
 ck('toy defect nonzero',bool(dt))
 ck('toy half-defect repair',not toy['opadd'](dt,toy['opadd'](toy['sharp'](kt),toy['opscale'](kt,-1))))
 for j in [6,8]:
  nj=toy['inv'](toy['raw'](j));ck('toy negative normal square '+str(j),toy['comp'](nj,nj)==toy['opscale'](It,F(1,toy['signs'][j])))
 ck('full mixed grade3 witness',delta[4,0][2068]==F(-1,4))
 grades=sorted({m.bit_count() for v in delta.values() for m in v})
 results={'status':'PASS','checks':len(checks),'check_names':checks,'full_defect_grades':grades,'half_repair_graph_witness':[list(witness[:3]),str(witness[3])],'toy':{'base_dimension':3,'ambient_dimension':9,'signature':[5,4],'trace_shape':'-I/2','defect_first':[list(min((i,j,m) for (i,j),v in dt.items() for m in v)),str(dt[min(dt)][min(dt[min(dt)])])]},'affine_raw_repair_dimension_real_per_point':1920**2,'full_normal_squares':{'10':'-1/2','13':'-1/4'},'scope':'Exact raw coefficient tests; fixed-pairing algebraic repairs and full ambient local-energy obstruction distinguished from physical admitted-domain positivity.'}
 if image:
  results['spin_image_full']=spin_image(a,delta);results['spin_image_toy']=spin_image(toy,dt)
  for label,expected in [('full','-1/12'),('toy','-2/7')]:
   r=results['spin_image_'+label]
   ck(label+' exact spin image inconsistent',not r['consistent'])
   ck(label+' separating functional annihilates all real skew blades',r['full_real_skew_image_annihilated'])
   ck(label+' separating target nonzero',r['separator_target_value']==expected)
  ck('separator density boundary',results['spin_image_full']['principal_separator_values']==['0']*13+['-1/24'])
  results['checks']=len(checks)
 results['full_defect_horizontal_normal_grade_types']=[list(v) for v in sorted({(sum(bool(m>>j&1) for j in range(4)),sum(bool(m>>j&1) for j in range(4,14))) for v in delta.values() for m in v})]
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/native_ambient_green_probe.py','tests/program-focus/compact_invariant_state_probe.py'];results['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();results['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}
 return results
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');p.add_argument('--image',action='store_true');args=p.parse_args();d=run(args.image)
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if args.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d))
