#!/usr/bin/env python3
"""Fixed-bank real convex scout and exact finite certificate. No global separator claim."""
from pathlib import Path
import sys,json,hashlib,argparse,time
sys.dont_write_bytecode=True
import sympy as s
import numpy as np
from scipy.optimize import linprog
import d2_symbol_span_probe as old
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-positive-balance-certificates.json'
def native_integer(y,rb):
 d=int(s.Matrix(y).det());adj=[[int(v)for v in row]for row in s.Matrix(y).adjugate().tolist()]
 def mm(A,B):return [[sum(A[i][k]*B[k][j]for k in range(4))for j in range(4)]for i in range(4)]
 def tr(A):return [list(x)for x in zip(*A)]
 G=[[(adj[m][r]*adj[n][t]-adj[m][t]*adj[n][r])for r,t in old.PAIRS]for m,n in old.PAIRS]
 aa=[]
 for rr in rb:
  dd={}
  for j,R in rr.items():
   V=mm(mm(adj,tr(R)),y);A=[[d*R[a][b]+V[a][b]for b in range(4)]for a in range(4)]
   assert sum(A[a][a]for a in range(4))==0
   dd[j]=([x for row in A for x in row],[x for row in tr(A)for x in row])
  aa.append(dd)
 out=[]
 for i,l in old.HP:
  h=sum(G[j][k]*sum(x*y for x,y in zip(A[0],B[1]))for j,A in aa[i].items()for k,B in aa[l].items())
  out.append(h*(1 if i==l else 2))
 return out,d

def bank():
 base,M,basis,piv,null,rows=old.universal();rb=old.curvature_bases();mods,ys=old.metric_list(base)
 prior=json.loads((ROOT/'lab/process/d2-symbol-span-certificates.json').read_text())
 assert old.digest(ys)==prior['metric_list_sha256']
 assert old.digest([[int(v)for v in row]for row in M.tolist()])==prior['universal_matrix_sha256']
 assert list(piv)==prior['universal_pivot_rows']
 seeds=[];factors=[]
 for y in base.Y:
  c=s.ilcm(*[v.q for v in y]);seeds.append([[int(c*v)for v in row]for row in y.tolist()]);factors.append(int(c))
 ys=seeds+ys;factors+= [1]*256
 sparse=[[(j,int(v))for j,v in enumerate(row)if v]for row in basis.tolist()]
 result=[];modrows=[];scalar_checks=0
 for i,y in enumerate(ys):
  h,d=native_integer(y,rb);v=[sum(a*h[j]for j,a in row)for row in sparse];result.append(v)
  # Exact polynomial coefficient is d^4 * h(c*y_original), hence /c² relative to original h.
  hm=[int(z%old.P)*pow(d%old.P,-4,old.P)*(factors[i]**2)%old.P for z in h]
  assert hm==old.native_h(mods[i],rb)
  modrows.append([sum(a*hm[j]for j,a in row)%old.P for row in sparse])
  if i<3:
   for xi in [(1,0,0,0),(1,s.Rational(1,8),0,0)]:
    for amp in [s.diag(0,1,0,0),s.diag(0,1,1,1)]:
     rr=base.curv(amp,xi);C=s.Matrix(6,6,lambda j,k:(base.ETA*rr[k])[old.PAIRS[j][0],old.PAIRS[j][1]]);cv=[C[j,k]for j,k in old.CP]
     val=sum(v*cv[j]*cv[k]for v,(j,k)in zip(h,old.HP))*s.Rational(factors[i]**2,d**4)
     assert s.expand(val-base.B(base.Y[i],amp,xi))==0;scalar_checks+=1
  if i%64==0:print('exact metric',i,flush=True)
 assert old.digest(modrows)==prior['native_rows_sha256'] and scalar_checks==12
 return result,ys,factors

def run(write=False):
 start=time.monotonic();vectors,ys,factors=bank();scales=[max(map(abs,v))for v in vectors];assert all(scales)
 A=np.array([[float(v/sc)for v in col]for col,sc in zip(vectors,scales)]).T
 # Invertible row equilibration only; column positive normalization is tracked.
 rn=np.maximum(np.max(np.abs(A),axis=1),1e-30);A=A/rn[:,None];n=len(vectors)
 c=np.zeros(n+1);c[-1]=-1;eq=np.zeros((190,n+1));eq[:189,:n]=A;eq[189,:n]=1;rhs=np.zeros(190);rhs[-1]=1
 ub=np.hstack([-np.eye(n),np.ones((n,1))])
 opt=linprog(c,A_ub=ub,b_ub=np.zeros(n),A_eq=eq,b_eq=rhs,bounds=[(0,None)]*(n+1),method='highs',options={'time_limit':120})
 result={'basis_revision':'7ccc5aee08636bb044332b69196194fa00277a86','sample_count':n,'dimension':189,'native_modular_crosschecks':n,'integer_vectors_sha256':old.digest(vectors),'metric_positive_rescalings':factors,'primal_scout':{'status':int(opt.status),'message':opt.message,'minimum_weight':float(opt.x[-1])if opt.success else None},'outcome':'UNDETERMINED','scope':'Fixed259 bank only; finite separation is not global sign theorem.','exact_certificate':None}
 if opt.success and opt.x[-1]>1e-10:
  # Exact correction: choose independent original columns, keep the remaining rational scout weights.
  from scipy.linalg import qr
  _,_,cols=qr(A,pivoting=True,mode='economic');chosen=list(map(int,cols[:189]));remaining=[i for i in range(n)if i not in chosen]
  # rational weights of integer vectors, not floating normalized columns
  weights=[s.Rational(float(opt.x[i])).limit_denominator(10**12)/scales[i]for i in range(n)]
  mat=s.polys.matrices.DomainMatrix.from_Matrix(s.Matrix([[vectors[j][i]for j in chosen]for i in range(189)])).to_field()
  b=s.Matrix([-sum(vectors[j][i]*weights[j]for j in remaining)for i in range(189)])
  sol=mat.inv().to_Matrix()*b
  for j,w in zip(chosen,sol):weights[j]=w
  if all(w>0 for w in weights) and all(sum(vectors[j][i]*weights[j]for j in range(n))==0 for i in range(189)):
   result['outcome']='ESTABLISHED';result['exact_certificate']={'kind':'positive_balance_integer_vectors','weights':[str(w)for w in weights],'spanning_columns':chosen}
 else:
  # Seek strict separator for ALL normalized columns. This is stronger than needed to reject full-support balance.
  dual=linprog(np.zeros(189),A_ub=-A.T,b_ub=-np.ones(n),bounds=[(None,None)]*189,method='highs',options={'time_limit':120})
  result['dual_scout']={'status':int(dual.status),'message':dual.message}
  if dual.success:
   raw=[float(z/rn[i])for i,z in enumerate(dual.x)];norm=max(map(abs,raw))
   ell=[s.Rational(round(z/norm*10**12),10**12)for z in raw]
   dots=[sum(a*b for a,b in zip(ell,v))for v in vectors]
   if all(v>0 for v in dots):
    den=s.ilcm(*[v.q for v in ell]);ell=[int(den*v)for v in ell];g=s.igcd(*ell);ell=[v//g for v in ell];dots=[sum(a*b for a,b in zip(ell,v))for v in vectors]
    assert all(v>0 for v in dots)
    result['outcome']='RULED OUT';result['exact_certificate']={'kind':'strict_finite_separator','ell_integer':ell,'dots_integer':[str(v)for v in dots]}
 result['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();result['preregistration_sha256']=hashlib.sha256((ROOT/'lab/process/d2-positive-balance-preregistration-2026-12-14.json').read_bytes()).hexdigest();result['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in ['tests/program-focus/d2_symbol_span_probe.py','tests/program-focus/d2_all_clock_test_probe.py','lab/process/d2-symbol-span-certificates.json']}
 if write:OUT.write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({k:result[k]for k in ['outcome','primal_scout','exact_certificate']})[:1200],flush=True)
 return result
def verify():
 stored=json.loads(OUT.read_text());vectors,ys,factors=bank();assert old.digest(vectors)==stored['integer_vectors_sha256'];assert factors==stored['metric_positive_rescalings']
 cert=stored['exact_certificate'];assert cert and cert['kind']=='strict_finite_separator'
 ell=cert['ell_integer']
 assert len(vectors)==259 and all(len(v)==189 and all(type(a)is int for a in v)for v in vectors)
 def wellformed(e,ds):return len(e)==189 and all(type(a)is int for a in e) and len(ds)==259 and all(isinstance(a,str) and str(int(a))==a for a in ds)
 assert wellformed(ell,cert['dots_integer'])
 assert not wellformed(ell[:-1],cert['dots_integer']),'truncated separator escaped'
 dots=[sum(a*b for a,b in zip(ell,v))for v in vectors]
 assert all(v>0 for v in dots) and list(map(str,dots))==cert['dots_integer']
 assert not all(-v>0 for v in dots),'reversed separator escaped'
 corrupt=dots.copy();corrupt[0]+=1;assert list(map(str,corrupt))!=cert['dots_integer'],'corrupt dot escaped'
 assert stored['probe_sha256']==hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 for p,h in stored['dependencies'].items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h
 assert stored['preregistration_sha256']==hashlib.sha256((ROOT/'lab/process/d2-positive-balance-preregistration-2026-12-14.json').read_bytes()).hexdigest()
 print('PASS259 strictly positive exact separator evaluations;12 rational native scalar controls; full inherited rank/sample hashes;3 corruptions detected; no optimizer used')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args()
 if args.verify:verify()
 else:run(args.write)
