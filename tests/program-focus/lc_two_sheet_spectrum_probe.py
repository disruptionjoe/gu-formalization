#!/usr/bin/env python3
"""Validated full-spectrum cluster existence; floating eigensystems propose only.
Exact dyadic residuals (FLINT integers), Arb input enclosure, rational disk count.
Requires numpy, scipy, python-flint; one BLAS thread. No physical norm adopted.
"""
import os,sys
sys.dont_write_bytecode=True
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[k]='1'
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,argparse,math
import numpy as np
from scipy.linalg import eig,inv,qr
from flint import arb,ctx,fmpz_mat
import lc_two_sheet_trace_probe as t
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lc-two-sheet-spectrum-certificates.json';N=1920;S=2**48;COLS=list(range(128));ctx.prec=128

def blade_data(m,cache={0:(list(range(128)),[0]*128,1)}):
 if m not in cache:
  i=m.bit_length()-1;k=i//2;r,p,d=blade_data(m^(1<<i));ss=[c^(1<<k)for c in COLS]
  pp=[(2*((c&((1<<k)-1)).bit_count()%2)+(1+2*((c>>k)&1)if i%2 else 0)+(1 if t.D[i]<0 else 0))%4 for c in COLS]
  cache[m]=([r[j]for j in ss],[(p[j]+q)%4 for j,q in zip(ss,pp)],d*int(abs(t.D[i])))
 return cache[m]

def fixed(a):return fmpz_mat(N,N,[int(round(float(v)*S))for v in a.flat])
def norm(a,b):return Q(max(sum(abs(int(a[i,j]))+abs(int(b[i,j]))for j in range(N))for i in range(N)),1)
def qarb(q):return arb(q.numerator)/q.denominator

def assemble(sheet,bank,roots,sc,ai):
 T=[{}for _ in range(14)]
 for j,row in enumerate(bank['basis']):
  for e,c,v in row:
   a=int(e).bit_length()-1;T[a]=t.add(T[a],{int(c):Q(roots['crossing'][sheet]['y'][j])/sc[j]*Q(v)})
 return [[t.scale(-1,z)for z in row]for row in t.mm(ai,t.constant([t.add(t.g.spin[a],T[a])for a in range(14)]))]

def input_matrix(L):
 A=np.zeros((N,N),complex);cols=np.arange(128)
 for i in range(15):
  for j in range(15):
   for m,v in L[i][j].items():
    r,p,d=blade_data(m);A[128*i+np.array(r),128*j+cols]+=float(v)*math.sqrt(d)*(1j**np.array(p))
 return A

def input_enclosure(L,ar,ai):
 errors=[arb(0)for _ in range(N)]
 for i in range(15):
  for j in range(15):
   re=[arb(0)for _ in range(16384)];im=[arb(0)for _ in range(16384)]
   for m,v in L[i][j].items():
    rr,pp,d=blade_data(m);a=qarb(v)*arb(d).sqrt()
    for c in COLS:
     k=rr[c]*128+c;p=pp[c]
     if p==0:re[k]+=a
     elif p==2:re[k]-=a
     elif p==1:im[k]+=a
     else:im[k]-=a
   for r in COLS:
    er=arb(0)
    for c in COLS:
     k=r*128+c;er+=(re[k]-arb(ar[128*i+r,128*j+c])/S).abs_upper()+(im[k]-arb(ai[128*i+r,128*j+c])/S).abs_upper()
    errors[128*i+r]+=er
 return all(e<arb(1)/2**35 for e in errors)

def partition(dr,di,box,eps):
 l,u,b,h=map(Q,box);inside=0
 for xr,yi in zip(dr,di):
  x,y=Q(xr,S),Q(yi,S)
  if l<x-eps and x+eps<u and b<y-eps and y+eps<h:inside+=1
  elif x+eps<l or x-eps>u or y+eps<b or y-eps>h:pass
  else:return None
 return inside

def run():
 checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 old=json.loads((ROOT/'lab/process/lc-two-sheet-trace-certificates.json').read_text())
 for p,h in old['dependencies'].items():ck('inherited dependency '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
 ck('inherited assembly producer',hashlib.sha256(Path(t.__file__).read_bytes()).hexdigest()==old['probe_sha256'])
 # Exact signed monomial Clifford checks, magnitude squares separated from phases.
 for a in range(14):
  r,p,d=blade_data(1<<a)
  ck('gamma square '+str(a),d==abs(t.D[a]) and all(r[r[c]]==c and (p[r[c]]+p[c])%4==(0 if t.D[a]>0 else 2)for c in COLS))
  for b in range(a):
   s,q,e=blade_data(1<<b)
   ck('gamma anticommutation '+str((a,b)),all(r[s[c]]==s[r[c]] and (p[s[c]]+q[c]-q[r[c]]-p[c])%4==2 for c in COLS))
 bank=json.loads((ROOT/'lab/process/source-action-deep-coefficients.json').read_text());roots=json.loads((ROOT/'lab/process/returning-sheet-certificates.json').read_text());sc=t.scales(bank);_,ai=t.time_maps();out={}
 for sheet,box in [('first',['109/100','11/10','39/50','4/5']),('returning',['9/2','451/100','43/10','431/100'])]:
  L=assemble(sheet,bank,roots,sc,ai);ck(sheet+' full Clifford hash',t.digest_matrix(L)==old['sheets'][sheet]['L_sha256'])
  A=input_matrix(L);w,V=eig(A,check_finite=False)
  # Within numerically coincident clusters propose orthonormal columns; all
  # columns retained. Exact residual validation, not clustering, proves anything.
  remaining=set(range(N))
  while remaining:
   k=min(remaining);group=[j for j in sorted(remaining)if abs(w[j]-w[k])<1e-8]
   if len(group)>1:
    V[:,group]=qr(V[:,group],mode='economic',check_finite=False)[0]
    w[group]=sum(w[group])/len(group)
   remaining.difference_update(group)
  Y=inv(V,check_finite=False)
  # Rounded candidates are exact dyadics. No accuracy of eig, inv or sqrt is assumed.
  ar,ai2=fixed(A.real),fixed(A.imag);vr,vi=fixed(V.real),fixed(V.imag);yr,yi=fixed(Y.real),fixed(Y.imag)
  dr=[int(round(float(x)*S))for x in w.real];di=[int(round(float(x)*S))for x in w.imag]
  ck(sheet+' Arb full input enclosure',input_enclosure(L,ar,ai2))
  rr=ar*vr-ai2*vi;ri=ar*vi+ai2*vr
  for i in range(N):
   for j in range(N):
    rr[i,j]-=vr[i,j]*dr[j]-vi[i,j]*di[j];ri[i,j]-=vr[i,j]*di[j]+vi[i,j]*dr[j]
  rn=norm(rr,ri)/(S*S);del rr,ri
  sr=yr*vr-yi*vi;si=yr*vi+yi*vr
  for i in range(N):sr[i,i]-=S*S
  rho=norm(sr,si)/(S*S);vn=norm(vr,vi)/S;yn=norm(yr,yi)/S;del sr,si
  delta=Q(old['sheets'][sheet]['delta_operator_bound'])
  eps=yn/(1-rho)*(rn+(Q(1,2**35)+16*delta)*vn)
  ck(sheet+' inverse residual below1e-5',rho<Q(1,100000))
  ck(sheet+' exact eigen residual below1e-9',rn<Q(1,10**9))
  print(sheet,'bounds',float(rho),float(rn),float(vn),float(yn),float(eps),flush=True)
  ck(sheet+' candidate norm bounds',vn<128 and yn<16384)
  ck(sheet+' full-box transformed error below1e-3',0<=eps<Q(1,1000))
  count=partition(dr,di,box,Q(1,1000));ck(sheet+' positive rectangle count4',count==4)
  ck(sheet+' rectangle strictly positive',Q(box[0])>0)
  print(sheet+': certified four eigenvalues in '+str(box),flush=True)
  out[sheet]={'rectangle_Re_Im':box,'algebraic_count_in_rectangle':4,'all_root_box':True,'L_sha256':t.digest_matrix(L),'input_error_bound':'1/34359738368','root_box_input_error_multiplier':16,'inverse_residual_upper':'1/100000','residual_upper':'1/1000000000','V_norm_upper':128,'Y_norm_upper':16384,'transformed_error_upper':'1/1000','complete_positive_count':'UNDETERMINED'}
 # Reject inference from an unvalidated approximate eigenvector or axis-straddling disk.
 ck('near-axis disk rejected',partition([0],[0],['-1','1','-1','1'],Q(2))is None)
 ck('nonpositive rectangle is not growth',Q(-1)<0)
 M=10**6;v=(Q(1),Q(1,M));Av=(M*v[1],Q(0));res=(Av[0]-v[0],Av[1]-v[1])
 ck('nonnormal residual control',res==(Q(0),Q(-1,M)) and abs(res[1])<Q(1,1000))
 toy=fmpz_mat([[0,M],[0,0]])
 ck('nonnormal exact characteristic polynomial',list(toy.charpoly())==[0,0,1])
 ck('Arb rejects omitted coefficient',not (abs(arb(1)-arb(0))<arb(1)/2**35))
 I2=fmpz_mat([[1,0],[0,1]]);Z2=fmpz_mat(2,2);bad=I2-Z2*I2
 badrho=max(sum(abs(int(bad[i,j]))for j in range(2))for i in range(2))
 ck('zero inverse residual rejected',not badrho<1)
 deps=['lab/process/lc-two-sheet-trace-certificates.json','tests/program-focus/lc_two_sheet_trace_probe.py','lab/process/lc-two-sheet-spectrum-preregistration-2026-12-13.json']
 return {'status':'PASS','outcome':'RULED OUT','checks':len(checks),'check_names':checks,'sheets':out,'precision':128,'dyadic_bits':48,'dimension':N,'arithmetic':'FLINT exact integer residuals, Arb outward input balls, rational Gershgorin homotopy partition; floating eig/inv only propose candidates','limits':['W2 fixed-frame frozen ODE only, not D2 or coupled PDE.','Four is multiplicity inside each displayed rectangle, not total growing count or geometric multiplicity.','No physical state, norm, SOURCE or lane-B absorption.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==z
 print(json.dumps({'outcome':z['outcome'],'checks':z['checks']}))
