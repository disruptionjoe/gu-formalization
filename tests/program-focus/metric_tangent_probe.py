#!/usr/bin/env python3
"""Exact full10 symbol of constant-moment curvature-linear density.
No higher-derivative/full-native/physical-gauge conclusion.
"""
from pathlib import Path
from itertools import combinations_with_replacement
import sympy as s,json,hashlib,argparse
R=Path(__file__).resolve().parents[2];checks=[]
def eq(name,a,b):
 assert s.expand(a-b)==0,(name,s.factor(a-b));checks.append(name)
pairs=list(combinations_with_replacement(range(4),2));hs=s.symbols('h0:10');eta=[-1,1,1,1];h=s.zeros(4)
for(a,b),v in zip(pairs,hs):h[a,b]=h[b,a]=v
w,k=s.symbols('w k',real=True);kv=[w,k,0,0];ys=s.symbols('y0:10');Y=s.zeros(4)
for(a,b),v in zip(pairs,ys):Y[a,b]=Y[b,a]=v
G=lambda a,b,c:s.Rational(1,2)*eta[a]*(kv[b]*h[a,c]+kv[c]*h[a,b]-kv[a]*h[b,c])
L=s.expand(sum(Y[a,b]*(sum(G(c,c,d)*G(d,a,b)-G(c,b,d)*G(d,a,c) for c in range(4)for d in range(4)))for a in range(4)for b in range(4)))
M=s.hessian(L,hs);TT=s.zeros(10,1);TT[pairs.index((2,3))]=1;E=M*TT
m=s.symbols('m0:4');diag={ys[j]:m[a]if a==b else 0 for j,(a,b)in enumerate(pairs)};q=(m[2]+m[3]-m[1])*k**2-(m[0]+m[2]+m[3])*w**2
for i,pair in enumerate(pairs):eq('full integrated row '+str(pair),E[i].subs(diag),q if pair==(2,3)else 0)
qY=-Y[0,0]*w**2-2*Y[0,1]*w*k-Y[1,1]*k**2+(Y[2,2]+Y[3,3])*(k**2-w**2)
eq('local TT row',E[pairs.index((2,3))],qY)
eq('local lapse row',E[0],Y[2,3]*(k**2-w**2)/2)
for i in range(10):eq('null wave pointwise row '+str(pairs[i]),E[i].subs(w,k),-k**2*(Y[0,0]+2*Y[0,1]+Y[1,1])if pairs[i]==(2,3)else 0)
# Pi=eta is a transparent algebraic control, not selected native reference.
for i in range(10):eq('control on shell '+str(i),E[i].subs(diag).subs(dict(zip(m,eta))).subs(w,k),0)
# Nonzero local density at an arbitrarily close Lorentzian fibre point.
d=s.symbols('d',positive=True);witness={ys[j]:(eta[a] if a==b else 0)for j,(a,b)in enumerate(pairs)};witness[ys[0]]=-1-d
eq('nearby local residual',qY.subs(w,k).subs(witness),d*k**2)
eq('witness determinant',Y.det().subs(witness),-1-d)
# Vanishing on an open fibre requires every linear coefficient to vanish.
eq('y00 coefficient',s.diff(qY,Y[0,0]),-w**2)
eq('y11 coefficient',s.diff(qY,Y[1,1]),-k**2)
# Tensor plus polarization is a separate exact control under transverse isotropy.
plus=s.zeros(10,1);plus[pairs.index((2,2))]=1;plus[pairs.index((3,3))]=-1
Ep=M*plus
for i,pair in enumerate(pairs):
 expected=q/2 if pair==(2,2)else -q/2 if pair==(3,3)else s.S.Zero
 eq('plus integrated row '+str(pair),Ep[i].subs(diag).subs(m[3],m[2]),expected.subs(m[3],m[2]))
# Homogeneous off-shell coefficient agrees with the previously owned metric sector.
l,v1,v2,v3=s.symbols('l v1 v2 v3');hh={x:0 for x in hs};hh[hs[0]]=l
for i,v in enumerate([v1,v2,v3],1):hh[hs[pairs.index((i,i))]]=v
ms=s.symbols('ms');expected=-(m[0]+ms)*l*(v1+v2+v3)/4-m[0]*(v1*v1+v2*v2+v3*v3)/4+ms*((v1+v2+v3)**2/4-(v1*v1+v2*v2+v3*v3)/2)
eq('reuse homogeneous kinetic coefficient',L.subs(diag).subs({m[1]:ms,m[2]:ms,m[3]:ms,k:0,w:1}).subs(hh),expected)
# Explicit wave polynomial relation, including a non-null diagonal-moment example.
num={m[0]:-s.Rational(7,4),m[1]:1,m[2]:1,m[3]:1,w:2,k:1}
eq('non-null diagonal control',q.subs(num),0)
eq('non-null local lapse component',E[0].subs({w:2,k:1}),-s.Rational(3,2)*Y[2,3])
result={'status':'ESTABLISHED leading integrated-to-pointwise tangent implication fails','full_native':'UNDETERMINED; higher base derivatives and higher inverse-kappa corrections, coupled tangent reconstruction, actual reference moment and current improvement not computed','count':len(checks),'checks':checks,'pair_order':[list(p)for p in pairs],'integrated_TT_symbol':str(q),'pointwise_TT_symbol':str(qY),'pointwise_nullwave':'-k^2(y00+2y01+y11)','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'owners':{p:hashlib.sha256((R/p).read_bytes()).hexdigest()for p in ['explorations/conditional-build/dilation-metric-concomitant-2026-12-03.md','explorations/conditional-build/dilation-local-identity-2026-12-03.md','explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md']}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');a=ap.parse_args()
 if a.write:(R/'lab/process/metric-tangent-certificates.json').write_text(json.dumps(result,indent=2)+'\n')
 print('PASS',len(checks),'exact metric checks');print(q);print(qY)
