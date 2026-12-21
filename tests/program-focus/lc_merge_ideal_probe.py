#!/usr/bin/env python3
"""Terminating exact two-sided ideal saturation of the owned frozen pair."""
from pathlib import Path
from fractions import Fraction as F
import ast,hashlib,json,sys
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]

def run():
 checks=[]
 def ck(k,v):
  assert bool(v),k
  checks.append(k)
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py';ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT}
 tree=ast.parse(src.read_text());exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);mul,add,sc=n['qcomp'],n['qoadd'],n['qos']
 def unpack(A):return {(i,j):{m:F(c)for m,c in v}for i,j,v in A}
 def flat(A):return {(i,j,m):c for(i,j),v in A.items()for m,c in v.items()}
 def block(v):
  out={}
  for(i,j,m),c in v.items():out.setdefault((i,j),{})[m]=c
  return out
 def pack(v):return [[*k,str(c)]for k,c in sorted(v.items())]
 old=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text());prev=json.loads((ROOT/'lab/process/lc-merge-subquotient-certificates.json').read_text())
 N,C,Z=[unpack(old[k])for k in ['natural_N','natural_C','natural_readout']];Id={(i,i):n['qI']for i in range(6)};H=add(mul(C,C),sc(Id,F(1,8)))
 ck('owned hashes',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in old['sha256'].items()))
 ck('owned N intertwiner',mul(N,Z)==mul(Z,n['qinv'](n['qraw'](6))))
 ck('owned C intertwiner',mul(C,Z)==mul(Z,n['C45']))
 ck('inherited H identical',H==unpack(prev['H']))
 ck('N square',mul(N,N)==sc(Id,F(1,2)))
 masks=[sum(1<<i for j,i in enumerate([0,4,5,6])if w>>j&1)for w in range(16)if w.bit_count()%2==0]
 ck('eight even masks',len(masks)==8)
 ck('all coefficients in declared ambient',all(k[2]in masks for A in [N,C,H,Id]for k in flat(A)))
 ck('XOR product support closed',all(a^b in masks for a in masks for b in masks))
 basis=[];pivots={};prov=[]
 def reduce(v):
  v=dict(v);used={}
  for pivot,idx in sorted(pivots.items()):
   co=v.get(pivot,F(0))
   if co:
    used[idx]=co
    for k,c in basis[idx].items():
     v[k]=v.get(k,F(0))-co*c
     if not v[k]:del v[k]
  return v,used
 def insert(v,source):
  residual,used=reduce(v)
  if not residual:return None
  pivot=min(residual);den=residual[pivot];idx=len(basis)
  basis.append({k:c/den for k,c in residual.items()});pivots[pivot]=idx
  prov.append(dict(source=source,subtract=[[i,str(c)]for i,c in sorted(used.items())],divide=str(den)))
  assert len(basis)<=288
  return idx
 ops=[('LN',lambda B:mul(N,B)),('LC',lambda B:mul(C,B)),('RN',lambda B:mul(B,N)),('RC',lambda B:mul(B,C))]
 insert(flat(H),['H']);idx=0;stages=[]
 while idx<len(basis):
  B=block(basis[idx]);before=len(basis)
  for label,op in ops:insert(flat(op(B)),[label,idx])
  stages.append([idx,before,len(basis)]);idx+=1
 jdim=len(basis);print('ideal closed dimension',jdim,flush=True)
 # Explicit provenance reconstruction, separate from reduction bookkeeping.
 for i,item in enumerate(prov):
  source=item['source'];v=flat(H)if source[0]=='H'else flat(dict(ops)[source[0]](block(basis[source[1]])))
  for a,c in item['subtract']:
   assert a<i
   for k,z in basis[a].items():
    v[k]=v.get(k,F(0))-F(c)*z
    if not v[k]:del v[k]
  assert {k:z/F(item['divide'])for k,z in v.items()}==basis[i]
 ck('all basis provenance reconstructed',True)
 ck('full four-sided generator closure',all(not reduce(flat(op(block(b))))[0]for b in basis for _,op in ops))
 ck('ambient bound respected',jdim<=288)
 residual,idcoeff=reduce(flat(Id));contains=not residual
 jbasis=[pack(b)for b in basis];jprov=list(prov)
 separator=[]
 if residual:
  pivot=min(residual);value=residual[pivot]
  for i in range(6):
   for j in range(6):
    for m in masks:
     co=reduce({(i,j,m):F(1)})[0].get(pivot,F(0))/value
     if co:separator.append([i,j,m,str(co)])
  def ell(v):return sum(F(c)*v.get((i,j,m),F(0))for i,j,m,c in separator)
  ck('separator vanishes on full ideal basis',all(ell(b)==0 for b in basis))
  ck('separator normalized on identity',ell(flat(Id))==1)
 else:
  reconstruction={}
  for idx,c in idcoeff.items():
   for k,v in basis[idx].items():reconstruction[k]=reconstruction.get(k,F(0))+c*v
  ck('identity reconstruction',{k:v for k,v in reconstruction.items()if v}==flat(Id))
 # Conditional preregistered algebra quotient: J already lies in alg(N,C).
 quotient={}
 if not contains:
  insert(flat(Id),['I']);idx=jdim
  while idx<len(basis):
   for label,op in ops[:2]:insert(flat(op(block(basis[idx]))),[label,idx])
   idx+=1
  adim=len(basis);qdim=adim-jdim;LN=s.zeros(qdim);LC=s.zeros(qdim)
  for j in range(qdim):
   for label,op in ops[:2]:
    rem,co=reduce(flat(op(block(basis[jdim+j]))));assert not rem
    mat=LN if label=='LN'else LC
    for i,c in co.items():
     if i>=jdim:mat[i-jdim,j]=s.Rational(c.numerator,c.denominator)
  ck('quotient N square',LN*LN==s.eye(qdim)/2)
  ck('quotient C square',LC*LC==-s.eye(qdim)/8)
  ck('quotient generators anticommute',LN*LC+LC*LN==s.zeros(qdim))
  ck('full generated algebra four-sided closure',all(not reduce(flat(op(block(b))))[0]for b in basis for _,op in ops))
  for i in range(jdim,len(prov)):
   item=prov[i];source=item['source'];v=flat(Id)if source[0]=='I'else flat(dict(ops)[source[0]](block(basis[source[1]])))
   for a,c in item['subtract']:
    assert a<i
    for k,z in basis[a].items():
     v[k]=v.get(k,F(0))-F(c)*z
     if not v[k]:del v[k]
   assert {k:z/F(item['divide'])for k,z in v.items()}==basis[i]
  ck('quotient extension provenance reconstructed',True)
  g=s.diag(1,2,2,4)
  ck('quotient positive Gram',qdim==4 and all(x>0 for x in g.diagonal()))
  ck('quotient N self adjoint',LN.T*g==g*LN)
  ck('quotient C skew adjoint',LC.T*g+g*LC==s.zeros(qdim))
  nn=s.Matrix([[0,1],[s.Rational(1,2),0]]);cc=s.Matrix([[0,s.Rational(1,2)],[-s.Rational(1,4),0]]);gg=s.diag(1,2)
  ck('two dimensional model relations',nn*nn==s.eye(2)/2 and cc*cc==-s.eye(2)/8 and nn*cc+cc*nn==s.zeros(2))
  ck('two dimensional model full matrix span',s.Matrix.hstack(*[s.Matrix(list(x))for x in [s.eye(2),nn,cc,nn*cc]]).rank()==4)
  ck('two dimensional positive compatible form',nn.T*gg==gg*nn and cc.T*gg+gg*cc==s.zeros(2))
  T=-4*s.I*LN*LC;ch=s.factor(T.charpoly().as_expr());eigs=T.eigenvals()
  unit={str(k):bool(s.simplify(k*s.conjugate(k)-1)==0)for k in eigs}
  quotient=dict(algebra_dimension=adim,quotient_dimension=qdim,LN=[[str(x)for x in LN.row(i)]for i in range(qdim)],LC=[[str(x)for x in LC.row(i)]for i in range(qdim)],T_characteristic=str(ch),T_eigenvalues={str(k):int(v)for k,v in eigs.items()},unit_circle=unit,positive_Gram=[[str(x)for x in g.row(i)]for i in range(qdim)],simple_N=[[str(x)for x in nn.row(i)]for i in range(2)],simple_C=[[str(x)for x in cc.row(i)]for i in range(2)],simple_Gram=['1','2'],extension_basis=[pack(b)for b in basis[jdim:]],extension_provenance=prov[jdim:])
  print('quotient',qdim,'char',ch,flush=True)
 # Elementary controls separate all-degree closure from a cutoff.
 # I in M2 ideal generated by E11 using both left and right full generators.
 E11=s.Matrix([[1,0],[0,0]]);E12=s.Matrix([[0,1],[0,0]]);E21=s.Matrix([[0,0],[1,0]])
 ck('proper initial span not a closed ideal',E11*E12!=s.zeros(2) and E11*E12!=E11)
 ck('two-sided toy identity',E11+E21*E11*E12==s.eye(2))
 ck('omitting right action misses toy corner',E21*E11*E12!=E21*E11)
 ck('old bounded rank not substituted',prev['bounded_span_rank']==40 and len(stages)==jdim)
 ck('wrong identity coefficient rejected',sc(Id,2)!=Id)
 deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','lab/process/lc-connection-merge-certificates.json','lab/process/lc-merge-subquotient-certificates.json','lab/process/lc-merge-ideal-preregistration-2026-12-21.json']
 return dict(id='lc-merge-ideal-2026-12-21',checks=checks,checks_passed=len(checks),ambient_masks=masks,ambient_dimension=288,ideal_dimension=jdim,identity_in_ideal=contains,ideal_basis=jbasis,ideal_provenance=jprov,closure_stages=stages,identity_coefficients=[[i,str(c)]for i,c in sorted(idcoeff.items())],identity_residual=pack(residual),separator=separator,quotient=quotient,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='Exact frozen generated-algebra result. Positive composition-factor consequence requires written argument; no original-view descent or native physical-domain inference.')
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/lc-merge-ideal-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(json.dumps({k:out[k]for k in ['checks_passed','ideal_dimension','identity_in_ideal','separator']},indent=2))
