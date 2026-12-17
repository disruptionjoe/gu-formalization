#!/usr/bin/env python3
"""Exact boundary and component certificates; connectedness proof is in the owner note."""
import argparse,hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2];src='lab/process/d2-copositivity-certificates.json';p=json.loads((ROOT/src).read_text());a,b,c,d=s.symbols('a b c d');D,t1,t2,N=[s.sympify(p['face'][k])for k in ['D','t1','t2','N']]
checks=[]
def ck(n,x):
 assert x,n
 checks.append(n)
x=s.symbols('x');lo=15-8*s.sqrt(3);hi=15+8*s.sqrt(3)
ck('determinant strip factorization',s.expand((x-lo)*(x-hi)-(x*x-30*x+33))==0)
ck('strip endpoints positive',lo>0 and hi>lo)
ck('lower endpoint exceeds one',lo>1)
ck('D expression',s.expand(D+(b-c)**2*((a+b+c-lo*d)*(a+b+c-hi*d))/4)==0)
sub={a:b,c:d};D0=s.factor(D.subs(sub,simultaneous=True));t10=s.factor(t1.subs(sub,simultaneous=True));t20=s.factor(t2.subs(sub,simultaneous=True))
ck('first equality family t2 zero',t20==0)
ck('first equality family negative coordinate identity',s.expand(t10+2*(b-d)**2*D0)==0)
sub={a:c,b:d};D1=s.factor(D.subs(sub,simultaneous=True));t11=s.factor(t1.subs(sub,simultaneous=True));t21=s.factor(t2.subs(sub,simultaneous=True))
ck('second equality family t1 zero',t11==0)
ck('second equality family negative coordinate identity',s.expand(t21+2*(c-d)**2*D1)==0)
ck('equality family distinct if D positive',s.factor(D0.subs(b,d))==0 and s.factor(D1.subs(c,d))==0)
for nm,z,w in [('D',D,D),('N',N,N),('t1 to t2',t1,t2),('t2 to t1',t2,t1)]:
 ck('swap '+nm,s.expand(z.subs({b:c,c:b},simultaneous=True)-w)==0)
controls=[]
for vals in [(11,10,1,1),(11,1,10,1)]:
 su=dict(zip((a,b,c,d),vals));v=[s.factor(z.subs(su))for z in [D,t1,t2,N]];ck('component control '+str(vals),v[0]>0 and (v[1]<0 or v[2]<0));controls.append({'parameters':list(vals),'D_t1_t2_N':list(map(str,v))})
# Reauthenticate stationary value and positive diagonal inherited from K.
k=json.loads((ROOT/'lab/process/d2-split-sign-certificates.json').read_text());K=s.Matrix([[s.sympify(e)for e in row]for row in k['K']]);H=K[1:3,1:3];l=2*K[0,1:3].T;C=K[0,0];t=s.Matrix([t1,t2]);
ck('stationary equations',s.simplify(H*t+D*l)==s.zeros(2,1))
ck('stationary value numerator',s.expand(4*D*C-(l.T*H.adjugate()*l)[0]-4*N)==0)
ck('positive diagonal H11',s.expand(H[0,0]-(a+b)*(c+d)-4*(c-d)**2)==0)
ck('positive diagonal H22',s.expand(H[1,1]-(a+c)*(b+d)-4*(b-d)**2)==0)
ck('planted reversed boundary sign rejected',s.expand(t10-2*(b-d)**2*D0)!=0)
ck('planted incorrect strip rejected',s.expand((x-14)*(x-16)-(x*x-30*x+33))!=0)
files=[src,'lab/process/d2-face-sign-certificates.json','lab/process/d2-sign-closure-preregistration-2026-12-17.json','tests/program-focus/d2_sign_closure_probe.py','Lean/GUFormalization/D2SignClosure.lean']
out={'outcome':'ESTABLISHED','scope':'ell-star>=0 on all split-preserving real Lorentzian A for the same leading D2 coefficient; no physical positivity claim.','component_description':'a,b,c,d>0; (15-8sqrt(3))*d<a+b+c<(15+8sqrt(3))*d; b>c or b<c. Each is a convex open intersection of half-spaces.','boundary_certificate':{'a=b,c=d':'t1=-2*(b-d)^2*D<0, t2=0 when D>0','a=c,b=d':'t1=0, t2=-2*(c-d)^2*D<0 when D>0'},'controls':controls,'checks':checks,'check_count':len(checks),'proof_dependencies':['d2-regulator-class-2026-12-16 Theorem4: aligned-shift nonnegativity','d2-copositivity-2026-12-16: full-A equivalence and coercivity','d2-face-sign-2026-12-17: N<=0 and equality locus'],'sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files}}
ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');ar=ap.parse_args();f=ROOT/'lab/process/d2-sign-closure-certificates.json'
if ar.write:f.write_text(json.dumps(out,indent=2)+'\n')
if ar.verify:assert json.loads(f.read_text())==out
print(json.dumps({'outcome':out['outcome'],'checks':len(checks),'controls':controls}))
