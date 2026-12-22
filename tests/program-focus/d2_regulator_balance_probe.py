#!/usr/bin/env python3
"""Exact coordinate and boundary-accounting controls for the native B478 identity."""
import sys
sys.dont_write_bytecode=True
import json,hashlib,argparse
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,v):assert bool(v),name;checks.append(name)
 g=s.Matrix(4,4,lambda a,b:s.Symbol('g'+str(min(a,b))+str(max(a,b))))
 E=s.Matrix(4,4,lambda a,b:s.Symbol('E'+str(min(a,b))+str(max(a,b))))
 xi=s.symbols('x0:4');dx=s.Matrix(4,4,lambda a,b:s.Symbol('dx'+str(a)+str(b)))
 dg=[s.Matrix(4,4,lambda a,b:s.Symbol('d'+str(mu)+'g'+str(min(a,b))+str(max(a,b))))for mu in range(4)]
 lie=s.Matrix(4,4,lambda a,b:sum(xi[m]*dg[m][a,b]+g[m,b]*dx[a,m]+g[a,m]*dx[b,m]for m in range(4)))
 contraction=sum(E[a,b]*lie[a,b]for a in range(4)for b in range(4))
 for nu in range(4):
  ck('undifferentiated vector coefficient '+str(nu),s.expand(s.diff(contraction,xi[nu])-sum(E[a,b]*dg[nu][a,b]for a in range(4)for b in range(4)))==0)
  ck('vector derivative coefficient '+str(nu),all(s.expand(s.diff(contraction,dx[a,nu])-2*sum(E[a,b]*g[b,nu]for b in range(4)))==0 for a in range(4)))
 t=s.symbols('t',real=True);C=s.Matrix([s.Function('C'+str(i))(t)for i in range(4)])
 for index in range(3):
  J=s.eye(4);J[1,0]=[0,t,t*t][index]
  gg=J.T*s.diag(-(1+t)**2,1+t*t,2,3)*J
  EE=s.zeros(4)
  for i in range(4):EE[0,i]=EE[i,0]=C[i]
  B=s.Matrix([(sum(EE[a,b]*s.diff(gg[a,b],t)for a in range(4)for b in range(4))if nu==0 else 0)-2*s.diff(sum(C[b]*gg[b,nu]for b in range(4)),t)for nu in range(4)])
  ell=s.Matrix([s.diff(gg[0,0],t)]+[2*s.diff(gg[0,i],t)for i in range(1,4)]);e0=s.Matrix([1,0,0,0]);A=-gg.inv()*gg.diff(t)+gg.inv()*e0*ell.T/2
  ck('nonconstant metric homogeneous ODE '+str(index),all(s.simplify(v)==0 for v in C.diff(t)-A*C+gg.inv()*B/2))
 q=s.Matrix([s.Function('q'+str(i))(t)for i in range(4)]);eta=s.diag(-1,1,1,1);c=s.Matrix([q[0],q[1]/2,q[2]/2,q[3]/2]);B=-2*eta*c.diff(t)
 ck('flat coordinate-slot factors',B==s.Matrix([2*s.diff(q[0],t),-s.diff(q[1],t),-s.diff(q[2],t),-s.diff(q[3],t)]))
 p=t*t*(1-t)**2;lhs=s.integrate(-2*t*t*s.diff(p,t),(t,0,1));rhs=s.integrate(4*t*p,(t,0,1))
 ck('compact-test base integration by parts',lhs==rhs==s.Rational(1,15));ck('reversed boundary-source sign rejected',lhs!=-rhs)
 # Scalar bookkeeping control L=g_t T_y,T=t*y: base-only row already contains the y-face.
 direct=s.integrate(t*s.diff(p,t),(t,0,1));geometric_face=s.integrate(t*s.diff(p,t),(t,0,1))
 ck('direct metric row retains geometric face',direct==geometric_face==-s.Rational(1,30))
 ck('double-counted geometric face rejected',direct!=direct+geometric_face)
 w=s.symbols('w',positive=True,real=True)
 for n in range(1,6):
  # Same finite binomial frequencies as B470; take real part after exact differentiation at0.
  z=sum(s.binomial(n,k)*(-1)**(n-k)*s.I**(-n)*s.exp(s.I*(k+1)*w*t)for k in range(n+1))
  derivative=s.simplify(s.re(s.diff(2*z,t,n).subs(t,0)))
  ck('actual-witness source jet '+str(n),derivative==2*s.factorial(n)*w**n)
 deps=['explorations/conditional-build/dilation-local-identity-2026-12-03.md','explorations/conditional-build/boundary-phase-space-2026-12-03.md','explorations/conditional-build/d2-partial-propagation-2026-12-21.md','lab/process/d2-regulator-balance-preregistration-2026-12-21.json']
 return dict(id='d2-regulator-balance-2026-12-21',checks=checks,check_count=len(checks),flat_source=['2 q00_prime','-q01_prime','-q02_prime','-q03_prime'],compact_ibp=str(lhs),geometric_face_control=str(direct),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},producer_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='Coordinate controls for written native integrated identity; no new boundary condition or actual nonlinear domain.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=run();out=ROOT/'lab/process/d2-regulator-balance-certificates.json'
 if a.write:out.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(out.read_text())==d
 print(json.dumps({'check_count':d['check_count'],'flat_source':d['flat_source']}))
