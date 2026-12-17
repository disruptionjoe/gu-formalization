#!/usr/bin/env python3
"""Exact orthant-coercivity certificate and two-shift reduction; no full-sign verdict."""
import argparse,hashlib,itertools,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
src='lab/process/d2-split-sign-certificates.json'
owned=json.loads((ROOT/src).read_text())
a,b,c,d,u,v,V,W,Z=s.symbols('a b c d u v V W Z')
K=s.Matrix([[s.sympify(e) for e in row]for row in owned['K']]);Q=K[1:,1:]
checks=[]
def ck(name,ok):
    assert ok,name
    checks.append(name)
xx=s.Matrix([1,V,W,Z]);P=s.expand((xx.T*K*xx)[0])
vs=(a,b,c,d,V,W,Z)
original=sum(co*s.prod(x**n for x,n in zip(vs,mo))for mo,co in owned['polynomial'])
ck('owned K reconstructs P',s.expand(P-original)==0)
q=(s.Matrix([V,W,Z]).T*Q*s.Matrix([V,W,Z]))[0]
qo=s.expand(q.subs({c:b+u,d:b+u+v},simultaneous=True))
base=2*b*(a+b)*(V+W+Z)**2
square=4*(v*V-u*Z)**2
rem=s.Poly(s.expand(qo-base-square),a,b,u,v,V,W,Z)
ck('orthant remainder has nonnegative coefficients',all(co>0 for mo,co in rem.terms()))
ck('orthant square identity',s.expand(qo-base-square-rem.as_expr())==0)
ck('planted reversed square rejected',s.expand(qo-base-4*(u*V-v*Z)**2-rem.as_expr())!=0)
ck('planted missing coercive term rejected',s.expand(qo-square-rem.as_expr())!=0)
detq=s.factor(Q.det());target=-192*(b-c)**2*(b-d)**2*(c-d)**2
ck('negative determinant on distinct spatial eigenvalues',s.expand(detq-target)==0)
for perm in itertools.permutations(range(3)):
    hs=[b,c,d];sh=[V,W,Z];sub={hs[i]:hs[perm[i]]for i in range(3)};sub.update({sh[i]:sh[perm[i]]for i in range(3)})
    ck('joint spatial permutation '+str(perm),s.expand(P.subs(sub,simultaneous=True)-P)==0)
# One representative two-shift face; all other faces are spatial permutations.
H=Q[:2,:2];L=s.Matrix([2*K[0,1],2*K[0,2]]);C=K[0,0]
D=s.factor(H.det());t=-H.adjugate()*L;s1,s2=map(s.factor,t)
N=s.factor(K[:3,:3].det())
ck('stationary numerator equations',s.simplify(H*t+D*L)==s.zeros(2,1))
ck('minimum value numerator',s.expand(4*D*C-(L.T*H.adjugate()*L)[0]-4*N)==0)
ck('face polynomial reconstruction',s.expand(P.subs(Z,0)-(C+(L.T*s.Matrix([V,W]))[0]+(s.Matrix([V,W]).T*H*s.Matrix([V,W]))[0]))==0)
ck('first face diagonal positive decomposition',s.expand(H[0,0]-((a+b)*(c+d)+4*(c-d)**2))==0)
ck('second face diagonal positive decomposition',s.expand(H[1,1]-((a+c)*(b+d)+4*(b-d)**2))==0)
ck('isotropic exact positive control',s.simplify(P.subs({c:b,d:b})-2*b*(a+b)*(V+W+Z)**2)==0)
# Rational controls authenticate the identities without claiming numerical positivity proves all-A.
for vals in [(2,3,5,7,1,2,3),(1,1,1,1,0,0,0),(1,2,3,4,4,1,9)]:
    sub=dict(zip(vs,vals));ck('rational polynomial control '+str(vals),P.subs(sub)==original.subs(sub))
files=[src,'lab/process/d2-copositivity-preregistration-2026-12-16.json','tests/program-focus/d2_copositivity_probe.py']
result={'outcome':'UNDETERMINED','established':'Shift quadratic orthant coercivity and equivalence of full-A sign to one two-shift face implication; not full-A positivity.','checks':checks,'check_count':len(checks),'ordered_substitution':{'c':'b+u','d':'b+u+v'},'coercive_lower_bound':str(base),'square':str(square),'remainder_variables':['a','b','u','v','V','W','Z'],'remainder_terms':[[list(mo),int(co)]for mo,co in rem.terms()],'det_Q':str(detq),'face':{'D':str(D),'t1':s1.__str__(),'t2':s2.__str__(),'N':str(N),'stationary_point':'(V,W)=(t1,t2)/(2D)','minimum':'N/D','remaining_implication':'a,b,c,d>0 and D>0 and t1>0 and t2>0 imply N>=0'},'proof_dependencies':['d2-split-sign-2026-12-16: exact P and rotation coverage','d2-regulator-class-2026-12-16 Theorem 4: aligned-shift positivity'],'sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files}}
ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();out=ROOT/'lab/process/d2-copositivity-certificates.json'
if args.write:out.write_text(json.dumps(result,indent=2)+'\n')
if args.verify:assert json.loads(out.read_text())==result,'certificate drift'
print(json.dumps({'outcome':result['outcome'],'checks':len(checks),'positive_remainder_terms':len(rem.terms())}))
