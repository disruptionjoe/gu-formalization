#!/usr/bin/env python3
"""Independent exact replay of the held local Gram/symbol keystone.

Standard library only. No original probe, Clifford matrix, inverse or basis is
imported. --verify never writes; missing/changed inputs or mismatches fail.
This does not certify source selection, lower terms, analytic PDEs or domains.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import argparse, hashlib, json
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/keystone-independent-check.json'
D=14
ETA=[-1,1,1,1]
I={0:F(1)}

def add(*terms):
    z={}
    for t in terms:
        for b,c in t.items(): z[b]=z.get(b,F(0))+c
    return {b:c for b,c in z.items() if c}

def scale(t,c): return {b:v*c for b,v in t.items() if v*c}

def gram(v,w,alpha=F(1,2)):
    return sum(F(ETA[i]*ETA[j])*v[i][j]*w[j][i] for i in range(4) for j in range(4))-alpha*sum(ETA[i]*v[i][i] for i in range(4))*sum(ETA[i]*w[i][i] for i in range(4))

def diag(v):return [[F(v[i]) if i==j else F(0) for j in range(4)]for i in range(4)]
def sym(i,j):
    a=diag([0]*4);a[i][j]=a[j][i]=F(1);return a

def rank(a):
    a=[row[:]for row in a];p=0
    for j in range(len(a[0])):
        k=next((i for i in range(p,len(a)) if a[i][j]),None)
        if k is None:continue
        a[p],a[k]=a[k],a[p];a[p]=[x/a[p][j]for x in a[p]]
        for i in range(len(a)):
            if i!=p:
                c=a[i][j];a[i]=[x-c*y for x,y in zip(a[i],a[p])]
        p+=1
        if p==len(a):break
    return p

def vertical():
    raw=[sym(i,j)for i in range(4)for j in range(i,4)]
    normal=[sym(1,2),sym(1,3),sym(2,3),diag([0,1,-1,0]),diag([0,1,1,-2]),diag([3,1,1,1]),sym(0,1),sym(0,2),sym(0,3),diag(ETA)]
    rawg=[[gram(v,w)for w in raw]for v in raw]
    g=[[gram(v,w)for w in normal]for v in normal]
    # Coordinates in the raw symmetric-matrix basis, independently check congruence.
    coords=[[v[i][j]for i in range(4)for j in range(i,4)]for v in normal]
    return rawg,g,coords,normal

def algebra(signs):
    @lru_cache(None)
    def blade(a,b):
        sign=F(-1 if sum((b&((1<<i)-1)).bit_count()for i in range(D)if a>>i&1)%2 else 1)
        for i in range(D):
            if (a&b)>>i&1:sign*=signs[i]
        return a^b,sign
    def mul(a,b):
        out={}
        for i,c in a.items():
            for j,e in b.items():
                k,s=blade(i,j);out[k]=out.get(k,F(0))+c*e*s
        return {k:v for k,v in out.items()if v}
    gam=[{1<<i:F(1)}for i in range(D)]
    up=[scale(gam[i],1/signs[i])for i in range(D)]
    def insert(op,a,c,val):
        for b,v in val.items():
            k=(a,c,b);op[k]=op.get(k,F(0))+v
    def raw(j,sw=1,se=-F(11,12),closed=False):
        op={};slash=up[j]
        for c in range(D+1):
            # Exterior definition: F_ba = xi_b zeta_a - xi_a zeta_b.
            Cs=[add(slash if a==c else {},scale(up[c],-1)if a==j and c<D else {})for a in range(D)]
            tr=add(*(mul(up[a],Cs[a])for a in range(D)))
            for a in range(D):
                val=add(Cs[a],scale(mul(gam[a],tr),-F(1,2)),I if a==j and c==D else {})
                if closed and c<D:
                    val=add(slash if a==c else {},scale(up[c],-1)if a==j else {},scale(gam[a],-1/signs[j])if c==j else {},mul(gam[a],mul(slash,up[c])))
                insert(op,a,c,val)
            val=scale(I,F(sw)/signs[j])if c==j else scale(slash,se)if c==D else {}
            insert(op,D,c,val)
        return {k:v for k,v in op.items()if v}
    def compose(a,b):
        rows={};out={}
        for (i,j,m),v in b.items():rows.setdefault(i,[]).append((j,m,v))
        for (i,k,m),v in a.items():
            for j,n,w in rows.get(k,[]):
                p,s=blade(m,n);key=(i,j,p);out[key]=out.get(key,F(0))+v*w*s
        return {k:v for k,v in out.items()if v}
    def inverse0():
        op={};r=F(11,12)
        # Eliminating the raw time symbol gives nu=w0, zeta0=r gamma0 w0-v,
        # zeta_i=gamma0 w_i-gamma_i sum_(c>0)(gamma^c gamma0 w_c)/(D-2).
        for c in range(D+1):
            insert(op,D,c,I if c==0 else {})
            insert(op,0,c,scale(gam[0],r)if c==0 else scale(I,-1)if c==D else {})
            z=mul(up[c],gam[0])if 0<c<D else {}
            for a in range(1,D):insert(op,a,c,add(gam[0]if a==c else {},scale(mul(gam[a],z),-F(1,D-2))))
        return {k:v for k,v in op.items()if v}
    return mul,gam,raw,compose,inverse0

def run():
    checks=[]
    def ck(name,condition):
        if not condition:raise AssertionError(name)
        checks.append(name)
    rawg,g,c,basis=vertical();ds=[g[i][i]for i in range(10)]
    ck('basis invertible',rank(c)==10)
    ck('Gram congruence',all(g[i][j]==sum(c[i][a]*rawg[a][b]*c[j][b]for a in range(10)for b in range(10))for i in range(10)for j in range(10)))
    ck('normal Gram diagonal',all(not g[i][j]for i in range(10)for j in range(10)if i!=j))
    ck('normal slots',ds==list(map(F,[2,2,2,2,6,12,-2,-2,-2,-4])))
    ck('fibre inertia6/4',sum(x>0 for x in ds)==6 and sum(x<0 for x in ds)==4)
    signs=list(map(F,ETA))+ds
    ck('ambient inertia9/5',sum(x>0 for x in signs)==9 and sum(x<0 for x in signs)==5)
    mul,gam,raw,compose,inv=algebra(signs);identity={(i,i,0):F(1)for i in range(D+1)}
    for i in range(D):
        for j in range(D):ck(f'Clifford {i},{j}',add(mul(gam[i],gam[j]),mul(gam[j],gam[i]))==(scale(I,2*signs[i])if i==j else {}))
    for j in range(D):ck(f'exterior versus closed raw {j}',raw(j)==raw(j,closed=True))
    ti=inv();ck('left time inverse',compose(ti,raw(0))==identity);ck('right time inverse',compose(raw(0),ti)==identity)
    negatives={}
    for j in range(1,D):
        n=scale(compose(ti,raw(j)),-1);square=compose(n,n)
        ck(f'normalized square {j}',square==scale(identity,1/signs[j]))
        if signs[j]<0:negatives['full:'+str(j)]=str(1/signs[j])
    # Final comparison oracle only: never used in reconstruction above.
    oracle=json.loads((ROOT/'lab/process/coupled-local-tangency-certificates.json').read_text())['negative_squares']
    ck('old finite result agrees',{k:v for k,v in oracle.items()if k.startswith('full:')}==negatives)
    ck('wrong trace reversal detected',gram(basis[-1],basis[-1],-F(1,2))!=ds[-1])
    ck('wrong SW sign detected',compose(ti,raw(0,sw=-1))!=identity)
    ck('wrong SE coefficient detected',compose(ti,raw(0,se=-1))!=identity)
    n=scale(compose(ti,raw(13)),-1)
    ck('wrong expected square detected',compose(n,n)!=scale(identity,F(1,4)))
    deps=['tests/program-focus/keystone_independent_check.py','lab/process/keystone-check-criteria-2026-12-12.json','explorations/conditional-build/d2-common-functional-2026-12-08.md','lab/process/d2-common-functional-preregistration.json','lab/process/coupled-local-tangency-certificates.json','lab/sources/signature-rationale-build-branch-source-reinspection-2026-08-08.md']
    return {'status':'ESTABLISHED','scope':'Independent exact replay of existing local finite identities only; no SOURCE or physical-domain conclusion','checks':len(checks),'check_names':checks,'vertical_gram_diagonal':list(map(str,ds)),'ambient_signature':[9,5],'negative_squares':negatives,'independence':'New standard-library implementation; no original probe imports. Shared declared equations, premises, Python runtime and agent author; not an external scientific replication.','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);m=parser.add_mutually_exclusive_group(required=True);m.add_argument('--write',action='store_true');m.add_argument('--verify',action='store_true');args=parser.parse_args()
    if args.verify:
        old=json.loads(OUT.read_text())
        for p,h in old['dependencies'].items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h,'changed input: '+p
    data=run()
    if args.write:OUT.write_text(json.dumps(data,indent=2)+'\n')
    else:assert data==old,'independent certificate mismatch'
    print(json.dumps({k:data[k]for k in ['status','checks','ambient_signature','negative_squares']}))
