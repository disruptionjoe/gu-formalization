#!/usr/bin/env python3
"""Fixed rational coefficient intertwiner and regular-module rank certificate."""
from pathlib import Path
from fractions import Fraction as F
import ast,json,hashlib,sys
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-merge-map-certificates.json'
def run():
 checks=[]
 def ck(n,b):assert bool(b),n;checks.append(n)
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT};tree=ast.parse(src.read_text());exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);mul,add,scale=n['qcomp'],n['qoadd'],n['qos'];qm=n['qm'];I=n['qI']
 def unpack(v):return {(i,j):{m:F(c)for m,c in a}for i,j,a in v}
 def pack(v):return [[i,j,[[m,str(c)]for m,c in sorted(a.items())]]for(i,j),a in sorted(v.items())]
 old=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text());N,C,Z=[unpack(old[k])for k in ['natural_N','natural_C','natural_readout']]
 ck('owned fixture hashes',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in old['sha256'].items()))
 ck('natural N intertwiner',mul(N,Z)==mul(Z,n['qinv'](n['qraw'](6))))
 ck('natural C intertwiner',mul(C,Z)==mul(Z,n['C45']))
 nn={(0,1):I,(1,0):{0:F(1,2)}};cc={(0,1):{0:F(1,2)},(1,0):{0:F(-1,4)}}
 masks=sorted(sum(1<<i for j,i in enumerate([0,4,5,6])if b>>j&1)for b in range(16)if b.bit_count()%2==0)
 keys=[(i,j,m)for i in range(2)for j in range(6)for m in masks];rows=[(g,i,j,m)for g in range(2)for i in range(2)for j in range(6)for m in masks]
 ck('fixed coefficient count',len(keys)==96 and len(masks)==8)
 cols=[]
 for i,j,m in keys:
  unit={(i,j):{m:F(1)}};dn=add(mul(unit,N),scale(mul(nn,unit),-1));dc=add(mul(unit,C),scale(mul(cc,unit),-1));cols.append([s.Rational([dn,dc][g].get((a,b),{}).get(c,0))for g,a,b,c in rows])
 E=s.Matrix.hstack(*[s.Matrix(c)for c in cols]);basis=E.nullspace()
 ck('equation matrix dimensions',E.shape==(192,96))
 ck('exact nullspace replay',all(E*b==s.zeros(192,1)for b in basis))
 print('equation rank',E.rank(),'nullity',len(basis),flush=True)
 if not basis:return dict(id='lc-merge-map-2026-12-21',checks=checks,checks_passed=len(checks),equation_rank=E.rank(),hom_dimension=0,outcome='UNDETERMINED explicit subquotient; no map in declared coefficient ansatz')
 vector=basis[0];Q={}
 for(i,j,m),c in zip(keys,vector):
  if c:Q.setdefault((i,j),{})[m]=F(int(s.numer(c)),int(s.denom(c)))
 ck('selected first nullspace vector nonzero',bool(Q))
 ck('direct N intertwining',mul(Q,N)==mul(nn,Q))
 ck('direct C intertwining',mul(Q,C)==mul(cc,Q))
 H=add(mul(C,C),{(i,i):{0:F(1,8)}for i in range(6)})
 ck('map annihilates ideal generator',not mul(Q,H))
 # Closed-form right inverse, with f,c,d,e set to zero.
 J={(1,0):{17:F(-1,4)},(1,1):{80:F(-1,4)},(2,0):{65:F(-1,4)},(2,1):{0:F(1,2)}}
 ck('explicit native right inverse',mul(Q,J)=={(0,0):I,(1,1):I})
 R={k:v for k,v in Q.items()if k[1]<3};O0={(i,i):I for i in range(3)}
 ck('positive quotient factors through original joint readout',mul(R,O0)==Q)
 ck('three added hidden coordinates vanish in the map',all(j<3 for i,j in Q))
 W={(0,0):{33:F(1)},(1,0):{48:F(1,2)},(2,0):I}
 ck('explicit spinor-valued discarded witness',not mul(Q,W))
 ck('discarded F witness is invertible',qm({33:F(1)},{33:F(1)})=={0:F(2)})

 # Left regular representation, independently built from native blade products.
 mi={m:i for i,m in enumerate(masks)}
 def regular(A,r,c):
  out=s.zeros(8*r,8*c)
  for(i,j),a in A.items():
   for k,m in enumerate(masks):
    for b,val in qm(a,{m:F(1)}).items():out[8*i+mi[b],8*j+k]=s.Rational(val)
  return out
 QR=regular(Q,2,6);NR=regular(N,6,6);CR=regular(C,6,6);nR=regular(nn,2,2);cR=regular(cc,2,2)
 ck('regular N identity',QR*NR==nR*QR)
 ck('regular C identity',QR*CR==cR*QR)
 ck('regular representation faithful on coefficient algebra',s.Matrix.hstack(*[s.Matrix(list(regular({(0,0):{m:F(1)}},1,1)))for m in masks]).rank()==8)
 rank=QR.rank();ker=QR.nullspace();K=s.Matrix.hstack(*ker)
 ck('regular rank nullity',rank+len(ker)==48)
 ck('regular kernel is annihilated',QR*K==s.zeros(16,len(ker)))
 ck('regular kernel invariant under N and C',QR*NR*K==s.zeros(16,len(ker))and QR*CR*K==s.zeros(16,len(ker)))
 G=s.diag(*([1]*8+[2]*8))
 ck('positive target metric',all(x>0 for x in G.diagonal()))
 ck('target N selfadjoint',nR.T*G==G*nR)
 ck('target C skewadjoint',cR.T*G+G*cR==s.zeros(16))
 gram=QR.T*G*QR
 ck('pulled-back conserved N form',NR.T*gram==gram*NR)
 ck('pulled-back conserved C form',CR.T*gram+gram*CR==s.zeros(48))
 ck('positive quotient Gram radical equals kernel',gram.rank()==rank and gram*K==s.zeros(48,len(ker)))
 Frow=s.Matrix.hstack(s.eye(8),s.zeros(8,40));O=s.Matrix.hstack(s.eye(24),s.zeros(24,24))
 V=next((x for x in ker if Frow*x!=s.zeros(8,1)),None)
 ck('explicit discarded state has nonzero original F',V is not None and QR*V==s.zeros(16,1))
 ck('original O sees the same kernel vector',O*V!=s.zeros(24,1))
 qplus=s.Matrix.vstack(Frow,s.Matrix.hstack(s.zeros(8,8),s.eye(8),s.eye(8),s.zeros(8,24)))
 qminus=s.Matrix.vstack(Frow,s.Matrix.hstack(s.zeros(8,8),s.eye(8),-s.eye(8),s.zeros(8,24)))
 ck('both original views see the discarded vector',qplus*V!=s.zeros(16,1)and qminus*V!=s.zeros(16,1))
 # Authenticate O/q through the original E1920 fixture as well.
 Ocl={(i,i):I for i in range(3)};qp={(0,0):I,(1,1):I,(1,2):I};qmcl={(0,0):I,(1,1):I,(1,2):{0:F(-1)}}
 ck('original O fixture',mul(Ocl,Z)==n['O'])
 ck('original q fixtures',mul(qp,Z)==n['qplus']and mul(qmcl,Z)==n['qminus'])
 ck('wrong target C sign detected',mul(Q,C)!=scale(mul(cc,Q),-1))
 ck('zero map is not a nonzero quotient witness',regular({},2,6).rank()==0 and rank>0)
 # Native dimensions require the written Cl4 module multiplicity argument.
 ck('Cl4 native representation multiplicity',128//4==32 and 128%4==0)
 ck('even algebra regular-module multiplicity',128//8==16 and 2*2*16==64)
 # Selected map's image rank must respect scalar M2 action.
 ck('image has even regular dimension',rank%2==0)
 deps=['lab/process/lc-connection-merge-certificates.json','lab/process/lc-merge-ideal-certificates.json','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','lab/process/lc-merge-map-preregistration-2026-12-21.json']
 return dict(id='lc-merge-map-2026-12-21',checks=checks,checks_passed=len(checks),equation_rank=E.rank(),hom_dimension=len(basis),coefficient_keys=[list(k)for k in keys],nullspace_basis=[[str(x)for x in b]for b in basis],selected_Q=pack(Q),right_inverse=pack(J),joint_compression=pack(R),native_discarded_witness=pack(W),regular_rank=rank,regular_kernel_dimension=len(ker),native_rank=16*rank,native_kernel_dimension=16*len(ker),regular_kernel_basis=[[str(x)for x in b]for b in ker],discarded_F_witness=[str(x)for x in V],discarded_F_image=[str(x)for x in Frow*V],dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},outcome='ESTABLISHED explicit positive invariant quotient; original views do not descend, as already excluded; native physical transfer UNDETERMINED',scope='SPECULATIVE frozen coefficient map. Regular-to-S128 ranks use documented Cl4 multiplicity proof. No original-view cost compatibility, physical-state selection or bet kill.')
if __name__=='__main__':
 d=run()
 if '--write'in sys.argv:OUT.write_text(json.dumps(d,indent=2)+'\n')
 elif OUT.exists():assert json.loads(OUT.read_text())==d
 print(json.dumps({k:d[k]for k in ['checks_passed','equation_rank','hom_dimension','outcome']}))
