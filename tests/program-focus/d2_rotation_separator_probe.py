#!/usr/bin/env python3
"""Exact fixed spatial rotation orbits; no optimizer or random samples."""
from pathlib import Path
import sys,json,hashlib,itertools,argparse,copy
sys.dont_write_bytecode=True
import sympy as s
import d2_positive_balance_probe as previous
old=previous.old
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-rotation-separator-certificates.json'
def digest(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def rotations():
 out=[]
 for perm in itertools.permutations(range(3)):
  for signs in itertools.product((-1,1),repeat=3):
   q=s.zeros(3)
   for i in range(3):q[i,perm[i]]=signs[i]
   if q.det()==1:out.append(s.diag(1,q))
 assert len(out)==24 and len({tuple(q)for q in out})==24
 return out

def accept(candidate,reference):
 eta=s.diag(-1,1,1,1)
 assert len(candidate['ell_integer'])==189 and candidate['ell_integer']==reference['ell_integer'], 'functional mismatch'
 for record in candidate['records']:
  q=s.Matrix(record['L']);assert q.det()==1 and q.T*eta*q==eta, 'invalid rotation'
 assert candidate==reference, 'recomputed certificate mismatch'

def run():
 base,M,basis,piv,null,rows=old.universal();rb=old.curvature_bases()
 cert=json.loads((ROOT/'lab/process/d2-positive-balance-certificates.json').read_text())
 ell=cert['exact_certificate']['ell_integer'];assert len(ell)==189 and all(type(a)is int for a in ell)
 prior=json.loads((ROOT/'lab/process/d2-symbol-span-certificates.json').read_text());assert list(piv)==prior['universal_pivot_rows'];assert old.digest([[int(x)for x in r]for r in M.tolist()])==prior['universal_matrix_sha256']
 sparse=[[(j,int(a))for j,a in enumerate(row)if a]for row in basis.tolist()]
 cache={};records=[];averages=[];native_checks=0;scalar_checks=0
 def evaluate(y):
  nonlocal scalar_checks
  key=tuple(y)
  if key not in cache:
   c=int(s.ilcm(*[x.q for x in y]));yp=[[int(c*x)for x in row]for row in y.tolist()]
   h,d=previous.native_integer(yp,rb);v=[sum(a*h[j]for j,a in row)for row in sparse]
   assert [int(z%old.P)*pow(d%old.P,-4,old.P)*(c*c)%old.P for z in h]==old.native_h([[old.ratmod(x)for x in row]for row in y.tolist()],rb)
   for xi in [(1,0,0,0),(1,s.Rational(1,8),0,0)]:
    for amp in [s.diag(0,1,0,0),s.diag(0,1,1,1)]:
     rr=base.curv(amp,xi);C=s.Matrix(6,6,lambda j,k:(base.ETA*rr[k])[old.PAIRS[j][0],old.PAIRS[j][1]]);cv=[C[j,k]for j,k in old.CP]
     value=sum(a*cv[j]*cv[k]for a,(j,k)in zip(h,old.HP))*s.Rational(c*c,d**4)
     assert s.expand(value-base.B(y,amp,xi))==0;scalar_checks+=1
   val=sum(a*b for a,b in zip(ell,v));cache[key]=(val,d,c,v)
  return cache[key]
 for i,y in enumerate(base.Y):
  original,dd,cc,v=evaluate(y);assert str(original)==cert['exact_certificate']['dots_integer'][i]
  vals=[]
  for j,L in enumerate(rotations()):
   assert L.T*base.ETA*L==base.ETA and L.det()==1
   yy=L.T*y*L;val,d,c,vector=evaluate(yy);assert d!=0 and yy.det()==y.det()
   vals.append(s.Rational(val*c*c,d**4))
   records.append({'seed':i,'rotation':j,'L':[[int(x)for x in row]for row in L.tolist()],'metric':[[str(x)for x in row]for row in yy.tolist()],'dot_integer':str(val),'det_scaled':d,'positive_scale':str(s.Rational(d**4,c*c))})
   # Covariance transports ALL tensor arguments; the tested functional itself is held fixed.
   xi=s.Matrix([1,s.Rational(1,8),0,0]);amp=s.diag(0,1,2,3)
   assert s.expand(base.B(yy,L.T*amp*L,tuple(L.T*xi))-base.B(y,amp,tuple(xi)))==0
   native_checks+=1
  averages.append(str(sum(vals)/24))
 negatives=[r for r in records if int(r['dot_integer'])<0]
 deps={p:digest(p)for p in ['tests/program-focus/d2_positive_balance_probe.py','tests/program-focus/d2_symbol_span_probe.py','tests/program-focus/d2_all_clock_test_probe.py','lab/process/d2-positive-balance-certificates.json','lab/process/d2-symbol-span-certificates.json','lab/process/d2-rotation-separator-preregistration-2026-12-14.json']}
 result={'basis_revision':'fb5c5762d761bbcddf1cba941052e73958951b02','outcome':'ESTABLISHED'if negatives else 'UNDETERMINED','pair_count':72,'distinct_metrics':len(cache),'negative_count':len(negatives),'covariance_checks':native_checks,'direct_scalar_checks':scalar_checks,'modular_checks':len(cache),'finite_group_average_unscaled':averages,'first_negative':negatives[0]if negatives else None,'records':records,'ell_integer':ell,'dependencies':deps,'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'ceiling':'Unchanged functional only; no global cone or physical regulator verdict.'}
 accept(result,result)
 corruptions=[]
 wrong_sign=copy.deepcopy(result);wrong_sign['records'][0]['dot_integer']=str(-int(wrong_sign['records'][0]['dot_integer']));corruptions.append(wrong_sign)
 wrong_rotation=copy.deepcopy(result);wrong_rotation['records'][0]['L'][0][0]=2;corruptions.append(wrong_rotation)
 wrong_functional=copy.deepcopy(result);wrong_functional['ell_integer'][0]+=1;corruptions.append(wrong_functional)
 for bad in corruptions:
  try:accept(bad,result)
  except AssertionError:pass
  else:raise AssertionError('corruption escaped certificate verifier')
 return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();r=run()
 if a.verify:accept(json.loads(OUT.read_text()),r);print('PASS exact replay and3 corruption controls')
 if a.write:OUT.write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps({k:v for k,v in r.items()if k not in ['records','dependencies']},indent=2))
