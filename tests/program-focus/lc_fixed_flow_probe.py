"""Exact symbolic Clifford observability of the unchanged fixed six-spinor flow."""
from pathlib import Path
from fractions import Fraction as F
import argparse,ast,json,hashlib
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT}
 tree=ast.parse(src.read_text());exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);old=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text())
 ck('owned dependency hashes',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in old['sha256'].items()))
 def unpack(A):return {(i,j):{m:s.Rational(c)for m,c in v}for i,j,v in A}
 N,C,Z=[unpack(old[k])for k in ['natural_N','natural_C','natural_readout']]
 # Extend the owned rational Clifford law to C(lambda), retaining all 14 signs.
 def clean(a):return {k:v for k,v0 in a.items()if (v:=s.cancel(v0))!=0}
 def add(a,b):return clean({k:a.get(k,0)+b.get(k,0)for k in set(a)|set(b)})
 def sc(a,c):return clean({k:v*c for k,v in a.items()})
 def mul(a,b):
  o={}
  for x,u in a.items():
   for y,v in b.items():
    sign=(-1)**sum((y&((1<<j)-1)).bit_count()for j in range(14)if x>>j&1)
    for j in range(14):
     if (x&y)>>j&1:sign*=n['signs'][j]
    o[x^y]=o.get(x^y,0)+u*v*sign
  return clean(o)
 def plus(A,B):return {k:v for k in set(A)|set(B)if(v:=add(A.get(k,{}),B.get(k,{})))}
 def scale(A,c):return {k:v for k,a in A.items()if(v:=sc(a,c))}
 def comp(A,B):
  o={}
  for(i,j),a in A.items():
   for(k,h),b in B.items():
    if j==k:o[i,h]=add(o.get((i,h),{}),mul(a,b))
  return {k:v for k,v in o.items()if v}
 def sub(A,val):return {k:v for k,a in A.items()if(v:=clean({m:c.subs(l,val)for m,c in a.items()}))}
 def pack(A):return [[i,j,[[m,str(c)]for m,c in sorted(v.items())]]for(i,j),v in sorted(A.items())]
 I={0:s.Integer(1)};Id={(i,i):I for i in range(6)};row=lambda j:{(0,j):I}
 O={(i,i):I for i in range(3)};l=s.symbols('lambda',real=True);L=plus(scale(N,-s.I),scale(C,-l))
 ck('native N intertwiner',comp(N,Z)==n['qcomp'](Z,n['qinv'](n['qraw'](6))))
 ck('native C intertwiner',comp(C,Z)==n['qcomp'](Z,n['C45']))
 masks={m for A in [N,C]for v in A.values()for m in v}
 ck('symbolic Clifford law equals owned rational law',all(mul({a:s.Integer(1)},{b:s.Integer(1)})==n['qm']({a:F(1)},{b:F(1)})for a in masks for b in masks))
 G={96:s.Integer(1)};g5={32:s.Integer(1)}
 ck('gamma56 square minus four',mul(G,G)==sc(I,-4))
 ck('invertible gamma5 exchanges blade eigenspaces',mul(g5,g5)==sc(I,2) and add(mul(g5,G),mul(G,g5))=={})
 qp={(0,0):I,(1,1):I,(1,2):I};qm={(0,0):I,(1,1):I,(1,2):sc(I,-1)}
 stack=dict(qp)
 for(i,j),v in qm.items():stack[i+2,j]=v
 dec={(0,0):I,(1,1):sc(I,s.Rational(1,2)),(1,3):sc(I,s.Rational(1,2)),(2,1):sc(I,s.Rational(1,2)),(2,3):sc(I,-s.Rational(1,2))}
 ck('original two views recover O',comp(dec,stack)==O)
 powers=[row(0)]
 for k in range(3):powers.append(comp(powers[-1],L))
 T=dict(O)
 for i,A in enumerate(powers[1:],3):
  for(_,j),v in A.items():T[i,j]=v
 # Exact row operations retain a replayable left multiplier E.
 D=dict(T);E=dict(Id);diags=[]
 for i in range(5):
  pivot=D[i,i];ck('scalar triangular pivot '+str(i),set(pivot)=={0});diags.append(str(pivot[0]))
  c=1/pivot[0]
  for A in [D,E]:
   for key in list(A):
    if key[0]==i:A[key]=sc(A[key],c)
  for j in range(6):
   if i==j:continue
   a=D.get((j,i),{})
   if not a:continue
   for A in [D,E]:
    for k in range(6):
     v=add(A.get((j,k),{}),sc(mul(a,A.get((i,k),{})),-1))
     if v:A[j,k]=v
     else:A.pop((j,k),None)
 A=add(sc(I,-s.I),sc(G,-l/4));expected={(i,i):I for i in range(5)};expected[5,5]=sc(A,s.I*l)
 ck('exact eliminated observation matrix',D==expected and comp(E,T)==D)
 Ai=sc(add(sc(I,-s.I),sc(G,l/4)),1/(l*l/4-1))
 ck('generic residual inverse is two sided',mul(A,Ai)==I and mul(Ai,A)==I)
 Dinv={(i,i):I for i in range(5)};Dinv[5,5]=sc(Ai,1/(s.I*l));Ti=comp(Dinv,E)
 ck('generic observation decoder two sided',comp(Ti,T)==Id and comp(T,Ti)==Id)
 ck('all generic exceptions are explicit',s.factor(l*(l*l/4-1))==l*(l-2)*(l+2)/4)
 T0=sub(T,0);Pi0={(i,i):I for i in range(4)};K0={(4,4):I,(5,5):I};L0=sub(L,0)
 ck('zero amplitude observation has no hidden columns',all(j<4 for(i,j)in T0))
 ck('zero amplitude jet decodes c',sub(powers[1],0)==scale(row(3),-s.I))
 ck('zero amplitude hidden pair invariant',comp(L0,K0)==comp(K0,comp(L0,K0)) and comp(L0,K0))
 ck('zero amplitude quotient intertwines',comp(Pi0,L0)==comp(Pi0,comp(L0,Pi0)))
 exceptional={}
 for val in [2,-2]:
  P=sc(add(I,sc(G,s.I*s.Rational(val,4))),s.Rational(1,2));V=add(I,sc(P,-1));K={(5,5):P};Pi=plus(Id,scale(K,-1));Lv=sub(L,val);Av=clean({m:c.subs(l,val)for m,c in A.items()})
  ck('exceptional projector identities '+str(val),mul(P,P)==P and mul(V,V)==V and mul(P,V)=={})
  ck('exceptional residual equals visible projector '+str(val),Av==sc(V,-2*s.I))
  ck('exceptional invisible states annihilated '+str(val),comp(Lv,K)=={} and comp(O,K)=={})
  ck('exceptional quotient intertwines '+str(val),comp(Pi,Lv)==comp(Pi,comp(Lv,Pi)))
  ck('exceptional views descend unchanged '+str(val),comp(qp,Pi)==qp and comp(qm,Pi)==qm)
  ck('blade eigenspaces paired equally '+str(val),mul(g5,P)==mul(V,g5))
  exceptional[str(val)]=dict(hidden_projector=pack(K),quotient_projector=pack(Pi),hidden_complex_dimension=64,observable_complex_dimension=704)
 # All Q jets through order2 miss e; order3 sees its visible part.
 current=O
 for k in range(3):
  assert all(j!=5 for(i,j)in current)
  current=comp(current,L)
 ck('third jet necessary for nonzero amplitude',bool({key:v for key,v in current.items()if key[1]==5}))
 ck('second jet sees d at nonzero amplitude',s.simplify(dict((j,v)for(i,j),v in powers[2].items()).get(4,{}).get(0,0)-s.I*l)==0)
 ck('wrong real versus imaginary sign rejected',mul(add(I,sc(G,l/4)),add(I,sc(G,-l/4)))!=sc(I,l*l/4-1))
 deps=['lab/process/lc-fixed-flow-preregistration-2026-12-21.json','lab/process/lc-connection-merge-certificates.json','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','explorations/conditional-build/lc-observable-cost-2026-12-21.md']
 assert len(checks)<=40
 return dict(id='lc-fixed-flow-2026-12-21',outcome='ESTABLISHED',check_count=len(checks),checks=checks,scalar_pivots=diags,observation_matrix=pack(T),elimination_multiplier=pack(E),diagonal_reduction=pack(D),generic_decoder=pack(Ti),exceptional=exceptional,zero_amplitude_observable_dimension=512,generic_observable_dimension=768,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='Exact fixed-flow information quotient only; no covariance feasibility, physical domain or state-count claim.')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();d=run();p=ROOT/'lab/process/lc-fixed-flow-certificates.json'
 if args.write:p.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(p.read_text())==d,'certificate drift'
 print(json.dumps({k:d[k]for k in ['outcome','check_count','scalar_pivots','generic_observable_dimension']}))
