#!/usr/bin/env python3
"""Exact native density and leading metric4 fibre-moment controls; no domain adoption."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import argparse,hashlib,json
import sympy as s
from d2_principal_order_probe import geometry,BASIS,PAIRS,ETA
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-fibre-moment-certificates.json'
def run():
 checks=[];plants=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 def eq(a,b):return s.simplify(a-b)==0
 def plant(name,a,b):
  assert not eq(a,b),name
  plants.append(name)
 a,b,c,d=s.symbols('a b c d',nonzero=True);y=s.diag(a,b,c,d);K,G=geometry(y)
 ck('diagonal native determinant including offdiagonal coordinate weights',eq(K.det(),-64/(a*b*c*d)**5))
 ck('ambient determinant',eq(G.det(),-64/(a*b*c*d)**4))
 ck('coordinate volume square',eq(G.det(),-(8/(a*b*c*d)**2)**2))
 # Sym^2 congruence determinant exponent n+1=5: diagonal generators and shear controls.
 t=s.symbols('t',real=True);P=s.eye(4);P[0,1]=t
 C=s.Matrix.hstack(*[s.Matrix([(P.T*q*P)[i,j]for i,j in PAIRS])for q in BASIS])
 ck('Sym4 shear determinant one',C.det()==1)
 Kp,_=geometry(P.T*y*P)
 # For y'=P^T y P, variations transform by C; C^T K(y') C=K(y).
 ck('native form congruence covariance',all(eq(z,0)for z in C.T*Kp*C-K))
 D=s.diag(a,b,c,d);CD=s.Matrix.hstack(*[s.Matrix([(D.T*q*D)[i,j]for i,j in PAIRS])for q in BASIS])
 ck('Sym4 diagonal congruence determinant exponent five',eq(CD.det(),D.det()**5))
 w=s.symbols('w',real=True);y=s.Matrix([[-2,w,0,0],[w,3,0,0],[0,0,5,0],[0,0,0,7]]);yi=y.inv();K,G=geometry(y)
 ck('tilted family stays nondegenerate Lorentz signature',eq(y.det(),-35*(6+w*w)))
 ck('tilted native determinant',eq(K.det(),-64/y.det()**5))
 xi=[1,0,0,0];p=s.zeros(4);p[1,1]=1
 gam=[s.Matrix(4,4,lambda i,j:sum(ETA[i,z]*(xi[mu]*p[z,j]+xi[j]*p[z,mu]-xi[z]*p[mu,j])/2 for z in range(4)))for mu in range(4)]
 om={(mu,nu):(xi[mu]*gam[nu]-xi[nu]*gam[mu]).T*y+y*(xi[mu]*gam[nu]-xi[nu]*gam[mu])for mu in range(4)for nu in range(4)}
 def form(u,v):return s.trace(yi*u*yi*v)-s.trace(yi*u)*s.trace(yi*v)/2
 B=s.simplify(sum(yi[mu,rho]*yi[nu,sig]*form(om[mu,nu],om[rho,sig])/2 for mu in range(4)for nu in range(4)for rho in range(4)for sig in range(4)))
 ck('tilt curvature trace zero',eq(s.trace(yi*om[0,1]),0))
 ck('complete inverse-metric two-form contraction',eq(B,(s.Rational(1,2)-2*w*w)/(6+w*w)**2))
 q=s.factor(-s.Rational(39,2)*B)
 ck('fixed witness recovered',q.subs(w,0)==-s.Rational(13,48))
 ck('opposite sign at fixed w1',q.subs(w,1)==s.Rational(117,196))
 ck('exact scalar zeros',s.solve(q,w)==[-s.Rational(1,2),s.Rational(1,2)])
 z=s.symbols('z',positive=True);Kz,Gz=geometry(z*y)
 ck('K has ray degree minus2',all(eq(x,0)for x in Kz-K/z**2))
 ck('ambient volume has ray degree minus8',eq(Gz.det(),G.det()/z**16))
 # Omega is linear in y, K(Omega,Omega) invariant; both inverse y factors remain.
 ck('Omega congruence norm ray invariant',eq((z*s.Matrix([om[0,1][i,j]for i,j in PAIRS])).dot(Kz*(z*s.Matrix([om[0,1][i,j]for i,j in PAIRS]))),form(om[0,1],om[0,1])))
 ck('radial integration exponent minus1',9-8-2==-1)
 ck('integrated prefactor',8*(-s.Rational(39,2))==-156)
 lo,hi,k=s.symbols('lo hi k',positive=True)
 ck('radial log width unchanged by common scaling',s.expand_log(s.log(k*hi/(k*lo))-s.log(hi/lo),force=True)==0)
 plant('omit offdiagonal coordinate volume factor',1,8)
 plant('use only diagonal inverse entries for tilted two-form',yi[0,0]*yi[1,1]*form(om[0,1],om[0,1]),B)
 plant('infer sign from diagonal fibre only',q.subs(w,0),q.subs(w,1))
 deps=['tests/program-focus/d2_principal_order_probe.py','explorations/conditional-build/d2-metric-fourth-2026-12-13.md','lab/process/d2-fibre-moment-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'planted_failures':plants,'det_K':'-64*(det y)^-5','volume_G':'8*abs(det y)^-2','B_tilt':str(B),'q1_tilt':str(q),'integral':'-156 integral_shape log_width(s)*B(s) d_sigma(s)','limits':['Leading h coefficient only, not full finite-h homogeneity.','Genericity is a proof in the owner, not numerical sampling.','No regulator chosen; scalar zero is not full-matrix cancellation.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==z,'certificate mismatch'
 print(json.dumps({k:z[k]for k in ['status','checks','planted_failures','q1_tilt']}))
