#!/usr/bin/env python3
"""Exact coefficient diagnostic; no physical state or new completion selected."""
from pathlib import Path
from fractions import Fraction as F
import importlib.util,json,hashlib,sys
sys.dont_write_bytecode=True
from native_graph_preservation_probe import fixture
ROOT=Path(__file__).resolve().parents[2]
n,ops,*_=fixture();checks=[]
def ck(name,v):assert bool(v),name;checks.append(name)
comp,add,scale,qm,qa,qs,g=[n[k] for k in ['qcomp','qoadd','qos','qm','qa','qs','qg']]
I={(i,i):n['qI'] for i in range(15)};L=ops['L'];N={a:n['qinv'](n['qraw'](a)) for a in range(1,14)}
def tr(A):return sum((v.get(0,F(0)) for (a,b),v in A.items() if a==b),F(0))
def witness(A):
 if not A:return None
 ab=sorted(A)[0];m=sorted(A[ab])[0];return {'block':list(ab),'blade':m,'coefficient':str(A[ab][m])}
def nonscalar_witness(A):
 return witness(add(A,scale(I,-tr(A)/15)))
def scalar(A):
 c=tr(A)/15
 return A==scale(I,c)
p=ROOT/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py';sp=importlib.util.spec_from_file_location('shape_native',p);sh=importlib.util.module_from_spec(sp);sp.loader.exec_module(sh);sh.MUT=''
trn,gram=sh.adapted_congruence(sh.dewitt(F(1,2)));normals=[sh.vec_to_sym([trn[j][i] for j in range(10)]) for i in range(10)];eta=[-1,1,1,1];ds=n['signs'][4:]
S=[[[-F(1,2)*eta[j]*h[j][k] for k in range(4)] for j in range(4)] for h in normals]
def shape_C(inds):
 Q={};G={};C={}
 for j in range(4):
  G[j]={}
  for r in inds:
   v={}
   for h in range(4):v=qa(v,qs(g[h],eta[h]*S[r][j][h]))
   Q[r,j]=v;G[j]=qa(G[j],qs(qm(g[r+4],v),F(1,ds[r])))
  for h in range(4):
   v={}
   for r in inds:v=qa(v,qs(g[r+4],-S[r][j][h]/ds[r]))
   C[h,j]=qa(v,qs(qm(g[h],G[j]),-1))
  for r in range(10):C[r+4,j]=qa(Q.get((r,j),{}),qs(qm(g[r+4],G[j]),-1))
 return {ab:v for ab,v in C.items() if v}
C=shape_C(range(10));ck('actual native lower reconstruction',scale(n['qinv'](C),-1)==L)
parts={name:scale(n['qinv'](shape_C(ids)),-1) for name,ids in [('positive_traceless',range(6)),('tilt',range(6,9)),('trace',[9])]}
total={}
for part in parts.values():total=add(total,part)
ck('exact three-part sum',total==L)
ck('trace shape only mean',all(sum(S[r][j][j] for j in range(4))==0 for r in range(9)) and sum(S[9][j][j] for j in range(4))==-2)
L2=comp(L,L);ck('lower square nonscalar',not scalar(L2));ck('lower trace zero',tr(L)==0)
partdata={}
for name,A in parts.items():
 A2=comp(A,A)
 partdata[name]={'Tr_over_128':str(tr(A)),'Tr_square_over_128':str(tr(A2)),'square_scalar':scalar(A2),'square_witness':witness(A2),'blocks':len(A),'grades':sorted({m.bit_count() for v in A.values() for m in v})}
 ck('nonempty shape component '+name,bool(A));ck('zero trace component '+name,tr(A)==0)
cross={}
for i,(name,A) in enumerate(parts.items()):
 for other,B in list(parts.items())[i+1:]:
  anti=add(comp(A,B),comp(B,A));comm=add(comp(A,B),scale(comp(B,A),-1))
  cross[name+'__'+other]={'anticommutator_nonzero':bool(anti),'commutator_nonzero':bool(comm),'trace_cross_over_128':str(tr(anti)),'anticommutator_witness':witness(anti)}
sum_sq={}
for A in parts.values():sum_sq=add(sum_sq,comp(A,A))
ck('cross terms cannot be discarded',sum_sq!=L2)
# Held SE coefficient sensitivity: same C and other raw arrows, no replacement theory.
delta={(0,b):qm(g[0],v) for (a,b),v in C.items() if a==0}
def inv_se(Y,c):
 change={(0,b):qs(qm(g[0],v),-(c+F(11,12))) for (a,b),v in Y.items() if a==0}
 return add(n['qinv'](Y),change)
Lzero=add(L,scale(delta,F(11,12)));se=[]
for c in [F(-11,12),F(0),F(1)]:
 A0=add(n['qraw'](0),{(14,14):qs(g[0],-(c+F(11,12)))})
 ck('time inverse at SE '+str(c),inv_se(A0,c)==I)
 Lc=scale(inv_se(C,c),-1)
 ck('SE lower affine identity '+str(c),Lc==add(Lzero,scale(delta,c)))
 se.append({'SE':str(c),'Tr_L_over_128':str(tr(Lc)),'Tr_L2_over_128':str(tr(comp(Lc,Lc)))})
se_poly=[tr(comp(Lzero,Lzero)),tr(add(comp(Lzero,delta),comp(delta,Lzero))),tr(comp(delta,delta))]
ck('SE does affect lower generator',bool(delta))
ck('exact SE polynomial coefficients',se_poly==[F(359,384),F(0),F(3,8)])
ck('SE trace affine coefficients zero',tr(Lzero)==0 and tr(delta)==0)
# Inverse affine in c; verify each coefficient of B(c) A0(c)=I exactly.
A00=add(n['qraw'](0),{(14,14):qs(g[0],-F(11,12))})
A01={(14,14):qs(g[0],-1)}
def inv_slope(Y):return {(0,b):qs(qm(g[0],v),-1) for(a,b),v in Y.items() if a==0 and v}
ck('inverse constant polynomial coefficient',inv_se(A00,F(0))==I)
ck('inverse linear polynomial coefficient',not add(inv_se(A01,F(0)),inv_slope(A00)))
ck('inverse quadratic polynomial coefficient',not inv_slope(A01))
for name,val in [('positive_traceless',F(841,768)),('tilt',F(121,384)),('trace',-F(41,256))]:
 ck('exact shape second moment '+name,tr(comp(parts[name],parts[name]))==val)
ck('all cross traces vanish with nonzero cross operators',all(v['trace_cross_over_128']=='0' and v['anticommutator_nonzero'] and v['commutator_nonzero'] for v in cross.values()))
# Full frozen opposite-partner product, with every spatial/normal coefficient.
K={a:add(comp(N[a],L),comp(L,N[a])) for a in N}
W={a:scale(K[a],-F(n['signs'][a],2)) for a in N}
squareW={}
for a in N:
 ck('first coefficient Bochner identity '+str(a),scale(W[a],-F(2,n['signs'][a]))==K[a])
 squareW=add(squareW,scale(comp(W[a],W[a]),F(1,n['signs'][a])))
E=add(scale(L2,-1),squareW)
ck('full frozen completed-square potential',add(scale(squareW,-1),E)==scale(L2,-1))
ck('full frozen E nonscalar',not scalar(E))
E1=add(scale(L2,-1),comp(W[1],W[1]))
ck('tangential frozen potential identity',add(scale(comp(W[1],W[1]),-1),E1)==scale(L2,-1))
ck('tangential first-order mixed term nonzero',bool(K[1]))
ck('full versus tangential frozen potential differ',E!=E1)
# Covariant first jets beyond point coefficients cannot be inferred by freezing.
# scalar D=d/dx+c(x): at x=0 c=0 both choices, but D^2 zero term differs by c'(0).
import sympy as sy
x=sy.symbols('x')
curves=[sy.Integer(0),x]
ck('same point C different square control',all(c.subs(x,0)==0 for c in curves) and [sy.diff(c,x).subs(x,0)+c.subs(x,0)**2 for c in curves]==[0,1])
# Scale control changes the given coefficient, not the native background.
for a in [F(0),F(1,2),F(-1)]:
 ck('shape scaling square '+str(a),comp(scale(L,a),scale(L,a))==scale(L2,a*a))
# Sparse tensor checksum makes coefficient claims reproducible.
def digest(A):return hashlib.sha256(json.dumps([[a,b,m,str(v)] for(a,b),cl in sorted(A.items()) for m,v in sorted(cl.items())]).encode()).hexdigest()
deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/native_ambient_green_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','lab/process/fermion-instability-origin-certificates.json']
out={'status':'PASS','checks':len(checks),'check_names':checks,'parts':partdata,'SE_controls':se,'SE_trace_square_polynomial_c_ascending':list(map(str,se_poly)),'cross_terms':cross,'full_L':{'trace_over_128':str(tr(L)),'trace_square_over_128':str(tr(L2)),'square_witness':nonscalar_witness(L2)},'frozen_square':{'formula':'(dt-N.d+L)(dt+N.d-L)=dt^2-sum(da^2/s_a)+sum({N_a,L}da)-L^2','Bochner_connection':'W_a=-(s_a/2){N_a,L}','potential':'E=-L^2+sum(W_a^2/s_a)','L2_sha256':digest(L2),'E_sha256':digest(E),'tangent_E_sha256':digest(E1),'E_witness':nonscalar_witness(E),'first_order_witness':witness(K[1]),'curvature_commutator_12_witness':witness(add(comp(W[1],W[2]),scale(comp(W[2],W[1]),-1)))},'scope':'Exact full E1920 frozen completed member and linear shape-component controls. No full covariant square, physical norm, changed-background stability or new numerical/interval eigenspectrum certificate.','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(ROOT/'lab/process/fermion-lower-decomposition-certificates.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'checks':len(checks),'parts':partdata,'full_L':out['full_L'],'SE_controls':se,'SE_polynomial':list(map(str,se_poly)),'cross_terms':cross,'square':out['frozen_square']},indent=2))
