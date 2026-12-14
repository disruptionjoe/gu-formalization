#!/usr/bin/env python3
"""Exact curvature factorization and fixed native span bounds; no cone fitting."""
import argparse,hashlib,importlib.util,json,random,time
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
P=1000003
PAIRS=[(i,j) for i in range(4) for j in range(i+1,4)]
CP=[(i,j)for i in range(6)for j in range(i,6)if (i,j)!=(2,3)]
HP=[(i,j)for i in range(20)for j in range(i,20)]
SP=[(i,j)for i in range(3)for j in range(i,3)]
def universal():
 spec=importlib.util.spec_from_file_location('old',ROOT/'tests/program-focus/d2_all_clock_test_probe.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
 xx=s.symbols('x1:4');pp=s.symbols('p0:6');amp=s.zeros(4)
 for a,(i,j)in zip(pp,SP):amp[i+1,j+1]=amp[j+1,i+1]=a
 R=old.curv(amp,(s.Integer(1),*xx));low=[old.ETA*r for r in R]
 C=s.Matrix(6,6,lambda i,j:s.expand(low[j][PAIRS[i][0],PAIRS[i][1]]))
 assert C==C.T and s.expand(C[0,5]-C[1,4]+C[2,3])==0
 rr=[C[i,j]for i,j in CP]
 xp=[(a,b,c)for a in range(5)for b in range(5-a)for c in range(5-a-b)]
 pe=[]
 for i in range(6):
  for j in range(i,6):
   v=[0]*6;v[i]+=1;v[j]+=1;pe.append(tuple(v))
 rows=[a+b for a in xp for b in pe];idx={x:i for i,x in enumerate(rows)}
 M=s.zeros(735,210)
 for col,(i,j)in enumerate(HP):
  for powers,coef in s.Poly(s.expand(4*rr[i]*rr[j]),*xx,*pp).terms():M[idx[powers],col]=coef
 # Exact rational row reduction gives upper bound, not merely a modular rank.
 T,piv=M.T.rref();rank=len(piv);basis=M[list(piv),:]
 assert T[rank:,:]==s.zeros(210-rank,735)
 null=M.nullspace();assert len(null)==210-rank and all(M*v==s.zeros(735,1)for v in null)
 return old,M,basis,piv,null,rows

def digest(x):return hashlib.sha256(json.dumps(x,separators=(',',':'),sort_keys=True).encode()).hexdigest()

def mm(A,B):
 return [[sum(A[i][k]*B[k][j]for k in range(4))%P for j in range(4)]for i in range(4)]
def tr(A):return [list(x)for x in zip(*A)]
def inv(A):
 a=[[int(x)%P for x in row]+[int(i==j)for j in range(4)]for i,row in enumerate(A)]
 for j in range(4):
  k=next(k for k in range(j,4)if a[k][j]);a[j],a[k]=a[k],a[j];z=pow(a[j][j],-1,P);a[j]=[x*z%P for x in a[j]]
  for i in range(4):
   if i!=j:
    z=a[i][j];a[i]=[(x-z*y)%P for x,y in zip(a[i],a[j])]
 return [row[4:]for row in a]
def ratmod(x):
 x=s.Rational(x);return int(x.p)*pow(int(x.q),-1,P)%P
def curvature_bases():
 out=[]
 for i,j in CP:
  C=[[0]*6 for _ in range(6)];C[i][j]=C[j][i]=1;C[2][3]=C[3][2]=C[1][4]-C[0][5]
  rr={}
  for b in range(6):
   R=[[0]*4 for _ in range(4)]
   for a,(u,v)in enumerate(PAIRS):R[u][v]=(-1 if u==0 else 1)*C[a][b];R[v][u]=-(-1 if v==0 else 1)*C[a][b]
   if any(any(row)for row in R):rr[b]=R
  out.append(rr)
 return out
def native_h(y,rb):
 yi=inv(y);G=[[ (yi[m][r]*yi[n][t]-yi[m][t]*yi[n][r])%P for r,t in PAIRS]for m,n in PAIRS]
 aa=[]
 for rr in rb:
  d={}
  for j,R in rr.items():
   V=mm(mm(yi,tr(R)),y);A=[[(R[a][b]+V[a][b])%P for b in range(4)]for a in range(4)]
   assert sum(A[a][a]for a in range(4))%P==0
   d[j]=([x for row in A for x in row],[x for row in tr(A)for x in row])
  aa.append(d)
 out=[]
 for i,l in HP:
  h=sum(G[j][k]*sum(x*y for x,y in zip(A[0],B[1]))for j,A in aa[i].items()for k,B in aa[l].items())%P
  out.append(h*(1 if i==l else 2)%P)
 return out
def metric_list(old):
 rng=random.Random(20261214);out=[[[ratmod(v)for v in row]for row in y.tolist()]for y in old.Y];integer_metrics=[]
 for n in range(256):
  L=[[int(i==j)for j in range(4)]for i in range(4)]
  for _ in range(12):
   a,b=rng.sample(range(4),2);c=rng.choice([-2,-1,1,2])
   for i in range(4):L[i][b]+=c*L[i][a]
  D=[-(1+n%5),1+n%7,1+n%11,1+n%13]
  y=[[sum(L[k][i]*D[k]*L[k][j]for k in range(4))for j in range(4)]for i in range(4)]
  integer_metrics.append(y);out.append([[x%P for x in row]for row in y])
 return out,integer_metrics
def reduce_rows(rows):
 echelon={};accepted=[];pivots=[];pivot_values=[]
 for idx,row in enumerate(rows):
  r=list(row)
  for col,b in sorted(echelon.items()):
   a=r[col]
   if a:r=[(x-a*y)%P for x,y in zip(r,b)]
  col=next((j for j,x in enumerate(r)if x),None)
  if col is not None:
   value=r[col];fac=pow(value,-1,P);echelon[col]=[x*fac%P for x in r];accepted.append(idx);pivots.append(col);pivot_values.append(value)
 return accepted,pivots,pivot_values

def run():
 old,M,basis,piv,null,rows=universal();print('universal rank',len(piv),flush=True)
 # Each curvature two-form contains xi, so all21 pairwise wedge products vanish.
 cc=s.symbols('c0:20');C=s.zeros(6)
 for z,(i,j)in zip(cc,CP):C[i,j]=C[j,i]=z
 C[2,3]=C[3,2]=C[1,4]-C[0,5]
 J=s.zeros(6)
 for i,j,sign in [(0,5,1),(1,4,-1),(2,3,1)]:J[i,j]=J[j,i]=sign
 Q=C*J*C;W=s.zeros(210,21)
 wedge_pairs=[(i,j)for i in range(6)for j in range(i,6)]
 for col,(i,j)in enumerate(wedge_pairs):
  poly=s.Poly(s.expand(Q[i,j]),*cc)
  for row,(a,b)in enumerate(HP):
   powers=[0]*20;powers[a]+=1;powers[b]+=1;W[row,col]=poly.coeff_monomial(tuple(powers))
 assert W.rank()==21 and M*W==s.zeros(735,21)
 assert s.Matrix.hstack(W,*null).rank()==21

 rb=curvature_bases();ys,integer_metrics=metric_list(old)
 sparse=[[(j,int(v))for j,v in enumerate(row)if v]for row in basis.tolist()]
 # Fixed prior35-node evaluations of the 21 amplitude-polynomial coefficients.
 xp=[row[:3]for row in rows[::21]]
 clocks=sorted(xp,key=lambda z:(sum(z),z))
 E=s.zeros(735,210)
 for n,(a,b,c)in enumerate(clocks):
  for m,(i,j,k)in enumerate(xp):
   factor=a**i*b**j*c**k*8**(4-i-j-k)
   if factor:
    for u in range(21):
     for col,value in enumerate(M[21*m+u,:]):
      if value:E[21*n+u,col]+=factor*value
 _,epiv=E.T.rref()
 assert len(epiv)==len(piv)
 native=[];hh=[]
 for n,y in enumerate(ys):
  h=native_h(y,rb);hh.append(h);native.append([sum(v*h[j]for j,v in row)%P for row in sparse])
  if n%64==0:print('metric',n,flush=True)
 accepted,cols,vals=reduce_rows(native)
 print('native rank lower',len(accepted),flush=True)
 # Independent scalar contraction checks against the prior native implementation.
 controls=0
 amps=[]
 for i,j in SP:
  a=s.zeros(4);a[i+1,j+1]=a[j+1,i+1]=1;amps.append(a)
 tests=amps+[amps[i]+amps[j]for i in range(6)for j in range(i+1,6)]
 wrong_bianchi_detected=False
 for seed,y in enumerate(old.Y):
  for xi in [(1,0,0,0),(1,s.Rational(1,8),s.Rational(1,8),s.Rational(1,8))]:
   for amp in tests:
    rr=old.curv(amp,xi);C=s.Matrix(6,6,lambda i,j:(old.ETA*rr[j])[PAIRS[i][0],PAIRS[i][1]])
    assert C==C.T and s.simplify(C[0,5]-C[1,4]+C[2,3])==0
    wrong_bianchi_detected |= s.simplify(C[0,5]-C[1,4]-C[2,3])!=0
    cv=[ratmod(C[i,j])for i,j in CP]
    val=sum(hh[seed][a]*cv[i]*cv[j]for a,(i,j)in enumerate(HP))%P
    assert val==ratmod(old.B(y,amp,xi));controls+=1
 assert wrong_bianchi_detected
 # Independent dense determinant of the reported native minor modulo P.
 minor=[[native[i][j]for j in cols]for i in accepted]
 det=1
 for j in range(len(minor)):
  k=next(k for k in range(j,len(minor))if minor[k][j])
  if k!=j:minor[j],minor[k]=minor[k],minor[j];det=-det
  v=minor[j][j];det=det*v%P;iv=pow(v,-1,P)
  for i in range(j+1,len(minor)):
   a=minor[i][j]*iv%P
   if a:
    for k in range(j+1,len(minor)):minor[i][k]=(minor[i][k]-a*minor[j][k])%P
   minor[i][j]=0
 assert det==int(s.prod(vals))%P and det!=0
 return {'scalar_native_control_count':controls,'wrong_bianchi_sign_detected':bool(wrong_bianchi_detected),'dense_minor_crosscheck':True,'preregistration_sha256':hashlib.sha256((ROOT/'lab/process/d2-symbol-span-preregistration-2026-12-14.json').read_bytes()).hexdigest(),'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'inherited_probe_sha256':hashlib.sha256((ROOT/'tests/program-focus/d2_all_clock_test_probe.py').read_bytes()).hexdigest(),'basis_revision':'4a9583e4cc74dabf9bc2d7275961d5cbbd0f29ad','prime':P,'universal_rank':len(piv),'universal_kernel_dimension':len(null),'native_lower_bound':len(accepted),'native_upper_bound':len(piv),'universal_pivot_rows':list(piv),'independent_prior_test_rows':list(epiv),'clock_numerators':[list(z)for z in clocks],'test_row_decoding':'row=21*clock_index+amplitude_pair_index, amplitude pairs lex i<=j in six spatial components; offdiagonal polynomial coefficients are twice bilinear entries','wedge_kernel_rank':21,'wedge_kernel_sparse':[[[i,str(W[i,j])]for i in range(210)if W[i,j]]for j in range(21)],'universal_kernel_sparse':[[[i,str(v)]for i,v in enumerate(n)if v]for n in null],'metric_list_sha256':digest(integer_metrics),'sample_rule':'random.Random(20261214),256 determinant-one12-shear congruences; exact recipe in preregistration','native_independent_sample_indices':accepted,'native_pivot_columns':cols,'native_pivot_values_mod_p':vals,'native_minor_determinant_mod_p':int(s.prod(vals))%P,'native_rows_sha256':digest(native),'universal_matrix_sha256':digest([[int(v)for v in row]for row in M.tolist()])}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();out=run();path=ROOT/'lab/process/d2-symbol-span-certificates.json';payload=json.dumps(out,indent=2)+'\n'
 if a.write:path.write_text(payload)
 if a.verify:assert json.loads(path.read_text())==out
 print(json.dumps({k:out[k]for k in ['universal_rank','universal_kernel_dimension','native_lower_bound','native_upper_bound']}))
