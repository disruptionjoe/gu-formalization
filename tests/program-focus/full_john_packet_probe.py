#!/usr/bin/env python3
"""Full frozen K95 John graph. Exploratory coordinates never physical choices."""
import os
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[key]='1'
import sys,json,hashlib,argparse,time
from pathlib import Path
from functools import lru_cache
sys.dont_write_bytecode=True
import sympy as s
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
ROOT=Path(__file__).resolve().parents[2]

def inputs(order=1):
 from native_graph_preservation_probe import fixture,john_vertices
 n,ops,_,_,_,_,N=fixture();vs,_=john_vertices(n,N)
 def combine(*terms):
  z={}
  for c,A in terms:
   for ab,row in A.items():
    dest=z.setdefault(ab,{})
    for m,v in row.items():dest[m]=dest.get(m,0)+c*v
  return {ab:{m:s.expand(v)for m,v in row.items()if s.expand(v)!=0}for ab,row in z.items()if any(s.expand(v)!=0 for v in row.values())}
 rt=[s.sqrt(abs(d))for d in n['signs']];Nk=combine((-6*rt[4],N[4]),(5*rt[10],N[10]))
 A=combine((-s.I,Nk),(1,ops['L']));B={};V={}
 for sign in [1,-1]:
  B[sign]=combine((-s.I,Nk),(-s.I*sign*order,N[1]),(-s.I*sign*order*6*rt[4],N[4]),(1,ops['L']))
  V[sign]=combine((s.Rational(1,2),vs['first_real']),(sign*s.I/2,vs['first_imag']))
 return n,A,B,V

def spin_entries(op,signs):
 @lru_cache(None)
 def blade(mask,col):
  row=col;c=s.Integer(1)
  for a in reversed(range(14)):
   if mask>>a&1:
    r=a//2;sg=(-1)**((row>>(7-r)).bit_count())
    if a%2:sg*=(-1)**((row>>(6-r))&1);c*=s.I
    if signs[a]<0:c*=s.I
    c*=sg*s.sqrt(abs(signs[a]));row^=1<<(6-r)
  return row,s.expand(c)
 @lru_cache(None)
 def canon(v):return s.expand(v)
 out={}
 for (a,b),cl in op.items():
  for mask,v in cl.items():
   for col in range(128):
    row,c=blade(mask,col);key=(a*128+row,b*128+col);out[key]=out.get(key,0)+canon(c*v)
 return {k:canon(v)for k,v in out.items()if canon(v)!=0}
def dense(en,dim=1920):
 out=np.zeros((dim,dim),complex)
 for (i,j),v in en.items():out[i,j]=complex(v)
 return out

p=1000033
# Every int64 sum has at most3840 terms of size(p-1)^2: <2^63.
assert s.isprime(p) and p%24==1
roots={s.I:int(s.sqrt_mod(-1,p)),s.sqrt(2):int(s.sqrt_mod(2,p)),s.sqrt(3):int(s.sqrt_mod(3,p))};roots[s.sqrt(6)]=roots[s.sqrt(2)]*roots[s.sqrt(3)]%p
from functools import lru_cache
@lru_cache(None)
def fp(v):
 v=s.expand(v.xreplace(roots));a,b=v.as_numer_denom();assert a.is_Integer and b.is_Integer and int(b)%p;return int(a)*pow(int(b),-1,p)%p

def charpoly(A):
 A=A.copy()%p;n=len(A)
 for m in range(1,n):
  nz=np.flatnonzero(A[m:,m-1])
  if not len(nz):continue
  k=m+int(nz[0])
  if k!=m:A[[k,m],:]=A[[m,k],:];A[:,[k,m]]=A[:,[m,k]]
  inv=pow(int(A[m,m-1]),-1,p);ys=A[m+1:,m-1]*inv%p
  A[m+1:,:]=(A[m+1:,:]-ys[:,None]*A[m,:])%p
  A[:,m]=(A[:,m]+A[:,m+1:]@ys)%p
 polys=np.zeros((n+1,n+1),np.int64);polys[0,0]=1
 for i in range(1,n+1):
  polys[i,1:i+1]=polys[i-1,:i];polys[i,:i]=(polys[i,:i]-A[i-1,i-1]*polys[i-1,:i])%p
  fac=1
  for m in range(i-1,0,-1):
   fac=fac*int(A[m,m-1])%p
   if not fac:break
   c=fac*int(A[m-1,i-1])%p
   if c:polys[i,:m]=(polys[i,:m]-c*polys[m-1,:m])%p
 return polys[n].tolist()
def gcd(a,b):
 a=list(a);b=list(b)
 while b:
  while a and a[-1]==0:a.pop()
  inv=pow(int(b[-1]),-1,p)
  while len(a)>=len(b):
   k=len(a)-len(b);v=a[-1]*inv%p
   for j,c in enumerate(b):a[k+j]=(a[k+j]-v*c)%p
   while a and a[-1]==0:a.pop()
  a,b=b,a
 return [(v*pow(int(a[-1]),-1,p))%p for v in a]
def rank_mod(A):
 A=A.copy();r=0;pivs=[]
 for c in range(A.shape[1]):
  nz=np.flatnonzero(A[r:,c])
  if not len(nz):continue
  k=r+int(nz[0]);A[[k,r],:]=A[[r,k],:];pivot=int(A[r,c]);pivs.append((c,pivot));y=A[r+1:,c]*pow(pivot,-1,p)%p
  A[r+1:,c:]=(A[r+1:,c:]-y[:,None]*A[r,c:])%p;r+=1
  if r==len(A):break
 return r,pivs

def closure(order=1,reach=True):
 # Independent small dense determinant tests of Hessenberg recurrence.
 for dim in range(1,8):
  a=np.array([[(i*17+j*23+i*j*7+int(i==j))%p for j in range(dim)]for i in range(dim)],np.int64)
  expect=[int(x)%p for x in reversed(s.Matrix(a).charpoly().all_coeffs())];assert charpoly(a)==expect
 rng=np.random.default_rng(7459)
 for dim in range(1,13):
  for typ in range(3):
   a=rng.integers(-9,10,size=(dim,dim),dtype=np.int64)
   if typ==1:a[np.abs(np.arange(dim)[:,None]-np.arange(dim)[None,:])>1]=0
   if typ==2:a[:,0]=0
   assert charpoly(a)==[int(x)%p for x in reversed(s.Matrix(a).charpoly().all_coeffs())]
 print('43 independent small controls pass',flush=True)
 n,A,B,V=inputs(order);ens={name:spin_entries(op,n['signs'])for name,op in [('A',A),('Bp',B[1]),('Bm',B[-1])]};pat=np.zeros((1920,1920),np.int8)
 for en in ens.values():
  for i,j in en:pat[i,j]=1
 nc,lab=connected_components(csr_matrix(pat),directed=False);cs=[np.flatnonzero(lab==j)for j in range(nc)]
 assert nc==2 and all(len(c)==960 for c in cs), 'all native invariant blocks must be retained'
 out={'prime':p,'roots':{str(k):v for k,v in roots.items()},'polynomials':{},'gcds':{}}
 for name,en in ens.items():
  for j,idx in enumerate(cs):
   pos={int(x):i for i,x in enumerate(idx)};a=np.zeros((len(idx),len(idx)),np.int64)
   for (u,v),z in en.items():
    if u in pos and v in pos:a[pos[u],pos[v]]=fp(z)
   if name!='A':a[np.diag_indices(len(a))]=(a.diagonal()-order*(1 if name=='Bp'else-1)*roots[s.I])%p
   cp=charpoly(a);out['polynomials'][name+str(j)]=cp
   print(name,j,'char done',flush=True)
 for name in ['Bp','Bm']:
  for i in range(2):
   for j in range(2):
    g=gcd(out['polynomials']['A'+str(j)],out['polynomials'][name+str(i)]);out['gcds'][name+str(i)+str(j)]=g;print('gcd',name,i,j,'degree',len(g)-1,flush=True)

 out['reachability']={}
 if not reach:return out
 for sign in [1,-1]:
  en=spin_entries(V[sign],n['signs']);M=np.zeros((1920,1920),np.int64)
  for (i,j),z in en.items():M[i,j]=fp(z)
  r,piv=rank_mod(M);print('V rank',sign,r,flush=True);out['reachability'][str(sign)]={'rank':r,'pivots':piv}
  if r<1920:
   en=ens['Bp'if sign==1 else'Bm'];BM=np.zeros((1920,1920),np.int64)
   for (i,j),z in en.items():BM[i,j]=fp(z)
   Z=np.hstack([M,BM@M%p]);r,piv=rank_mod(Z);print('V,BV rank',sign,r,flush=True);out['reachability'][str(sign)].update(closure_rank=r,closure_pivots=piv)
  AA=np.zeros((1920,1920),np.int64)
  for (i,j),z in ens['A'].items():AA[i,j]=fp(z)
  r,piv=rank_mod(np.vstack([M,M@AA%p]).T)
  print('V;VA rank',sign,r,flush=True);out['reachability'][str(sign)].update(observability_rank=r,observability_pivots=piv)
 return out

def bezout(a,b):
 x=s.Symbol('x');aa=s.Poly.from_list(list(reversed(a)),x,modulus=p);bb=s.Poly.from_list(list(reversed(b)),x,modulus=p)
 u,v,g=s.gcdex(aa,bb)
 assert g==s.Poly(1,x,modulus=p)
 assert u*aa+v*bb==g
 return {'u': [int(c)%p for c in reversed(u.all_coeffs())], 'v':[int(c)%p for c in reversed(v.all_coeffs())]}

def verify_bezout(data):
 for key in data['gcds']:
  name=key[:2];i,j=map(int,key[2:]);a=data['polynomials']['A'+str(j)];b=data['polynomials'][name+str(i)]
  assert gcd(a,b)==[1]
  data.setdefault('bezout',{})[key]=bezout(a,b)
 return data

def stability():
 K=s.QQ.algebraic_field(s.I,s.sqrt(2));n,A,B,V=inputs()
 @lru_cache(None)
 def cv(v):return K.from_sympy(v)
 @lru_cache(None)
 def blade(a,b):
  c=(-1)**sum((b&((1<<i)-1)).bit_count()for i in range(14)if a>>i&1)
  for i in range(14):
   if (a&b)>>i&1:c*=n['signs'][i]
  return a^b,c

 def mul(A,B):
  by={}
  for (i,j),v in B.items():by.setdefault(i,[]).append((j,v))
  out={}
  for (i,j),v in A.items():
   for k,w in by.get(j,[]):
    row=out.setdefault((i,k),{})
    for a,x in v.items():
     for b,y in w.items():
      mask,c=blade(a,b);row[mask]=row.get(mask,K.zero)+x*y*c
  return {ab:{m:v for m,v in row.items()if v}for ab,row in out.items()if any(row.values())}

 def convert(op):return {ab:{m:cv(v)for m,v in row.items()}for ab,row in op.items()}
 def tr(P):return s.simplify(K.to_sympy(sum((P.get((i,i),{}).get(0,K.zero)for i in range(15)),K.zero)*128))
 def trace_product(P,Q):
  # Independent scalar-trace path: only equal Clifford masks survive trace.
  z=K.zero
  for (i,j),row in P.items():
   other=Q.get((j,i),{})
   for mask,x in row.items():
    if mask in other:z+=x*other[mask]*blade(mask,mask)[1]
  return s.simplify(K.to_sympy(z*128))
 AA=convert(A);powers=[{(i,i):{0:K.one}for i in range(15)}]
 for _ in range(4):powers.append(mul(powers[-1],AA))
 ms=[(-1)**j*trace_product(powers[j],powers[j])for j in range(5)]
 assert tr(AA)==0 and ms[0]==1920
 h=s.Matrix([[ms[i+j]for j in range(3)]for i in range(3)]);det=s.factor(h.det());assert det<0
 out={'input_moments':list(map(str,ms)),'input_hankel_determinant':str(det),'trace_A':'0','output':{}}
 cert=json.loads((ROOT/'lab/process/full-john-packet-certificates.json').read_text())['closure']
 traces=[0]*9
 for block in range(2):
  coeff=list(reversed(cert['polynomials']['A'+str(block)]));v=[960]
  for k in range(1,9):v.append((-sum(coeff[j]*v[k-j]for j in range(1,k))-k*coeff[k])%p)
  traces=[(a+b)%p for a,b in zip(traces,v)]
 assert traces[1]==0
 assert all(traces[2*j]==fp((-1)**j*ms[j])for j in range(5))
 out['independent_Newton_moment_residues']=traces
 for sign,op in B.items():
  BB=convert(op);BB2=mul(BB,BB);m=[s.Integer(1920),-tr(BB2),trace_product(BB2,BB2)];assert tr(BB)==0
  d=s.factor(m[0]*m[2]-m[1]**2)
  if sign==1:assert m[1]<0
  else:assert d<0
  out['output'][str(sign)]={'moments':list(map(str,m)),'hankel2_determinant':str(d),'trace':'0'}
 return out


def preservation():
 from printed_equation_jets_symbol_probe import engine
 from cw_fullsystem_domain_probe import D,add as fa,scale as fs
 en=engine(D);seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)};freq={0:1,1:1,4:6}
 def P(r,T):return en.Phi(en.wedge({(1<<a,0):s.I*r*v for a,v in freq.items()},T))if r else{}
 T={r:fs(s.Rational(1,2),fa(fs(12,seed),fs(-1,P(r,seed))))for r in [1,-1]}
 for r in [1,-1]:assert not fa(fs(12,T[r]),P(r,T[r]))
 forces={r:{}for r in [-2,0,2]}
 for a in [-1,1]:
  for b in [-1,1]:forces[a+b]=fa(forces[a+b],en.Phi(en.wedge(T[a],T[b])))
 x=s.Symbol('x');corr={};data={}
 for r,force in forces.items():
  if r==0:correction=fs(-s.Rational(1,12),force);den=12
  else:
   q=sum(D[a]*(r*v)**2 for a,v in freq.items());m=x*(x*x-48*q)*(x*x+4*q);den=m.subs(x,-12);assert den!=0
   h=s.div(m-den,x+12,x)[0];powers=[force]
   for _ in range(4):powers.append(P(r,powers[-1]))
   correction={}
   for j in range(5):correction=fa(correction,fs(h.expand().coeff(x,j)/den,powers[j]))
  assert not fa(fa(fs(12,correction),P(r,correction)),force)
  corr[r]=correction;data[str(r)]={'forcing_terms':len(force),'correction_terms':len(correction),'denominator':str(den),'correction':[[a,b,str(v)]for(a,b),v in sorted(correction.items())]}
 conj=lambda z:{k:s.conjugate(v)for k,v in z.items()}
 assert corr[-2]==conj(corr[2]) and corr[0]==conj(corr[0])
 # The same owned Clifford insertion, not an unrelated John quadratic pair.
 n,ops,M,J,H,X,N=__import__('native_graph_preservation_probe').fixture();roots2=[s.sqrt(abs(d))for d in n['signs']]
 for r,T2 in corr.items():
  W={}
  for(form,blade),v in T2.items():
   assert form.bit_count()==1;a=form.bit_length()-1
   rho=v*roots2[a]/s.prod(roots2[b]for b in range(14)if blade>>b&1)
   term=n['qcomp'](N[a],{(j,j):{blade:rho}for j in range(15)})
   for ab,row in term.items():
    dest=W.setdefault(ab,{})
    for m,z in row.items():dest[m]=s.expand(dest.get(m,0)-z)
  W={ab:{m:v for m,v in row.items()if v!=0}for ab,row in W.items()if any(v!=0 for v in row.values())}
  data[str(r)]['insertion_blocks']=len(W);data[str(r)]['insertion_terms']=sum(map(len,W.values()))
 # Exact finite control of graph bookkeeping, with independently solved 2x2 blocks.
 A=s.Matrix([[0,1],[-2,0]]);Vs={1:s.Matrix([[1,2],[0,1]]),-1:s.Matrix([[0,1],[2,1]])}
 Bs={1:s.diag(1,-3),-1:s.Matrix([[2,1],[0,-4]])};B2={1:s.Matrix([[-1,1],[0,-2]]),-1:s.diag(3,-5)};W0=s.eye(2);Ws={1:s.Matrix([[1,0],[1,1]]),-1:s.Matrix([[0,1],[1,0]])}
 def solve(B,nu,R):
  h=s.Matrix(2,2,s.symbols('h:4'));sol=s.solve(list(s.I*nu*h+h*A-B*h-R),list(h));assert len(sol)==4
  hh=h.subs(sol);assert s.simplify(s.I*nu*hh+hh*A-B*hh-R)==s.zeros(2);return hh
 h={r:solve(Bs[r],r,Vs[r])for r in [1,-1]};G2=W0+Vs[1]*h[-1]+Vs[-1]*h[1]
 h2={r:solve(B2[r],2*r,Ws[r]+Vs[r]*h[r])for r in [1,-1]}
 assert s.simplify(G2-W0-Vs[1]*h[-1]-Vs[-1]*h[1])==s.zeros(2)
 spectral=verify_bezout(closure(order=2,reach=False))
 return {'connection_order2':data,'second_harmonic_spectral':spectral,'central_feedback':'G2=W0+V_plus H_minus+V_minus H_plus; central embedding identity','side_forcing':'W_(2s)+V_s H_s','control':'Exact2x2 Sylvester and central-feedback bookkeeping passed','scope':'Formal same-history epsilon² frozen coefficient expansion; no all-order, stability or physical selection.'}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--stage',choices=['closure','stability','preservation'],default='closure');ap.add_argument('--verify',action='store_true');ap.add_argument('--write',action='store_true');args=ap.parse_args()
 dest=ROOT/'lab/process/full-john-packet-certificates.json'
 if args.stage=='closure':result=verify_bezout(closure())
 elif args.stage=='stability':result=stability()
 else:result=preservation()
 result=json.loads(json.dumps(result)) # Normalize tuple pivots to JSON lists before replay comparison.
 old=json.loads(dest.read_text())if dest.exists()else{}
 if args.verify:
  assert old[args.stage]==result;print('verified',args.stage)
 elif args.write:
  old[args.stage]=result;dest.write_text(json.dumps(old,indent=2)+'\n');print('written',args.stage)
 else:print(json.dumps(result))
if __name__=='__main__':main()
