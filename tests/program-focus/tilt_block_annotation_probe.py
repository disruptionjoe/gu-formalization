#!/usr/bin/env python3
"""Exact basis/normalization controls for the existing held K95 graph ranks.
No physical gauge, clock or coupled-geometry claim.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, ast, importlib.util, json,itertools
root=Path(__file__).resolve().parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(root/'tests/program-focus'))
from native_graph_preservation_probe import fixture
import sympy as s
from sympy.polys.matrices import DomainMatrix
n,ops,M,J,H,X,N=fixture()
p=root/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py'
spec=importlib.util.spec_from_file_location('shape_control',p);sh=importlib.util.module_from_spec(spec);spec.loader.exec_module(sh);sh.MUT=''
T,D=sh.adapted_congruence(sh.dewitt(F(1,2)))
normals=[sh.vec_to_sym([T[j][i]for j in range(10)])for i in range(10)]
eta=s.diag(-1,1,1,1)
assert s.Matrix(normals[9])==eta
assert [D[i][i]for i in range(10)]==n['signs'][4:]
for i in range(3):
 expected=s.zeros(4);expected[0,i+1]=expected[i+1,0]=1
 assert s.Matrix(normals[6+i])==expected
for i in range(9):assert s.trace(eta*s.Matrix(normals[i]))==0
print('Basis check: 10=h01, 11=h02, 12=h03, 13=g; all other directions tracefree.',flush=True)
K=s.QQ.algebraic_field(s.sqrt(2));rt=K.from_sympy(s.sqrt(2))
def kF(a,b=1):return K.convert(a)/K.convert(b)
owner=root/'tests/program-focus/compact_invariant_state_probe.py';txt=owner.read_text();tree=ast.parse(txt)
names={'qa','qs','qm','qsum','qb','qc','qoadd','qos','qcomp','qraw','qinv'}
ns={'F':kF,'signs':n['signs'][:13]+[-2]}
exec(compile(ast.Module(body=[a for a in tree.body if isinstance(a,ast.FunctionDef)and a.name in names],type_ignores=[]),str(owner),'exec'),ns)
ns['qI']={0:K.one};ns['qg']=[{1<<j:K.one}for j in range(14)]
lambdaE=[K.one]*15;lambdaE[13]=K.one/rt
newnormals=[[[kF(v)*lambdaE[i+4]for v in row]for row in B]for i,B in enumerate(normals)]
ns.update(eta=[-1,1,1,1],ds=ns['signs'][4:],normals=newnormals)
exec(compile(txt[txt.index('qA={};qG={};qC={};qBH={}'):txt.index('qF={(0,h)')],str(owner),'exec'),ns)
cp,ad,sc,qm,g,I,qs=[ns[k]for k in ['qcomp','qoadd','qos','qm','qg','qI','qs']]
Sold=n['signs'];Snew=ns['signs'];lambdaV=[K.one]*12;lambdaV[10]=rt
lambdaZ=[K.one]*3

def transport(A,outsc,insc):
 return {(a,b):{m:kF(v)*outsc[a]/insc[b]*(rt if m&(1<<13)else K.one)for m,v in d.items()}for(a,b),d in A.items()}
newL=ns['qL'];assert newL==transport(ops['L'],lambdaE,lambdaE)
Fop={(0,h):qs(g[h],3*Snew[h])for h in range(4)};Fop[0,14]=qs(I,-5)
newM=dict(Fop);newJ={(0,0):qs(g[0],kF(1,3))}
for col,b in enumerate(range(4,14),1):
 row=cp(Fop,ns['qinv'](ns['qraw'](b)))
 newM.update({(col,j):v for(_,j),v in row.items()})
 for a in range(4,14):
  v=qs(qm(g[a],qm(g[b],g[0])),kF(1,48))
  if a==b:v=ns['qa'](v,qs(g[0],kF(-Snew[a],6)))
  if v:newJ[a,col]=v
W={(0,0):qs(g[0],kF(5,3)),(14,0):I,**{(a,0):qs(g[a],kF(-1,12))for a in range(4,14)}}
newM[11,14]=I;newJ.update({(a,11):v for(a,_),v in W.items()})
newX=transport(X,lambdaZ,lambdaE)
assert newM==transport(M,lambdaV,lambdaE)
assert newJ==transport(J,lambdaE,lambdaV)
assert cp(newM,newJ)=={(a,a):I for a in range(12)}
for j in [1,2,3]:assert ns['qinv'](ns['qraw'](j))==transport(N[j],lambdaE,lambdaE)
print('Equal-negative-weight control: rebuilt lower completion, observation, graph lift and all three base principals match exact coordinate transport over Q(sqrt(2)).',flush=True)
oldcp,oldad,oldsc,oldqm,oldg,oldI,oldqs=[n[k]for k in ['qcomp','qoadd','qos','qm','qg','qI','qs']]
def comm(a,b):return ad(cp(a,b),sc(cp(b,a),-1))
def oldcomm(a,b):return oldad(oldcp(a,b),oldsc(oldcp(b,a),-1))
pairs=list(itertools.combinations(range(4,14),2));first=[];second=[];lowers=[];oldfirst=[]
for a,b in pairs:
 R=ad({(j,j):qs(qm(g[a],g[b]),kF(1,2))for j in range(15)},{(a,b):qs(I,Snew[a]),(b,a):qs(I,-Snew[b])})
 oldR=oldad({(j,j):oldqs(oldqm(oldg[a],oldg[b]),F(1,2))for j in range(15)},{(a,b):oldqs(oldI,Sold[a]),(b,a):oldqs(oldI,-Sold[b])})
 assert R==sc(transport(oldR,lambdaE,lambdaE),lambdaE[a]*lambdaE[b])
 C=comm(R,newL);C1=cp(cp(newX,C),newJ)
 oldC=oldcomm(oldR,ops['L']);oldC1=oldcp(oldcp(X,oldC),J)
 assert C1==sc(transport(oldC1,lambdaZ,lambdaV),lambdaE[a]*lambdaE[b])
 first.append(C1);lowers.append(C);oldfirst.append(oldC1)
 if not C1:
  C2=cp(cp(newX,comm(C,newL)),newJ)
  oldC2=oldcp(oldcp(X,oldcomm(oldC,ops['L'])),J)
  assert C2==sc(transport(oldC2,lambdaZ,lambdaV),lambdaE[a]*lambdaE[b])
  second.append(C2)
keep=[4,5,6,7,8,9,13]
assert [p for p,c in zip(pairs,first)if not c]==list(itertools.combinations(keep,2))
cert=json.loads((root/'lab/process/native-joint-current-certificates.json').read_text())['ranks']
for name,cols,rank in [('tensor_lower',lowers,45),('graph_first',first,24),('graph_second_on_first_kernel',second,21)]:
 c=cert[name];rows=c['independent_rows'];ix=c['independent_columns']
 A=[[cols[j].get((a,b),{}).get(m,K.zero)for j in ix]for a,b,m in rows]
 det=DomainMatrix(A,(len(rows),len(ix)),K).det();assert det
 print(name,'nonzero exact minor size',rank,'confirmed',flush=True)
Bs=[]
for a,b in itertools.combinations(keep,2):
 B=s.zeros(10);B[a-4,b-4]=Sold[b];B[b-4,a-4]=-Sold[a];Bs.append(B)
Z=s.Matrix.vstack(*Bs).nullspace()
assert Z==[s.eye(10)[:,i]for i in [6,7,8]]
assert Bs[5]*s.eye(10)[:,9]!=s.zeros(10,1)
S=s.eye(10);S[6,6]=s.Rational(1,3);S[6,9]=-s.Rational(4,3);S[9,6]=s.Rational(2,3);S[9,9]=s.Rational(1,3)
G=s.diag(*Sold[4:]);assert S.T*G*S==G
mixed=oldad(oldsc(oldfirst[pairs.index((4,10))],F(-4,3)),oldsc(oldfirst[pairs.index((4,13))],F(1,3)))
assert mixed
print('Intrinsic common fixed space: precisely span(h01,h02,h03). Trace line is NOT selected inside the seven-dimensional complement.',flush=True)
print('Label control: a K-isometric trace/tilt basis mixing changes which numbered generators vanish, but not the transported subspace/ranks.',flush=True)
print('PASS: basis identification, exact normalization, transported operators and maps, 45/24/21 nonzero minors, invariant geometric subspace, non-invariant raw labels.',flush=True)
