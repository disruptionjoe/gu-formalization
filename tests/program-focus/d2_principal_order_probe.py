#!/usr/bin/env python3
"""Exact interior IBP and native top metric-to-connection symbol; no global domain."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
import argparse,hashlib,json
import sympy as s
import wedge_shiab_action_recheck_probe as w
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-principal-order-certificates.json'
L,A,M,S=w.letter,w.add,w.mul,w.scale
DEG={'H':11,'B':1,'T':1,'dH':12,'dB':2,'dT':2}

def d(poly):
 out={}
 for word,c in poly.items():
  degree=0
  for j,x in enumerate(word):
   if not x.startswith('d'):
    out=A(out,{word[:j]+('d'+x,)+word[j+1:]:c*(-1)**degree})
   degree+=DEG[x]
 return out

def cyclic(poly):
 out={}
 for word,c in poly.items():
  choices=[]
  for j in range(len(word)):
   sign=(-1)**(sum(DEG[x]for x in word[:j])*sum(DEG[x]for x in word[j:]))
   choices.append((word[j:]+word[:j],sign))
  key,sign=min(choices)
  # If the same cyclic word has both signs, its trace is zero.
  if any(k==key and z!=sign for k,z in choices):continue
  out=A(out,{key:c*sign})
 return out

PAIRS=[(i,j)for i in range(4)for j in range(i,4)]
BASIS=[]
for i,j in PAIRS:
 p=s.zeros(4);p[i,j]=p[j,i]=1;BASIS.append(p)
ETA=s.diag(-1,1,1,1)

def geometry(y):
 yi=y.inv();K=s.Matrix(10,10,lambda i,j:s.trace(yi*BASIS[i]*yi*BASIS[j])-s.trace(yi*BASIS[i])*s.trace(yi*BASIS[j])/2)
 return K,s.diag(y,K)

def native(p,xi,y,K,gram):
 # xi denotes formal derivatives, not i times a Fourier covector.
 gam=[]
 for mu in range(4):
  gam.append(s.Matrix(4,4,lambda a,b:sum(ETA[a,z]*(xi[mu]*p[z,b]+xi[b]*p[z,mu]-xi[z]*p[mu,b])/2 for z in range(4))))
 C=s.Matrix(10,4,lambda a,mu:(gam[mu].T*y+y*gam[mu])[PAIRS[a][0],PAIRS[a][1]])
 Q=s.zeros(14);Q[4:14,0:4]=-C
 D=Q.T*gram+gram*Q
 xx=s.Matrix(list(xi)+[0]*10);gi=gram.inv();om=[];raw=[];closed=[]
 for I in range(14):
  lc=gi*(xx[I]*D+D[:,I]*xx.T-xx*D[I,:])/2
  raw.append(lc);om.append(lc-xx[I]*Q)
  z=s.zeros(14)
  if I<4:
   z[4:14,0:4]=s.Matrix(10,4,lambda a,nu:(xi[I]*C[a,nu]-xi[nu]*C[a,I])/2)
   z[0:4,4:14]=-y.inv()*z[4:14,0:4].T*K
  else:
   low=s.Matrix(4,4,lambda mu,nu:sum(K[I-4,a]*(xi[mu]*C[a,nu]-xi[nu]*C[a,mu])/2 for a in range(10)))
   z[0:4,0:4]=y.inv()*low
  closed.append(z)
 split=[]
 for z in om:
  a=s.zeros(14);a[0:4,0:4]=z[0:4,0:4];a[4:14,4:14]=z[4:14,4:14];split.append(a)
 return om,closed,raw,split,C

def flatten(ms):return s.Matrix([z for m in ms for z in m])

def mixed_native_symbol(p,xi,y):
 # Rational orthogonal adapted frame; omit only common nonzero volume factor.
 from itertools import combinations
 from shiab_graded_derivation_probe import prod,add,scale,wedge
 K,gram=geometry(y);om,_,_,_,_=native(p,xi,y,K,gram)
 v=s.zeros(10);shapes=[(1,-1,0,0),(1,1,-2,0),(1,1,1,-3),(1,1,1,1)]
 for a,vec in enumerate(shapes):
  for i in range(4):v[PAIRS.index((i,i)),a]=y[i,i]*vec[i]
 for a,(i,j)in enumerate([(i,j)for i,j in PAIRS if i!=j],4):v[PAIRS.index((i,j)),a]=1
 P=s.diag(s.eye(4),v);mi=P.T*gram*P
 assert mi.is_diagonal();metric=list(mi.diagonal());Pi=P.inv()
 b={}
 for a in range(14):
  wa=Pi*sum((P[I,a]*om[I]for I in range(14)),s.zeros(14))*P
  low=mi*wa
  for i,j in combinations(range(14),2):
   c=low[i,j]/(2*metric[i]*metric[j])
   if c:b[(1<<a,(1<<i)|(1<<j))]=F(c)
 th={};full=(1<<14)-1
 for inds in combinations(range(14),3):
  mask=sum(1<<i for i in inds);comp=full^mask;co,_=wedge(mask,comp)
  for i in inds:co/=metric[i]
  th[(comp,mask)]=F(co)
 xx={(1<<i,0):F(xi[i])for i in range(4)if xi[i]}
 curv=prod(xx,b,metric)
 res=scale(add(prod(th,curv,metric),prod(curv,th,metric)),-1)
 return res,metric,b,th,curv

def run():
 checks=[];plants=[]
 def ck(name,x):
  if not x:raise AssertionError(name)
  checks.append(name)
 def plant(name,wrong,correct):
  if wrong==correct:raise AssertionError('undetected plant '+name)
  plants.append(name)
 H,B,T,dH,dB,dT=map(L,DEG)
 curvature=M(H,A(M(dB,T),M(T,dB),M(B,B,T),M(T,B,B)))
 reduced=A(M(dH,A(M(B,T),S(-1,M(T,B)))),M(H,A(M(B,dT),M(dT,B),M(B,B,T),M(T,B,B))))
 boundary=M(H,A(M(T,B),S(-1,M(B,T))))
 ck('ordered curvature density equals reduced density plus exact boundary',not A(curvature,S(-1,reduced),S(-1,d(boundary))))
 ck('boundary exact differential is closed',not d(d(boundary)))
 plant('reverse boundary sign',A(reduced,S(-1,d(boundary))),curvature)
 plant('omit moving insertion derivative',A(reduced,S(-1,M(dH,A(M(B,T),S(-1,M(T,B)))))),reduced)
 plant('commute B and T in boundary',{},boundary)
 compatible=w.vary(reduced,{'dH':S(-1,A(M(B,H),M(H,B)))})
 # vary is a derivation, not substitution. Here every dH-word has one dH;
 # retain the unaffected words explicitly.
 compatible=A(compatible,{k:v for k,v in reduced.items()if 'dH'not in k})
 compatible_expected=M(H,A(S(2,M(B,T,B)),M(B,dT),M(dT,B)))
 ck('parallel insertion cyclic reduction',cyclic(A(compatible,S(-1,compatible_expected)))=={})
 # Independent scalar Euler calculation illustrates sharp possible order in the
 # general curvature-linear jet class, not sharpness of the native contraction.
 x=s.symbols('x');g=s.Function('g')(x);t=s.Function('t')(x)
 original=(1+s.diff(g,x))*s.diff(g,x,3)*t
 red=-s.diff(g,x,2)**2*t-(1+s.diff(g,x))*s.diff(g,x,2)*s.diff(t,x)
 bd=(1+s.diff(g,x))*s.diff(g,x,2)*t
 ck('independent scalar IBP control',s.expand(original-red-s.diff(bd,x))==0)
 def euler(Lag,f,n):return s.expand(sum((-1)**j*s.diff(s.diff(Lag,s.diff(f,x,j)),x,j)for j in range(n+1)))
 eg=euler(original,g,3);et=euler(original,t,1)
 ck('scalar primitive Euler unchanged by IBP',s.simplify(eg-euler(red,g,2))==0 and s.simplify(et-euler(red,t,1))==0)
 ck('general structural class permits fourth metric derivative',s.expand(eg).coeff(s.diff(g,x,4))!=0)
 ck('general structural class permits third mixed derivative',s.expand(eg).coeff(s.diff(t,x,3))!=0)
 points=[('section',ETA),('off_section_1',s.diag(-2,3,5,7)),('off_section_2',s.diag(-3,2,4,9))]
 xis=[(1,0,0,0),(0,1,0,0),(1,1,0,0),(1,2,3,0)]
 rows=[];frame_plant=False
 for label,y in points:
  K,gram=geometry(y)
  for xi in xis:
   maps=[];splits=[];closed_ok=True;skew_ok=True
   for p in BASIS:
    om,closed,raw,split,C=native(p,xi,y,K,gram)
    closed_ok &= om==closed
    skew_ok &= all(z.T*gram+gram*z==s.zeros(14)for z in om)
    maps.append(flatten(om));splits.append(flatten(split))
    if not frame_plant and om!=raw:
     plant('omit moving adapted-frame derivative',raw,om);ck('omitted frame actually violates metric skewness',any(a.T*gram+gram*a!=s.zeros(14)for a in raw));frame_plant=True
   ck(label+str(xi)+' coordinate and curvature-defect symbol equality',closed_ok)
   ck(label+str(xi)+' metric-skew connection symbol',skew_ok)
   mat=s.Matrix.hstack(*maps);smat=s.Matrix.hstack(*splits)
   gauge=s.Matrix.hstack(*[s.Matrix([(xi[i]*(1 if j==a else 0)+xi[j]*(1 if i==a else 0))for i,j in PAIRS])for a in range(4)])
   ck(label+str(xi)+' four linearized diffeomorphism symbol directions',gauge.rank()==4 and mat*gauge==s.zeros(mat.rows,4))
   rank=mat.rank();srank=smat.rank()
   if label=='section':ck(label+str(xi)+' observer-section second-jet symbol vanishes',rank==0)
   else:ck(label+str(xi)+' distinct eigenvalue off-section symbol rank6',rank==6 and srank==6)
   rows.append({'point':label,'y_diagonal':list(map(int,y.diagonal())),'xi':list(xi),'reference_rank':rank,'split_rank':srank,'kernel_dimension':10-rank})
 ck('omitted-frame plant exercised',frame_plant)
 plant('infer full fibre rank from observer section',rows[0]['reference_rank'],rows[4]['reference_rank'])
 # Native Clifford contraction on one preregistered off-section point/clock.
 # No background Tstar is needed for the degree3 connection-metric row.
 symbols=[];section=[]
 y=s.diag(-2,3,5,7);xi=(1,0,0,0)
 for p in BASIS:
  res,metric,b,th,curv=mixed_native_symbol(p,xi,y);symbols.append(res)
  sec,*_=mixed_native_symbol(p,xi,ETA);section.append(sec)
 keys=sorted(set().union(*(set(a)for a in symbols)))
 sm=s.Matrix([[a.get(k,0)for a in symbols]for k in keys]) if keys else s.zeros(0,10)
 ck('native degree3 Clifford row zero on section',not any(section))
 ck('native degree3 Clifford row nonzero off section',bool(keys))
 ck('native degree3 row Clifford grade1',all(c.bit_count()==1 for _,c in keys))
 native_rank=sm.rank()
 # A coordinate source amplitude fixed before examining the output: p11.
 witness=symbols[PAIRS.index((1,1))]
 ck('fixed p11 off-section mixed witness nonzero',bool(witness))
 from shiab_graded_derivation_probe import prod,add,scale
 res,metric,b,th,curv=mixed_native_symbol(BASIS[PAIRS.index((1,1))],xi,y)
 ck('native Riemann commutator control',not add(prod(th,curv,metric),scale(prod(curv,th,metric),-1)))
 plant('use curvature commutator instead of Euler anticommutator',{},res)
 tt={(1<<8,1<<1):F(1)}
 paired=prod(tt,res,metric)
 normalized_trace=paired.get(((1<<14)-1,0),F(0))
 ck('allowed spatial gamma1 test has positive square3',metric[1]==3)
 ck('native grade1 primary-minus sharp sign',(-1)**(1*(1+1)//2)==-1)
 ck('p11 native mixed real normalized trace witness',normalized_trace==F(1,8))
 mixed={'point':'off_section_1','xi':list(xi),'rank':native_rank,'output_grade':1,'allowed_test':{'form_index':8,'Clifford_index':1,'normalized_real_trace_pairing':str(normalized_trace)},'normalization':'common nonzero orthogonal-frame volume factor omitted','p11_witness':[[a,b,str(c)]for(a,b),c in sorted(witness.items())]}
 deps=['explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','explorations/conditional-build/d2-common-functional-2026-12-08.md','explorations/conditional-build/wedge-shiab-action-recheck-2026-11-27.md','tests/program-focus/wedge_shiab_action_recheck_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/native-john-real-form-2026-12-03.md','lab/process/d2-principal-order-preregistration-2026-12-13.json']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'planted_failures':plants,'boundary_13_form':w.serialize(boundary),'reduced_curvature_density':w.serialize(reduced),'parallel_insertion_reduction':w.serialize(compatible_expected),'native_symbol_controls':rows,'native_mixed_contraction':mixed,'interior_upper_orders':{'bosonic_gg':4,'bosonic_gT':3,'bosonic_Tg':3,'bosonic_TT':1,'matter_contribution_gg':4,'matter_contribution_gT':2,'metric_matter':2,'connection_matter':0,'matter_matter':1},'limits':['Metric degree4 remains an upper bound; mixed degree3 has an exact allowed-real local witness, not a global rank/domain theorem.','Rank6 is of the local metric-to-connection symbol, not a reduced physical phase space or integrated Hessian.','No class-C membership, global current/domain, positivity or SOURCE inference.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==z,'certificate mismatch'
 print(json.dumps({'status':z['status'],'checks':z['checks'],'planted_failures':len(z['planted_failures']),'ranks':z['native_symbol_controls']}))
