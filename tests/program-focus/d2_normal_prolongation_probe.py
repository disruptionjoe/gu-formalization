#!/usr/bin/env python3
"""Bounded exact native symbol probes for differentiated-constraint order."""
from pathlib import Path
import argparse,ast,json,hashlib,sys
from functools import lru_cache
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2];checks=[];block_count=0
source=ROOT/'tests/program-focus/boundary_admission_wave_probe.py'
fn=next(x for x in ast.walk(ast.parse(source.read_text()))if isinstance(x,ast.FunctionDef)and x.name=='block')
ns={'s':s,'cmul':cmul};exec(compile(ast.Module(body=[fn],type_ignores=[]),str(source),'exec'),ns);block=ns['block']
n=14;eta=(-1,)+(1,)*9+(-1,)*4
@lru_cache(None)
def cp(u,v):return cmul(u,v,eta)
def act(j,w):
 out={}
 for (b,M),v in w.items():
  if b==j:continue
  for a in range(n):
   if a in(b,j):continue
   c,g=cp(1<<a,1<<j);d,g=cp(g,1<<b);u,N=cp(g,M);uu,NN=cp(M,g);assert N==NN
   z=-eta[j]*eta[b]*c*d*(u+uu)*v
   if z:out[a,N]=out.get((a,N),0)+z
 return {k:s.simplify(v)for k,v in out.items()if v}
@lru_cache(None)
def info(S):
 global block_count
 P,keys=block(n,eta,0,S);N=P.nullspace();R=P.columnspace();U=s.Matrix.hstack(*(N+R));Pi=U*s.diag(*([1]*len(N)+[0]*len(R)))*U.inv();G=(P+Pi).inv()-Pi
 assert Pi*Pi==Pi and P*Pi==s.zeros(P.rows)and Pi*P==s.zeros(P.rows)
 assert P*G==s.eye(P.rows)-Pi and G*P==s.eye(P.rows)-Pi and G*Pi==s.zeros(P.rows)
 block_count+=1
 return keys,{k:i for i,k in enumerate(keys)},Pi,G

def apply(kind,w):
 out={k:v for k,v in w.items()if k[0]==0}if kind=='Pi'else {};groups={}
 for (a,M),v in w.items():
  if a==0:continue
  S=(M^(1<<a))&~1;keys,idx,Pi,G=info(S);groups.setdefault(S,s.zeros(len(keys),1))[idx[a,M]]+=v
 for S,col in groups.items():
  keys,idx,Pi,G=info(S);z=(Pi if kind=='Pi'else G)*col
  out.update({keys[i]:z[i]for i in range(len(keys))if z[i]})
 return out

def sub(a,b):return {k:s.simplify(a.get(k,0)-b.get(k,0))for k in a.keys()|b.keys()if s.simplify(a.get(k,0)-b.get(k,0))}
def serial(w):return [[a,M,str(v)]for (a,M),v in sorted(w.items())if v]
def ck(name,v):assert bool(v),name;checks.append(name)
found=None;tested=0
for j in (1,4):
 for b in range(n):
  for M in (0,7,14,28):
   seed={(b,M):s.Integer(1)};r=sub(seed,apply('Pi',seed));tested+=1
   if not r:continue
   dr=apply('Pi',act(j,r));mid=apply('G',act(j,r));res=apply('Pi',act(j,mid))
   if res:
    found=dict(tangent=j,seed=[b,M],r=r,D_r=dr,residual=res);break
  if found:break
 if found:break
ck('fixed seed budget',tested<=112)
ck('native remaining quadratic witness',found is not None)
r=found['r'];j=found['tangent'];dr=found['D_r'];res=found['residual']
ck('normal image input',not apply('Pi',r))
ck('native imaginary carrier',all(M.bit_count()%4 in(0,3)for a,M in r))
ck('output in kernel',apply('Pi',res)==res and not act(0,res))
ck('kernel quadratic cancellation on intermediate',not apply('Pi',act(j,apply('G',act(j,dr)))))
# These are a conditional stronger test, not assumed in outcome criterion.
factor_obstruction=not dr
if factor_obstruction:ck('zero constraint symbol but nonzero residual',not dr and bool(res))
# Exact actual-coefficient differentiation identity on a small descriptor control.
t,x=s.symbols('t x',real=True);q=s.Function('q')(t,x);rfun=s.Function('r')(t,x)
C=1+t+x*x;D=lambda v:s.diff(v,x)+x*v;B=lambda v:2*s.diff(v,x)+t*v;E=lambda v:3*s.diff(v,x)+x*v;A=1+t*t
rt=-(E(rfun)+B(q))/A
qt=-(s.diff(C,t)*q+D(rt))/C
ck('differentiated constraint identity',s.simplify(C*qt+s.diff(C,t)*q+D(rt))==0)
ck('differentiated C term not optional',s.simplify(C*(-D(rt)/C)+s.diff(C,t)*q+D(rt))!=0)
ck('evolution sign control',s.simplify(A*rt+E(rfun)+B(q))==0)
ck('wrong evolution sign rejected',s.simplify(A*(-rt)+E(rfun)+B(q))!=0)
files=['tests/program-focus/boundary_admission_wave_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md','explorations/conditional-build/d2-reduced-symbol-2026-12-16.md','explorations/conditional-build/d2-variable-jets-2026-12-19.md','lab/process/d2-normal-prolongation-preregistration-2026-12-19.json']
out=dict(id='d2-normal-prolongation-2026-12-19',checks_passed=len(checks),checks=checks,native_seed_tests=tested,exact_blocks_checked=block_count,witness={k:serial(v)if isinstance(v,dict)else v for k,v in found.items()},factorization_obstruction=factor_obstruction,scope='Native principal order only; actual analytic existence and enlarged prolongation UNDETERMINED',owner_hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files})
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();assert args.write or args.verify;path=ROOT/'lab/process/d2-normal-prolongation-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps(out,indent=2))
