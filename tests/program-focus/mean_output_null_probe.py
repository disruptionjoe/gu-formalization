#!/usr/bin/env python3
"""Same-bank mean output-nulling: exact derivative separator or Krylov closure."""
from pathlib import Path
import sys,json,ast,hashlib
sys.dont_write_bytecode=True
import sympy as s
from sympy.polys.matrices import DomainMatrix
from printed_equation_jets_symbol_probe import engine,compact
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
ROOT=Path(__file__).resolve().parents[2]
def build():
 e=engine(D);checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 def clean(v):return {k:s.expand(a) for k,a in v.items() if s.expand(a)!=0}
 def ser(v):return [[list(k),str(a)] for k,a in sorted(v.items())]
 def de(v):return {(a,b):s.sympify(c) for a,b,c in v}
 cj=lambda v:{k:s.conjugate(a) for k,a in v.items()}
 T=lambda v:compact(e,v)
 B=lambda u,v:clean(add(e.Phi(e.wedge(u,v)),e.Phi(e.wedge(v,u))))
 freq=lambda k:{0:s.Rational(27,2)*k[0]-9*k[1],4:s.Rational(21,2)*k[0]-3*k[1],5:6*(k[0]-k[1])}
 x=s.Symbol('x');zp=s.Poly(s.prod((x+4*a)/(4*a) for a in FACTORS),x)
 pp={a:s.Poly(x/(-4*a)*s.prod((x+4*b)/(4*(b-a)) for b in FACTORS if b!=a),x) for a in FACTORS}
 dp=s.Poly(sum(p.as_expr()/(-4*a) for a,p in pp.items()),x)
 def ev(poly,v):
  z={}
  for a in poly.all_coeffs():z=clean(add(T(T(z)),scale(a,v)))
  return z
 def grow(v):
  powers=[v]
  for _ in range(max(p.degree() for p in pp.values())):powers.append(T(T(powers[-1])))
  out={}
  for a in range(-1,-13,-1):
   p=pp[a];w=clean(add(*(scale(p.nth(j),powers[j]) for j in range(p.degree()+1))))
   g=clean(scale(s.Rational(1,2),add(w,scale(-1/(2*s.sqrt(-a)),T(w)))))
   ck('growing projector '+str(len(checks)),not clean(add(T(g),scale(2*s.sqrt(-a),g))))
   for key,val in g.items():out[(a,*key)]=val
  return out
 src=json.loads((ROOT/'lab/process/error-trace-certificates.json').read_text());prev=json.loads((ROOT/'lab/process/mean-trace-map-certificates.json').read_text());mean=json.loads((ROOT/'lab/process/mean-residual-certificates.json').read_text())
 fdict={ast.literal_eval(k):de(v) for k,v in src['sources'].items()}
 # Factory freezes each spatial label in closures (no loop-variable capture).
 def descriptor(k):
  kv=freq(k);om=kv[0];r2=sum(D[j]*a*a for j,a in kv.items() if j!=0)
  S=lambda v:e.Phi(e.wedge({(1<<j,0):s.I*a for j,a in kv.items() if j!=0 and a},v))
  A=lambda v:clean(add(scale(12,v),S(v)))
  def Cs(v):
   z0={};z1={};z2={}
   for a in zp.all_coeffs():
    z2=clean(add(T(T(z2)),T(S(z1)),S(T(z1)),S(S(z0)),scale(-r2,T(T(z0)))))
    z1=clean(add(T(T(z1)),T(S(z0)),S(T(z0))))
    z0=clean(add(T(T(z0)),scale(a,v)))
   c0=clean(add(scale(s.Rational(1,12),z0),scale(-s.Rational(1,144),add(S(z0),T(z1)))))
   d0=clean(add(scale(s.Rational(1,12),z1),scale(-s.Rational(1,144),add(S(z1),T(z2))),T(ev(dp,v))))
   return c0,d0
  J=lambda v:Cs(A(v))[0]
  Pi=lambda v:clean(add(v,scale(-1,J(v))))
  def G(v):
   out=clean(add(scale(-1,Cs(A(v))[1]),scale(-s.I*om,v)))
   ck('propagated native finite descriptor '+str(len(checks)),not clean(add(T(add(out,scale(s.I*om,v))),A(v))))
   return out
  U=de(prev['native'][str(k)]['input']);b=de(prev['native'][str(k)]['finite_forcing']);h=de(prev['native'][str(k)]['algebraic_trace']);f=fdict[k]
  ck('owned finite forcing '+str(k),b==scale(-1,Cs(f)[1]))
  seeds=[Pi(w) for w in [U,f,T(f),S(f)]]
  for v in seeds:ck('consistent bank trace '+str(k)+str(len(checks)),not J(v))
  return {'k':k,'G':G,'U':U,'b':b,'h':h,'vectors':seeds,'constant':{}}
 ds=[descriptor((1,0)),descriptor((0,1))]
 pair=lambda U,v:clean(add(B(cj(U),v),B(U,cj(v))))
 base=clean(add(de(mean['mean_residual']['R40']),*(pair(d['U'],d['h']) for d in ds)))
 r31=de(mean['mean_residual']['R31']);labels=prev['bank_labels'];ck('same bank labels',len(labels)==16)
 # Real augmented state includes positive Fourier coefficients and scalars one,time.
 def state(vs,one=0,time=0):
  out={}
  for n,v in enumerate(vs):
   for key,val in v.items():
    for part,a in enumerate([s.re(val),s.im(val)]):
     a=s.expand(a)
     if a:out[(n,*key,part)]=a
  if one:out[(2,0,0,0)]=s.Integer(one)
  if time:out[(2,0,0,1)]=s.Integer(time)
  return out
 span={}
 def insert(v):
  v=dict(v)
  for pivot,b in sorted(span.items()):
   if pivot in v:v=clean(add(v,scale(-v[pivot],b)))
  if not v:return False
  pivot=min(v);span[pivot]=scale(1/v[pivot],v);return True
 def rref(m):
  rr,piv=DomainMatrix.from_Matrix(m,extension=True).to_field().rref()
  return rr.to_Matrix(),piv
 def rank(m):return len(rref(m)[1])
 rows=[];mat=s.zeros(0,16);const=s.zeros(0,1);history=[];last_witness=None;result=None;alljets=[]
 rawstates=[];rawoutputs=[];independent=[];reduced=None;closure_data=None;obs=None;last_obs=None;obs_rank=None
 for j in range(25):
  if reduced is None:
   constant=clean(add(base if j==0 else {},r31 if j==1 else {},*(pair(d['U'],d['constant']) for d in ds)))
   cols=[];states=[state([d['constant'] for d in ds],one=int(j==0),time=int(j==1))]
   for n,d in enumerate(ds):
    for v in d['vectors']:
     for z in [s.Integer(1),s.I]:
      vv=scale(z,v);cols.append(pair(d['U'],vv));states.append(state([vv if l==n else {} for l in range(2)]))
   newdim=0
   for v in states:
    idx=len(rawstates);rawstates.append(v)
    if insert(v):independent.append(idx);newdim+=1
   reachable_closed=j>0 and newdim==0
   q=grow(constant);cc=[grow(v) for v in cols];rawoutputs.extend([q]+cc)
   closed=False
   if reachable_closed:
    ambient_keys=sorted(set().union(*(set(v) for v in rawstates)))
    R=s.Matrix([[rawstates[i].get(k,0) for i in independent] for k in ambient_keys])
    nxt=s.Matrix([[rawstates[i+17].get(k,0) for i in independent] for k in ambient_keys])
    initial=s.Matrix([[rawstates[i].get(k,0) for i in range(17)] for k in ambient_keys])
    _,pivrows=rref(R.T);inv=R[list(pivrows),:].inv(method='DM')
    Ar=inv*nxt[list(pivrows),:];Z=inv*initial[list(pivrows),:]
    ck('exact reduced evolution embedding',R*Ar==nxt)
    ck('exact initial affine embedding',R*Z==initial)
    output_keys=sorted(set().union(*(set(v) for v in rawoutputs)))
    C=s.Matrix([[rawoutputs[i].get(k,0) for i in independent] for k in output_keys])
    fullobs=[];op=C;oranks=[]
    for ell in range(j+1):
     fullobs.append(op);oranks.append(rank(s.Matrix.vstack(*fullobs)))
     if ell<j:op=op*Ar
    obs=s.Matrix.vstack(*fullobs);last_obs=op;obs_rank=oranks[-1];closed=len(oranks)>1 and oranks[-1]==oranks[-2]
    observed=op*Z
    for i,key in enumerate(output_keys):
     ck('compressed current source '+str(i),s.simplify(observed[i,0]-q.get(key,0))==0)
     ck('compressed current bank '+str(i),all(s.simplify(observed[i,l+1]-cc[l].get(key,0))==0 for l in range(16)))
    reduced=(Ar,Z,output_keys)
    closure_data={'reachable_derivative':j,'dimension':len(independent),'independent_raw_indices':independent,'ambient_coordinates':len(ambient_keys),'dynamics':[[str(v) for v in row] for row in Ar.tolist()],'initial_map':[[str(v) for v in row] for row in Z.tolist()],'output_keys':[list(k) for k in output_keys],'output_map':[[str(v) for v in row] for row in C.tolist()],'initial_observation_ranks':oranks}
  else:
   Ar,Z,output_keys=reduced;last_obs=last_obs*Ar;obs=obs.col_join(last_obs);newrank=rank(obs);closed=newrank==obs_rank;obs_rank=newrank
   value=(last_obs*Z).applyfunc(s.expand)
   q={key:value[i,0] for i,key in enumerate(output_keys) if value[i,0]!=0};cc=[{key:value[i,l+1] for i,key in enumerate(output_keys) if value[i,l+1]!=0} for l in range(16)]
   newdim=0;reachable_closed=True
  keys=sorted(set(q)|set().union(*(set(v) for v in cc)))
  rr=[(j,*k) for k in keys];mm=s.Matrix([[v.get(k,0) for v in cc] for k in keys]) if keys else s.zeros(0,16);qq=s.Matrix([q.get(k,0) for k in keys]) if keys else s.zeros(0,1)
  rows.extend(rr);mat=mat.col_join(mm);const=const.col_join(qq)
  ck('real derivative data '+str(j),all(s.im(v)==0 for v in mm) and all(s.im(v)==0 for v in qq))
  mr=rank(mat);aug=rank(mat.row_join(const));history.append({'derivative':j,'rows':mat.rows,'rank':mr,'augmented_rank':aug,'augmented_state_span_dimension':len(span),'new_state_dimensions':newdim,'reachable_closure':reachable_closed,'full_observation_rank':obs_rank,'observation_invariant_closure':closed})
  alljets.append({'derivative':j,'rows':[list(row) for row in rr],'constant':[str(v) for v in qq],'matrix':[[str(v) for v in row] for row in mm.tolist()]})
  print('JET',history[-1],flush=True)
  if j==1:
   oldrows=[tuple(v) for v in prev['bank_rows']];oldm=s.Matrix([[s.sympify(v) for v in row] for row in prev['bank_matrix']]);oldq=s.Matrix([s.sympify(v) for v in prev['bank_constant']]);idx=[rows.index(v) for v in oldrows]
   ck('same initial two-jet row set',set(rows)==set(oldrows));ck('same initial two-jet matrix',(mat[idx,:]-oldm).applyfunc(s.simplify)==s.zeros(len(idx),16));ck('same compulsory initial two jets',(const[idx,:]-oldq).applyfunc(s.simplify)==s.zeros(len(idx),1))
  if aug>mr:
   # Deterministic exact row elimination with row-operation coefficients, at most17 pivots.
   basis={};separator=None
   for i in range(mat.rows):
    v={l:mat[i,l] for l in range(16) if mat[i,l]!=0};rhs=const[i];weights={i:s.Integer(1)}
    for pivot,(b,br,bw) in sorted(basis.items()):
     if pivot in v:
      c=v[pivot];v={k:s.simplify(a) for k,a in add(v,scale(-c,b)).items() if s.simplify(a)!=0};rhs=s.simplify(rhs-c*br);weights={k:s.simplify(a) for k,a in add(weights,scale(-c,bw)).items() if s.simplify(a)!=0}
    if not v:
     if rhs!=0:separator=(weights,rhs);break
    else:
     pivot=min(v);c=v[pivot];basis[pivot]=(scale(1/c,v),s.simplify(rhs/c),scale(1/c,weights))
   ck('dual separator found',separator is not None);weights,rhs=separator;w=s.zeros(mat.rows,1)
   for i,a in weights.items():w[i]=a
   ck('dual separator kills all16 columns',(w.T*mat).applyfunc(s.simplify)==s.zeros(1,16));ck('dual separator nonzero forcing',s.simplify((w.T*const)[0]-rhs)==0 and rhs!=0)
   result={'outcome':'RULED OUT','first_incompatible_derivative':j,'separator':{'rows':[[list(rows[i]),str(a)] for i,a in sorted(weights.items())],'constant_value':str(rhs)},'previous_witness':last_witness};break
  rrref,piv=rref(mat.row_join(-const));sol=s.zeros(16,1)
  for i,p in enumerate(piv):
   if p<16:sol[p]=s.simplify(rrref[i,16])
  ck('exact feasible prefix '+str(j),(mat*sol+const).applyfunc(s.simplify)==s.zeros(mat.rows,1))
  last_witness={'through_derivative':j,'coordinates':{labels[i]:str(a) for i,a in enumerate(sol) if a!=0}}
  if closed:
   result={'outcome':'ESTABLISHED','closed_at_derivative':j,'witness':last_witness,'invariant_span_dimension':len(span),'full_observation_rank':obs_rank};break
  if j<24 and reduced is None:
   for d in ds:
    d['vectors']=[d['G'](v) for v in d['vectors']]
    d['constant']=d['b'] if j==0 else d['G'](d['constant'])
 if result is None:result={'outcome':'UNDETERMINED','gap':'No inconsistent derivative or invariant augmented-state Krylov closure through derivative24.','previous_witness':last_witness}
 # Exact controls: early-jet cancellation can miss the next derivative; closure can prove all-time nullness.
 K=s.Matrix([[0,1,0],[0,0,1],[0,0,0]]);C=s.Matrix([[1,0,0]]);z=s.Matrix([0,0,1])
 ck('toy early jets vanish',C*z==s.zeros(1,1) and C*K*z==s.zeros(1,1));ck('toy next jet nonzero',(C*K*K*z)[0]==1);ck('regression reachable closure insufficient',s.Matrix.hstack(s.eye(3),K).rank()==3 and (C*K*K*z)[0]!=0)
 K2=s.diag(2,-1);C2=s.Matrix([[1,0]]);z2=s.Matrix([0,1]);ck('toy invariant null state',C2*z2==s.zeros(1,1) and K2*z2==-z2)
 deps=['lab/process/mean-trace-map-certificates.json','lab/process/error-trace-certificates.json','lab/process/mean-residual-certificates.json','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py']
 return {'status':'PASS','checks':checks,'history':history,'reduced_system':closure_data,'implementation_correction':'Reachable block-Krylov closure alone was rejected by an exact countercontrol and independent review; only full observation-row closure certifies all-time nullness. No provisional outcome was scored or accepted.','jets':alljets,'result':result,'bank_labels':labels,'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'scope':'Full-time growing quartic mean-source nullness in unchanged16-real-parameter bank of complete consistent cubic traces; formal constant-coefficient hierarchy only. Not all preparations, nonlinear stability or physical state selection.'}
if __name__=='__main__':
 d=build();p=ROOT/'lab/process/mean-output-null-certificates.json'
 if '--verify' in sys.argv:assert json.loads(p.read_text())==d
 else:p.write_text(json.dumps(d,indent=2)+'\n')
 print('RESULT',d['result'],flush=True);print('PASS',len(d['checks']))
