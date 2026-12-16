"""One exact native predictive quotient; rational Clifford row operations."""
from pathlib import Path
from fractions import Fraction as F
import ast,sys,json,hashlib
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
src=ROOT/'tests/program-focus/joint_view_cover_probe.py';ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT}
tree=ast.parse(src.read_text());exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];qa,qm,qs=n['qa'],n['qm'],n['qs'];I=n['qI'];O,J=n['O'],n['J'];N=n['qinv'](n['qraw'](6));Q=add({(j,j):I for j in range(15)},scale(comp(J,O),-1))
ck('owned O right inverse',comp(O,J)=={(i,i):I for i in range(3)})
ck('owned direction6 defect nonzero',bool(comp(comp(O,N),Q)))
def rows(A,m):return [{j:c for (i,j),c in A.items() if i==r} for r in range(m)]
def mat(rs):return {(i,j):c for i,r in enumerate(rs) for j,c in r.items() if c}
def lm(c,r):return {j:z for j,v in r.items() if (z:=qm(c,v))}
def sub(a,b):
 out=dict(a)
 for j,v in b.items():
  z=qa(out.get(j,{}),qs(v,-1))
  if z:out[j]=z
  else:out.pop(j,None)
 return out

def inverse_blade(c):
 assert len(c)==1,('non-blade pivot',c)
 sq=qm(c,c);assert set(sq)=={0} and sq[0]
 return qs(c,1/sq[0])
def insert(basis,row,hist):
 row=dict(row);hist=dict(hist)
 for p,r,h in basis:
  if p in row:
   c=row[p];row=sub(row,lm(c,r));hist=sub(hist,lm(c,h))
 if not row:return False
 p=min(row);z=inverse_blade(row[p]);row=lm(z,row);hist=lm(z,hist)
 for i,(pp,r,h) in enumerate(basis):
  if p in r:
   c=r[p];basis[i]=(pp,sub(r,lm(c,row)),sub(h,lm(c,hist)))
 basis.append((p,row,hist));basis.sort(key=lambda x:x[0]);return True
basis=[];power=O;history={};ranks=[];closure=None
for k in range(15):
 for a,row in enumerate(rows(power,3)):
  idx=3*k+a
  history.update({(idx,j):v for j,v in row.items()})
  insert(basis,row,{idx:I})
 R=mat([r for _,r,_ in basis]);piv=[p for p,_,_ in basis];m=len(basis);RN=comp(R,N)
 B={(i,j):RN[i,p] for i in range(m) for j,p in enumerate(piv) if (i,p) in RN}
 ranks.append({'highest_power':k,'spinor_blocks':m,'complex_rank':128*m})
 if RN==comp(B,R):closure=k;break
 power=comp(power,N)
ck('bounded invariant closure',closure is not None)
H=mat([h for _,_,h in basis]);ck('history reconstructs reduced rows',comp(H,history)==R)
T={(i,j):history[i,p] for i in range(3*(closure+1)) for j,p in enumerate(piv) if (i,p) in history}
ck('reduced rows reconstruct all history',comp(T,R)==history)
ck('normalized full-spinor pivot columns',{(i,j):R[i,p] for i in range(m) for j,p in enumerate(piv) if (i,p) in R}=={(i,i):I for i in range(m)})
D={(i,j):O[i,p] for i in range(3) for j,p in enumerate(piv) if (i,p) in O}
ck('output decoder',comp(D,R)==O);ck('quotient dynamics',comp(B,R)==RN)
# Preserve original three spinor observations, add only independent rows.
b2=[];selected=rows(O,3)
for i,r in enumerate(selected):assert insert(b2,r,{i:I})
added=[]
for i,r in enumerate(rows(R,m)):
 if len(b2)==m:break
 idx=len(selected)
 if insert(b2,r,{idx:I}):selected.append(r);added.append(i)
Z=mat(selected);H2=mat([h for _,_,h in b2]);T2={(i,j):Z[i,p] for i in range(m) for j,p in enumerate(piv) if (i,p) in Z}
ck('extended output has exact minimum dimension',len(selected)==m)
ck('extension inverse',comp(H2,Z)==R and comp(T2,R)==Z)
ck('two-sided coordinate inverse',comp(H2,T2)==comp(T2,H2)=={(i,i):I for i in range(m)})
Bz=comp(comp(T2,B),H2);ck('extension autonomous dynamics',comp(Bz,Z)==comp(Z,N))
ck('old readout retained',rows(Z,m)[:3]==rows(O,3))
# The natural fourth view FN6 is an equally minimal coordinate choice.
Zn=dict(O);Zn.update({(3,j):v for (i,j),v in comp(n['Fop'],N).items()})
b3=[]
for i,row in enumerate(rows(Zn,4)):ck('natural four-view independent row'+str(i),insert(b3,row,{i:I}))
H3=mat([h for _,_,h in b3]);T3={(i,j):Zn[i,p] for i in range(4) for j,p in enumerate(piv) if (i,p) in Zn}
ck('natural four-view basis',mat([r for _,r,_ in b3])==R and comp(H3,T3)==comp(T3,H3)=={(i,i):I for i in range(4)})
Bn=comp(comp(T3,B),H3);ck('natural four-view dynamics',comp(Bn,Zn)==comp(Zn,N))
gam=n['qg'];expected={(0,3):I,(1,0):qs(qm(gam[4],gam[6]),F(-1,4)),(1,1):qs(qm(gam[0],gam[6]),F(-1,2)),(1,3):qs(qm(gam[0],gam[4]),F(1,2)),(2,0):qs(qm(gam[5],gam[6]),F(-1,4)),(2,2):qs(qm(gam[0],gam[6]),F(-1,2)),(2,3):qs(qm(gam[0],gam[5]),F(1,2)),(3,0):qs(I,F(1,2))}
ck('displayed natural symbol formula',Bn==expected)
bad=add(expected,{(3,0):qs(I,-1)})
ck('planted sign reversal fails closure',comp(bad,Zn)!=comp(Zn,N))
ck('dropping extra view changes trajectories',comp(comp(O,N),Q)!= {})
W=comp(Q,{(4,0):I});ck('same old output hidden family',not comp(O,W));ck('hidden derivative survives',bool(comp(comp(O,N),W)));ck('extension distinguishes hidden family',bool(comp(Z,W)))
# Nonzero k merely scales time derivatives; k=0 is a distinct static limit.
ck('all computed powers exactly lifted',all(comp({(0,i):I},history)=={(0,j):v for (r,j),v in history.items() if r==i} for i in range(3*(closure+1))))
# Do not infer closure one derivative earlier.
ck('old readout not already invariant',ranks[0]['spinor_blocks']==3 and closure>0)
def pack(A):return [[i,j,[[mask,str(c)]for mask,c in sorted(v.items())]]for(i,j),v in sorted(A.items())]
deps=['lab/process/lc-predictive-merge-preregistration-2026-12-16.json','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','explorations/conditional-build/lc-support-descent-2026-12-15.md','explorations/conditional-build/memory-two-map-2026-12-16.md','tests/program-focus/lc_predictive_merge_probe.py']
out={'outcome':'ESTABLISHED','checks':checks,'ranks':ranks,'closure_power':closure,'pivot_columns':piv,'observable_complex_dimension':128*m,'additional_complex_coordinates':128*(m-3),'unobservable_complex_dimension':1920-128*m,'added_R_rows':added,'R':pack(R),'history_to_R':pack(H),'history':pack(history),'R_to_history':pack(T),'quotient_symbol':pack(B),'output_decoder':pack(D),'extended_readout':pack(Z),'extended_symbol':pack(Bz),'natural_four_view':pack(Zn),'natural_four_view_symbol':pack(Bn),'natural_to_R':pack(H3),'R_to_natural':pack(T3),'Z_to_R':pack(H2),'R_to_Z':pack(T2),'scope':'Fixed frozen N6 principal system, all complex amplitudes. Evolution is -i times displayed symbol. No physical positivity/current or full D2 domain.','sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
p=ROOT/'lab/process/lc-predictive-merge-certificates.json'
if '--verify' in sys.argv:assert json.loads(p.read_text())==out
else:p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'checks;',ranks,'additional',128*(m-3))
