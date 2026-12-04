#!/usr/bin/env python3
"""Declared operator-factor controls; no physical action or measure selected."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,sys,math
from itertools import combinations
sys.dont_write_bytecode=True
import sympy as s
from positivity_defect_harness import algebra,shape_lower,spin_image
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/factorial-certificates.json'
eta=[-1,1,1];normals=[[[1,0,0],[0,1,0],[0,0,0]],[[1,0,0],[0,-1,0],[0,0,2]],[[0,0,0],[0,0,1],[0,1,0]],[[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[-1,0,0],[0,1,0],[0,0,1]]]
def repair_witness(a,delta):
 # Separate elimination with coefficient transport, followed by direct substitution.
 flat=lambda A:{(i,j,m):v for (i,j),b in A.items() for m,v in b.items() if v}
 cols=[];labels=[];basis={}
 def axpy(v,w,c):
  for k,t in w.items():
   z=v.get(k,F(0))+c*t
   if z:v[k]=z
   else:v.pop(k,None)
 for j in range(a['d']):
  for x,y in combinations(range(a['d']),2):
   K={(1<<x)|(1<<y):F(1)}
   col=flat({ij:a['add'](a['mul'](K,v),a['scale'](a['mul'](v,K),-1))for ij,v in a['raw'](j).items()})
   idx=len(cols);cols.append(col);labels.append([j,x,y]);v=dict(col);rep={idx:F(1)}
   while v and min(v) in basis:
    p=min(v);b,r=basis[p];c=v[p];axpy(v,b,-c);axpy(rep,r,-c)
   if v:
    p=min(v);c=v[p];basis[p]=({k:t/c for k,t in v.items()},{k:t/c for k,t in rep.items()})
 target=flat(a['opscale'](delta,-1));v=dict(target);answer={}
 while v and min(v) in basis:
  p=min(v);b,r=basis[p];c=v[p];axpy(v,b,-c);axpy(answer,r,c)
 assert not v
 check={}
 for idx,c in answer.items():axpy(check,cols[idx],c)
 assert check==target
 return {'rank':len(basis),'verified_substitution':True,'coefficients':[[labels[i],str(v)]for i,v in sorted(answer.items())]}
def run():
 checks=[];rows=[];images=[];geoms=[]
 def ck(n,v):assert v,n;checks.append(n)
 for lam in [F(0),F(1,2)]:
  for sig in [1,-1]:
   def gram(v,w):return sig*(sum(eta[i]*eta[j]*v[i][j]*w[j][i]for i in range(3)for j in range(3))-lam*sum(eta[i]*v[i][i]for i in range(3))*sum(eta[i]*w[i][i]for i in range(3)))
   ds=[gram(v,v)for v in normals];a=algebra(eta+ds);d=a['d'];I={(i,i):a['I']for i in range(d+1)};raw0=a['raw'];cn=-F(d-3,d-2);nativeC,_=shape_lower(a,eta,normals);w=[F(1,z)for z in a['signs']]+[F(-1)]
   tag=f'lam{lam}_sig{sig}'
   ck(tag+' Gram diagonal',all(gram(v,z)==(ds[i]if i==j else 0)for i,v in enumerate(normals)for j,z in enumerate(normals)))
   hcoef=-F(1,2)/(sig*(1-3*lam));ck(tag+' nonzero trace mean curvature',hcoef!=0)
   geoms.append({'lambda':str(lam),'sigma':sig,'normal_squares':[str(x)for x in ds],'negative_indices':[j for j,x in enumerate(a['signs'])if j and x<0],'H_trace_coefficient':str(hcoef),'fixed_base_dilation_character':1})
   def norm2(A):
    return 2**d*sum(v*v*abs(w[i]/w[j])*math.prod(abs(a['signs'][k])for k in range(d)if mask>>k&1)for (i,j),b in A.items()for mask,v in b.items())
   for completion in [0,1]:
    c=cn if completion else F(0)
    def raw(j):
     A=dict(raw0(j));v=a['scale'](a['g'][j],c/a['signs'][j])
     if v:A[d,d]=v
     else:A.pop((d,d),None)
     return A
    def inv(Y):
     A=a['inv'](Y)
     for b in range(d+1):
      v=a['add'](A.get((0,b),{}),a['scale'](a['mul'](a['g'][0],Y.get((0,b),{})),-(c-cn)))
      if v:A[0,b]=v
      else:A.pop((0,b),None)
     return A
    ck(tag+f' completion{completion} inverse',inv(raw(0))==I)
    ck(tag+f' completion{completion} principal sharp',all(not a['opadd'](a['sharp'](raw(j)),raw(j))for j in range(d)))
    trace=[];squares=[];nil=[]
    for j in range(1,d):
     N=inv(raw(j));NN=a['comp'](N,N);diff=a['opadd'](NN,a['opscale'](I,-F(1,a['signs'][j])))
     trace.append(sum(NN.get((k,k),{}).get(0,F(0))for k in range(d+1)))
     squares.append(not diff);nil.append(not a['comp'](diff,diff))
    ck(tag+f' completion{completion} negative trace witness',any(t<0 for t in trace))
    if completion:ck(tag+' completed normalized squares',all(squares))
    delta=a['opadd'](a['sharp'](nativeC),a['opscale'](nativeC,-1))
    aa=dict(a);aa['raw']=raw;image=spin_image(aa,delta)
    # No separator exists in consistent rows; do not export a vacuous True.
    if image['consistent']:image['full_real_skew_image_annihilated']=None
    witness=repair_witness(aa,delta) if not completion else None
    if witness:ck(tag+' SE0 repair direct substitution',witness['verified_substitution'] and witness['rank']==324)
    images.append({'lambda':str(lam),'sigma':sig,'completion':completion,'image':image,'repair_witness':witness})
    for shape in [0,1]:
     C=nativeC if shape else {};Delta=delta if shape else {}
     ck(tag+f' c{completion} shape{shape} defect support',bool(Delta)==bool(shape))
     rows.append({'lambda':str(lam),'sigma':sig,'completion':completion,'c':str(c),'shape':shape,'negative_indices':geoms[-1]['negative_indices'],'normalized_trace_N2':[str(t)for t in trace],'exact_square_flags':squares,'square_difference_nilpotent_flags':nil,'defect_norm2':str(norm2(Delta)),'lower_norm2':str(norm2(C)),'relative_defect_norm2':str(norm2(Delta)/norm2(C))if C else None,'bivector_image_consistent':image['consistent']if shape else True,'full_skew_separator':image['full_real_skew_image_annihilated']if shape else None,'separator_value':image['separator_target_value']if shape else None,'F4':'UNDETERMINED: no action/branch transfer to this operator cell'})
    print(tag,'completion',completion,'traces',list(map(str,trace)),'square',squares,file=sys.stderr,flush=True)
 # Analytic Gaussian baseline, no sampling. Coordinates fixed before result.
 for N in [2,3,4]:
  v=s.symbols('v0:'+str(N*N));C=s.Matrix(N,N,v);J=s.diag(*[-1 if i<N//2 else 1 for i in range(N)]);Delta=J*C.T*J-C;norm=s.expand(sum(x*x for x in Delta))
  expectation=sum(norm.coeff(x,2)for x in v)/N
  ck(f'Gaussian exact second moment N{N}',expectation==2*(N-1))
  ck(f'Gaussian pair degrees N{N}',N*(N-1)//2==sum(1 for i in range(N)for j in range(N)if i<j))
 N=10*2**9;m=N*(N-1)//2
 ck('regular carrier dimension',N==5120)
 ck('chi square mean',F(4,N)*m==2*(N-1))
 ck('chi square variance',F(16,N*N)*2*m==F(16*(N-1),N))
 ck('factorial sixteen distinct settings',len(rows)==16 and len({(r['lambda'],r['sigma'],r['completion'],r['shape'])for r in rows})==16)
 for lam in ['0','1/2']:
  for sig in [1,-1]:
   rr=[r for r in rows if r['lambda']==lam and r['sigma']==sig and r['shape']]
   ck(f'completion independent raw defect {lam} {sig}',rr[0]['defect_norm2']==rr[1]['defect_norm2'])
 return {'status':'PASS','checks':len(checks),'check_names':checks,'rows':rows,'geometries':geoms,'repair_diagnostics':images,'random_baseline':{'N':N,'ensemble':'iid real Gaussian variance1/N in canonical absolute-bar regular coordinates; no draws','defect_squared_law':f'(4/{N}) chi_square({m})','expected_defect_norm2':2*(N-1),'variance_defect_norm2':str(F(16*(N-1),N)),'expected_lower_norm2':N,'ratio_of_expectations':str(F(2*(N-1),N)),'principal_obstruction_probability':1},'completion_typing':'SE switch changes principal grammar; independent additional lower-completion switch not supplied','scope':'Faithful regular Clifford/operator controls; no physical measure, norm, action or state selection.'}
if __name__=='__main__':
 r=run();r['producer_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();r['dependency_sha256']=hashlib.sha256((ROOT/'tests/program-focus/positivity_defect_harness.py').read_bytes()).hexdigest()
 if '--verify'in sys.argv:assert json.loads(OUT.read_text())==r
 else:OUT.write_text(json.dumps(r,indent=2)+'\n')
 print('PASS',r['checks'])
