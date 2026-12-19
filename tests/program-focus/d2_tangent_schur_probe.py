"""Complete leading-h tangent Schur polynomial on fixed native source sector.
Exact rational arithmetic, formal derivative covectors (no Fourier i).
"""
from pathlib import Path
import sys,json,hashlib
from itertools import combinations_with_replacement
import sympy as s
sys.dont_write_bytecode=True
import d2_kernel_feedback_probe as prev
old=prev.old;t=old.t
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
def add(*vs):
 out={}
 for v in vs:
  for k,x in v.items():out[k]=out.get(k,0)+x
 return {k:x for k,x in out.items()if x}
def scale(v,a):return {k:a*x for k,x in v.items()if a*x}
serial=prev.serial

def run():
 y=s.diag(-2,3,5,7);frame,K,G,m=t.frame(y,(1,0,0,0));rho=(frame.T*s.Matrix([1,0,0,0]+[0]*10))[0]
 Q=lambda v:t.project_and_act(v,m,0)[0]
 Pi=lambda v:prev.sub(v,Q(v))
 bs=[Q(t.source(p,(1,0,0,0),y,frame,K,G,m))for p in t.n.BASIS]
 ps=[scale(t.project_and_act(v,m,0)[1],rho)for v in bs];full=bs+ps
 keys=sorted(set().union(*(v.keys()for v in full)));B=old.colmat(full,keys);inds=list(B.rref()[1]);basis=[full[i]for i in inds];B=old.colmat(basis,keys)
 ck('twelve independent source columns',len(inds)==12)
 piv=list(B.T.rref()[1]);R=B.extract(piv,range(12)).inv();pivotkeys=[keys[i]for i in piv]
 def coefficients(v):return R*s.Matrix([v.get(k,0)for k in pivotkeys])
 def residual(v):
  z=B*coefficients(v)
  return prev.sub(v,{k:z[i]for i,k in enumerate(keys)if z[i]})
 ck('all twenty source columns in V',all(not residual(v)for v in full))
 P=prev.principal_engine(m);P0=old.engine(m)[1]
 ck('normal symbol independently authenticated',all(P(0,v)==P0(v)for v in full))
 z={(j,a):Pi(P(j,v))for j in range(14)for a,v in enumerate(basis)}
 ck('normal-right term zero',all(not z[0,a]for a in range(12)))
 ck('normal-left term zero',all(not P(0,v)for v in z.values()))
 # Coefficients of eta_j^2 and eta_j eta_k, latter includes BOTH orders.
 coeffs={};summary=[];witness=[]
 for j,k in combinations_with_replacement(range(1,14),2):
  cols=[]
  for a in range(12):
   v=scale(Q(P(j,z[k,a])),-1)
   if j!=k:v=add(v,scale(Q(P(k,z[j,a])),-1))
   cols.append(v)
   ck('image '+str((j,k,a)),not Pi(v))
   res=residual(v)
   if res and len(witness)<2:
    key=sorted(res)[0];ann={key:s.Integer(1)}
    if key in keys:
     row=B[keys.index(key),:]*R
     ann=add(ann,{p:-row[i]for i,p in enumerate(pivotkeys)if row[i]})
    dot=lambda w:sum(c*w.get(b,0)for b,c in ann.items())
    ck('dual witness '+str((j,k,a)),all(dot(v0)==0 for v0 in full) and dot(v)!=0)
    witness.append(dict(directions=[j,k],basis_index=a,original_input_index=inds[a],input=serial(basis[a]),output=serial(v),annihilator=serial(ann),value=str(dot(v))))
  coeffs[j,k]=cols;leak=sum(bool(residual(v))for v in cols)
  summary.append(dict(directions=[j,k],nonzero_columns=sum(bool(v)for v in cols),columns_outside_V=leak,rank=old.rank(cols) if j==k else None,span_plus_V_rank=old.rank(basis+cols)if j==k else None,sha256=hashlib.sha256(json.dumps([serial(v)for v in cols],sort_keys=True).encode()).hexdigest()))
 # Full all-direction evaluation authenticates every mixed coefficient at once.
 eta={j:s.Integer((-1)**j*j)for j in range(1,14)}
 Pt=lambda v:add(*(scale(P(j,v),eta[j])for j in eta))
 evalcols=[]
 for a,v in enumerate(basis):
  direct=scale(Q(Pt(Pi(Pt(v)))),-1)
  poly=add(*(scale(cols[a],eta[j]*eta[k])for (j,k),cols in coeffs.items()))
  ck('general tangent polynomial '+str(a),direct==poly);evalcols.append(poly)
 good={4,5,6,7,11,12,13}
 ck('seven-direction polynomial preservation',all(not row['columns_outside_V']for row in summary if set(row['directions'])<=good))
 # Ordered mixed cross terms cannot silently be replaced by just the diagonal sum.
 mixed=add(*(scale(cols[0],eta[j]*eta[k])for (j,k),cols in coeffs.items()if j!=k))
 ck('mixed contribution nonzero',bool(mixed))
 c,b,d,e=s.symbols('c b d e',nonzero=True)
 ck('Schur minus sign',s.expand(s.Matrix([[c,d],[b,e]]).det()-c*(e-b*d/c))==0)
 ck('opposite Schur sign rejected',s.expand(s.Matrix([[c,d],[b,e]]).det()-c*(e+b*d/c))!=0)
 # Native variational dual: W P skew implies W(-P Pi P) symmetric.
 for j in range(1,14):
  M=s.Matrix(12,12,lambda a,b:t.pair(basis[a],coeffs[j,j][b],m))
  ck('native variational symmetry '+str(j),M==M.T)
 deps=['lab/process/d2-tangent-schur-preregistration-2026-12-18.json','tests/program-focus/d2_kernel_feedback_probe.py','tests/program-focus/d2_source_leakage_probe.py','tests/program-focus/d2_normal_transfer_probe.py','tests/program-focus/d2_fourth_normal_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-reduced-symbol-2026-12-16.md']
 return dict(outcome='RULED OUT'if witness else 'ESTABLISHED',basis_revision='d7bf377e3eb13445fed8ad5e4e62080adb6a8c39',input_basis_original_indices=inds,metric=list(map(str,m)),coefficient_count=len(coeffs),coefficient_summary=summary,witnesses=witness,general_tangent={str(k):str(v)for k,v in eta.items()},general_tangent_rank=old.rank(evalcols),general_tangent_enlarged_rank=old.rank(basis+evalcols),checks=checks,check_count=len(checks),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),ceiling='Complete leading-h degree-two connection Schur polynomial on V at one native point. Exact finite-h C_h, lower coefficients, metric coupling and admitted domain remain separate.')
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/d2-tangent-schur-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'checks; coefficients',out['coefficient_count'],'general ranks',out['general_tangent_rank'],out['general_tangent_enlarged_rank'])
 print([x for x in out['coefficient_summary']if x['directions'][0]==x['directions'][1]])
