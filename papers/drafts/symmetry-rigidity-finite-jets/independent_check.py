#!/usr/bin/env python3
"""Independent finite checks using only Python's standard-library rationals.
Not a proof of analytic extension, spin geometry or physical applicability.
"""
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib,sys,copy
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
OUT=HERE/'independent-check.json'
def mat(n,m=None):return [[Q(0) for _ in range(m or n)]for _ in range(n)]
def mul(a,b):return [[sum((x*y for x,y in zip(row,col)),Q(0))for col in zip(*b)]for row in a]
def sub(a,b):return [[x-y for x,y in zip(ar,br)]for ar,br in zip(a,b)]
def trace(a):return sum(a[i][i]for i in range(len(a)))
def rref(a):
 a=copy.deepcopy(a);piv=[];r=0
 for j in range(len(a[0])):
  pivot=next((i for i in range(r,len(a))if a[i][j]),None)
  if pivot is None:continue
  a[r],a[pivot]=a[pivot],a[r];q=a[r][j];a[r]=[x/q for x in a[r]]
  for i in range(len(a)):
   if i!=r:
    q=a[i][j];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
  piv.append(j);r+=1
  if r==len(a):break
 return a,piv
def determinant(a):
 a=copy.deepcopy(a);d=Q(1)
 for j in range(len(a)):
  p=next((i for i in range(j,len(a))if a[i][j]),None)
  if p is None:return Q(0)
  if p!=j:a[p],a[j]=a[j],a[p];d=-d
  q=a[j][j];d*=q
  for i in range(j+1,len(a)):
   c=a[i][j]/q;a[i]=[x-c*y for x,y in zip(a[i],a[j])]
 return d
def compare(computed,rotation,jets):
 assert computed['SO3_fixed_dimension']==len(rotation['SO3_fixed_covectors_native'])
 assert computed['Lorentz_fixed_dimension']==len(rotation['Lorentz_fixed_covectors_native'])
 assert computed['trace_coordinate_dual_norm']==rotation['trace_coordinate_dual_norm']
 assert computed['jacobian']==jets['jacobian']
 assert computed['jacobian_determinant']==jets['jacobian_determinant']
 assert computed['graded_counts']==jets['graded_counts']
 assert computed['cumulative_counts']==jets['cumulative_counts']
def build():
 checks=[]
 def ck(name,yes):assert yes,name;checks.append(name)
 eta=[1,1,1,-1];slots=[(i,j)for i in range(4)for j in range(i,4)];basis=[]
 for i,j in slots:
  b=mat(4);b[i][j]=1;b[j][i]=Q(eta[i]*eta[j]);basis.append(b)
 generators=[]
 for i in range(4):
  for j in range(i+1,4):
   l=mat(4);l[i][j]=1;l[j][i]=-Q(eta[i]*eta[j]);generators.append((i,j,l))
 constraints={};tr=[Q(i==j)for i,j in slots]
 for label,chosen in [('SO3',[g for g in generators if g[1]<3]),('Lorentz',generators)]:
  rows=[]
  for i,j,l in chosen:
   for b in basis:
    c=sub(mul(l,b),mul(b,l));rows.append([c[a][b]for a,b in slots])
    ck(label+' commutator selfadjoint '+str(len(rows)),all(eta[a]*c[a][b]==eta[b]*c[b][a]for a in range(4)for b in range(4)))
  _,piv=rref(rows);constraints[label]=10-len(piv)
  ck(label+' trace annihilates generators',all(sum(x*y for x,y in zip(row,tr))==0 for row in rows))
  if label=='Lorentz':ck('Lorentz fixed covector space equals trace line',len(piv)==9 and any(tr))
 # Independent vertical Gram and solving the coordinate covector dual.
 G=[[trace(mul(a,b))-trace(a)*trace(b)/2 for b in basis]for a in basis]
 cov=[-trace(a)/8 for a in basis];aug=[row+[v]for row,v in zip(G,cov)];rr,piv=rref(aug)
 ck('vertical metric invertible',piv==list(range(10)))
 dual=[row[-1]for row in rr];expected=[Q(1,8)if i==j else Q(0)for i,j in slots]
 ck('dr dual is identity over8',dual==expected)
 dualnorm=sum(x*y for x,y in zip(cov,dual));ck('dr nonnull',dualnorm!=0)
 # Ordinary diagonal traceless matrices: no original native basis imported.
 xyz=[Q(1),Q(2),Q(3)];w=-sum(xyz)
 J=[[Q(p)*(x**(p-1)-w**(p-1))for x in xyz]for p in [2,3,4]];jd=determinant(J)
 ck('invariant polynomial independence witness',jd!=0)
 for scale in [Q(1,2),Q(-1,3),Q(1,7)]:
  JJ=[[Q(p)*((scale*x)**(p-1)-(scale*w)**(p-1))for x in xyz]for p in [2,3,4]]
  ck('Jacobian scale degree6 '+str(scale),determinant(JJ)==scale**6*jd)
 # Dynamic generating-product coefficients, independently cross-checked by enumeration.
 counts=[0]*33;counts[0]=1
 for weight in [2,3,4]:
  for n in range(weight,33):counts[n]+=counts[n-weight]
 for n in range(33):ck('count enumeration '+str(n),counts[n]==sum(2*a+3*b+4*c==n for a in range(n//2+1)for b in range(n//3+1)for c in range(n//4+1)))
 cumulative=[];total=0
 for c in counts:total+=c;cumulative.append(total)
 computed={'SO3_fixed_dimension':constraints['SO3'],'Lorentz_fixed_dimension':constraints['Lorentz'],'trace_coordinate_dual_norm':str(dualnorm),'jacobian':[[str(v)for v in row]for row in J],'jacobian_determinant':int(jd),'graded_counts':counts,'cumulative_counts':cumulative}
 rp=ROOT/'lab/process/source-action-rotation-rigidity.json';jp=ROOT/'lab/process/source-action-covariant-jet-ambiguity.json';rotation=json.loads(rp.read_text())['exact_probe'];jets=json.loads(jp.read_text())['exact_probe'];compare(computed,rotation,jets);checks.append('all specified owner outputs agree')
 for field in ['Lorentz_fixed_dimension','jacobian_determinant','trace_coordinate_dual_norm']:
  bad=copy.deepcopy(computed);bad[field]='bad'
  try:compare(bad,rotation,jets)
  except AssertionError:checks.append('mutation rejected '+field)
  else:raise AssertionError('mutation survived '+field)
 ledger=json.loads((HERE/'CLAIM-AND-PREMISE-LEDGER.json').read_text());custody={}
 for name in ['manuscript.tex','build.sh']:
  actual=hashlib.sha256((HERE/name).read_bytes()).hexdigest();ck('draft ledger hash '+name,actual==ledger['sha256'][name]);custody[name]=actual
 deps=[rp,jp,HERE/'manuscript.tex',HERE/'CLAIM-AND-PREMISE-LEDGER.json']
 return {'generator_version':1,'basis_commit':'94f1d55cea7a4b962b6907d248f2fc1901cd803e','status':'ESTABLISHED finite-check agreement','scope':'Independent finite algebra replication only; not original306/488-check suites, analytic proof, spin geometry, physical necessity or novelty.','computed':computed,'checks':checks,'exact_assertions':len(checks),'dependencies':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()for p in deps},'custody':custody}
if __name__=='__main__':
 result=build()
 if '--verify' in sys.argv:assert json.loads(OUT.read_text())==result,'certificate drift'
 else:OUT.write_text(json.dumps(result,indent=2)+'\n')
 print('PASS',result['exact_assertions'],'independent finite controls')
