#!/usr/bin/env python3
"""Exact replays of owned finite controls; no native state or financial model."""
from fractions import Fraction as F

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def mv(a,v): return [dot(row,v) for row in a]
def quad(a,v): return dot(v,mv(a,v))
def transpose(a): return list(map(list,zip(*a)))
def mul(a,b): return [[dot(row,col) for col in zip(*b)] for row in a]
checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name)

# Owned connection-sharp identities, reduced to their stated scalar relations.
check('odd sharp-square',-F(1)==-1)
check('even blade square',-F(1)*F(-1)==1)
check('even sharp-square',-(-F(1)*F(-1))==-1)
check('normalization conflicts with sharp positivity',-F(1)<0)
# A positive normalized state need not be faithful/strictly positive.
rho=[[F(1),F(0)],[F(0),F(0)]]
check('positive-state normalization',rho[0][0]+rho[1][1]==1)
check('nonzero positive vector can be null',quad(rho,[0,1])==0)
# Owned fully specified three-plane correlation example.
r=F(-3,4);G=[[F(1) if i==j else r for j in range(3)] for i in range(3)]
check('all pair determinants positive',1-r*r==F(7,16)>0)
check('global negative eigenvector',mv(G,[1,1,1])==[F(-1,2)]*3)
check('explicit negative Gram certificate',quad(G,[1,1,1])==F(-3,2))
# Owned lc-positive-merge ambient relation v1-2v2+v3=0.
H=[[F(i+j) for j in (1,2,3)] for i in (1,2,3)]
check('inherited local lengths', [H[i][i] for i in range(3)]==[2,4,6])
check('relation annihilated',mv(H,[1,-2,1])==[0,0,0])
check('relation forces endpoint cross term', (4*F(4)-F(2)-F(6))/2==4)
check('embedded negative squared length',quad([[F(2),F(4)],[F(4),F(6)]],[1,F(-2,3)])==F(-2,3))
check('free merge relation has positive length',2+4*4+6==24)
# Holonomy -I: no fixed vectors but exact positive-form preservation.
I=[[F(1),F(0)],[F(0),F(1)]];T=[[-x for x in row] for row in I]
check('minus identity preserves positive form',mul(transpose(T),mul(I,T))==I)
check('minus identity fixed-space zero',(T[0][0]-1)*(T[1][1]-1)==4)
# Contrary controls: correlation zero and a nonorthogonal scaling loop.
check('zero correlations positive control',quad([[F(i==j) for j in range(3)] for i in range(3)],[1,1,1])==3)
S=[[F(2),F(0)],[F(0),F(1,2)]]
check('noncompact scaling fails same norm',mul(transpose(S),mul(I,S))!=I)
print(f'PASS {len(checks)} exact reference checks; existing-owner identities, not new native computation')
