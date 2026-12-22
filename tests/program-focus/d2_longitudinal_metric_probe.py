#!/usr/bin/env python3
"""Exact mixed coordinate-curvature jets for B474; no fibre integration by parts."""
import sys
sys.dont_write_bytecode=True
import itertools,json,argparse,hashlib
from pathlib import Path
import sympy as s
from math import factorial
ROOT=Path(__file__).resolve().parents[2]
PAIRS=[(i,j) for i in range(4) for j in range(i,4)]
H=[]
for i,j in PAIRS:
 a=s.zeros(4);a[i,j]=a[j,i]=1;H.append(a)
Y=s.diag(-1,4,9,16);Z=Y.inv();eta=s.diag(-1,1,1,1)

def add(*xs):return tuple(sum((x[k] for x in xs),s.zeros(*xs[0][k].shape)) for k in range(4))
def neg(x):return tuple(-v for v in x)
def mul(x,y):
 z=[s.zeros(x[0].rows,y[0].cols) for _ in range(4)]
 for i in range(4):
  for j in range(4):
   if not i&j:z[i|j]+=x[i]*y[j]
 return tuple(z)
def trans(x):return tuple(v.T for v in x)
def const(x):return (x,)+(s.zeros(*x.shape),)*3
def inv(x):
 z=x[0].inv();return (z,-z*x[1]*z,-z*x[2]*z,z*x[1]*z*x[2]*z+z*x[2]*z*x[1]*z-z*x[3]*z)
def scalarprod(x,y):
 return tuple(sum(x[i]*y[k^i] for i in range(4) if i&k==i) for k in range(4))
def entry(x,i,j):return tuple(v[i,j] for v in x)
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
ZERO=(s.S.Zero,)*4

def metric_background():
 # Derivative-labelled products retain multiplicities for repeated coordinates.
 def zj(ds):
  if not ds:return Z
  if len(ds)==1:return -Z*H[ds[0]]*Z
  a,b=ds;return Z*H[a]*Z*H[b]*Z+Z*H[b]*Z*H[a]*Z
 def k(ds):
  out=s.zeros(10)
  for a in range(10):
   for b in range(10):
    v=0
    for bits in itertools.product(range(2),repeat=len(ds)):
     left=tuple(ds[j] for j in range(len(ds)) if bits[j]==0);right=tuple(ds[j] for j in range(len(ds)) if bits[j]==1)
     A=zj(left);B=zj(right)
     v+=s.trace(A*H[a]*B*H[b])-s.trace(A*H[a])*s.trace(B*H[b])/2
    out[a,b]=v
  return out
 M={():s.diag(Y,k(()))}
 for a in range(10):M[(4+a,)]=s.diag(H[a],k((a,)))
 for a in range(10):
  for b in range(a,10):M[(4+a,4+b)]=s.diag(s.zeros(4),k((a,b)))
 return M
M=metric_background()

def geometry(a,p,omit_mixed=False):
 # e=bit1 is test a=e^-t; bit2 is input p=e^t. Coefficients are derivatives, not divided jets.
 g=[(eta if n==0 else s.zeros(4),(-1)**n*a,p,s.zeros(4)) for n in range(4)]
 gi=[inv(g[0])]
 for n in (1,2):
  terms=[tuple(s.binomial(n,k)*x for x in mul(g[k],gi[n-k])) for k in range(1,n+1)]
  gi.append(neg(mul(gi[0],add(*terms))))
 gam=[]
 for n in range(3):
  out=[]
  for mu in range(4):
   L=[]
   for q in range(4):
    # L_{d,nu}=d_mu g_dnu+d_nu g_dmu-d_d g_munu
    L.append(s.Matrix(4,4,lambda d,nu:(g[n+1][q][d,nu] if mu==0 else 0)+(g[n+1][q][d,mu] if nu==0 else 0)-(g[n+1][q][mu,nu] if d==0 else 0)))
   # convolution of time derivatives must use L at lower derivative orders
   out.append(tuple(v/2 for v in mul(gi[0],tuple(L))))
  gam.append(out)
 # Correct the n>0 convolution explicitly.
 for n in (1,2):
  for mu in range(4):
   terms=[]
   for k in range(n+1):
    L=tuple(s.Matrix(4,4,lambda d,nu:(g[n-k+1][q][d,nu] if mu==0 else 0)+(g[n-k+1][q][d,mu] if nu==0 else 0)-(g[n-k+1][q][mu,nu] if d==0 else 0)) for q in range(4))
    terms.append(tuple(s.binomial(n,k)*v/2 for v in mul(gi[k],L)))
   gam[n][mu]=add(*terms)
 if a==H[4] and p==H[0]:
  for n in range(3):assert gam[n][1][3][0,1]==(-s.Rational(1,2) if n==0 else 0)
 def qjet(ds):
  t=ds.count(0);ys=[i-4 for i in ds if i>=4]
  if any(0<i<4 for i in ds) or len(ys)>1:return const(s.zeros(14))
  yy=Y if not ys else H[ys[0]]
  out=[s.eye(14) if not ds and v==0 else s.zeros(14) for v in range(4)]
  for mu in range(4):
   for v in range(4):
    C=gam[t][mu][v].T*yy+yy*gam[t][mu][v]
    for b,(i,j) in enumerate(PAIRS):out[v][4+b,mu]=-C[i,j]
  return tuple(out)
 zero=const(s.zeros(14));Q={():qjet(())}
 for i in range(14):Q[(i,)]=qjet((i,))
 for i in range(14):
  for j in range(i,14):Q[(i,j)]=qjet((i,j))
 def Gjet(ds):
  terms=[]
  for lab in itertools.product(range(3),repeat=len(ds)):
   sets=[tuple(ds[k] for k in range(len(ds)) if lab[k]==j) for j in range(3)]
   mm=M.get(sets[1]);
   if mm is not None:terms.append(mul(mul(trans(Q[sets[0]]),const(mm)),Q[sets[2]]))
  return add(*terms) if terms else zero
 G=Gjet(());D=[Gjet((i,)) for i in range(14)]
 DD={(i,j):Gjet((i,j)) for i in range(14) for j in range(i,14)}
 if omit_mixed:
  G=G[:3]+(s.zeros(14),);D=[v[:3]+(s.zeros(14),) for v in D];DD={k:v[:3]+(s.zeros(14),) for k,v in DD.items()}
 I=inv(G);assert mul(I,G)==const(s.eye(14))
 DI=[neg(mul(mul(I,d),I)) for d in D]
 def dd(i,j,k,l):return entry(DD[tuple(sorted((i,j)))],k,l)
 # First-kind connection C_lij and its derivatives.
 C={};DC={}
 for l in range(14):
  for i in range(14):
   for j in range(i,14):
    v=tuple((D[i][q][l,j]+D[j][q][l,i]-D[l][q][i,j])/2 for q in range(4));C[l,i,j]=v;C[l,j,i]=v
 def christ(k,i,j):
  z=ZERO
  for l in range(14):
   if C[l,i,j]!=ZERO:z=plus(z,scalarprod(entry(I,k,l),C[l,i,j]))
  return z
 Chr={(k,i,j):christ(k,i,j) for k in range(14) for i in range(14) for j in range(14)}
 def ric(i,j):
  z=ZERO
  for k in range(14):
   for l in range(14):
    # d_k Gamma^k_ij - d_j Gamma^k_ik, evaluated directly.
    z=plus(z,scalarprod(entry(DI[k],k,l),C[l,i,j]))
    z=plus(z,tuple(-v for v in scalarprod(entry(DI[j],k,l),C[l,i,k])))
    v=tuple((dd(k,i,l,j)[q]+dd(k,j,l,i)[q]-dd(k,l,i,j)[q]-dd(j,i,l,k)[q]-dd(j,k,l,i)[q]+dd(j,l,i,k)[q])/2 for q in range(4))
    z=plus(z,scalarprod(entry(I,k,l),v))
    z=plus(z,scalarprod(Chr[k,k,l],Chr[l,i,j]))
    z=plus(z,tuple(-v for v in scalarprod(Chr[k,j,l],Chr[l,i,k])))
  return tuple(s.cancel(v) for v in z)
 Ric=[s.zeros(14) for _ in range(4)]
 for i in range(14):
  for j in range(i,14):
   z=ric(i,j)
   for q in range(4):Ric[q][i,j]=Ric[q][j,i]=z[q]
 for i,j in [(0,4),(4,7),(1,8),(4,5)]:
  assert ric(j,i)==entry(tuple(Ric),i,j),('Ricci symmetry',i,j)
 for i in range(14):
  tr=tuple(sum(Chr[k,k,i][q] for k in range(14)) for q in range(4))
  assert tr==tuple(s.trace(v)/2 for v in mul(I,D[i])),('connection trace',i)
 IR=mul(I,tuple(Ric));sc=tuple(s.trace(v) for v in IR);ri=tuple(s.trace(v) for v in mul(IR,IR));sc2=scalarprod(sc,sc)
 up=mul(IR,I);direct=ZERO
 for i in range(14):
  for j in range(14):direct=plus(direct,scalarprod(entry(tuple(Ric),i,j),entry(up,i,j)))
 assert direct==ri
 f=tuple(s.cancel((ri[q]+s.Rational(5,2)*sc2[q])/2) for q in range(4))
 return f,sc,IR[0],G

def controls():
 u,v=s.symbols('u v');names=[]
 for aa,bb,cc,dd in [(1,1,0,4),(1,4,1,4),(0,9,0,9)]:
  zz=(Y+u*H[aa]+v*H[bb]).inv()
  expr=s.trace(zz*H[cc]*zz*H[dd])-s.trace(zz*H[cc])*s.trace(zz*H[dd])/2
  assert s.diff(expr,u,v).subs({u:0,v:0})==M[tuple(sorted((4+aa,4+bb)))][4+cc,4+dd]
 names.append('independent symbolic fibre K mixed/repeated derivatives')
 A=(s.eye(2),s.Matrix([[1,2],[0,1]]),s.Matrix([[0,1],[3,0]]),s.Matrix([[2,1],[1,0]]))
 assert mul(inv(A),A)==const(s.eye(2)) and mul(A,inv(A))==const(s.eye(2));names.append('noncommuting dual inverse both sides')
 tt=s.symbols('t');gg=eta+u*s.exp(-tt)*H[4]+v*s.exp(tt)*H[0];gginv=gg.inv()
 # Direct diagonal basic Christoffel check through two time derivatives.
 gamma=gginv[0,0]*s.diff(gg[1,1],tt)*(-s.Rational(1,2))
 for n in range(3):assert s.diff(gamma,tt,n,u,v).subs({u:0,v:0,tt:0})==(-s.Rational(1,2) if n==0 else 0)
 names.append('direct symbolic diagonal Gamma mixed temporal derivatives')
 return names

def run(limit=None):
 rows=[];checks=controls()
 for ai,a in enumerate(H):
  row=[]
  for bi in range(4):
   f,sc,R,G=geometry(a,H[bi]);assert f[0]==s.Rational(2115,16);assert sc[0]==-10,('background scalar',sc[0]);assert (R-s.eye(14)/4)*(R+5*s.eye(14)/4)==s.zeros(14)
   assert s.trace(R)==-10 and s.trace(R*R)==s.Rational(115,8)
   row.append(str(f[3]));print('coefficient',ai,bi,f[3],flush=True)
  rows.append(row)
  if limit and len(rows)>=limit:break
 if not limit:
  wrong=geometry(H[4],H[0],omit_mixed=True)[0][3]
  assert wrong!=s.Rational(rows[4][0]),('omitted second-chain control not discriminating',wrong)
  checks+=['all40 background Ricci eigenvalues/scalar/leading density','all40 exact metric inverse','all40 independent raised-index Ricci contraction','all40 reversed Ricci components','all40 connection trace identities','omitted mixed geometry changes native coefficient']
 else:wrong=None
 deps=['explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','explorations/conditional-build/d2-longitudinal-lift-2026-12-21.md','lab/process/d2-longitudinal-metric-preregistration-2026-12-21.json']
 return dict(id='d2-longitudinal-metric-2026-12-21',producer_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),checks=checks,check_count=len(checks),omitted_mixed_geometry_value=str(wrong),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},matrix=rows,point=[-1,4,9,16],normalization='-ReTr/128; coefficient of h times native volume',background_scalar='-10',scope='Full coordinate curvature leading-h mixed coefficients at frequency1; no finite-h stationarity or regulator integration.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--limit',type=int);args=p.parse_args();d=run(args.limit)
 out=ROOT/'lab/process/d2-longitudinal-metric-certificates.json'
 if args.write:out.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(out.read_text())==d
 print(json.dumps({'check_count':d['check_count'],'matrix':d['matrix']}))
