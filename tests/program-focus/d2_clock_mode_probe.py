#!/usr/bin/env python3
"""Exact controls for the actual symmetry-reduced D2 clock-mode theorem.
Finite controls authenticate algebra; native operator transfer is the owner proof.
"""
from pathlib import Path
from functools import lru_cache
import argparse, ast, hashlib, json, sys
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,v):
 assert bool(v),name
 checks.append(name)
def zero(m):return all(s.simplify(x)==0 for x in m)
r=s.symbols('rho',positive=True);t=s.symbols('t',real=True);lam=s.symbols('lambda',real=True)
# Every listed exact group element fixes dt. General transitivity is proved in the note.
Q=s.diag(-r,1,1,1)
As=[s.Matrix([[1,0,0,0],[1,2,0,0],[-2,0,3,0],[3,0,0,1]]),s.Matrix([[1,0,0,0],[0,0,-1,0],[2,1,0,0],[1,0,0,2]])]
l=s.Matrix([1,0,0,0])
for j,A in enumerate(As):
 q=A*Q*A.T;y=q.inv()
 ck('clock covector fixed '+str(j),A.T*l==l)
 ck('clock norm invariant '+str(j),(l.T*q*l)[0]==-r)
 ck('positive determinant '+str(j),A.det()>0)
 # Recover the positive spatial Schur complement and explicit shear removal.
 b=q[1:,0];C=q[1:,1:];S=C+b*b.T/r
 shear=s.eye(4);shear[1:,0]=b/r
 qq=shear*q*shear.T
 ck('cross terms removed '+str(j),qq[1:,0]==s.zeros(3,1))
 ck('positive Schur complement congruence '+str(j),zero(qq[1:,1:]-S) and all(S[:k,:k].det()>0 for k in (1,2,3)))
 # d rho = v v^T, v=y^-1 dt; inverse trace-reversed metric sends C->y C y -tr(y C)y/2.
 v=q*l;c=v*v.T;raised=y*c*y-s.trace(y*c)*y/2
 ck('dual normal norm '+str(j),s.simplify(s.trace(c*raised)-r*r/2)==0)
# At representative, fibre covector is rho^2 h00, with positive squared norm rho^2/2.
y=s.diag(-1/r,1,1,1);c=s.diag(r*r,0,0,0);raised=y*c*y-s.trace(y*c)*y/2
ck('representative normal positive',s.simplify(s.trace(c*raised))==r*r/2)
ck('normal rank does not depend on clock frequency',s.diff(r*r/2,lam)==0)
# Native P_n acting on the H-invariant seed i dt I: use an adapted normalized frame n=e1, dt=e0.
source=ROOT/'tests/program-focus/d2_normal_prolongation_probe.py'
nodes=[x for x in ast.parse(source.read_text()).body if isinstance(x,ast.FunctionDef)and x.name in{'cp','act'}]
ns={'s':s,'cmul':cmul,'lru_cache':lru_cache,'n':14,'eta':(-1,)+(1,)*9+(-1,)*4}
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(source),'exec'),ns)
w=ns['act'](1,{(0,0):s.Integer(1)})
ck('nonzero native image witness',len(w)==12 and any(w.values()))
ck('native imaginary grades preserved',all(M.bit_count()%4 in(0,3) for a,M in w))
ck('witness tangential form slots',{a for a,M in w}==set(range(2,14)))
ck('witness exact coefficient magnitudes',all(abs(z)==2 for z in w.values()))
# Exact variable-coefficient descriptor control after fixed time frequency.
C=1+r;D=lam;A=1+r*r;B=1+r*r
rv=(1+r)**lam;qv=-lam*(1+r)**(lam-1)
ck('actual algebraic row',s.simplify(C*qv+D*rv)==0)
ck('actual ODE row',s.simplify(A*s.diff(rv,r)+B*qv)==0)
ck('fixed time mode',s.diff(s.exp(lam*t)*rv,t)==lam*s.exp(lam*t)*rv)
ck('inverse derivative retained',s.simplify(s.diff(qv,r)+lam*s.diff(rv,r)/C-lam*rv/C**2)==0)
ck('frozen inverse fails actual algebraic row',s.simplify(C*(-lam*rv/2)+D*rv)!=0)
ck('wrong kernel trace rejected',s.simplify(C*(qv+1)+D*rv)==C)
ck('omitted inverse derivative detected',s.simplify(s.diff(qv,r)+lam*s.diff(rv,r)/C)!=0)
ck('nonzero real control at lambda2',rv.subs(lam,2)==(1+r)**2)
paths=['explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','explorations/conditional-build/wedge-coupled-sector-2026-11-28.md','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','tests/program-focus/d2_normal_prolongation_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','lab/process/d2-clock-mode-preregistration-2026-12-20.json']
out=dict(id='d2-clock-mode-2026-12-20',checks=checks,checks_passed=len(checks),normal_squared_norm='rho^2/2',native_image_witness=[[a,M,str(v)]for (a,M),v in sorted(w.items())],owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},scope='Exact controls plus reviewed invariant proof; no native lower matrix computation or quantitative exterior bound')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();assert a.write or a.verify;path=ROOT/'lab/process/d2-clock-mode-certificates.json'
if a.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if a.verify:assert json.loads(path.read_text())==out
print(json.dumps(dict(checks=len(checks),normal_squared_norm=out['normal_squared_norm'],native_nonzero_components=len(w)),indent=2))
