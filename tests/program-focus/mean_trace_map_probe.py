#!/usr/bin/env python3
"""Exact complete-trace mean-source jets; no physical preparation adopted."""
from pathlib import Path
import sys,json,hashlib,ast
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine,compact
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
ROOT=Path(__file__).resolve().parents[2]
def build():
 e=engine(D);checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 def clean(v):return {k:s.expand(a) for k,a in v.items() if s.expand(a)!=0}
 def ser(v):return [[*k,str(a)] for k,a in sorted(v.items())]
 def de(v):return {(a,b):s.sympify(c) for a,b,c in v}
 cj=lambda v:{k:s.conjugate(a) for k,a in v.items()}
 T=lambda v:compact(e,v)
 B=lambda u,v:clean(add(e.Phi(e.wedge(u,v)),e.Phi(e.wedge(v,u))))
 freq=lambda k:{0:s.Rational(27,2)*k[0]-9*k[1],4:s.Rational(21,2)*k[0]-3*k[1],5:6*(k[0]-k[1])}
 x=s.Symbol('x');zp=s.Poly(s.prod((x+4*a)/(4*a) for a in FACTORS),x)
 pp={a:s.Poly(x/(-4*a)*s.prod((x+4*b)/(4*(b-a)) for b in FACTORS if b!=a),x) for a in FACTORS}
 dp=s.Poly(sum(v.as_expr()/(-4*a) for a,v in pp.items()),x)
 def ev(poly,v):
  z={}
  for a in poly.all_coeffs():z=clean(add(T(T(z)),scale(a,v)))
  return z
 TD=lambda v:T(ev(dp,v))
 def grow(v):
  powers=[v]
  for _ in range(max(p.degree() for p in pp.values())):powers.append(T(T(powers[-1])))
  out={}
  for a in range(-1,-13,-1):
   p=pp[a];w=clean(add(*(scale(p.nth(j),powers[j]) for j in range(p.degree()+1))))
   g=clean(scale(s.Rational(1,2),add(w,scale(-1/(2*s.sqrt(-a)),T(w)))))
   ck('growing eigenidentity '+str(len(checks)),not clean(add(T(g),scale(2*s.sqrt(-a),g))))
   out[a]=g
  return out
 trace=json.loads((ROOT/'lab/process/consistent-trace-certificates.json').read_text())
 source=json.loads((ROOT/'lab/process/error-trace-certificates.json').read_text())
 mean=json.loads((ROOT/'lab/process/mean-residual-certificates.json').read_text())
 sources={ast.literal_eval(k):de(v) for k,v in source['sources'].items()}
 sp={(2,4):s.Integer(1),(4,2):s.Integer(1)}
 sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
 constants=[de(mean['mean_residual']['R40']),de(mean['mean_residual']['R31'])];columns=[];labels=[];native={};free_vectors=[]
 for k,seed in [((1,0),sp),((0,1),sm)]:
  kv=freq(k);om=kv[0];r2=sum(D[j]*a*a for j,a in kv.items() if j!=0)
  S=lambda v:e.Phi(e.wedge({(1<<j,0):s.I*a for j,a in kv.items() if j!=0 and a},v))
  A=lambda v:clean(add(scale(12,v),S(v)))
  P=lambda v:clean(add(S(v),scale(s.I*om,T(v))))
  U=clean(add(scale(12,seed),scale(-1,P(seed))));f=sources[k]
  def Zs(v):
   z0={};z1={};z2={}
   for a in zp.all_coeffs():
    z2=clean(add(T(T(z2)),T(S(z1)),S(T(z1)),S(S(z0)),scale(-r2,T(T(z0)))))
    z1=clean(add(T(T(z1)),T(S(z0)),S(T(z0))))
    z0=clean(add(T(T(z0)),scale(a,v)))
   return z0,z1,z2
  def Cs(v):
   z0,z1,z2=Zs(v)
   c1=scale(-s.Rational(1,144),T(z0))
   c0=clean(add(scale(s.Rational(1,12),z0),scale(-s.Rational(1,144),add(S(z0),T(z1)))))
   d0=clean(add(scale(s.Rational(1,12),z1),scale(-s.Rational(1,144),add(S(z1),T(z2))),TD(v)))
   return c1,c0,d0
  C0=lambda v:Cs(v)[1]
  D0=lambda v:Cs(v)[2]
  J=lambda v:C0(A(v))
  Pi=lambda v:clean(add(v,scale(-1,J(v))))
  c1,c0,df=Cs(f);h=clean(add(scale(-1,c0),scale(-s.I*om,c1)));b=scale(-1,df)
  ck('owned compulsory trace '+str(k),h==de(trace['native'][str(k)]['forced_algebraic_trace']))
  ck('left constant resolvent identity '+str(k),not clean(add(T(df),A(c0),scale(-1,f))))
  ck('right constant resolvent identity '+str(k),not clean(add(D0(T(f)),C0(A(f)),scale(-1,f))))
  ck('forcing finite part consistent '+str(k),not J(b))
  ck('forced derivative satisfies all rows '+str(k),not clean(add(T(add(scale(s.I*om,h),b)),A(h),f)))
  pair=lambda v:clean(add(B(cj(U),v),B(U,cj(v))))
  constants[0]=clean(add(constants[0],pair(h)));constants[1]=clean(add(constants[1],pair(b)))
  native[str(k)]={'algebraic_trace':ser(h),'finite_forcing':ser(b),'input':ser(U)}
  for name,w in [('U',U),('f',f),('Tf',T(f)),('Sf',S(f))]:
   eta=Pi(w);da=D0(A(eta));g=clean(add(scale(-1,da),scale(-s.I*om,eta)))
   ck('free trace algebraic projector zero '+str(k)+name,not J(eta))
   ck('finite evolution consistent '+str(k)+name,not J(g))
   ck('free derivative all rows '+str(k)+name,not clean(add(T(add(scale(s.I*om,eta),g)),A(eta))))
   for quad,z in [('real',s.Integer(1)),('imag',s.I)]:
    v=scale(z,eta);vg=scale(z,g);columns.append([pair(v),pair(vg)]);labels.append(str(k)+':'+name+':'+quad);free_vectors.append((k,v))
   print('BANK',k,name,'free',len(eta),flush=True)
 # Stack all actual growing projections, all coefficient coordinates, both source jets.
 gp0=grow(constants[0]);gp1=grow(constants[1]);gps=[(grow(c[0]),grow(c[1])) for c in columns]
 rows=sorted({(j,a,*key) for j,grp in enumerate([gp0,gp1]) for a,v in grp.items() for key in v}|{(j,a,*key) for pair in gps for j,grp in enumerate(pair) for a,v in grp.items() for key in v})
 const=s.Matrix([([gp0,gp1][j][a]).get((fm,bm),0) for j,a,fm,bm in rows])
 mat=s.Matrix([[pair[j][a].get((fm,bm),0) for pair in gps] for j,a,fm,bm in rows])
 ck('real source-bank matrix',all(s.im(v)==0 for v in mat) and all(s.im(v)==0 for v in const))
 # Algebraic extensions are exact; no floating-point feasibility or tolerance.
 rank=mat.rank();aug=mat.row_join(const).rank();rref,piv=mat.row_join(-const).rref()
 ck('bank dimensions fixed',mat.cols==16)
 nonzero=next(((i,j,mat[i,j]) for i in range(mat.rows) for j in range(mat.cols) if mat[i,j]!=0),None)
 ck('preparation affects growing source jets',nonzero is not None)
 result={'rank':rank,'augmented_rank':aug,'rows':len(rows),'columns':16,'feasible':rank==aug,'nonzero_entry':{'row':list(rows[nonzero[0]]),'column':labels[nonzero[1]],'value':str(nonzero[2])}}
 if rank==aug:
  sol=s.zeros(16,1)
  for i,p in enumerate(piv):
   if p<16:sol[p]=rref[i,16]
  ck('exact simultaneous two-jet cancellation witness',(mat*sol+const).applyfunc(s.simplify)==s.zeros(mat.rows,1));result['witness']={labels[j]:str(sol[j]) for j in range(16) if sol[j]!=0}
 else:
  # Row elimination supplies a checked incompatibility certificate in the dual row space.
  dual=mat.T.nullspace();sep=next(v for v in dual if (v.T*const)[0]!=0)
  ck('exact bank separator annihilates all columns',sep.T*mat==s.zeros(1,16));value=s.simplify((sep.T*const)[0]);ck('exact bank separator sees compulsory source',value!=0)
  result['separator']={'coefficients':[[list(rows[j]),str(v)] for j,v in enumerate(sep) if v!=0],'constant_value':str(value)}
 print('FEASIBILITY',result,flush=True)
 # Independent finite descriptor control: second Laurent coefficient and affine forcing signs.
 z,t=s.symbols('z t');N=s.Matrix([[0,1],[0,0]]);TT=s.diag(N,-s.Rational(1,6));AA=s.eye(3)
 RR=(AA+z*TT).inv();cc1=-s.diag(N,0);cc0=s.diag(1,1,0);dd0=s.diag(0,0,-6)
 ck('toy left constant resolvent',TT*dd0+AA*cc0==s.eye(3));ck('toy right constant resolvent',dd0*TT+cc0*AA==s.eye(3))
 w=s.Integer(2);ff=s.Matrix([1,2,3]);hh=-(cc0+s.I*w*cc1)*ff;bb=-dd0*ff
 ck('toy compulsory forcing signs',TT*(s.I*w*hh+bb)+AA*hh==-ff)
 la,c,d,xi=s.symbols('lambda c d xi',nonzero=True)
 rr=s.exp(la*t)*xi+c*(s.exp(la*t)-1)/12+d*(s.exp(la*t)-1-la*t)/(12*la)
 ck('mean Duhamel affine forcing control',s.simplify(s.diff(rr,t)-la*rr-la*(c+d*t)/12)==0)
 deps=['lab/process/consistent-trace-certificates.json','lab/process/error-trace-certificates.json','lab/process/mean-residual-certificates.json','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py']
 return {'status':'PASS','checks':checks,'native':native,'constant_growing_jets':[{str(a):ser(v) for a,v in gp.items() if v} for gp in [gp0,gp1]],'bank_labels':labels,'bank_rows':[list(row) for row in rows],'bank_matrix':[[str(v) for v in row] for row in mat.tolist()],'bank_constant':[str(v) for v in const],'bank_result':result,'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'scope':'Fixed-time order-epsilon4 mean-source value and derivative with complete consistent cubic traces; sixteen-real-parameter source-generated bank. Finite-time affine transfer formula, no long-time cancellation, physical preparation, full nonlinear error bound or action-backreaction claim.'}
if __name__=='__main__':
 d=build();p=ROOT/'lab/process/mean-trace-map-certificates.json'
 if '--verify' in sys.argv:assert json.loads(p.read_text())==d
 else:p.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',len(d['checks']))
