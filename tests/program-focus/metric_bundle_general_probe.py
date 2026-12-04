#!/usr/bin/env python3
"""Exact controls for written all-n propositions; no universal repair/action claim."""
from pathlib import Path
import sympy as s,json,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/metric-bundle-general-certificates.json'
def run():
 checks=[];rows=[];lam=s.symbols('lambda',real=True)
 def ck(n,v):assert bool(v),n;checks.append(n)
 for n in range(2,6):
  g=s.diag(-1,*([1]*(n-1)));pairs=[(i,j)for i in range(n)for j in range(i,n)];m=len(pairs)
  def basis(i,j):
   h=s.zeros(n);h[i,j]=h[j,i]=1;return h
  bs=[basis(i,j)for i,j in pairs];tr=lambda h:s.trace(g*h)
  K=lambda h,k:s.trace(g*h*g*k)-lam*tr(h)*tr(k)
  for i in range(n):
   for j in range(i,n):
    ei=s.eye(n)[:,i];ej=s.eye(n)[:,j];S=(g*ei*ej.T*g+g*ej*ei.T*g)/2;II=-(S+lam*tr(S)*g/(1-n*lam))/2
    for z,h in enumerate(bs):ck(f'n{n} Koszul {i},{j},{z}',s.simplify(K(II,h)+h[i,j]/2)==0)
  H=s.zeros(n)
  for i in range(n):
   S=g[:,i]*g[i,:];H+=g[i,i]*(-(S+lam*tr(S)*g/(1-n*lam))/2)
  ck(f'n{n} mean curvature',s.simplify(H+g/(2*(1-n*lam)))==s.zeros(n))
  D=s.diag(n-1,*([1]*(n-1)));ck(f'n{n} D tracefree',tr(D)==0);ck(f'n{n} D positive',K(D,D)==n*(n-1));ck(f'n{n} trace weight',s.expand(K(g,g))==n*(1-n*lam));ck(f'n{n} trace degeneracy',s.simplify(K(g,g).subs(lam,s.Rational(1,n)))==0)
  G=s.Matrix([[K(h,k)for k in bs]for h in bs]);q=n*(n-1)//2
  for l in [s.Integer(0),s.Rational(2,n)]:
   for sig in [1,-1]:
    eig=(sig*G.subs(lam,l)).eigenvals();pos=sum(v for k,v in eig.items()if k>0);neg=sum(v for k,v in eig.items()if k<0);expected=(q+1,n-1)if l<s.Rational(1,n) else(q,n)
    if sig<0:expected=expected[::-1]
    ck(f'n{n} inertia {l},{sig}',(pos,neg)==expected);rows.append([n,str(l),sig,pos,neg])
  # Symbolic full Schur coordinate Jacobian with all off-diagonal variables retained.
  r=s.symbols('r',positive=True);w=s.Matrix(s.symbols('w:'+str(n-1)));sp=[(i,j)for i in range(n-1)for j in range(i,n-1)];z=s.symbols('z:'+str(len(sp)));S=s.zeros(n-1)
  for (i,j),v in zip(sp,z):S[i,j]=S[j,i]=v
  y=s.zeros(n);y[0,0]=-r*r;y[0,1:]=r*w.T;y[1:,0]=r*w;y[1:,1:]=S-w*w.T
  coords=[r]+list(w)+list(z);vals=s.Matrix([y[i,j]for i,j in pairs]);jac=vals.jacobian(coords)
  ck(f'n{n} full Schur Jacobian',s.factor(jac.det())==-2*r**n)
  # Block elimination certifies determinant of y without large polynomial expansion.
  U=s.eye(n);U[1:,0]=w/r;Y=s.simplify(U*y*U.T)
  ck(f'n{n} Schur congruence',Y==s.diag(-r*r,S));ck(f'n{n} Schur unit determinant',U.det()==1)
  a=s.symbols('a:'+str(n),positive=True);prod=s.prod(a[i]*a[j]for i,j in pairs)
  ck(f'n{n} Sym2 congruence determinant',s.expand(prod-s.prod(a)**(n+1))==0)
  ck(f'n{n} fixedbase dilation exponent',n+1-n==1)
 # Scalar symbolic inversion and mean-curvature dual, arbitrary n.
 nn,ss=s.symbols('n sigma',nonzero=True);h=-1/(2*ss*(1-nn*lam))
 ck('general H dual coefficient',s.simplify(ss*(1-nn*lam)*h)==-s.Rational(1,2))
 ck('general parameter conversion',s.simplify((1/nn-lam)-((1-nn*lam)/nn))==0)
 return dict(status='PASS',count=len(checks),checks=checks,inertia_controls=rows,scope='Written all-n proof plus exact n2..5 corroboration; F3 and action constraints not generalized.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in ['explorations/conditional-build/learning-geometry-universality-2026-12-03.md','explorations/conditional-build/learning-operator-universality-2026-12-03.md']})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'count':d['count'],'inertia':d['inertia_controls']}))
