#!/usr/bin/env python3
"""Exact cubic coordinate-curvature jet on the actual native shift family."""
import sys
sys.dont_write_bytecode=True
import itertools,json,argparse,hashlib
from pathlib import Path
import sympy as s
import d2_longitudinal_metric_probe as old
ROOT=Path(__file__).resolve().parents[2]
PAIRS,H,Y,Z,eta,M=old.PAIRS,old.H,old.Y,old.Z,old.eta,old.M
ND=8
def add(*xs):return tuple(sum((x[k] for x in xs),s.zeros(*xs[0][k].shape)) for k in range(ND))
def neg(x):return tuple(-v for v in x)
def mul(x,y):
 z=[s.zeros(x[0].rows,y[0].cols) for _ in range(ND)]
 for i in range(ND):
  for j in range(ND):
   if not i&j:z[i|j]+=x[i]*y[j]
 return tuple(z)
def trans(x):return tuple(v.T for v in x)
def const(x):return (x,)+(s.zeros(*x.shape),)*(ND-1)
def inv(x):
 z=[x[0].inv()]
 for mask in range(1,ND):
  total=s.zeros(*x[0].shape)
  for sub in range(1,mask+1):
   if sub&mask==sub:total+=x[sub]*z[mask^sub]
  z.append(-z[0]*total)
 return tuple(z)
def scalarprod(x,y):
 return tuple(sum(x[i]*y[k^i] for i in range(ND) if i&k==i) for k in range(ND))
def entry(x,i,j):return tuple(v[i,j] for v in x)
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
ZERO=(s.S.Zero,)*ND

def geometry(a,omit_chain=False,test_frequency=-2):
 # Bits1=test,2=first shift,4=second shift. The mixed shift chain is essential.
 g=[]
 for n in range(4):
  jets=[s.zeros(4) for _ in range(ND)]
  if n==0:jets[0]=eta
  jets[1]=test_frequency**n*a
  jets[2]=jets[4]=H[1]
  if not omit_chain:jets[6]=2*2**n*H[0]
  g.append(tuple(jets))
 gi=[inv(g[0])]
 for n in (1,2):
  terms=[tuple(s.binomial(n,k)*x for x in mul(g[k],gi[n-k])) for k in range(1,n+1)]
  gi.append(neg(mul(gi[0],add(*terms))))
 gam=[]
 for n in range(3):
  out=[]
  for mu in range(4):
   L=[]
   for q in range(ND):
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
    L=tuple(s.Matrix(4,4,lambda d,nu:(g[n-k+1][q][d,nu] if mu==0 else 0)+(g[n-k+1][q][d,mu] if nu==0 else 0)-(g[n-k+1][q][mu,nu] if d==0 else 0)) for q in range(ND))
    terms.append(tuple(s.binomial(n,k)*v/2 for v in mul(gi[k],L)))
   gam[n][mu]=add(*terms)
 def qjet(ds):
  t=ds.count(0);ys=[i-4 for i in ds if i>=4]
  if any(0<i<4 for i in ds) or len(ys)>1:return const(s.zeros(14))
  yy=Y if not ys else H[ys[0]]
  out=[s.eye(14) if not ds and v==0 else s.zeros(14) for v in range(ND)]
  for mu in range(4):
   for v in range(ND):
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
 I=inv(G);assert mul(I,G)==const(s.eye(14))
 DI=[neg(mul(mul(I,d),I)) for d in D]
 def dd(i,j,k,l):return entry(DD[tuple(sorted((i,j)))],k,l)
 # First-kind connection C_lij and its derivatives.
 C={};DC={}
 for l in range(14):
  for i in range(14):
   for j in range(i,14):
    v=tuple((D[i][q][l,j]+D[j][q][l,i]-D[l][q][i,j])/2 for q in range(ND));C[l,i,j]=v;C[l,j,i]=v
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
    v=tuple((dd(k,i,l,j)[q]+dd(k,j,l,i)[q]-dd(k,l,i,j)[q]-dd(j,i,l,k)[q]-dd(j,k,l,i)[q]+dd(j,l,i,k)[q])/2 for q in range(ND))
    z=plus(z,scalarprod(entry(I,k,l),v))
    z=plus(z,scalarprod(Chr[k,k,l],Chr[l,i,j]))
    z=plus(z,tuple(-v for v in scalarprod(Chr[k,j,l],Chr[l,i,k])))
  return tuple(s.cancel(v) for v in z)
 Ric=[s.zeros(14) for _ in range(ND)]
 for i in range(14):
  for j in range(i,14):
   z=ric(i,j)
   for q in range(ND):Ric[q][i,j]=Ric[q][j,i]=z[q]
 for i,j in [(0,4),(4,7),(1,8),(4,5)]:
  assert ric(j,i)==entry(tuple(Ric),i,j),('Ricci symmetry',i,j)
 for i in range(14):
  tr=tuple(sum(Chr[k,k,i][q] for k in range(14)) for q in range(ND))
  assert tr==tuple(s.trace(v)/2 for v in mul(I,D[i])),('connection trace',i)
 IR=mul(I,tuple(Ric));sc=tuple(s.trace(v) for v in IR);ri=tuple(s.trace(v) for v in mul(IR,IR));sc2=scalarprod(sc,sc)
 up=mul(IR,I);direct=ZERO
 for i in range(14):
  for j in range(14):direct=plus(direct,scalarprod(entry(tuple(Ric),i,j),entry(up,i,j)))
 assert direct==ri
 f=tuple(s.cancel((ri[q]+s.Rational(5,2)*sc2[q])/2) for q in range(ND))
 return f,sc,IR[0],G

def controls():
 checks=[]
 # Noncommuting three-direction inverse includes every mixed partition.
 A=tuple(s.Matrix([[1+i,2*i],[i*i,2-i]])for i in range(ND))
 assert A[0].det()!=0
 assert mul(inv(A),A)==const(s.eye(2)) and mul(A,inv(A))==const(s.eye(2))
 checks.append('eight-component noncommuting inverse both sides')
 A4=A[:4];embedded=A4+(s.zeros(2),)*4
 assert inv(embedded)[:4]==old.inv(A4) and mul(embedded,embedded)[:4]==old.mul(A4,A4)
 checks.append('two-variable algebra agrees with owned B474 implementation')
 aa,dd,zz=s.symbols('aa dd zz')
 assert s.expand(aa*(dd+zz)**2).coeff(aa).coeff(dd).coeff(zz)==2
 checks.append('equal-direction polarization factor two')
 # Direct analytic inverse for the pure shift metric, including its quadratic term.
 e,z,t=s.symbols('e z t');b=(e+z)*s.exp(t);J=s.eye(4);J[1,0]=b;g=J.T*eta*J
 assert g[0,0]==-1+b*b and g[0,1]==b and g.det()==-1
 assert J.inv()*J.diff(t)==s.Matrix([[0,0,0,0],[s.diff(b,t),0,0,0],[0,0,0,0],[0,0,0,0]])
 gi=g.inv();jets=const(eta);jets=list(jets);jets[2]=jets[4]=H[1];jets[6]=2*H[0];jets=tuple(jets)
 expected=[gi.subs({e:0,z:0,t:0}),s.diff(gi,e).subs({e:0,z:0,t:0}),s.diff(gi,z).subs({e:0,z:0,t:0}),s.diff(gi,e,z).subs({e:0,z:0,t:0})]
 assert [inv(jets)[i]for i in (0,2,4,6)]==expected
 checks.append('nonlinear shift metric and independent symbolic inverse')
 # The two equal shift directions transform together: their quadratic character is trivial.
 for signs in itertools.product((-1,1),repeat=3):
  L=s.diag(1,*signs)
  assert L.T*Y*L==Y and L.T*eta*L==eta
  assert L.T*H[1]*L==signs[0]*H[1] and L.T*H[0]*L==H[0]
 checks.append('quadratic shift has trivial spatial-reflection character')
 return checks

def run():
 checks=controls();calculated=[];rows=['0']*10
 def evaluate(i,omit=False):
  f,sc,R,G=geometry(H[i],omit_chain=omit)
  assert f[0]==s.Rational(2115,16) and sc[0]==-10
  assert (R-s.eye(14)/4)*(R+5*s.eye(14)/4)==s.zeros(14)
  if not omit:
   assert all(f[k]==0 and sc[k]==0 for k in (2,4,6)),('flat-family scalar invariants',i,f,sc)
  calculated.append(dict(row=i,omit_chain=omit,mixed_derivative=str(f[7]),epsilon_squared_coefficient=str(f[7]/2)))
  print(calculated[-1],flush=True)
  return f[7]/2
 for i in (0,4,7,9):rows[i]=str(evaluate(i))
 checks.append('four diagonal cubic curvature jets and flat-family invariant controls')
 for i in (1,5):assert evaluate(i)==0
 checks.append('two forbidden offdiagonal quadratic coefficients')
 wrong=evaluate(4,True)
 # A discriminating control is reported, not assumed from the chosen family.
 distinguishes=wrong!=s.Rational(rows[4]);assert distinguishes;checks.append('omitted nonlinear-chain coefficient explicitly compared')
 deps=['tests/program-focus/d2_longitudinal_metric_probe.py','explorations/conditional-build/d2-longitudinal-lift-2026-12-21.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','lab/process/d2-shift-residual-preregistration-2026-12-21.json']
 return dict(id='d2-shift-residual-2026-12-21',producer_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},checks=checks,check_count=len(checks),calculated=calculated,quadratic_residual=rows,omitted_chain_discriminates=distinguishes,point=[-1,4,9,16],scope='Order h epsilon² of original metric row on actual natural shift family; sequential fixed regulator/amplitude then small h only.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();d=run();out=ROOT/'lab/process/d2-shift-residual-certificates.json'
 if args.write:out.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(out.read_text())==d
 print(json.dumps({'check_count':d['check_count'],'quadratic_residual':d['quadratic_residual'],'omitted_chain_discriminates':d['omitted_chain_discriminates']}))
