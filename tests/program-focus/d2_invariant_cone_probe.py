#!/usr/bin/env python3
"""Exact spatial SO3 invariant quotient; no metric search or cone optimization."""
from pathlib import Path
import sys,json,argparse,hashlib,copy
sys.dont_write_bytecode=True
import sympy as s
import d2_symbol_span_probe as old
import d2_positive_balance_probe as native
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-invariant-cone-certificates.json'
def weights(mults):
 out=[]
 for j,n in enumerate(mults):
  for _ in range(n):out+=list(range(-j,j+1))
 return out
def symmetric_weights(w):
 return {m:sum(w[i]+w[j]==m for i in range(len(w))for j in range(i,len(w)))for m in range(-2*max(w),2*max(w)+1)}
def irreps(w):return [w.get(j,0)-w.get(j+1,0)for j in range(max(w)+1)]
def accept(candidate,reference):assert candidate==reference,'exact certificate mismatch'
def run():
 base,M,basis,piv,null,rows=old.universal();N=s.Matrix.hstack(*null);c=s.symbols('c0:20');C=s.zeros(6)
 for z,(i,j)in zip(c,old.CP):C[i,j]=C[j,i]=z
 C[2,3]=C[3,2]=C[1,4]-C[0,5]
 prior=json.loads((ROOT/'lab/process/d2-symbol-span-certificates.json').read_text());assert list(piv)==prior['universal_pivot_rows'];assert old.digest([[int(a)for a in row]for row in M.tolist()])==prior['universal_matrix_sha256']
 Ds=[];Hs=[]
 mon=[c[i]*c[j]for i,j in old.HP];lookup={pair:k for k,pair in enumerate(old.HP)}
 for a,b in [(1,2),(2,3),(3,1)]:
  J=s.zeros(4);J[a,b]=1;J[b,a]=-1
  A=s.Matrix(6,6,lambda i,j:J[old.PAIRS[i][0],old.PAIRS[j][0]]*int(old.PAIRS[i][1]==old.PAIRS[j][1])+int(old.PAIRS[i][0]==old.PAIRS[j][0])*J[old.PAIRS[i][1],old.PAIRS[j][1]]-J[old.PAIRS[i][0],old.PAIRS[j][1]]*int(old.PAIRS[i][1]==old.PAIRS[j][0])-int(old.PAIRS[i][0]==old.PAIRS[j][1])*J[old.PAIRS[i][1],old.PAIRS[j][0]])
  dC=A.T*C+C*A;assert s.expand(dC[2,3]-dC[1,4]+dC[0,5])==0
  D=s.Matrix([[s.expand(dC[i,j]).coeff(z)for z in c]for i,j in old.CP]);H=s.zeros(210)
  for row,(i,j)in enumerate(old.HP):
   for k in range(20):
    if D[i,k]:H[row,lookup[tuple(sorted((k,j)))]]+=D[i,k]
    if D[j,k]:H[row,lookup[tuple(sorted((i,k)))]]+=D[j,k]
  assert M*H.T*N==s.zeros(735,21),'quotient not invariant'
  Ds.append(D);Hs.append(H)
 print('generators assembled',flush=True)
 stacked=s.Matrix.vstack(*Hs);fixed=stacked.nullspace();assert len(fixed)==10
 W=s.Matrix.hstack(*s.Matrix.vstack(stacked,N.T).nullspace())
 assert W.cols==7 and W.rank()==7 and N.T*W==s.zeros(21,7) and all(H*W==s.zeros(210,7)for H in Hs)
 # Exact representation check independent of invariant-nullspace elimination.
 lam=s.symbols('lambda');assert Ds[0].charpoly(lam).as_expr().expand()==(lam**6*(lam**2+1)**4*(lam**2+4)**3).expand()
 whole=irreps(symmetric_weights(weights([2,1,3])))
 kernel=irreps(symmetric_weights(weights([0,2])))
 quotient=[whole[i]-(kernel[i]if i<len(kernel)else 0)for i in range(len(whole))]
 assert whole==[10,8,16,6,6] and kernel==[3,1,3] and quotient==[7,7,13,6,6]
 assert sum((2*j+1)*n for j,n in enumerate(quotient))==189
 print('invariant quotient dimension',W.cols,flush=True)
 rb=old.curvature_bases();seedvals=[];checks=0
 for y in base.Y:
  scale=int(s.ilcm(*[x.q for x in y]));yp=[[int(scale*x)for x in row]for row in y.tolist()];h,d=native.native_integer(yp,rb);h=s.Matrix(h)*s.Rational(scale**2,d**4);seedvals.append([str(v)for v in W.T*h])
  # Non-cube rational proper rotation in12 plane; tests continuous-group generator interpretation.
  L=s.eye(4);L[1,1]=L[2,2]=s.Rational(3,5);L[1,2]=s.Rational(4,5);L[2,1]=-s.Rational(4,5);assert L.T*base.ETA*L==base.ETA
  yy=L.T*y*L;scale2=int(s.ilcm(*[x.q for x in yy]));hh,dd=native.native_integer([[int(scale2*x)for x in row]for row in yy.tolist()],rb);hh=s.Matrix(hh)*s.Rational(scale2**2,dd**4)
  assert W.T*h==W.T*hh;checks+=7
 deps={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in ['tests/program-focus/d2_symbol_span_probe.py','tests/program-focus/d2_positive_balance_probe.py','lab/process/d2-symbol-span-certificates.json','lab/process/d2-invariant-cone-preregistration-2026-12-14.json']}
 result={'basis_revision':'87f444b57a409d68ba755e6a097f9cf577b352c3','outcome':'ESTABLISHED','curvature_dimension':20,'quadratic_dimension':210,'quotient_dimension':189,'unquotiented_invariants':10,'quotient_invariants':7,'whole_multiplicities':whole,'kernel_multiplicities':kernel,'quotient_multiplicities':quotient,'W_rows':[[str(v)for v in row]for row in W.tolist()],'seed_invariant_coordinates':seedvals,'rational_rotation_checks':checks,'generator_hashes':[old.digest([[int(x)for x in row]for row in H.tolist()])for H in Hs],'dependencies':deps,'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 accept(result,result)
 for key in ['quotient_invariants','W_rows','seed_invariant_coordinates']:
  bad=copy.deepcopy(result)
  if key=='quotient_invariants':bad[key]=8
  else:bad[key][0][0]=str(s.Rational(bad[key][0][0])+1)
  try:accept(bad,result)
  except AssertionError:pass
  else:raise AssertionError('corruption escaped')
 # A vector not in the invariant dual must fail the Lie constraints.
 e=s.zeros(210,1);k=next(k for k in range(210)if any(H[:,k]!=s.zeros(210,1)for H in Hs));e[k]=1;assert any(H*e!=s.zeros(210,1)for H in Hs)
 return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();r=run()
 if a.write:OUT.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:accept(json.loads(OUT.read_text()),r);print('PASS exact replay;3 certificate mutations and1 non-invariant-vector control')
 print(json.dumps({k:v for k,v in r.items()if k not in ['W_rows','dependencies','generator_hashes']},indent=2))
