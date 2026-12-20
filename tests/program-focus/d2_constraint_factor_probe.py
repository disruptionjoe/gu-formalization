#!/usr/bin/env python3
"""Exact closed-module test; no carrier-wide census."""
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
add({(2,0):s.Integer(1)});pos=0;applications=0
while pos<len(basis):
 for j in (0,1):
  applications+=1;assert applications<=128;add(act(j,basis[pos]))
 pos+=1
m=len(basis)
def coord(v):
 rem,c=reduce(v);assert not rem;return s.Matrix(c)
closure_applications=applications
A=s.Matrix.hstack(*(coord(act(0,b))for b in basis));B=s.Matrix.hstack(*(coord(act(1,b))for b in basis));applications+=2*m
assert applications<=128
ck('exact closed native module',A.shape==(m,m)and B.shape==(m,m))
N=A.nullspace();R=A.columnspace();U=s.Matrix.hstack(*(N+R));ck('semisimple zero decomposition',U.det()!=0)
Pi=U*s.diag(*([1]*len(N)+[0]*len(R)))*U.inv();Q=s.eye(m)-Pi;G=(A+Pi).inv()-Pi
ck('kernel projector',Pi*Pi==Pi and A*Pi==s.zeros(m)and Pi*A==s.zeros(m))
ck('group inverse',A*G==Q and G*A==Q and G*Pi==s.zeros(m))
ck('inherited sandwich cancellation',Pi*B*G*B*Pi==s.zeros(m))
ck('imaginary carrier closure',all(M.bit_count()%4 in(0,3)for b in basis for a,M in b))
V=s.Matrix.hstack(*R);D=Pi*B*V;S=Pi*B*G*B*V
rd=D.rank();rs=D.col_join(S).rank();w=None
for v in D.nullspace():
 if S*v!=s.zeros(m,1):w=v;break
status='RULED OUT'if w is not None else 'ESTABLISHED'
ck('rank-kernel consistency',(rs>rd)==(w is not None))
def ser(v):return [[a,M,str(c)]for (a,M),c in sorted(v.items())if c]
def native(v):
 out={}
 for c,b in zip(v,basis):
  for k,z in b.items():out[k]=out.get(k,0)+c*z
 return clean(out)
def mat(M):return [[str(z)for z in row]for row in M.tolist()]
out=dict(id='d2-constraint-factor-2026-12-19',status=status,module_dimension=m,closure_symbol_applications=closure_applications,symbol_applications=applications,kernel_dimension=len(N),image_dimension=len(R),rank_D=rd,rank_stacked=rs,basis=[ser(b)for b in basis],normal_matrix=mat(A),tangent_matrix=mat(B),D=mat(D),S=mat(S))
if w is not None:
 den=s.ilcm(*[v.q for v in w]);w=w*den;z=V*w;dw=D*w;sw=S*w
 ck('native image witness',Pi*z==s.zeros(m,1))
 ck('zero constraint and nonzero residual',dw==s.zeros(m,1)and sw!=s.zeros(m,1))
 ck('imaginary carrier closed',all(M.bit_count()%4 in(0,3)for b in basis for a,M in b))
 ck('native constraint independently zero',native(Pi*coord(act(1,native(z))))=={})
 first=coord(act(1,native(z)));second=coord(act(1,native(G*first)))
 ck('native residual reconstructed',native(Pi*second)==native(sw))
 out.update(witness_image_coordinates=[str(x)for x in w],witness_module_coordinates=[str(x)for x in z],witness_native=ser(native(z)),D_w=[str(x)for x in dw],S_w=[str(x)for x in sw],residual_native=ser(native(sw)))
else:
 # Solve every row of F D=S exactly, choose all free parameters zero.
 rows=[]
 for j in range(S.rows):
  sol,params=D.T.gauss_jordan_solve(S[j,:].T);sol=sol.subs({p:0 for p in params});rows.append(list(sol))
 F=s.Matrix(rows);ck('factorization certificate',F*D==S);out['F']=mat(F)
prior=json.loads((ROOT/'lab/process/d2-normal-prolongation-certificates.json').read_text())
seedcoord=coord({(2,0):s.Integer(1)})
ck('prior native residual reproduced',ser(native(Pi*B*G*B*seedcoord))==prior['witness']['residual'])
# Generic wrong implication control: a nonzero S is not a no-factor certificate.
d=s.Matrix([[1,0]]);ss=s.Matrix([[2,0]]);ck('nonzero residual can factor',ss==2*d and ss!=s.zeros(1,2))
files=['lab/process/d2-normal-prolongation-certificates.json','tests/program-focus/d2_normal_prolongation_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-normal-prolongation-2026-12-19.md','lab/process/d2-constraint-factor-preregistration-2026-12-19.json']
out.update(checks=checks,checks_passed=len(checks),owner_hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files},scope='One native closed module/covector; no enlarged normal-form or analytic-existence verdict')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();assert args.write or args.verify;path=ROOT/'lab/process/d2-constraint-factor-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps({k:v for k,v in out.items()if k not in('basis','normal_matrix','tangent_matrix','D','S','owner_hashes')},indent=2))
