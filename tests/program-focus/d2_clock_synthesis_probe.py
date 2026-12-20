#!/usr/bin/env python3
"""Exact algebra/analytic controls for Gaussian synthesis; no native lower-matrix substitute."""
from pathlib import Path
import argparse, hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,v):
 assert bool(v),name
 checks.append(name)
z,w,lam=s.symbols('z omega lambda',real=True)
# Noncommuting coefficient blocks; C inverse is lambda-independent.
A=s.Matrix([[2,1],[0,1]]);C=s.Matrix([[1,0],[1,2]])
B0=s.Matrix([[1,2],[0,1]]);B1=s.Matrix([[0,1],[2,0]])
D0=s.Matrix([[0,2],[1,0]]);D1=s.Matrix([[1,0],[0,-1]])
E0=s.Matrix([[3,0],[1,1]]);E1=s.Matrix([[0,2],[0,0]])
F=-A.inv()*(E0+lam*E1-(B0+lam*B1)*C.inv()*(D0+lam*D1))
f0=-A.inv()*(E0-B0*C.inv()*D0);f1=-A.inv()*(E1-B1*C.inv()*D0-B0*C.inv()*D1);f2=A.inv()*B1*C.inv()*D1
ck('ordered degree expansion',s.simplify(F-f0-lam*f1-lam**2*f2)==s.zeros(2))
ck('noncommuting order matters',B1*C.inv()*D1!=D1*C.inv()*B1)
ck('frequency polynomial degree at most2',all(s.Poly(x,lam).degree()<=2 for x in F))
R=-C.inv()*(D0+lam*D1)
ck('reconstruction degree at most1',all(s.Poly(x,lam).degree()<=1 for x in R))
ck('complex Fourier reality',s.conjugate(F.subs(lam,s.I*w))==F.subs(lam,-s.I*w))
ck('kernel reconstruction reality',s.conjugate(R.subs(lam,s.I*w))==R.subs(lam,-s.I*w))
# Ordered propagator: F(z)=N+zJ; naive exp(integral F) is wrong at order3.
N=s.Matrix([[0,w*w],[0,0]]);J=s.Matrix([[0,0],[1,0]])
u=[s.eye(2),N,(N*N+J)/2];u.append((N*u[2]+J*u[1])/3)
ck('propagator recursion at order2',3*u[3]==N*u[2]+J*u[1])
naive=(N*J+J*N)/4
ck('naive commuting exponential rejected',s.simplify(u[3]-naive)==(J*N-N*J)/12 and J*N!=N*J)
ck('propagator initial normalization',u[0]==s.eye(2))
# Variable-coefficient heat-type descriptor control, not identified with native symbol.
rho,a,t=s.symbols('rho a t',positive=True);b=a+s.log((1+rho)/2)
rf=s.exp(-b*w*w);qf=-s.I*w*rf/(1+rho)
ck('Fourier algebraic row',(s.simplify((1+rho)*qf+s.I*w*rf))==0)
ck('Fourier image row',s.simplify(s.diff(rf,rho)+s.I*w*qf)==0)
ck('Gaussian initial value',rf.subs(rho,1)==s.exp(-a*w*w))
ck('frequency-dependent common budget',s.simplify(s.diff(b,rho)-1/(1+rho))==0)
# Inverse Fourier transform with convention (2pi)^-1 integral.
bb=s.symbols('b',positive=True);g=s.exp(-t*t/(4*bb))/(2*s.sqrt(s.pi*bb))
ck('Gaussian transform PDE',s.simplify(s.diff(g,bb)-s.diff(g,t,2))==0)
r=g.subs(bb,b);q=-s.diff(r,t)/(1+rho)
ck('physical-coordinate algebraic row',s.simplify((1+rho)*q+s.diff(r,t))==0)
ck('physical-coordinate image row',s.simplify(s.diff(r,rho)+s.diff(q,t))==0)
ck('inverse derivative not disposable',s.simplify(s.diff(q,rho)+s.diff(r,t,rho)/(1+rho))!=0)
ck('frozen inverse countercontrol',s.simplify((1+rho)*(-s.diff(r,t)/2)+s.diff(r,t))!=0)
ck('inconsistent trace countercontrol',s.simplify((1+rho)*(q+1)+s.diff(r,t))==1+rho)
# Elementary majorant controls; the general analytic estimate is proved in prose.
ck('linear frequency absorbed',s.expand((1+w*w)-w)==w*w-w+1 and s.discriminant(w*w-w+1,w)<0)
ck('two-sided collar loss',a-s.Rational(1,2)*a==a/2)
margin=s.symbols('margin',positive=True);height=s.symbols('height',real=True)
ck('Gaussian margin absorbs imaginary time',s.expand(-margin*w*w+height*w+margin*(w-height/(2*margin))**2-height**2/(4*margin))==0)
paths=['explorations/conditional-build/d2-clock-mode-2026-12-20.md','lab/process/d2-clock-mode-certificates.json','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','lab/process/d2-clock-synthesis-preregistration-2026-12-20.json']
out=dict(id='d2-clock-synthesis-2026-12-20',checks_passed=len(checks),checks=checks,degree_bound=2,reconstruction_degree_bound=1,ordered_exponential_defect=[[str(x) for x in row]for row in (u[3]-naive).tolist()],gaussian_control_width='a+log((1+rho)/2), required positive',owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},scope='Exact controls for reviewed native theorem; auxiliary descriptor is not a D2 replacement; no numeric native radius')
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();assert args.write or args.verify;path=ROOT/'lab/process/d2-clock-synthesis-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps(dict(checks=len(checks),degree_bound=2,reconstruction_degree_bound=1),indent=2))
