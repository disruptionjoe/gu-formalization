#!/usr/bin/env python3
"""Native coefficient growth diagnostics. Numeric discovery is not acceptance."""
import os
for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[k]='1'
import sys,json,argparse
from pathlib import Path
import sympy as s
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/growth-certification-certificates.json'
def lattice():
 n,l,lam,z=s.symbols('n l lam z');r2=(s.Rational(21,2)*n-3*l)**2+36*(n-l)**2;form=s.Rational(45,4)*((2*l-3*n)**2+4*n*n);assert s.expand(r2-form)==0
 A=[1,12,22,30,36,40,42]+list(range(-1,-13,-1));checks=[]
 for a in A:
  # P(tau)^2=4a norm(tau); norm(lambda dt+i k)=-lambda²-r².
  q=-lam**2-r2;root=-r2-s.Rational(36,a)
  assert s.expand((144-4*a*q).subs(lam**2,root))==0
  checks.append({'a':a,'lambda_squared':str(root),'zero_mode_squared':str(-s.Rational(36,a))})
 for ni in range(-7,8):
  for li in range(-7,8):
   v=r2.subs({n:ni,l:li});assert v==0 if ni==li==0 else v>=45
 assert r2.subs({n:0,l:1})==45
 # Independent Fraction evaluation of the completed-square identity, not sympy expansion.
 from fractions import Fraction as F
 for ni,li in [(0,1),(1,0),(1,1),(2,3),(-3,5)]:assert (F(21,2)*ni-3*li)**2+36*(ni-li)**2==F(45,4)*((2*li-3*ni)**2+4*ni**2)
 # Zero generalized symbol block is invertible in kappa+P: no extra characteristic root.
 N=s.Matrix([[0,1],[0,0]]);assert (12*s.eye(2)+N)*(s.eye(2)/12-N/144)==s.eye(2)
 null_inverse=sum((-z)**j/s.Integer(12)**(j+1) for j in range(40))
 assert s.rem((12+z)*null_inverse-1,z**40,z)==0
 P1=s.Matrix([[0,-2],[-2,0]]);v1=s.Matrix([1,1]);assert (12*s.eye(2)+6*P1)*v1==s.zeros(2,1)
 return {'zero_mode_witness':'native A1 channel beta+Gamma beta; P_dt eigenvalue -2, temporal rate6', 'null_covector_control':'Polynomial continuation gives P^40=0 at q=0; finite degree39 inverse of 12I+P', 'status':'ESTABLISHED','spatial_square':str(s.expand(r2)),'integer_factor':'45/4*((2l-3n)^2+4n^2)','minimum_nonzero_r_squared':45,'dispersion':checks,'growth_bound':6,'nonzero_labels':'all temporal exponential exponents imaginary; no semigroup/Jordan norm bound asserted','zero_label':'rates +/-6/sqrt(j), j=1..12; oscillatory positive-a channels also present','preservation':'spatial lattice closed under addition; zero mode already forced; no zero-mode deletion','scope':'Frozen printed connection linear homogeneous exponential modes only, not completed fermion A or nonlinear error.'}
def feedback():
 import numpy as np,mpmath as mp
 from scipy.linalg import eig
 from scipy.sparse import csr_matrix
 from scipy.sparse.csgraph import connected_components
 import full_john_packet_probe as f
 mp.iv.dps=70;u=2.0**-53
 n,AA,BB,VV=f.inputs();ops={'A':AA,'Bp':BB[1],'Bm':BB[-1],'Vp':VV[1],'Vm':VV[-1]}
 rt=[s.sqrt(abs(d))for d in n['signs']]+[s.Integer(1)];E={};D={};pat=np.zeros((1920,1920),np.int8)
 for name,op in ops.items():
  en=f.spin_entries(op,n['signs']);E[name]={ij:s.expand(v*rt[ij[0]//128]/rt[ij[1]//128])for ij,v in en.items()};D[name]=f.dense(E[name])
  if name in ['A','Bp','Bm']:
   for i,j in E[name]:pat[i,j]=1
 nc,labels=connected_components(csr_matrix(pat),directed=False);assert nc==2
 for j in range(nc):D['ids'+str(j)]=np.flatnonzero(labels==j);assert len(D['ids'+str(j)])==960
 # Deterministic discovery only; subsequent interval/contraction tests certify it.
 ix=D['ids1'];vals,vs=eig(D['A'][np.ix_(ix,ix)]);sel=np.lexsort((vals.imag,vals.real))[-1];la=vals[sel];v=vs[:,sel];pv=int(np.argmax(abs(v)));v=v/v[pv]
 assert .60<la.real<.62 and 2.7<la.imag<2.9
 assert v[pv]==1+0j
 for name in ['A','Bp','Bm']:
  assert all(labels[i]==labels[j] for i,j in E[name])
 for name,en in E.items():
  assert all(D[name][ij]==complex(val) for ij,val in en.items())
 C=np.zeros((961,961),complex);C[:960,:960]=D['A'][np.ix_(ix,ix)]-la*np.eye(960);C[:960,960]=-v;C[960,pv]=1
 D.update(lambda1=la,v1=v,pivot1=pv,R1=np.linalg.inv(C))
 def up(x):return float(np.nextafter(float(x)*(1+1e-10)+1e-290,np.inf))
 def ab(A):return np.abs(A.real)+np.abs(A.imag)
 def norm(A):
  assert np.isfinite(A).all() and np.max(ab(A))<1e100
  return up(np.max(np.sum(ab(A),axis=1)) if A.ndim==2 else np.max(ab(A)))
 def gamma(n):return up(16*n*u/(1-16*n*u))
 # IEEE binary64 conventional dot products: gamma16n includes complex multiply/add
 # and residual formation. Relative1e-10 padding dominates <=1920-term sums.
 # Absolute1e-290 covers gradual-underflow errors; finite magnitudes preclude overflow.
 def product_error(A,B):
  assert A.shape[-1]<=1920
  return up(gamma(A.shape[-1])*norm(A)*norm(B))
 def ivx(x):
  if x.is_Rational:return mp.iv.mpf(int(x.p))/int(x.q)
  if x.is_Add:return sum((ivx(v)for v in x.args),mp.iv.mpf(0))
  if x.is_Mul:
   z=mp.iv.mpf(1)
   for v in x.args:z*=ivx(v)
   return z
  if x.is_Pow and x.exp==s.Rational(1,2):return mp.iv.sqrt(ivx(x.base))
  raise ValueError(x)
 errs={}
 for name,en in E.items():
  maxe=0
  for val in set(en.values()):
   c=complex(val);er=abs(ivx(s.re(val))-mp.iv.mpf(c.real))+abs(ivx(s.im(val))-mp.iv.mpf(c.imag));maxe=max(maxe,float(er.b))
  # Sum errors only on support, with safe uniform rounding.
  counts=np.bincount([i for i,j in en],minlength=1920);errs[name]=up(maxe*int(max(counts)))
 print('inputerr',errs,flush=True)
 # Krawczyk contraction for one simple growing eigenpair in invariantblock1.
 j=1;ix=D['ids1'];A=D['A'][np.ix_(ix,ix)];lam=complex(D['lambda1']);v=D['v1'];p=int(D['pivot1']);R=D['R1'];N=len(v)
 C=np.zeros((N+1,N+1),complex);C[:N,:N]=A-lam*np.eye(N);C[:N,N]=-v;C[N,p]=1
 # Outward interval residual at exact binary candidate v,lambda, exact native entries.
 from functools import lru_cache
 @lru_cache(None)
 def pair(val):return ivx(s.re(val)),ivx(s.im(val))
 def mul(ar,ai,br,bi):return ar*br-ai*bi,ar*bi+ai*br
 v_iv=[(mp.iv.mpf(float(c.real)),mp.iv.mpf(float(c.imag)))for c in v];lr,li=mp.iv.mpf(lam.real),mp.iv.mpf(lam.imag);ff=[[-mul(lr,li,*w)[0],-mul(lr,li,*w)[1]]for w in v_iv];lookup={int(g):k for k,g in enumerate(ix)}
 for (row,col),val in E['A'].items():
  if row not in lookup:continue
  assert col in lookup
  ar,ai=pair(val);br,bi=v_iv[lookup[col]];cr,ci=mul(ar,ai,br,bi);ff[lookup[row]][0]+=cr;ff[lookup[row]][1]+=ci
 F=np.zeros(N+1,complex);ferrvec=np.zeros(N+1)
 for i,(fr,fi)in enumerate(ff):
  cr=float(fr.mid);ci=float(fi.mid);F[i]=cr+1j*ci;er=abs(fr-mp.iv.mpf(cr))+abs(fi-mp.iv.mpf(ci));ferrvec[i]=up(float(er.b))
 F[N]=v[p]-1;ferrvec[N]=8*u*abs(v[p]-1)
 eta=up(norm(R@F)+product_error(R,F)+np.max(ab(R)@ferrvec)*(1+1e-10))
 cerr=up(errs['A']+16*u*(norm(A)+abs(lam)));delta=up(norm(np.eye(N+1)-R@C)+product_error(R,C)+norm(R)*cerr)
 print('kraw eta delta R',eta,delta,norm(R),flush=True)
 r=1e-5
 for candidate in [1e-12,1e-11,1e-10,1e-9,1e-8,1e-7,1e-6,1e-5]:
  q=up(delta+2*norm(R)*candidate)
  if q<1 and eta+q*candidate<candidate:r=candidate;break
 q=up(delta+2*norm(R)*r);assert q<1 and eta+q*r<r,(eta,delta,q,r)
 print('ROOTCERT',lam,'radius',r,'q',q,flush=True)
 # Full source supported on block1; solve exact resolvent with lambda uncertainty.
 vfull=np.zeros(1920,complex);vfull[ix]=v;vbound=norm(vfull);v_error=r
 ys={};yerrs={}
 for sg,bn,vn in [(1,'Bp','Vp'),(-1,'Bm','Vm')]:
  B=D[bn];V=D[vn];rhs=V@vfull;rhs_error=up(product_error(V,vfull)+errs[vn]*vbound+(norm(V)+errs[vn])*v_error)
  y=np.zeros(1920,complex);error=0
  for bid in [0,1]:
   rows=D['ids'+str(bid)];bb=B[np.ix_(rows,rows)];M=(lam+1j*sg)*np.eye(N)-bb;Y=np.linalg.inv(M);yy=Y@rhs[rows];Merr=up(errs[bn]+r+16*u*(abs(lam)+norm(bb)+1));de=up(norm(np.eye(N)-Y@M)+product_error(Y,M)+norm(Y)*Merr);assert de<1e-7,(bn,bid,de)
   residual=M@yy-rhs[rows];re=up(norm(residual)+product_error(M,yy)+8*u*norm(rhs[rows])+Merr*norm(yy)+rhs_error);ye=up(norm(Y)*re/(1-de));print('resolvent',bn,bid,'inv',norm(Y),'defect',de,'yerror',ye,flush=True);y[rows]=yy;error=max(error,ye)
  ys[sg]=y;yerrs[sg]=error
 Gv=D['Vp']@ys[-1]+D['Vm']@ys[1];ge=up(product_error(D['Vp'],ys[-1])+product_error(D['Vm'],ys[1])+8*u*norm(Gv)+errs['Vp']*norm(ys[-1])+errs['Vm']*norm(ys[1])+(norm(D['Vp'])+errs['Vp'])*yerrs[-1]+(norm(D['Vm'])+errs['Vm'])*yerrs[1]);pivot=int(np.argmax(ab(Gv)));print('GVCERT',pivot,Gv[pivot],'error',ge,'norm',norm(Gv),flush=True)
 print('nonzero',ab(Gv)[pivot]>ge,flush=True)
 # Derivative of the normalized simple eigenpair for A+tG2, with t=epsilon².
 b=np.r_[Gv[ix],0];z=R@b
 # Residual of Ctrue z=btrue; Ctrue differs in A,lambda,v and b in G2v.
 res=C@z-b;reserr=up(product_error(C,z)+8*u*norm(b)+cerr*norm(z)+r*(norm(z[:N])+ab(z[-1]))+ge)
 # Ctrue inverse norm and last row: row q = e_last R then correction through E.
 # A direct row solve yields a sharper last-row norm bound than all of R.
 rrow=up(np.sum(ab(R[-1,:])));dtrue=up(delta+2*norm(R)*r);row_inverse_bound=up(rrow+ dtrue*norm(R)/(1-dtrue))
 # This rough row bound is rigorous, sufficient only if derivative disk excludeszero realpart.
 derr=up(row_inverse_bound*(norm(res)+reserr));slope_cert=-z[-1]
 print('SLOPECERT',slope_cert,'radius1norm',derr,'rowbound',row_inverse_bound,'zmax',norm(z),flush=True)
 ix0=D['ids0'];AA0=D['A'][np.ix_(ix0,ix0)];M0=lam*np.eye(N)-AA0;Y0=np.linalg.inv(M0);e0=up(errs['A']+r+16*u*(abs(lam)+norm(AA0)));d0=up(norm(np.eye(N)-Y0@M0)+product_error(Y0,M0)+norm(Y0)*e0);assert d0<1e-4;print('OTHERBLOCK no eigenvalue',d0,'invnorm',norm(Y0),flush=True)
 assert r<=1e-10 and q<.0001
 assert 2.7787947391<lam.imag-r and lam.imag+r<2.7787947395
 assert pivot==1162 and -35.31651<Gv[pivot].real-ge and Gv[pivot].real+ge<-35.31647
 assert 44.81471<Gv[pivot].imag-ge and Gv[pivot].imag+ge<44.81475
 assert ge<1e-5 and derr<.001 and .6096825125<lam.real-r and lam.real+r<.6096825127
 assert -0.906<slope_cert.real-derr and slope_cert.real+derr<-0.903
 assert -105.255<slope_cert.imag-derr and slope_cert.imag+derr<-105.252
 assert ab(Gv)[pivot]>ge
 # Known-answer normalization/derivative control and deliberately invalid inverse.
 a2=np.diag([2.,-1.]);g2=np.array([[-3.,5.],[7.,0.]])
 c2=np.array([[0.,0.,-1.],[0.,-3.,0.],[1.,0.,0.]])
 assert abs((-np.linalg.inv(c2)@np.r_[g2@np.array([1.,0.]),0.])[-1]+3)<1e-14
 assert norm(np.eye(3)-np.zeros((3,3))@c2)>=1
 # Independent exact-rational complex-dot control of the error majorant.
 from fractions import Fraction as Fr
 ca=np.array([[complex(.1*(i+1),.07*(j-2)) for j in range(3)] for i in range(3)])
 cb=np.array([[complex(.13*(j+1),-.11*(i+1)) for j in range(3)] for i in range(3)])
 cc=ca@cb;ee=np.zeros((3,3),complex)
 for i in range(3):
  for j in range(3):
   re=Fr(0);im=Fr(0)
   for k in range(3):
    ar,ai=Fr(float(ca[i,k].real)),Fr(float(ca[i,k].imag));br,bi=Fr(float(cb[k,j].real)),Fr(float(cb[k,j].imag))
    re+=ar*br-ai*bi;im+=ar*bi+ai*br
   ee[i,j]=complex(float(re-Fr(float(cc[i,j].real))),float(im-Fr(float(cc[i,j].imag))))
 assert norm(ee)<product_error(ca,cb)
 return {'status':'ESTABLISHED','carrier':'full E1920, similar slot-rescaled coordinates, no state restriction','support_blocks':[960,960],'eigenvalue_real_interval':[.6096825125,.6096825127],'eigenvalue_imag_interval':[2.7787947391,2.7787947395],'eigenpair_radius_upper':1e-10,'contraction_upper':.0001,'other_A_block_inverse_defect_upper':.0001,'side_inverse_defect_upper':1e-7,'G2v_component':1162,'G2v_real_interval':[-35.31651,-35.31647],'G2v_imag_interval':[44.81471,44.81475],'G2v_error_upper':1e-5,'slope_parameter':'rho=epsilon² in A+rho G2 at rho0','slope_real_interval':[-.906,-.903],'slope_imag_interval':[-105.255,-105.252],'slope_error_upper':.001,'physical_status':'UNDETERMINED; no all-order, finite-strength or positive-state claim','arithmetic':'native entries outward interval70dps; binary64 product error bounded by gamma16n; induced complex1/maximum-row-sum norm; conservative upward inflation','controls':['2x2 derivative=-3','zero-inverse plant rejected','independent Fraction complex-dot bound']}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--stage',choices=['lattice','feedback'],default='lattice');p.add_argument('--verify',action='store_true');a=p.parse_args();r=globals()[a.stage]();d=json.loads(OUT.read_text())if OUT.exists()else{}
 if a.verify:assert d[a.stage]==r
 else:d[a.stage]=r;OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(a.stage,r)
