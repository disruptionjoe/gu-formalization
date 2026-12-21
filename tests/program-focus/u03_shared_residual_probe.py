#!/usr/bin/env python3
"""Exact U03 identity-dictionary comparison; no closure or root transfer assumed."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import json,hashlib,argparse
import source_action_deep_geometry as geo
import source_action_deep_algebra as alg
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/u03-shared-residual-certificates.json'
def rec(f):return [[e,c,str(v)]for(e,c),v in sorted(f.items())]
def run():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 E=alg.Engine(geo);add,scale=alg.add,alg.scale
 data=json.loads((ROOT/'lab/process/source-action-deep-coefficients.json').read_text())
 old=json.loads((ROOT/'lab/process/source-action-theta-divergence-certificates.json').read_text())
 basis=[{(int(e),int(c)):Q(v)for e,c,v in row}for row in data['basis']]
 def expand(v):return add(*(scale(Q(a),basis[int(i)])for i,a in v.items()))
 ts=[expand(row['T_coordinates'])for row in old['small_h_branch']['coefficients']]
 ck('three inherited branch coefficients',len(ts)==3)
 ck('same frame Gram',list(E.d)==list(map(Q,data['gram'])))
 ck('K95 inertia',sum(x>0 for x in E.d)==9 and sum(x<0 for x in E.d)==5)
 phi3={(sum(1<<i for i in ids),sum(1<<i for i in ids)):Q(1)for ids in combinations(range(14),3)}
 theta=E.star(phi3)
 ck('native Hodge inverse on Phi3',E.star_inverse(theta)==phi3)
 F=E.curvature();S=E.Phi(F)
 ck('W2 source table authenticated',S==expand(data['S'])==E.S_known())
 def wedge_phi(U):return E.star_inverse(scale(-1,add(E.wedge(theta,U),E.wedge(U,theta))))
 def P(T):return wedge_phi(E.D(T))
 def N(T):
  tt=E.wedge(T,T)
  return E.star_inverse(scale(Q(-2,3),add(E.wedge(theta,tt),E.wedge(tt,theta),scale(-1,E.wedge(E.wedge(T,theta),T)))))
 J=wedge_phi(F)
 # Independent raw wedge/Clifford producer, with the exact nonunit Gram.
 import shiab_graded_derivation_probe as raw
 def direct(U):return E.star_inverse(scale(-1,raw.add(raw.prod(theta,U,E.d),raw.prod(U,theta,E.d))))
 ck('independent own-wedge source contraction',J==direct(F))
 ck('W2 t1 recurrence',ts[0]==scale(-1,S))
 k1=E.K(ts[0]);k2=E.K(ts[1]);n11=E.N_diag(ts[0])
 ck('W2 t2 recurrence',ts[1]==scale(-1,k1))
 ck('W2 t3 recurrence',ts[2]==scale(-1,add(k2,n11)))
 p1=P(ts[0]);p2=P(ts[1]);nw=N(ts[0])
 for i,T in enumerate(ts[:2]):ck('independent own-wedge linear contraction '+str(i+1),P(T)==direct(E.D(T)))
 tt=raw.prod(ts[0],ts[0],E.d)
 nwraw=E.star_inverse(scale(Q(-2,3),raw.add(raw.prod(theta,tt,E.d),raw.prod(tt,theta,E.d),scale(-1,raw.prod(raw.prod(ts[0],theta,E.d),ts[0],E.d)))))
 ck('independent quadratic wedge contraction',nw==nwraw)
 coeff=[add(ts[0],J),add(ts[1],p1),add(ts[2],p2,nw)]
 ck('all outputs in declared real skew coefficient class',all(E.real_skew(x)for x in [J,p1,p2,nw]+coeff))
 ck('quadratic homogeneity',N(scale(2,ts[0]))==scale(4,nw))
 ck('linear homogeneity',P(scale(2,ts[0]))==scale(2,p1))
 ck('wrong source sign detected',J and J!=scale(-1,J))
 # Difference-map calculation authenticates the kappa=T/h order shift.
 diffs=[add(J,scale(-1,S)),add(p1,scale(-1,k1)),add(p2,scale(-1,k2),nw,scale(-1,n11))]
 ck('residual equals equation-difference expansion',coeff==diffs)
 own=[scale(-1,J)]
 own.append(scale(-1,P(own[0])))
 own.append(scale(-1,add(P(own[1]),N(own[0]))))
 ck('own-wedge recurrence through third order',not add(own[0],J) and not add(own[1],P(own[0])) and not add(own[2],P(own[1]),N(own[0])) )
 ck('two coefficient triples agree exactly',own==ts)
 ck('three residual coefficients vanish exactly',not any(coeff))
 files=['tests/program-focus/source_action_deep_geometry.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/shiab_graded_derivation_probe.py','lab/process/source-action-deep-coefficients.json','lab/process/source-action-theta-divergence-certificates.json','lab/process/u03-shared-residual-preregistration-2026-12-21.json']
 return dict(id='u03-shared-residual-2026-12-21',checks=checks,check_count=len(checks),gram=list(map(str,E.d)),volume=str(E.volume),source_difference=rec(diffs[0]),linear_difference_t1=rec(diffs[1]),quadratic_order_difference=rec(diffs[2]),w2_coefficients=list(map(rec,ts)),own_wedge_coefficients=list(map(rec,own)),own_wedge_residual_on_w2=[dict(order=i,coefficient=rec(c))for i,c in enumerate(coeff)],dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in files},outcome='ESTABLISHED',ceiling='Identity dictionary, fixed common frame, residual through h^2 only. No full216/59 map classification or finite-h branch transfer.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d
 print(json.dumps({'checks':d['check_count'],'source_difference':d['source_difference'],'residual_support':[len(x['coefficient'])for x in d['own_wedge_residual_on_w2']],'quadratic_order_difference':d['quadratic_order_difference']}))
