#!/usr/bin/env python3
"""B454 exact fixed-bank full leading temporal response; proof supplies native limits."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import sympy as s
import argparse,json,hashlib
import shiab_graded_derivation_probe as alg
from d2_principal_order_probe import mixed_native_symbol,PAIRS
alg.wedge=lru_cache(None)(alg.wedge)
oldmul=alg.cmul
@lru_cache(None)
def cm(a,b,metric):return oldmul(a,b,metric)
alg.cmul=lambda a,b,metric:cm(a,b,tuple(metric))
prod,add,scale,wedge=alg.prod,alg.add,alg.scale,alg.wedge
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-temporal-response-certificates.json';FULL=(1<<14)-1

def run():
 checks=[]
 def ck(name,condition):assert bool(condition),name;checks.append(name)
 y=s.diag(-1,4,9,16);spatial=[(i,j)for i in range(1,4)for j in range(i,4)]
 sources=[]
 for i,j in spatial:
  p=s.zeros(4);p[i,j]=p[j,i]=1
  J,metric,_,th,_=mixed_native_symbol(p,(1,0,0,0),y);sources.append(J)
 metric=tuple(map(F,metric))
 def trprod(a,b):
  z=F(0)
  for (fa,ca),va in a.items():
   fb=FULL^fa;vb=b.get((fb,ca),0)
   if vb:z+=va*vb*wedge(fa,fb)[0]*cm(ca,ca,metric)[0]
  return z
 def star1(a):return {(FULL^f,c):v*F((-1)**(f.bit_length()-1))/metric[f.bit_length()-1] for(f,c),v in a.items()}
 def invstar13(a):return {(FULL^f,c):v*metric[(FULL^f).bit_length()-1]*(-1)**((FULL^f).bit_length()-1)for(f,c),v in a.items()}
 def P(n,a):
  na=prod(n,a,metric)
  return invstar13(scale(add(prod(th,na,metric),prod(na,th,metric)),-1))
 V=s.zeros(10)
 for j,vec in enumerate([(1,-1,0,0),(1,1,-2,0),(1,1,1,-3),(1,1,1,1)]):
  for i in range(4):V[PAIRS.index((i,i)),j]=y[i,i]*vec[i]
 for j,pair in enumerate([p for p in PAIRS if p[0]!=p[1]],4):V[PAIRS.index(pair),j]=1
 t1={(1<<i,1<<i):F(21,4)if i<4 or i==7 else F(15,4)for i in range(14)}
 ck('trace transported to slot seven',t1[(1<<7,1<<7)]==F(21,4)and t1[(1<<13,1<<13)]==F(15,4))
 shears=[]
 for j in range(4):
  gam=s.zeros(4);gam[j,0]=-s.Rational(1,2)if j==0 else 1
  C=gam.T*y+y*gam;coords=s.Matrix([C[i,k]for i,k in PAIRS]);vec=-V.inv()*coords
  U=s.zeros(14)
  for a in range(10):U[4+a,0]=vec[a]
  shears.append(U)
 ck('four coframe shears independent',s.Matrix.hstack(*[s.Matrix(list(U))for U in shears]).rank()==4)
 def derive(U,a):
  out={}
  for(f,c),v in a.items():
   inds=[i for i in range(14)if f>>i&1]
   for old in inds:
    for new in range(14):
     coef=U[old,new]
     if not coef or(new!=old and f>>new&1):continue
     arr=[new if i==old else i for i in inds]
     sign=(-1)**sum(arr[i]>arr[j]for i in range(len(arr))for j in range(i+1,len(arr)))
     key=(f^(1<<old)^(1<<new),c)
     out[key]=out.get(key,F(0))+v*F(coef)*sign
  return {k:v for k,v in out.items()if v}
 dth=[derive(U,th)for U in shears];dt=[derive(U,t1)for U in shears];sdt=[star1(x)for x in dt]
 # Independent inverse-metric differentiation authenticates the Hodge commutator.
 G=s.diag(*metric);Gi=G.inv()
 for j,U in enumerate(shears):
  dGi=-Gi*(U.T*G+G*U)*Gi
  for a in range(14):
   field={(1<<a,0):F(1)}
   lhs=add(derive(U,star1(field)),scale(star1(derive(U,field)),-1))
   rhs={(FULL^(1<<b),0):F(dGi[b,a])*(-1)**b for b in range(14)if dGi[b,a]}
   assert lhs==rhs,(j,a)
  ck('Hodge shear commutator all one-form slots '+str(j),True)
 # Jacobian identity for a flat-coordinate curve, with identity first Jacobian.
 eps=s.symbols('eps')
 for j,U in enumerate(shears):
  gam=s.zeros(4);gam[j,0]=-s.Rational(1,2)if j==0 else 1
  J=s.eye(4)+eps*gam
  dY=(J.inv().T*y*J.inv()).diff(eps).subs(eps,0)
  ck('flat-coordinate fibre Jacobian sign '+str(j),dY==-(gam.T*y+y*gam))
 frame=s.diag(s.eye(4),V).inv()
 for j,U in enumerate(shears):
  gam=s.zeros(4);gam[j,0]=-s.Rational(1,2)if j==0 else 1
  C=gam.T*y+y*gam;Q=s.eye(14)
  for a,(i,k)in enumerate(PAIRS):Q[4+a,0]=-C[i,k]
  ck('independent coordinate-to-adapted shear '+str(j),frame*Q==(s.eye(14)+U)*frame)
 lam=s.symbols('lambda')
 ck('odd weak transpose signs',(-lam)**3==-lam**3 and -lam!=lam)
 normals=[{(1<<a,0):F(-1)for a in range(4,8)}]+[{(1<<a,0):F(1)}for a in (8,9,10)]
 columns=[];masscols=[];kincols=[];labels=[]
 for ni,n in enumerate(normals):
  nq=sum(v*v/metric[f.bit_length()-1]for(f,_),v in n.items());ck('normal nonnull '+str(ni),nq!=0)
  for i in range(14):
   for j in range(14):
    seed={(1<<i,1<<j):F(1)}
    pa=P(n,seed);v=P(n,pa);d=scale(pa,-1)
    nd=prod(n,d,metric)
    kin=add(prod(nd,t1,metric),prod(t1,nd,metric))
    mrow=[-trprod(v,x)for x in sdt]
    krow=[trprod(x,kin)/2 for x in dth]
    col=[-trprod(v,J)for J in sources]+[-m-k for m,k in zip(mrow,krow)]
    columns.append(col);masscols.append(mrow);kincols.append(krow);labels.append([ni,i,j])
  print('evaluated normal',ni,flush=True)
 mat=s.Matrix(10,len(columns),lambda i,j:columns[j][i]);mass=s.Matrix(4,len(columns),lambda i,j:masscols[j][i]);kin=s.Matrix(4,len(columns),lambda i,j:kincols[j][i]);rank=mat.rank();piv=list(mat.rref()[1]);rr=list(mat[:,piv].T.rref()[1]);minor=mat.extract(rr,piv)
 ck('fixed seed bank count',len(labels)==784)
 ck('exact retained minor certifies rank',minor.det()!=0 and len(piv)==rank)
 for col in piv:
  ni,i,j=labels[col];n=normals[ni];pa=P(n,{(1<<i,1<<j):F(1)});vv=P(n,pa);nd=prod(n,scale(pa,-1),metric);kk=add(prod(nd,t1,metric),prod(t1,nd,metric))
  direct=[-prod(vv,J,metric).get((FULL,0),0)for J in sources]+[prod(vv,sd,metric).get((FULL,0),0)-F(1,2)*prod(dh,kk,metric).get((FULL,0),0) for sd,dh in zip(sdt,dth)]
  assert direct==columns[col]
 ck('selected ten columns independently replay full wedge traces',True)
 ck('all coefficients exact rational',all(x.is_Rational for x in mat))
 ck('wrong kinetic sign changes test',mat[6:,:] != -mass+kin)
 ck('mass alone differs from complete temporal row',mat[6:,:]!=-mass)
 ck('native spatial source leading six retained',mat[:6,:].rank()==6)
 # Abstract rank failure never proves finite-h impossibility.
 z=s.symbols('z');ck('subleading-rank countercontrol',s.diag(1,z).subs(z,0).rank()==1 and s.diag(1,z).det()==z)
 files=['tests/program-focus/d2_principal_order_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-image-values-2026-12-21.md','explorations/conditional-build/d2-clock-feedback-2026-12-21.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','lab/process/d2-temporal-response-preregistration-2026-12-21.json']
 return dict(id='d2-temporal-response-2026-12-21',checks=checks,check_count=len(checks),point=[-1,4,9,16],metric=list(map(str,metric)),shears=[[[int(a),int(b),str(U[a,b])]for a in range(14)for b in range(14)if U[a,b]]for U in shears],labels=labels,matrix=[[str(x)for x in mat.row(i)]for i in range(10)],rank=rank,spatial_rank=mat[:6,:].rank(),temporal_rank=mat[6:,:].rank(),mass_rank=mass.rank(),kinetic_rank=kin.rank(),selected_mass_rows=[[str(mass[i,j])for j in piv]for i in range(4)],selected_kinetic_rows=[[str(kin[i,j])for j in piv]for i in range(4)],pivot_columns=piv,pivot_labels=[labels[j]for j in piv],minor_rows=rr,minor_determinant=str(minor.det()),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in files},outcome='ESTABLISHED'if rank==10 else 'UNDETERMINED',limits='Fixed leading-small-h response bank. Native transfer requires written shear and actual-first-jet proof; no finite-h numerical threshold or nonlinear coupled realization.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();d=run()
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d
 print(json.dumps({k:d[k]for k in ['check_count','rank','spatial_rank','temporal_rank','mass_rank','kinetic_rank','minor_determinant','outcome']}))
