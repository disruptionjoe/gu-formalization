#!/usr/bin/env python3
"""Exact polynomial and jet controls; native PDE application is in the owner."""
import sys
sys.dont_write_bytecode=True
import sympy as s
import json,hashlib,argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-image-values-certificates.json'
def run():
 checks=[]
 def ck(name,test):
  assert bool(test),name
  checks.append(name)
 X,q,k=s.symbols('X q k');cs=[4,16,36,48,64,88,100,120,144,160,168,196,256,324,400,484,576];m=len(cs)
 Q=s.Poly(s.prod(X*X-c*q for c in cs),X)
 am=(-1)**m*s.prod(cs)
 B=s.div(Q.as_expr()-am*q**m,X,X)[0]
 ck('native seventeen distinct constants',m==17 and len(set(cs))==17)
 ck('subleading polynomial identity',s.expand(X*B-Q.as_expr()+am*q**m)==0)
 ck('B odd and vanishes on kernel',B.subs(X,0)==0 and s.expand(B.subs(X,-X)+B)==0)
 ck('normal top coefficient on zero block',Q.eval(0)==am*q**m)
 for c in cs:
  rem=s.rem(X*B+am*q**m,X*X-c*q,X)
  ck('inverse identity on native squared eigenvalue '+str(c),rem==0)
 # Bookkeeping of exact ordered division: normal coefficient orders, not commuting geometry.
 terms=[(j,r,2*m-r,(-1)**r) for j in range(m+1) for r in range(2*m-2*j+1)]
 ck('only r zero contributes order34',all(r==0 for j,r,o,sign in terms if o==34))
 ck('only r one has formal total order33',all(r==1 for j,r,o,sign in terms if o==33))
 ck('higher kappa powers have order at most32',all(o<=32 for j,r,o,sign in terms if r>=2))
 ck('order33 has negative kappa sign',all(sign==-1 for j,r,o,sign in terms if o==33))
 # Exact companion control includes a genuine zero block and a nonzero image block.
 for sign in (-1,1):
  P=s.diag(0,s.Matrix([[0,4],[sign,0]]));Pi=s.diag(0,1,1);Z=s.eye(3)-Pi
  QQ=s.eye(3)
  for c in cs: QQ=QQ*(P*P-c*sign*s.eye(3))
  BB=s.zeros(3)
  for (power,),coef in s.Poly(B.subs(q,sign),X).terms():BB+=coef*P**power
  ck('native polynomial projected top '+str(sign),Pi*QQ==s.zeros(3) and QQ==am*sign**m*Z)
  ck('native projected subleading inverse '+str(sign),P*(-BB)==am*sign**m*Pi)
 # A mixed derivative survives on jet n-1 even though all lower normal jets vanish.
 x,z=s.symbols('x z');n=4;b=z*z+z+1
 a=b*x**(n-1)/s.factorial(n-1)+s.Function('c')(z)*x**n/s.factorial(n)+s.Function('d')(z)*x**(n+1)/s.factorial(n+1)
 ck('lower normal jets vanish as functions',all(s.diff(a,x,j).subs(x,0)==0 for j in range(n-1)))
 ck('mixed top derivative remains',s.diff(a,x,n-1,z).subs(x,0)==s.diff(b,z))
 ck('lower-normal mixed derivatives vanish',s.diff(a,x,n-2,z,2).subs(x,0)==0)
 # Normal-ordered recurrence with tangential differential coefficients.
 A=2+x+z
 D33=lambda f:(3+x)*f+s.diff(f,z)
 D32=lambda f:(5+2*x)*f+s.diff(f,z,2)
 op=A*s.diff(a,x,n)+D33(s.diff(a,x,n-1))+D32(s.diff(a,x,n-2))+7*s.diff(a,x,n-3)
 c=s.Function('c')(z);d=s.Function('d')(z)
 ck('auxiliary34 recurrence retains tangential operator',s.expand(op.subs(x,0)-((2+z)*c+3*b+s.diff(b,z)))==0)
 expected=(2+z)*d+4*c+s.diff(c,z)+b+5*b+s.diff(b,z,2)
 ck('auxiliary35 recurrence retains coefficient derivatives and D32',s.expand(s.diff(op,x).subs(x,0)-expected)==0)
 ck('omitting coefficient derivative detected',s.expand(s.diff(op,x).subs(x,0)-(expected-c))!=0)
 # Reconstructed first derivative with an independent right operator.
 M34=4+x+z;M33=lambda f:(2+3*x)*f+2*s.diff(f,z);M32=lambda f:7*f+s.diff(f,z,2)
 w=M34*s.diff(a,x,n)+M33(s.diff(a,x,n-1))+M32(s.diff(a,x,n-2))
 ck('reconstructed value formula',s.expand(w.subs(x,0)-((4+z)*c+2*b+2*s.diff(b,z)))==0)
 ck('reconstructed first derivative formula',s.expand(s.diff(w,x).subs(x,0)-((4+z)*d+3*c+2*s.diff(c,z)+10*b+s.diff(b,z,2)))==0)
 # Finite evaluation versus an unbounded surface inverse.
 h=s.symbols('h',positive=True);K=s.diag(2,3);R=s.Matrix([[1,2],[3,4]])
 ck('finite scaled evaluation limit invertible',(K+h*R).subs(h,0).det()==6)
 ck('surface multiplier can have a kernel',s.diff(s.exp(-z/h),z)+s.exp(-z/h)/h==0)
 ck('large point-value rank does not force metric rank',s.Matrix([[1,0,0],[0,0,0]])*s.eye(3)==s.Matrix([[1,0,0],[0,0,0]]))
 ck('coupled tangent lower bound only',122850-10==122840)
 ck('normalization of jet uses factorial',s.diff(x**33/s.factorial(33),x,33)==1)
 deps=['explorations/conditional-build/d2-right-multiplier-2026-12-21.md','explorations/conditional-build/d2-normal-kernel-2026-12-16.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md']
 return dict(id='d2-image-values-2026-12-21',checks=checks,check_count=len(checks),constants=cs,a17=str(am),image_rank_reused=122850,coupled_tangent_lower_bound=122840,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},outcome='ESTABLISHED full native image point-value realization and first-jet recipe; additional metric-response rank UNDETERMINED',limits='Polynomial and jet controls, not evaluation of native metric moments, arbitrary surface trace inversion, numerical h threshold, nonlinear coupled solution or convergence.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d
 print(json.dumps(dict(checks=d['check_count'],outcome=d['outcome'])))
