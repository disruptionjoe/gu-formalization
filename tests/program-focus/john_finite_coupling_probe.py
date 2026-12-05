#!/usr/bin/env python3
"""Validated native second-order John matrices; no physical-state prescription."""
import os
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[key]='1'
import sys,json,argparse
from pathlib import Path
sys.dont_write_bytecode=True
import numpy as np,sympy as s,mpmath as mp
from scipy.linalg import eig,solve_sylvester
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from functools import lru_cache
import full_john_packet_probe as f
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/john-finite-coupling-certificates.json'
u=2.0**-53;mp.iv.dps=70
assert np.finfo(float).eps==2*u

def up(x):return float(np.nextafter(float(x)*(1+1e-10)+1e-290,np.inf))
def ab(x):return abs(x.real)+abs(x.imag)
def norm(x):
 assert np.isfinite(x).all() and np.max(ab(x))<1e100
 return up(np.max(np.sum(ab(x),axis=1)) if x.ndim==2 else np.max(ab(x)))
def gamma(n):return up(16*n*u/(1-16*n*u))
def prod_error(A,B):return up(gamma(A.shape[-1])*norm(A)*norm(B))

def data():
 n,A,B,V=f.inputs();rt=[s.sqrt(abs(d))for d in n['signs']]+[s.Integer(1)];E={};D={};pat=np.zeros((1920,1920),np.int8)
 for key,op in {'A':A,'Bp':B[1],'Bm':B[-1],'Vp':V[1],'Vm':V[-1]}.items():
  E[key]={ij:s.expand(v*rt[ij[0]//128]/rt[ij[1]//128])for ij,v in f.spin_entries(op,n['signs']).items()};D[key]=f.dense(E[key])
  if key in ['A','Bp','Bm']:
   for i,j in E[key]:pat[i,j]=1
 nc,labels=connected_components(csr_matrix(pat),directed=False);ids=[np.flatnonzero(labels==j)for j in range(nc)];assert nc==2 and all(len(ix)==960 for ix in ids)
 for key in ['A','Bp','Bm']:assert all(labels[i]==labels[j]for i,j in E[key])
 for key,en in E.items():
  er=0.
  for val in set(en.values()):
   z=complex(val);b=abs(ivx(s.re(val))-mp.iv.mpf(z.real))+abs(ivx(s.im(val))-mp.iv.mpf(z.imag));er=max(er,float(b.b))
  counts=np.bincount([i for i,j in en],minlength=1920);assert up(er*max(counts))<4e-14
 for sg,key in [(1,'Bp'),(-1,'Bm')]:
  rowerr=np.zeros(1920)
  for (i,j),val in E[key].items():
   exact=val-s.I*sg if i==j else val;rounded=D[key][i,j]-1j*sg if i==j else D[key][i,j]
   z=abs(ivx(s.re(exact))-mp.iv.mpf(float(rounded.real)))+abs(ivx(s.im(exact))-mp.iv.mpf(float(rounded.imag)))
   rowerr[i]+=float(z.b)
  assert up(max(rowerr))<4e-14
 return E,D,ids

def twosum(a,b):
 z=a+b;t=z-a;e=(a-(z-t))+(b-t);return z,e
def safe_input(z):
 z=np.asarray(z);nz=abs(z)[abs(z)>0];assert not len(nz) or (nz.min()>=1e-100 and nz.max()<=1e100)
def twoprod(a,b):
 # Inputs are globally range-checked before native residual loops and in controls.
 split=134217729.
 p=a*b;ca=split*a;ah=ca-(ca-a);al=a-ah;cb=split*b;bh=cb-(cb-b);bl=b-bh;e=((ah*bh-p)+ah*bl+al*bh)+al*bl;return p,e
def plus(ah,al,bh,bl):
 z,e=twosum(ah,bh);t=al+bl;c=e+t;err=(u*(abs(al)+abs(bl)+abs(e)+abs(t))+1e-290)*(1+1e-10);h,l=twosum(z,c);return h,l,err
def mul(ah,al,b):
 p,e=twoprod(ah,b);t=al*b;c=e+t;err=(u*(abs(al*b)+abs(e)+abs(t))+1e-290)*(1+1e-10);h,l=twosum(p,c);return h,l,err
@lru_cache(None)
def ivx(x):
 if x.is_Rational:return mp.iv.mpf(int(x.p))/int(x.q)
 if x.is_Add:return sum((ivx(v)for v in x.args),mp.iv.mpf(0))
 if x.is_Mul:
  z=mp.iv.mpf(1)
  for v in x.args:z*=ivx(v)
  return z
 if x.is_Pow and x.exp==s.Rational(1,2):return mp.iv.sqrt(ivx(x.base))
 raise ValueError(x)
@lru_cache(None)
def entry(x):
 out=[]
 for y in [s.re(x),s.im(x)]:
  z=ivx(y);h=float(z.mid);r=z-mp.iv.mpf(h);l=float(r.mid);er=float(abs(r-mp.iv.mpf(l)).b)*(1+1e-10)+1e-290;out.extend([h,l,er])
 for v in [out[0],out[1],out[3],out[4]]:safe_input(v)
 return out
def product(v,z):
 ar,al,ae,ai,ail,aie=entry(v);rh,rl,re=mul(ar,al,z.real);h,l,e=mul(ai,ail,z.imag);rh,rl,er=plus(rh,rl,-h,-l);re+=e+er+ae*abs(z.real)+aie*abs(z.imag)
 ih,il,ie=mul(ar,al,z.imag);h,l,e=mul(ai,ail,z.real);ih,il,er=plus(ih,il,h,l);ie+=e+er+ae*abs(z.imag)+aie*abs(z.real)
 return rh,rl,ih,il,(re+ie)*(1+1e-10)+1e-280

def powers(D,ids):
 ps={};bd={};summary={}
 for key in ['A','Bp','Bm']:
  for j,ix in enumerate(ids):
   A=D[key][np.ix_(ix,ix)];ein=4e-14
   if key=='A':T=A/4;et=ein/4
   else:
    sg=1 if key=='Bp'else-1;A=A-1j*sg*np.eye(960);T=np.linalg.inv(A)*4;de=up(norm(np.eye(960)-T@A/4)+prod_error(T,A/4)+norm(T)*ein/4);assert de<1;et=up(norm(T)*de/(1-de))
   P=np.eye(960,dtype=complex);ns=[1.];ds=[]
   for m in range(1,129):
    ds.append(up(prod_error(P,T)+norm(P)*et));P=P@T;ns.append(norm(P))
   dt=up(sum(ds));assert dt<1e-4;M=up(max(ns)/(1-dt));ep=up(M*dt);ps[key,j]=np.array(ns);bd[key,j]=ep
   summary[key+str(j)]={'defect_sum':dt,'power_error':ep};print('power',key,j,dt,ep,flush=True)
 betas={}
 for sg,bn in [(1,'Bp'),(-1,'Bm')]:
  for j in range(2):
   for k in range(2):
    qa=ps['A',k]+bd['A',k];qy=ps[bn,j]+bd[bn,j];q=up(qa[-1]*qy[-1]);assert q<.03
    beta=up(sum(qa[:-1]*qy[1:])/4/(1-q));assert beta<(15400 if sg==1 else 54);betas[sg,j,k]=beta
 print('Sylvester inverse bounds passed',flush=True)
 return betas

def graphs(D,ids):
 H={}
 for sg,bn,vn in [(1,'Bp','Vp'),(-1,'Bm','Vm')]:
  h=np.zeros((1920,1920),complex)
  for rows in ids:
   for cols in ids:
    a=D['A'][np.ix_(cols,cols)];b=D[bn][np.ix_(rows,rows)]-1j*sg*np.eye(960);vv=D[vn][np.ix_(rows,cols)];hh=solve_sylvester(-b,a,vv)
    # Numerical refinement only. Exact-entry DD residual below decides acceptance.
    ca=csr_matrix(a);cb=csr_matrix(b);res=(ca.T@hh.T).T-cb@hh-vv;hh-=solve_sylvester(-b,a,res);h[np.ix_(rows,cols)]=hh
  H[sg]=h
 return H

def residuals(E,H,ids):
 resout={}
 for sg,bn,vn in [(1,'Bp','Vp'),(-1,'Bm','Vm')]:
  h=H[sg];safe_input(h.real);safe_input(h.imag);rh=np.zeros_like(h.real);rl=rh.copy();ih=rh.copy();il=rh.copy();er=rh.copy()
  colcounts=np.bincount([j for i,j in E['A']],minlength=1920);rowcounts=np.bincount([i for i,j in E[bn]],minlength=1920);assert max(colcounts)+max(rowcounts)+2<=512
  def add_at(idx,val,z):
   a,b,c,d,e=product(val,z);ph,pl,pe=plus(rh[idx],rl[idx],a,b);qh,ql,qe=plus(ih[idx],il[idx],c,d);rh[idx]=ph;rl[idx]=pl;ih[idx]=qh;il[idx]=ql;er[idx]+=e+pe+qe
  for (i,j),val in E['A'].items():add_at((slice(None),j),val,h[:,i])
  for (i,j),val in E[bn].items():add_at((i,slice(None)),-val,h[j,:])
  for i in range(1920):add_at((i,slice(None)),s.I*sg,h[i,:])
  for (i,j),val in E[vn].items():add_at((i,j),-val,np.array(1+0j))
  absr=abs(rh)+abs(rl)+abs(ih)+abs(il);err=er*(1+1e-8)+1e-270
  for j,rows in enumerate(ids):
   for k,cols in enumerate(ids):
    rr=np.ix_(rows,cols);bound=up(np.max(np.sum(absr[rr]+err[rr],axis=1)));resout[sg,j,k]=bound
    print('native H residual',sg,j,k,bound,flush=True)
 return resout

def feedback(D,H,betas,res):
 he={}
 for sg in [1,-1]:he[sg]=up(max(sum(betas[sg,j,k]*res[sg,j,k]for k in range(2))for j in range(2)))
 G=D['Vp']@H[-1]+D['Vm']@H[1]
 ge=up(prod_error(D['Vp'],H[-1])+prod_error(D['Vm'],H[1])+8*u*norm(G)+4e-14*(norm(H[-1])+norm(H[1]))+(norm(D['Vp'])+4e-14)*he[-1]+(norm(D['Vm'])+4e-14)*he[1])
 print('G error',ge,'norm',norm(G),flush=True)
 return G,ge

def finite_pairs(D,G,ge):
 result=[]
 for ep in [.01,.1]:
  rho=ep**2;M=D['A']+rho*G;ev,vs=eig(M);k=ev.real.argmax();la=ev[k];v=vs[:,k];p=int(abs(v).argmax());v=v/v[p];v[p]=1+0j;assert v[p]==1+0j;N=1920;a=.001
  C=np.zeros((N+1,N+1),complex);C[:N,:N]=M-la*np.eye(N);C[:N,N]=-a*v;C[N,p]=1;R=np.linalg.inv(C)
  # eps is the exact rational1/100 or1/10. Include rho multiplication representation error.
  me=up(4e-14+rho*ge+16*u*(norm(D['A'])+rho*norm(G)));ce=up(me+16*u*(norm(M)+abs(la)+norm(v)))
  F=np.r_[M@v-la*v,v[p]-1];fe=up(prod_error(M,v)+16*u*(abs(la)+norm(M))*norm(v)+me*norm(v));eta=up(norm(R@F)+prod_error(R,F)+norm(R)*fe);delta=up(norm(np.eye(N+1)-R@C)+prod_error(R,C)+norm(R)*ce)
  disc=(1-delta)**2-8*a*norm(R)*eta;assert disc>0,(ep,eta,delta,disc)
  r=up(2*eta/(1-delta+np.sqrt(disc))*1.25);q=up(delta+2*a*norm(R)*r);assert q<1 and eta+q*r<r,(ep,eta,delta,r,q)
  print('finite pair',ep,la,'eta',eta,'radius',a*r,'q',q,flush=True)
  if ep==.01:assert .60943<la.real-a*r and la.real+a*r<.60945;assert 2.76739<la.imag-a*r and la.imag+a*r<2.76742
  else:assert 1.22790<la.real-a*r and la.real+a*r<1.22794;assert -3.34950<la.imag-a*r and la.imag+a*r<-3.34944
  result.append({'epsilon':str(ep),'real_interval':[.60943,.60945]if ep==.01 else[1.22790,1.22794],'imag_interval':[2.76739,2.76742]if ep==.01 else[-3.34950,-3.34944],'status':'ESTABLISHED isolated growing eigenvalue; continued-branch identity UNDETERMINED'})
 return result

def local_window(E,D,G,ge,ids):
 # Re-certify base eigenpair with exact-entry DD residual, retaining full other block.
 ix=ids[1];vals,vs=eig(D['A'][np.ix_(ix,ix)]);k=np.lexsort((vals.imag,vals.real))[-1];la=vals[k];v=np.zeros(1920,complex);v[ix]=vs[:,k];p=int(abs(v).argmax());v=v/v[p];v[p]=1+0j;assert v[p]==1+0j
 safe_input(v.real);safe_input(v.imag)
 N=1920;C=np.zeros((N+1,N+1),complex);C[:N,:N]=D['A']-la*np.eye(N);C[:N,N]=-v;C[N,p]=1;R=np.linalg.inv(C)
 rh=np.zeros(N);rl=rh.copy();ih=rh.copy();il=rh.copy();er=rh.copy()
 def accum(i,val,z):
  a,b,c,d,e=product(val,z);rh[i],rl[i],x=plus(rh[i],rl[i],a,b);ih[i],il[i],y=plus(ih[i],il[i],c,d);er[i]+=e+x+y
 for (i,j),val in E['A'].items():accum(i,val,np.array(v[j]))
 lr=s.Rational(float(la.real));li=s.Rational(float(la.imag))
 for i in range(N):accum(i,-lr-s.I*li,np.array(v[i]))
 F=np.r_[rh+rl+1j*(ih+il),0];fe=up(np.max(er)*(1+1e-8)+4*u*(np.max(abs(rh)+abs(rl)+abs(ih)+abs(il))))
 ce=up(4e-14+16*u*(norm(D['A'])+abs(la)));eta=up(norm(R@F)+prod_error(R,F)+norm(R)*fe);delta=up(norm(np.eye(N+1)-R@C)+prod_error(R,C)+norm(R)*ce);r=1e-10;q=up(delta+2*norm(R)*r);assert q<1 and eta+q*r<r
 assert .6096825124<la.real-r and la.real+r<.6096825128
 d=up(delta+2*norm(R)*r);rv=up(norm(R)/(1-d));rlam=up(np.sum(ab(R[-1,:]))+d*norm(R)/(1-d));print("local inverse",rv,rlam,eta,delta,flush=True);assert rv<60000 and rlam<130
 b=np.r_[G@v,0];z=-R@b;rr=C@z+b;err=up(prod_error(C,z)+prod_error(G,v)+16*u*norm(b)+(ce+2*r)*norm(z)+ge*norm(v)+(norm(G)+ge)*r)
 ze=up(rv*(norm(rr)+err));assert norm(z[:-1])+ze<19000
 # Re-certify the derivative at THIS exact eigenpair; overlapping boxes do not identify roots.
 le=up(rlam*(norm(rr)+err));assert -.91<z[-1].real-le and z[-1].real+le<-.90
 assert ab(z[-1])+le<110
 print('fresh slope',z[-1],'error',le,flush=True)
 assert norm(G)+ge<5630
 K=s.Integer(19000);L=s.Integer(110);Rv=s.Integer(60000);Rl=s.Integer(130);g=s.Integer(5630);h=s.Rational(1,10**11)
 K2=2*Rl*K*(g+2*L);qq=h*(g+4*L)*max(Rv,Rl*K/L)
 assert qq<s.Rational(1,2) and 2*Rv*(g+2*L)*h<1 and K2*h<L
 assert K2*h<s.Rational(90,100)
 print('local window',float(h),'K2',K2,'q',qq,flush=True)
 return {'rho_interval':['0','1e-11'],'epsilon_upper':'sqrt(1e-11)','Taylor_remainder_bound':str(K2)+' rho^2','real_shift_bounds':['(-0.91-0.28899)rho','(-0.90+0.28899)rho'],'status':'ESTABLISHED strictly reduced growth for0<rho<=1e-11; still positive growth','fixed_sample_branch_tracking':'UNDETERMINED'}

def controls():
 from fractions import Fraction as Fr
 tests=[(.1,.2),(1e60,1e-60),(1.23456789012345,-1.23456789012344),(2**-50,2**50),(-3.25,7.125)]
 for a,b in tests:
  safe_input(a);safe_input(b)
  x,y=twosum(np.array(a),np.array(b));assert Fr(float(x))+Fr(float(y))==Fr(a)+Fr(b)
  x,y=twoprod(np.array(a),np.array(b));assert Fr(float(x))+Fr(float(y))==Fr(a)*Fr(b)
  al=a*2**-54;bl=b*2**-54
  x,y,e=plus(np.array(a),np.array(al),np.array(b),np.array(bl));actual=abs(Fr(float(x))+Fr(float(y))-Fr(a)-Fr(al)-Fr(b)-Fr(bl));assert actual<=Fr(float(e))
  x,y,e=mul(np.array(a),np.array(al),np.array(b));actual=abs(Fr(float(x))+Fr(float(y))-(Fr(a)+Fr(al))*Fr(b));assert actual<=Fr(float(e))
 # Independent exact noncommutative coefficient bookkeeping for all harmonics.
 eps=s.symbols('eps');A=s.Symbol('A',commutative=False);G=s.Symbol('G',commutative=False)
 H={0:s.Integer(1),1:s.Symbol('Hp',commutative=False),-1:s.Symbol('Hm',commutative=False),2:s.Symbol('H2p',commutative=False),-2:s.Symbol('H2m',commutative=False)}
 V={j:s.Symbol('V'+str(j),commutative=False)for j in [1,-1]};W={j:s.Symbol('W'+str(j),commutative=False)for j in [2,-2]}
 # Eliminate the owned free+frequency Sylvester terms exactly.
 residual={}
 for j in range(-4,5):
  free=0
  if j==0:free=eps**2*G
  elif abs(j)==1:free=eps*V[j]+eps**3*H[j]*G
  elif abs(j)==2:sg=j//2;free=eps**2*(W[j]+V[sg]*H[sg])+eps**4*H[j]*G
  rhs=0
  for k,vv in V.items():
   if j-k in H:rhs+=eps**(1+abs(j-k))*vv*H[j-k]
  for k,ww in W.items():
   if j-k in H:rhs+=eps**(2+abs(j-k))*ww*H[j-k]
  residual[j]=s.expand((free-rhs).subs(G,V[1]*H[-1]+V[-1]*H[1]))
 for j,rr in residual.items():
  assert s.expand(rr).coeff(eps,0)==0 and s.expand(rr).coeff(eps,1)==0 and s.expand(rr).coeff(eps,2)==0
  if j%2==0:assert rr.coeff(eps,3)==0
 assert residual[0]==-eps**4*W[2]*H[-2]-eps**4*W[-2]*H[2]
 # Exact arbitrary fourth-order sensitivity, not a native correction.
 c,rho,z=s.symbols('c rho z');M=s.Matrix([[2,3],[0,-1]]);assert s.expand((z*s.eye(2)-M-c*rho**2*s.eye(2)).det()-( (z-c*rho**2)*s.eye(2)-M).det())==0
 return {'DD_controls':'Fraction exact TwoSum/TwoProd and bounded low-part errors; cancellation and exponent separation','graph_residual':{str(j):str(v)for j,v in residual.items()},'central_order':4,'side_order':3,'higher_order_sensitivity':'c epsilon^4 I shifts eigenvalues exactly, preserving the second-order jet and parity; generic inference control only','full_evolution_transfer':'UNDETERMINED: all-order connection/graph remainder and an evolution-domain bound not established'}

def run():
 control=controls();E,D,ids=data();betas=powers(D,ids);H=graphs(D,ids);res=residuals(E,H,ids);G,ge=feedback(D,H,betas,res);assert ge<1e-5
 pairs=finite_pairs(D,G,ge);local=local_window(E,D,G,ge,ids)
 return {'status':'ESTABLISHED local damping window, implicit feedback enclosure and two finite growing eigenvalues; fixed-sample branch tracking and native all-order transfer UNDETERMINED','basis':'29468566e','carrier':'complex full K95 E1920; computational similarity only','Sylvester_bounds':{'plus_upper':15400,'minus_upper':54,'power':128,'contraction_upper':.03},'G2_error_upper':1e-5,'finite_pairs':pairs,'local':local,'controls':control,'arithmetic':'binary64 round-to-nearest; exact-transform compensated residual;70dps native-entry intervals; gamma16n and explicit underflow/range/accumulation guards','physical_effect':'none; no state, pairing, boundary, coupling or measure adopted'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');a=p.parse_args();r=run()
 if a.verify:assert json.loads(OUT.read_text())==r
 else:OUT.write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps(r,indent=2))
