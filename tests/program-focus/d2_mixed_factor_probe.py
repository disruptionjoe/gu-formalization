#!/usr/bin/env python3
"""Exact mixed-sign native principal factorization on one closed module."""
from pathlib import Path
import argparse,ast,hashlib,json,sys
from functools import lru_cache
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2];source=ROOT/'tests/program-focus/d2_normal_prolongation_probe.py'
nodes=[x for x in ast.parse(source.read_text()).body if isinstance(x,ast.FunctionDef)and x.name in{'cp','act'}]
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
 for j in (0,1,10):applications+=1;assert applications<=384;add(act(j,basis[pos]))
 pos+=1
m=len(basis);closure_apps=applications
def coord(v):
 rem,c=reduce(v);assert not rem;return s.Matrix(c)
mats={j:s.Matrix.hstack(*(coord(act(j,b))for b in basis))for j in (0,1,10)};applications+=3*m;assert applications<=384
A=mats[0];B=mats[1];C=mats[10];N=A.nullspace();R=A.columnspace();nk=len(N);nr=len(R);U=s.Matrix.hstack(*(N+R));ck('semisimple normal module',U.det()!=0);Ui=U.inv();V=s.Matrix.hstack(*R);K=s.Matrix.hstack(*N);Pi=U*s.diag(*([1]*nk+[0]*nr))*Ui;G=(A+Pi).inv()-Pi;Kcoord=Ui[:nk,:]
ck('normal projector',Pi*Pi==Pi and A*Pi==s.zeros(m)and Pi*A==s.zeros(m))
ck('normal group inverse',A*G==s.eye(m)-Pi and G*A==s.eye(m)-Pi and G*Pi==s.zeros(m))
ck('native imaginary module',all(M.bit_count()%4 in(0,3)for b in basis for a,M in b))
ck('kernel square cancellation positive',Pi*B*G*B*Pi==s.zeros(m))
ck('kernel square cancellation negative',Pi*C*G*C*Pi==s.zeros(m))
ck('kernel mixed cancellation',Pi*(B*G*C+C*G*B)*Pi==s.zeros(m))
D1=Kcoord*B*V;D2=Kcoord*C*V;S11=Kcoord*B*G*B*V;S22=Kcoord*C*G*C*V;S12=Kcoord*(B*G*C+C*G*B)*V
L=D1.T.row_join(s.zeros(nr,nk)).col_join(s.zeros(nr,nk).row_join(D2.T)).col_join(D2.T.row_join(D1.T))
RHS=S11.T.col_join(S22.T).col_join(S12.T)
rank=L.rank();aug=L.row_join(RHS).rank();status='ESTABLISHED'if rank==aug else'RULED OUT'
def mat(x):return [[str(v)for v in row]for row in x.tolist()]
def ser(v):return [[a,M,str(c)]for (a,M),c in sorted(v.items())if c]
out=dict(id='d2-mixed-factor-2026-12-19',status=status,module_dimension=m,kernel_dimension=nk,image_dimension=nr,closure_symbol_applications=closure_apps,symbol_applications=applications,basis=[ser(b)for b in basis],normal_matrix=mat(A),positive_matrix=mat(B),negative_matrix=mat(C),kernel_basis=mat(K),image_basis=mat(V),D1=mat(D1),D10=mat(D2),S11=mat(S11),S1010=mat(S22),S1_10=mat(S12),compatibility_matrix=mat(L),compatibility_rhs=mat(RHS),compatibility_rank=rank,augmented_rank=aug)
if status=='ESTABLISHED':
 sol,params=L.gauss_jordan_solve(RHS);sol=sol.subs({p:0 for p in params});F1=sol[:nk,:].T;F2=sol[nk:,:].T
 ck('positive square factor',F1*D1==S11);ck('negative square factor',F2*D2==S22);ck('mixed factor',F1*D2+F2*D1==S12)
 for x,y in ((1,1),(1,-1),(2,1),(1,2)):
  P=x*B+y*C;ck(f'full plane control {x},{y}',(x*F1+y*F2)*(x*D1+y*D2)==Kcoord*P*G*P*V)
 out.update(F1=mat(F1),F10=mat(F2),homogeneous_parameter_dimension_per_output=2*nk-rank)
else:
 found=None
 for v in L.T.nullspace():
  bad=v.T*RHS
  if bad!=s.zeros(1,nk):found=(v,bad);break
 assert found is not None;v,bad=found;ck('exact left null incompatibility',v.T*L==s.zeros(1,2*nk)and bad!=s.zeros(1,nk));out.update(left_null=[str(z)for z in v],incompatibility=[str(z)for z in bad])
# Authenticate separate-axis compatibility and the preregistered null/nonnull controls.
iso=[]
for label,d,z in [('positive',D1,S11),('negative',D2,S22)]:
 sol,params=d.T.gauss_jordan_solve(z.T);f=sol.subs({p:0 for p in params}).T
 ck(label+' isolated factor',f*d==z);iso.append(dict(direction=label,rank=d.rank(),stacked_rank=d.col_join(z).rank(),factor=mat(f)))
out['isolated_axes']=iso
plane=[]
for x,y in ((1,1),(1,-1),(2,1),(1,2)):
 d=x*D1+y*D2;z=x*x*S11+y*y*S22+x*y*S12;rr=d.rank();rz=d.col_join(z).rank();row=dict(covector=[x,y],squared_norm=x*x-y*y,rank=rr,stacked_rank=rz)
 if rz>rr:
  w=next(w for w in d.nullspace()if z*w!=s.zeros(nk,1));w=w*s.ilcm(*[v.q for v in w]);ck(f'plane kernel witness {x},{y}',d*w==s.zeros(nk,1)and z*w!=s.zeros(nk,1))
  row.update(image_coordinates=[str(v)for v in w],module_coordinates=[str(v)for v in V*w],constraint=[str(v)for v in d*w],residual_kernel_coordinates=[str(v)for v in z*w])
 else:ck(f'plane kernel inclusion {x},{y}',rr==rz)
 plane.append(row)
out['plane_controls']=plane
# Square tests alone do not imply mixed identity: independent abstract control.
d1=s.Matrix([[1,0]]);d2=s.Matrix([[0,1]]);f1=s.Matrix([[1]]);f2=s.Matrix([[2]])
ck('mixed condition independent of squares',f1*d2+f2*d1!=s.zeros(1,2))
files=['tests/program-focus/d2_normal_prolongation_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-constraint-factor-2026-12-19.md','lab/process/d2-mixed-factor-preregistration-2026-12-19.json']
out.update(checks=checks,checks_passed=len(checks),owner_hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files},scope='One native mixed-sign principal plane; no full lower-coefficient or solution-domain claim')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();assert args.write or args.verify;path=ROOT/'lab/process/d2-mixed-factor-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps({k:out[k]for k in ['status','module_dimension','kernel_dimension','image_dimension','symbol_applications','compatibility_rank','augmented_rank','checks_passed']},indent=2))
