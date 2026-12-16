"""Fixed-view conserved covariance on the owned N6 predictive quotient.
Exact rational Clifford algebra; auxiliary coefficient form only.
"""
from pathlib import Path
from fractions import Fraction as F
import ast,sys,json,hashlib,argparse
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert ok,name
  checks.append(name)
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py'
 ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT};tree=ast.parse(src.read_text())
 exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT); comp,add,scale=n['qcomp'],n['qoadd'],n['qos']; qm,qs=n['qm'],n['qs'];I=n['qI'];gam=n['qg']
 def dag(A):
  out={}
  for (i,j),v in A.items():
   z={mask:c*(-1)**(mask.bit_count()*(mask.bit_count()-1)//2+sum(1 for k in range(14) if mask>>k&1 and qm(gam[k],gam[k])[0]<0)) for mask,c in v.items()}
   if z:out[j,i]=z
  return out
 def unpack(A):return {(i,j):{m:F(c)for m,c in v}for i,j,v in A}
 cert=json.loads((ROOT/'lab/process/lc-predictive-merge-certificates.json').read_text());M=unpack(cert['natural_four_view_symbol']);Z=unpack(cert['natural_four_view']);N=n['qinv'](n['qraw'](6))
 ck('inherited dependency hashes',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in cert['sha256'].items()))
 ck('native intertwiner ZN6=MZ',comp(Z,N)==comp(M,Z))
 ck('inherited four-view rank and invertible coordinate maps',cert['observable_complex_dimension']==512 and comp(unpack(cert['natural_to_R']),unpack(cert['R_to_natural']))=={(i,i):I for i in range(4)})
 D=qs(qm(gam[0],gam[6]),F(-1,2));U=[qs(qm(gam[0],gam[j]),F(1,2))for j in [4,5]];V=[qs(qm(gam[j],gam[6]),F(-1,4))for j in [4,5]]
 ck('D Hermitian square one-half',dag({(0,0):D})=={(0,0):D} and qm(D,D)==qs(I,F(1,2)))
 for j in range(2):
  ck('U Hermitian and square '+str(j),dag({(0,0):U[j]})=={(0,0):U[j]} and qm(U[j],U[j])==qs(I,F(1,2)))
  ck('V=UD and DU=-V '+str(j),qm(U[j],D)==V[j] and qm(D,U[j])==qs(V[j],-1))
  ck('V skew and VdagV=one-quarter '+str(j),dag({(0,0):V[j]})=={(0,0):qs(V[j],-1)} and qm(qs(V[j],-1),V[j])==qs(I,F(1,4)))
 A={(0,0):I,(1,1):qs(I,F(1,2)),(2,2):qs(I,F(1,2))};AI={(0,0):I,(1,1):qs(I,2),(2,2):qs(I,2)};E={(i,i):I for i in range(4)}
 Qp={(0,0):I,(1,1):I,(1,2):I};Qm={(0,0):I,(1,1):I,(1,2):qs(I,-1)};E2={(i,i):I for i in range(2)}
 def covariance(t):
  C=dict(A);C[3,3]=qs(I,F(1,2));B={(0,3):qs(D,-t),(1,3):qs(V[0],1-t),(2,3):qs(V[1],1-t)}
  return add(add(C,B),dag(B)),B
 rows=[];Cs=[]
 for t in [F(1,2),F(3,4),F(0),F(1,3),F(1)]:
  C,B=covariance(t);S=(1-t)*(3*t-1)/2
  T=add(E,scale(comp(AI,B),-1));diag=dict(A)
  if S:diag[3,3]=qs(I,S)
  ck('Hermitian covariance t='+str(t),dag(C)==C)
  ck('Schur congruence t='+str(t),comp(comp(dag(T),C),T)==diag)
  ck('fixed plus quotient norm t='+str(t),comp(comp(Qp,C),dag(Qp))==E2)
  ck('fixed minus quotient norm t='+str(t),comp(comp(Qm,C),dag(Qm))==E2)
  ck('stationary covariance t='+str(t),comp(M,C)==comp(C,dag(M)))
  if S>0:
   DI=dict(AI);DI[3,3]=qs(I,1/S);G=comp(comp(T,DI),dag(T))
   ck('two-sided inverse t='+str(t),comp(G,C)==E and comp(C,G)==E)
   ck('Hermitian metric t='+str(t),dag(G)==G)
   ck('conserved metric t='+str(t),comp(dag(M),G)==comp(G,M))
   pulled=comp(comp(dag(Z),G),Z)
   ck('ambient semidefinite current identity t='+str(t),comp(dag(N),pulled)==comp(pulled,N))
   Cs.append(C)
  rows.append({'t':str(t),'schur_scalar':str(S),'positive':S>0,'singular':S==0})
 ck('two distinct positive metrics with same prescribed norms',Cs[0]!=Cs[1])
 ck('boundary singular and zero parameter nonpositive',rows[2]['schur_scalar']=='-1/2' and rows[3]['singular'] and rows[4]['singular'])
 C,B=covariance(F(1,2));bad=add(C,scale(add({(0,3):C[0,3]},dag({(0,3):C[0,3]})),-2))
 ck('wrong cross sign breaks conservation',comp(M,bad)!=comp(bad,dag(M)))
 ck('naive identity fails fixed view normalization',comp(comp(Qp,E),dag(Qp))!=E2)
 ck('naive identity not conserved',M!=dag(M))
 # Algebraic normalization change independently exposes the semisimple oscillator.
 T=add(E,{(1,0):qs(U[0],-1),(2,0):qs(U[1],-1)})
 Ti=add(E,{(1,0):U[0],(2,0):U[1]});Md={(0,3):I,(3,0):qs(I,F(1,2)),(1,1):D,(2,2):D}
 ck('exact decoupling of four-view dynamics',comp(comp(T,M),Ti)==Md and comp(T,Ti)==E)
 ck('whole quotient symbol square one-half',comp(M,M)==scale(E,F(1,2)))
 deps=['lab/process/lc-conserved-merge-preregistration-2026-12-16.json','lab/process/lc-predictive-merge-certificates.json','explorations/conditional-build/lc-quotient-merge-2026-12-14.md','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/lc_conserved_merge_probe.py']
 def pack(A):return [[i,j,[[m,str(c)]for m,c in sorted(v.items())]]for(i,j),v in sorted(A.items())]
 C,B=covariance(F(1,2));T=add(E,scale(comp(AI,B),-1));DI=dict(AI);DI[3,3]=qs(I,8);G=comp(comp(T,DI),dag(T))
 return {'outcome':'ESTABLISHED','checks':checks,'check_count':len(checks),'scope':'SPECULATIVE auxiliary fixed N6 quotient and inherited unit minimum norms; no action-derived physical current or coupled D2 domain','positive_family':'1/3 < t < 1 (this ansatz only; not all invariant forms)','schur_formula':'(1-t)(3t-1)/2','controls':rows,'witness_covariance':pack(C),'witness_metric':pack(G),'quotient_complex_rank':512,'ambient_radical_dimension':1408,'symbol_square':'I/2','sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=run();p=ROOT/'lab/process/lc-conserved-merge-certificates.json'
 if a.write:p.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert json.loads(p.read_text())==r,'certificate drift'
 print(json.dumps({k:r[k]for k in ['outcome','check_count','positive_family']}))
