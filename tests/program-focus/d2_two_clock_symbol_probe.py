#!/usr/bin/env python3
"""Native real two-clock principal module; no lower-term truncation or PDE claim."""
from pathlib import Path
import argparse,ast,hashlib,json,sys
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2];eta=(-1,1,-1,1,1,1,-1,-1,-1,1,1,1,1,1)
source=ROOT/'tests/program-focus/d2_clock_compatibility_probe.py';tree=ast.parse(source.read_text());fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name=='act');ns={'cmul':cmul,'eta':eta};exec(compile(ast.Module(body=[fn],type_ignores=[]),str(source),'exec'),ns);act=ns['act'];checks=[]
def ck(n,v):assert bool(v),n;checks.append(n)
def clean(w):return {k:s.cancel(v)for k,v in w.items()if v}
def plus(a,b):return clean({k:a.get(k,0)+b.get(k,0)for k in a.keys()|b.keys()})
def op(j,w):return plus(act(2,w),act(9,w))if j=='null'else act(j,w)
def ser(w):return [[a,M,str(v)]for (a,M),v in sorted(w.items())]
def mat(M):return [[str(v)for v in row]for row in M.tolist()]
seed={(0,1):s.Integer(1)};applications=0

def module(ops):
 global applications
 basis=[];piv=[]
 def reduce(w):
  w=dict(w);co=[]
  for k,b in zip(piv,basis):
   c=w.get(k,0);co.append(c)
   if c:w=clean({z:w.get(z,0)-c*b.get(z,0)for z in w.keys()|b.keys()})
  return w,co
 def add(w):
  w,_=reduce(w)
  if not w:return
  assert len(basis)<128,'module dimension cap';k=min(w);a=w[k];piv.append(k);basis.append({z:v/a for z,v in w.items()})
 add(seed);i=0
 while i<len(basis):
  for j in ops:
   applications+=1;assert applications<=1200,'application cap';add(op(j,basis[i]))
  i+=1
 def coord(w):
  rem,c=reduce(w);assert not rem;return s.Matrix(c)
 def native(v):
  out={}
  for c,b in zip(v,basis):out=plus(out,{k:c*z for k,z in b.items()})
  return out
 matrices={}
 for j in ops:
  cols=[]
  for b in basis:
   applications+=1;assert applications<=1200;cols.append(coord(op(j,b)))
  matrices[str(j)]=s.Matrix.hstack(*cols)
 return basis,matrices,coord,native

basis,Ms,coord,native=module([1,6]);A=Ms['1'];B=Ms['6'];K=A.nullspace();R=A.columnspace();J=s.Matrix.hstack(*(K+R));ck('single module semisimple normal',J.det()!=0);Pi=J*s.diag(*([1]*len(K)+[0]*len(R)))*J.inv();Q=s.eye(A.rows)-Pi;G=(A+Pi).inv()-Pi
ck('single native group inverse',A*G==Q and G*A==Q and G*Pi==s.zeros(A.rows))
S=G*B*Pi*B*Q;v=coord(seed);w=A*v;response=S*w
ck('single real grade sector',all(M.bit_count()%4 in(1,2)for b in basis for a,M in b))
ck('single normal-image witness',Pi*w==s.zeros(A.rows,1)and w!=s.zeros(A.rows,1))
ck('single leading nonzero',response!=s.zeros(A.rows,1))
ck('single leading square zero',S*S==s.zeros(A.rows))
first=dict(dimension=len(basis),basis=[ser(b)for b in basis],normal=mat(A),tilt=mat(B),projector=mat(Pi),group_inverse=mat(G),leading=mat(S),rank=S.rank(),input=ser(native(w)),response=ser(native(response)))
# Joint symbol-invariant module; closure is principal only.
basis,Ms,coord,native=module([1,6,'null']);A=Ms['1'];B=Ms['6'];H=Ms['null'];K=A.nullspace();R=A.columnspace();J=s.Matrix.hstack(*(K+R));nk=len(K);nr=len(R);ck('joint native semisimple normal',J.det()!=0);Ji=J.inv();AR=(Ji*A*J)[nk:,nk:];parts=[]
for P in [B,H]:
 pp=Ji*P*J;ck('joint kernel sandwich '+str(len(parts)),pp[:nk,:nk]==s.zeros(nk));parts.append((pp[:nk,nk:],AR.inv()*pp[nk:,:nk],AR.inv()*pp[nk:,nk:]))
D,U,T=parts[0];E,V,W=parts[1]
ck('single direction Schur identities',D*U==s.zeros(nk)and E*V==s.zeros(nk))
ck('mixed symmetric rank identity',D*V+E*U==s.zeros(nk))
mixed=D*V
cols=s.Matrix.hstack(U,V).columnspace();flag=s.Matrix.hstack(*cols)if cols else s.zeros(nr,0)
while True:
 big=s.Matrix.hstack(flag,T*flag,W*flag);new=big.columnspace();new=s.Matrix.hstack(*new)if new else s.zeros(nr,0)
 if new.cols==flag.cols:break
 flag=new
ck('minimal common flag stabilized',s.Matrix.hstack(flag,T*flag,W*flag).rank()==flag.cols)
ob=s.Matrix.vstack(D*flag,E*flag);common=ob==s.zeros(2*nk,flag.cols)
xi,nu=s.symbols('xi nu');NN=(xi*U+nu*V)*(xi*D+nu*E)
ck('joint directional quadratic square zero',(NN*NN).applyfunc(s.expand)==s.zeros(nr))
ck('joint real grade sector',all(M.bit_count()%4 in(1,2)for b in basis for a,M in b))
Pi=J*s.diag(*([1]*nk+[0]*nr))*Ji;G=(A+Pi).inv()-Pi
ck('joint group inverse',(A*G==s.eye(A.rows)-Pi)and(G*Pi==s.zeros(A.rows)))
ck('mixed coordinate and ambient agree',Pi*B*G*H*Pi==J[:,:nk]*(D*V)*Ji[:nk,:])
# Native geometric normalization in the ten independent symmetric coordinates.
g=s.diag(-1,1,1,1);ij=[(i,j)for i in range(4)for j in range(i,4)];bs=[]
for i,j in ij:
 b=s.zeros(4);b[i,j]=1;b[j,i]=1;bs.append(b)
F=s.Matrix(10,10,lambda i,j:s.trace(g*bs[i]*g*bs[j])-s.trace(g*bs[i])*s.trace(g*bs[j])/2);I=F.inv();cov=lambda i,j:s.eye(10)[:,ij.index((i,j))]
a0=cov(0,0);a1=cov(1,1);a2=cov(2,2);a3=cov(3,3)
n1=s.sqrt(2)*a0;n2=(a1+a2+a3-3*a0)/s.sqrt(6);n6=s.sqrt(2)*cov(0,1);n9=(2*a1-a2-a3)/s.sqrt(6);frame=s.Matrix.hstack(n1,n2,n6,n9)
ck('adapted native covector signs',(frame.T*I*frame).applyfunc(s.simplify)==s.diag(1,-1,-1,1))
ck('determinant differential exact',(a0-a1+s.sqrt(s.Rational(2,3))*(n2+n9)).applyfunc(s.simplify)==s.zeros(10,1))
ck('null determinant tangent',(n2+n9).T*I*(n2+n9)==s.zeros(1)and n1.T*I*(n2+n9)==s.zeros(1))
# The SO2 rotates coordinates2,3; direct infinitesimal action fixes all four covectors.
rot=s.zeros(4);rot[2,3]=1;rot[3,2]=-1
for n in [n1,n2,n6,n9]:
 ck('SO2 covector invariance '+str(len(checks)),all(s.simplify((n.T*s.Matrix([(rot.T*b+b*rot)[i,j]for i,j in ij]))[0])==0 for b in bs))
h=s.symbols('h');C=s.eye(2)/h+s.Matrix([[1,2],[3,4]])+h*s.eye(2)
ck('actual inverse leading limit control',C.inv().applyfunc(lambda x:s.limit(x/h,h,0))==s.eye(2))
ck('finite inverse is not mass only',C.inv()!=h*s.eye(2))
# Record exact witness if any, without asserting its absence on the full receiver otherwise.
if mixed!=s.zeros(nk):
 j=next(j for j in range(nk)if mixed[:,j]!=s.zeros(nk,1));kvec=J[:,:nk][:,j];mixed_witness=dict(kernel_input=ser(native(kvec)),response=ser(native(Pi*B*G*H*kvec)))
else:mixed_witness=None
out=dict(id='d2-two-clock-symbol-2026-12-21',checks=checks,checks_passed=len(checks),symbol_applications=applications,signature=list(eta),single=first,joint=dict(dimension=len(basis),kernel_dimension=nk,image_dimension=nr,basis=[ser(b)for b in basis],normal=mat(A),tilt=mat(B),null=mat(H),kernel_projector=mat(Pi),group_inverse=mat(G),D1=mat(D),D2=mat(E),U1=mat(U),U2=mat(V),T1=mat(T),T2=mat(W),mixed=mat(mixed),mixed_witness=mixed_witness,common_flag_dimension=flag.cols,common_flag=mat(flag),flag_obstruction=mat(ob),common_flag_passes=common),scope='Native principal real SO2 seed module, not actual lower-term invariant; full receiver transfer only for nonzero witnesses and actual small-h limit.')
deps=['tests/program-focus/d2_clock_compatibility_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-two-clock-2026-12-21.md','lab/process/d2-two-clock-symbol-preregistration-2026-12-21.json'];out['owner_hashes']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps};out['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();path=ROOT/'lab/process/d2-two-clock-symbol-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps(dict(checks=len(checks),single=first['dimension'],single_rank=first['rank'],response=first['response'],joint=len(basis),kernel=nk,image=nr,mixed_rank=mixed.rank(),common_flag=common,flag_dimension=flag.cols,applications=applications)))
