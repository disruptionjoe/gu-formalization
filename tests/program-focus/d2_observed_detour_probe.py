#!/usr/bin/env python3
"""Exact observed literal-connection YM coefficient; no geometry/PDE solver.

--verify is read-only and fails on changed input hashes or certificate contents.
Two algebra implementations: bit-blade multiplication and adjacent word sorting.
The geometric pullback and analytic-germ argument are written proofs in the owner.
"""
from pathlib import Path
from fractions import Fraction as Q
import argparse, hashlib, json
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-observed-detour-certificates.json'
ETA=(-1,1,1,1)

def add(*xs):
    r={}
    for x in xs:
        for k,v in x.items():r[k]=r.get(k,Q(0))+v
    return {k:v for k,v in r.items()if v}
def scale(x,c):return {k:v*c for k,v in x.items()if v*c}
def blade(a,b):
    c=Q((-1)**sum((b&((1<<i)-1)).bit_count() for i in range(4)if a>>i&1))
    for i in range(4):
        if (a&b)>>i&1:c*=ETA[i]
    return a^b,c
def word(a,b):
    w=[i for i in range(4)if a>>i&1]+[i for i in range(4)if b>>i&1];c=Q(1)
    while True:
        change=False
        for j in range(len(w)-1):
            if w[j]>w[j+1]:w[j],w[j+1]=w[j+1],w[j];c=-c;change=True;break
            if w[j]==w[j+1]:c*=ETA[w[j]];del w[j:j+2];change=True;break
        if not change:break
    return sum(1<<i for i in w),c
def mul(a,b,product=blade):
    r={}
    for i,v in a.items():
        for j,w in b.items():
            k,s=product(i,j);r[k]=r.get(k,Q(0))+v*w*s
    return {k:v for k,v in r.items()if v}
def comm(a,b,product=blade):return add(mul(a,b,product),scale(mul(b,a,product),-1))
def current(A,product=blade,raise_index=True):
    return [scale(add(*(scale(comm(A[m],comm(A[m],A[n],product),product),ETA[m] if raise_index else 1)for m in range(4))),-1)for n in range(4)]
def run():
    checks=[]
    def check(name,condition):
        assert condition,name;checks.append(name)
    g=[{1<<i:Q(1)}for i in range(4)];one={0:Q(1)};a=Q(21,4)
    for i in range(16):
        for j in range(16):check(f'word-product-{i}-{j}',blade(i,j)==word(i,j))
    for i in range(4):
        for j in range(4):
            anti=add(mul(g[i],g[j]),mul(g[j],g[i]));check(f'Clifford-{i}-{j}',anti==(scale(one,2*ETA[i])if i==j else {}))
    A=[scale(x,a)for x in g];J=current(A)
    for i in range(4):
        check(f'current-{i}',J[i]==scale(g[i],-12*a**3))
        check(f'word-current-{i}',J[i]==current(A,word)[i])
        check(f'nonzero-invertible-leading-{i}',mul(J[i],J[i])==scale(one,144*a**6*ETA[i]))
    check('zero-connection',current([{}for _ in range(4)])==[{}for _ in range(4)])
    check('commuting-connection',current([scale(g[0],Q(i+1))for i in range(4)])==[{}for _ in range(4)])
    check('index-raising-mutation-detected',current(A,raise_index=False)!=J)
    check('sign-mutation-detected',[scale(x,-1)for x in J]!=J)
    check('coefficient-mutation-detected',current([scale(x,Q(21,5))for x in g])!=J)
    check('abelianized-product-mutation-detected',J!=[{}for _ in range(4)])
    deps=['tests/program-focus/d2_observed_detour_probe.py','lab/process/d2-observed-detour-preregistration-2026-12-12.json','explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','explorations/conditional-build/source-chimeric-trace-compatibility-2026-11-13.md','explorations/conditional-build/selected-k77-local-twistor-bach-detour-composition-gate-2026-08-14.md']
    return {'outcome':'RULED OUT','scope':'Literal observed D2 connection generic detour closure on punctured small-h own-wedge stationary germ only','convention':'F_mu,nu=[A_mu,A_nu]; (delta_D F)_nu=-sum eta_mu[A_mu,F_mu,nu]','a':str(a),'leading_h_power':3,'coefficient_per_gamma_nu':str(-12*a**3),'current':[{str(k):str(v)for k,v in x.items()}for x in J],'checks':len(checks),'check_names':checks,'dependencies':{x:hashlib.sha256((ROOT/x).read_bytes()).hexdigest()for x in deps},'proof_ceiling':'Finite algebra certificate only; split-pullback and analytic remainder are written arguments, no numeric h radius, kappa12, twistor adapter or positive physical-current claim.'}
def main():
    p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
    if a.verify:assert json.loads(OUT.read_text())==d,'certificate or input hash mismatch'
    else:OUT.write_text(json.dumps(d,indent=2)+'\n')
    print(json.dumps({k:d[k]for k in ['outcome','checks','leading_h_power','coefficient_per_gamma_nu']}))
if __name__=='__main__':main()
