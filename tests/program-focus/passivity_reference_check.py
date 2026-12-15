#!/usr/bin/env python3
"""Exact standard reference controls; no native operator or physical port is supplied."""
from fractions import Fraction as F

def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def tr(a): return [list(c) for c in zip(*a)]
def add(a,b): return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def scale(s,a): return [[s*x for x in row] for row in a]
def quad(v,a):return mm(mm([v],a),[[x] for x in v])[0][0]
names=[]
def ck(name,yes):
    assert yes,name
    names.append(name)
I=[[1,0],[0,1]]; J=[[1,0],[0,-1]]
c,s=F(5,4),F(3,4)
T=[[c,s],[s,c]]
S=[[-s/c,1/c],[1/c,s/c]]
ck('transfer preserves signed flux',mm(mm(tr(T),J),T)==J)
ck('scattering preserves positive channel norm',mm(tr(S),S)==I)
ck('transfer has expanding eigenvalue2',mm(T,[[1],[1]])==[[2],[2]])
ck('transfer has contracting eigenvalue1/2',mm(T,[[1],[-1]])==[[F(1,2)],[-F(1,2)]])
aL,aR=F(2),F(3)
bL,bR=[row[0] for row in mm(S,[[aL],[aR]])]
ck('scattering solves original relation',mm(T,[[aL],[bL]])==[[bR],[aR]])
ck('incoming equals outgoing power',aL*aL+aR*aR==bL*bL+bR*bR)
ck('wrong transfer sign rejected',mm(mm(tr([[c,-s],[s,c]]),J),[[c,-s],[s,c]])!=J)
ck('wrong scattering normalization rejected',mm(tr(T),T)!=I)
# xdot=-x+u, y=x, V=x^2: residual = -(x-u)^2.
M=[[-1,1],[1,-1]]
ck('stable storage matrix factorization',M==scale(-1,mm([[1],[-1]],[[1,-1]])))
ck('stable storage nonzero dissipation',quad([2,1],M)==-1)
ck('stable storage equality direction',quad([1,1],M)==0)
# xdot=x+u, y=x, P=1 fails already at zero input.
ck('growing storage control fails',quad([1,0],[[3,1],[1,-1]])==3)
A=[[1,0],[0,-1]]; P=[[0,0],[0,1]]
res=add(mm(tr(A),P),mm(P,A))
ck('semidefinite storage may erase growth',res==[[0,0],[0,-2]])
ck('erased growing direction has zero storage',quad([1,0],P)==0)
ck('visible unstable readout cannot descend',mm([[1,0]],[[1],[0]])==[[1]])
ck('coarse stable readout can descend',mm([[0,1]],[[1],[0]])==[[0]])
ck('signed nonnegative set contains both null vectors',quad([1,1],J)==quad([-1,1],J)==0)
ck('signed nonnegative set is not convex',quad([0,1],J)<0)
# Scalar graph norm and Cayley identity, real reference impedance1.
z=F(3,2); gamma=(z-1)/(z+1)
ck('Smith disk identity',1-gamma*gamma==4*z/(z+1)**2)
ck('negative resistance lies outside disk',abs((F(-2)-1)/(F(-2)+1))>1)
print('PASS',len(names),'exact reference checks')
