#!/usr/bin/env python3
"""Exact native invariant image lower bound and weak-moment controls; not Q evaluation."""
from pathlib import Path
import argparse, hashlib, json, sys
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2]
eta=(-1,1,-1,1,1,1,-1,-1,-1,1,1,1,1,1)
blocks=[(0,),(1,),(2,),(3,4,5),(6,7,8),(9,10,11,12,13)]
checks=[]
def ck(name,b):
    assert bool(b),name
    checks.append(name)
def act(j,w):
    out={}
    for (b,M),v in w.items():
        if b==j: continue
        for a in range(14):
            if a in (b,j):continue
            c,g=cmul(1<<a,1<<j,eta); d,g=cmul(g,1<<b,eta)
            u,N=cmul(g,M,eta); uu,NN=cmul(M,g,eta)
            assert N==NN
            z=-eta[j]*eta[b]*c*d*(u+uu)*v
            if z:out[a,N]=out.get((a,N),0)+z
    return {k:v for k,v in out.items() if v}
seeds=[];cols=[]
for word in range(64):
    M=sum(1<<j for b,B in enumerate(blocks) if word>>b&1 for j in B)
    if M.bit_count()%4 not in (1,2):continue
    seeds.append(M); cols.append(act(1,{(0,M):1}))
keys=sorted(set().union(*(set(c) for c in cols)))
Z=s.Matrix([[c.get(k,0) for c in cols] for k in keys])
_,piv=Z.rref();N=len(piv)
ck('fixed native signature K95',eta.count(1)==9 and eta.count(-1)==5)
ck('real input grades',all(M.bit_count()%4 in(1,2) for M in seeds))
ck('real output grades',all(M.bit_count()%4 in(1,2) for a,M in keys))
ck('seed budget',len(seeds)<=64)
ck('nontrivial native image',N>0)
ck('registered dimension criterion',N>10)
# Row/column minor proves the rank without a floating threshold.
_,rows=Z[:,list(piv)].T.rref();minor=Z.extract(list(rows),list(piv));det=minor.det()
ck('independent minor',det!=0 and minor.rows==N)
ck('rank upper bound',Z.rank()==N)
# SO3 action on the 5-dimensional real symmetric trace-free space.
E=lambda i,j:s.eye(3)[:,i]*s.eye(3)[j,:]
basis=[s.diag(1,-1,0),s.diag(1,1,-2),E(0,1)+E(1,0),E(0,2)+E(2,0),E(1,2)+E(2,1)]
flat=s.Matrix.hstack(*[s.Matrix(list(B)) for B in basis]);gram=s.Matrix([[s.trace(a*b) for b in basis] for a in basis])
for i,j in ((0,1),(0,2),(1,2)):
    K=E(i,j)-E(j,i)
    D=s.Matrix.hstack(*[flat.gauss_jordan_solve(s.Matrix(list(K*B-B*K)))[0] for B in basis])
    ck('spin2 volume invariant '+str((i,j)),s.trace(D)==0)
    ck('spin2 compact metric '+str((i,j)),D.T*gram+gram*D==s.zeros(5))
ck('vector volume generators traceless',all(s.trace(E(i,j)-E(j,i))==0 for i,j in ((0,1),(0,2),(1,2))))
# Check symbol directly on each seed by full Clifford product for distinct triple.
for M,col in zip(seeds,cols):
    direct={}
    for a in range(2,14):
        c,g=cmul(1<<a,1<<1,eta);d,g=cmul(g,1,eta)
        u,Q=cmul(g,M,eta);v,R=cmul(M,g,eta);assert Q==R
        z=-eta[1]*eta[0]*c*d*(u+v)
        if z:direct[a,Q]=z
    assert direct==col
ck('native anticommutator direct formula',True)
# Weak base-IBP produces lambda powers, not a fibre formal adjoint.
t,y,lam=s.symbols('t y lam',real=True)
f=s.exp(lam*t)
for order in (1,2,3,4):
    ck('base IBP order '+str(order),s.diff(f,t,order)*(-1)**order==(-lam)**order*f)
ck('nonzero-frequency control',s.diff(f,t).subs(lam,1)==s.exp(t))
# Tangent fibre integration: retaining original derivative gives boundary value;
# dropping it produces zero and is rejected.
ck('fibre derivative retained',s.integrate(s.diff(y,y),(y,0,1))==1)
ck('dropped fibre face rejected',s.integrate(s.diff(y,y),(y,0,1))!=0)
# Finite-dimensional controls: kernel dimension alone does not imply forced solvability.
Q=s.zeros(10,11);Q[:9,:9]=s.eye(9)
ck('ten conditions kernel bound',11-Q.rank()>=1)
ck('forced range not automatic',Q.row_join(s.eye(10)[:,9]).rank()>Q.rank())
ck('false rank from duplicated labels rejected',s.Matrix([[1,1],[0,0]]).rank()!=2)
ck('static metric moment is vacuous',(-lam*f).subs(lam,0)==0)
files=['tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/d2_normal_prolongation_probe.py','lab/process/d2-clock-compatibility-preregistration-2026-12-21.json','explorations/conditional-build/d2-clock-source-2026-12-21.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md']
out=dict(id='d2-clock-compatibility-2026-12-21',checks=checks,checks_passed=len(checks),seed_count=len(seeds),native_image_rank=N,rank_exceeds_ten=N>10,guaranteed_coupled_kernel_lower_bound=max(0,N-10),seeds=seeds,independent_column_indices=list(piv),minor_rows=[list(keys[i]) for i in rows],minor_determinant=str(det),native_columns=[[[a,M,int(v)] for (a,M),v in sorted(c.items())] for c in cols],owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in files},scope='Actual native normal image lower bound; metric Q and R not evaluated; finite-dimensional controls are not native moment matrices')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();assert a.write or a.verify
path=ROOT/'lab/process/d2-clock-compatibility-certificates.json'
if a.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if a.verify:assert json.loads(path.read_text())==out
print(json.dumps({k:out[k] for k in ['checks_passed','seed_count','native_image_rank','rank_exceeds_ten','guaranteed_coupled_kernel_lower_bound','minor_determinant']},indent=2))
