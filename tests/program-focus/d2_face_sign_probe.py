#!/usr/bin/env python3
"""Exact discriminant certificate for the D2 face; feasibility remains open."""
import argparse,hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2];src='lab/process/d2-copositivity-certificates.json';old=json.loads((ROOT/src).read_text())
a,b,c,d,x,R=s.symbols('a b c d x R');D,t1,t2,N=[s.sympify(old['face'][k])for k in ['D','t1','t2','N']]
checks=[]
def ck(n,p):
 assert p,n
 checks.append(n)
F=s.cancel(N/(-3*d*(b-c)**2*(a+b+c-d)))
f0,rem,m=s.symmetrize(F,[b,c],formal=True);ck('face factor symmetric in b,c',rem==0)
f=s.expand(f0.subs({m[0][0]:x-a,m[1][0]:R,d:1}));A=s.Poly(f,R).nth(2);B=s.Poly(f,R).nth(1);g=x*x-30*x+33
ck('homogeneous degree six factor',s.Poly(F,a,b,c,d).homogeneous_order()==6)
ck('normalized F identity',s.expand(f.subs({a:a/d,x:(a+b+c)/d,R:b*c/d**2},simultaneous=True)*d**6-F)==0)
ck('determinant normalization',s.expand(D+(b-c)**2*d**2*((a+b+c)**2/d**2-30*(a+b+c)/d+33)/4)==0)
ck('positive quadratic leading coefficient',s.expand(A-24*(a-(x+1)/4)**2+g/2)==0)
ck('discriminant factorization',s.expand(s.discriminant(f,R)-12*(x-1)**2*(-2*a+x-1)**2*g)==0)
ck('square completion',s.expand(4*A*f-(2*A*R+B)**2+12*(x-1)**2*(-2*a+x-1)**2*g)==0)
ck('zero locus on exceptional line',s.factor(f.subs(a,(x-1)/2)-(2*R-x+1)**2*(x*x+6*x-3)/4)==0)
ck('x at most one precludes g negative',s.expand(g.subs(x,1-s.Symbol('q'))-(s.Symbol('q')**2+28*s.Symbol('q')+4))==0)
ck('zero locus roots',s.expand((s.Symbol('z')-a)*(s.Symbol('z')-1)-(s.Symbol('z')**2-(a+1)*s.Symbol('z')+a))==0)
ck('first exceptional family has t2 zero',s.expand(t2.subs({a:b,c:d},simultaneous=True))==0)
ck('second exceptional family has t1 zero',s.expand(t1.subs({a:c,b:d},simultaneous=True))==0)
ck('planted opposite discriminant rejected',s.expand(s.discriminant(f,R)+12*(x-1)**2*(-2*a+x-1)**2*g)!=0)
ck('planted missing square term rejected',s.expand(4*A*f+12*(x-1)**2*(-2*a+x-1)**2*g)!=0)
# This exact point illustrates why a negative unrestricted minimum is not a witness.
sub={a:11,b:10,c:1,d:1};control={k:str(z.subs(sub))for k,z in [('D',D),('t1',t1),('t2',t2),('N',N)]}
ck('infeasible negative-minimum control',D.subs(sub)>0 and N.subs(sub)<0 and t1.subs(sub)<0 and t2.subs(sub)>0)
files=[src,'lab/process/d2-face-sign-preregistration-2026-12-17.json','tests/program-focus/d2_face_sign_probe.py']
out={'outcome':'UNDETERMINED','established':'N<=0 wherever D>0; N<0 if additionally t1,t2>0. Full-A nonnegativity is equivalent to infeasibility of that stationary region.','normalization':{'alpha':'a/d','x':'(a+b+c)/d','R':'bc/d^2','F':'d^6*f(alpha,x,R)'},'f':str(f.subs(a,s.Symbol('alpha'))),'A':str(A.subs(a,s.Symbol('alpha'))),'B':str(B.subs(a,s.Symbol('alpha'))),'g':str(g),'identity':'4*A*f=(2*A*R+B)^2-12*(x-1)^2*(x-1-2*alpha)^2*g','zero_locus_under_D_positive':'a/d=(x-1)/2, R=(x-1)/2; equivalently {b,c}={a,d}','remaining_object':'Feasibility of a,b,c,d>0, D>0, t1>0, t2>0, with D,t from predecessor. Any feasible point has N<0.','infeasible_control':control,'checks':checks,'check_count':len(checks),'sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in files}}
ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');ar=ap.parse_args();p=ROOT/'lab/process/d2-face-sign-certificates.json'
if ar.write:p.write_text(json.dumps(out,indent=2)+'\n')
if ar.verify:assert json.loads(p.read_text())==out
print(json.dumps({'outcome':out['outcome'],'checks':len(checks)}))
