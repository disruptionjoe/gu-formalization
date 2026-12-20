#!/usr/bin/env python3
"""Leading clock quadratic coefficient; exact principal module, no lower closure assumption."""
from pathlib import Path
import argparse,ast,hashlib,json,sys
from functools import lru_cache
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2]
source=ROOT/'tests/program-focus/d2_normal_prolongation_probe.py'
tree=ast.parse(source.read_text());wanted={'cp','act'};nodes=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in wanted]
ns={'s':s,'cmul':cmul,'lru_cache':lru_cache,'n':14,'eta':(-1,)+(1,)*9+(-1,)*4};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(source),'exec'),ns);act=ns['act'];checks=[]
def ck(name,v):assert bool(v),name;checks.append(name)
def clean(v):return {k:s.cancel(c)for k,c in v.items()if c}
basis=[];piv=[]
def reduce(v):
 v=dict(v);coef=[]
 for p,b in zip(piv,basis):
  c=v.get(p,0);coef.append(c)
  if c:
   for k,z in b.items():v[k]=v.get(k,0)-c*z
   v=clean(v)
 return v,coef

def add(v):
 v,_=reduce(v)
 if not v:return False
 p=min(v);c=v[p];basis.append({k:z/c for k,z in v.items()});piv.append(p);assert len(basis)<=64
 return True
add({(0,0):s.Integer(1)});pos=0;applications=0
while pos<len(basis):
 for j in (0,1):
  applications+=1;assert applications<=128;add(act(j,basis[pos]))
 pos+=1
m=len(basis)
def coord(v):
 rem,c=reduce(v);assert not rem;return s.Matrix(c)
closure_applications=applications
A=s.Matrix.hstack(*(coord(act(1,b))for b in basis));B=s.Matrix.hstack(*(coord(act(0,b))for b in basis));applications+=2*m
assert applications<=128
ck('exact closed native module',A.shape==(m,m)and B.shape==(m,m))
N=A.nullspace();R=A.columnspace();U=s.Matrix.hstack(*(N+R));ck('semisimple native normal',U.det()!=0)
Pi=U*s.diag(*([1]*len(N)+[0]*len(R)))*U.inv();Q=s.eye(m)-Pi;G=(A+Pi).inv()-Pi
ck('native group inverse',A*G==Q and G*A==Q and G*Pi==s.zeros(m))
ck('kernel time sandwich',Pi*B*Pi==s.zeros(m))
S=G*B*Pi*B*Q;v=coord({(0,0):s.Integer(1)});w=A*v;sw=S*w
ck('leading rank one',S.rank()==1)
ck('leading square zero',S**2==s.zeros(m))
ck('exact clock response',sw==-48*v)
ck('seed image nonzero',w!=s.zeros(m,1) and Pi*w==s.zeros(m,1))
ck('native imaginary grades',all(M.bit_count()%4 in(0,3)for b in basis for aa,M in b))
def native(v):
 out={}
 for c,b in zip(v,basis):
  for k,z in b.items():out[k]=out.get(k,0)+c*z
 return clean(out)
def ser(v):return [[aa,M,str(c)]for (aa,M),c in sorted(v.items())if c]
def mat(M):return [[str(z)for z in row]for row in M.tolist()]
first=Pi*coord(act(0,native(w))); second=G*coord(act(0,native(first))); applications+=2; assert applications<=128; ck('independent sparse composite',native(second)==native(sw))
# Controls: a nonzero quadratic coefficient need not give exponential-quadratic growth.
z,om,h=s.symbols('z omega h',real=True);J=s.Matrix([[0,1],[0,0]]);V=s.eye(2)-z*om**2*J
ck('nilpotent quadratic exact propagator',V.diff(z)==-om**2*J*V and V.subs(z,0)==s.eye(2))
ck('nonzero coefficient polynomial growth',J!=s.zeros(2) and J**2==s.zeros(2))
# An O(h^2) remainder can destroy leading nilpotence and create real eigenvalues.
F=h*J+h**2*J.T
ck('higher_order_changes_square',F**2==h**3*s.eye(2))
C=s.eye(2)/h+s.Matrix([[1,2],[0,3]])
ck('small_h_inverse_limit',C.inv().applyfunc(lambda x:s.limit(x/h,h,0))==s.eye(2))
ck('finite_h_inverse_not_mass_only',C.inv()!=h*s.eye(2))
out=dict(id='d2-clock-quadratic-2026-12-20',status='ESTABLISHED',checks=checks,checks_passed=len(checks),module_dimension=m,symbol_applications=applications,normal_matrix=mat(A),time_matrix=mat(B),kernel_projector=mat(Pi),group_inverse=mat(G),leading_quadratic=mat(S),leading_rank=S.rank(),leading_square_zero=S**2==s.zeros(m),basis=[ser(b)for b in basis],seed_image=ser(native(w)),leading_response=ser(native(sw)),scope='Exact principal seed module; actual F2/h limit transfer is reviewed proof. No full lower invariance, growth-rate or Gaussian necessity conclusion.')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();outpath=ROOT/'lab/process/d2-clock-quadratic-certificates.json'
if a.write:outpath.write_text(json.dumps(out,indent=2)+'\n')
if a.verify:assert json.loads(outpath.read_text())==out
print(json.dumps(dict(checks=len(checks),dimension=m,applications=applications,leading_rank=S.rank(),square_zero=out['leading_square_zero'],response=out['leading_response'])))
