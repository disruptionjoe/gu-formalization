#!/usr/bin/env python3
"""Native compact separation, lift closure, moving forms and residual-square controls.
Finite exact certification only; common PDE domains/source bridges remain prose.
"""
from pathlib import Path
import argparse,hashlib,json,sys
import sympy as s
ap=argparse.ArgumentParser();ap.add_argument('--repo',default=str(Path(__file__).resolve().parents[2]));ap.add_argument('--output');args=ap.parse_args();root=Path(args.repo).resolve()
owned=root/'tests/program-focus/paired_current_probe.py';txt=owned.read_text();marker='# Changed connection controls:';assert txt.count(marker)==1
ns={'__file__':str(owned),'__name__':'state_closure_native'};saved=sys.argv;sys.argv=[str(owned),'--repo',str(root)]
try:exec(compile(txt.split(marker)[0],str(owned),'exec'),ns)
finally:sys.argv=saved
checks={}
def ok(k,v):
 checks[k]=bool(v)
 if not v:raise AssertionError(k)
gam,R,ds=[ns[k]for k in ['gam','R','ds']];zero,add,simp,van,norm=[ns[k]for k in ['zero','add','simp','van','norm']]
Id=s.SparseMatrix(s.eye(128));edge_results=[]
# Fresh B replay binds the all-hidden proof to the actual normalized temporal row.
for lo,hi in [(0,6),(6,10)]:
 for a in range(lo,hi):
  for b in range(a+1,hi):
   den=s.sqrt(abs(ds[a]*ds[b]));T=s.SparseMatrix(gam[a+4]*gam[b+4]/(2*den))
   ok('compact antiadjoint '+str((a,b)),van(T.H+T))
   # Exact block-column commutator identity, every hidden vector (not a sampled rank).
   diffs=[]
   for c in range(10):
    rhs=(gam[b+4]if c==a else -gam[a+4]if c==b else s.zeros(128))/den
    diffs.append(van((gam[c+4]*T-T*gam[c+4])/ds[c]-rhs))
   ok('allhidden compact commutator '+str((a,b)),all(diffs))
   direct=simp(add(gam[c+4]*T*R[c]/ds[c]for c in range(10)))
   pred=simp((gam[b+4]*R[a]-gam[a+4]*R[b])/den)
   ok('actual resonant packet detector '+str((a,b)),van(direct-pred))
   edge_results.append({'pair':[a,b],'norm2':str(norm(direct))})
# Unsigned incidence is invertible on a triangle plus leaves, in every spinor copy.
edge6=[(0,1),(1,2),(2,0),(0,3),(0,4),(0,5)];edge4=[(0,1),(1,2),(2,0),(0,3)]
def incidence(m,es):return s.Matrix([[int(j==a or j==b)for j in range(m)]for a,b in es])
E6=incidence(6,edge6);E4=incidence(4,edge4)
ok('tenedge determinant absolute4',abs(E6.det()*E4.det())==4)
for m in (6,4):
 E=incidence(m,[(a,b)for a in range(m)for b in range(a+1,m)])
 ok('full compact Gram '+str(m),E.T*E==(m-2)*s.eye(m)+s.ones(m))
 Epath=incidence(m,[(i,i+1)for i in range(m-1)])
 ok('triangle deletion genuine survivor '+str(m),Epath*s.Matrix([(-1)**i for i in range(m)])==s.zeros(m-1,1))
# Generic blocks validate arbitrary hidden lift and same-frequency eigenlift criterion.
w=s.symbols('w',positive=True,real=True);bp,bm,hp,hm,o=s.symbols('bp bm hp hm o')
M=s.Matrix([[s.I*w,0,bp],[0,-s.I*w,bm],[0,0,s.I*w]])
d=s.Matrix([hp,hm,o]);r=s.Matrix([bp*o,0,0]);g=(M+s.I*w*s.eye(3))*d/(2*s.I*w)
ok('arbitrary lift cancels',(M*M+w*w*s.eye(3))*d==2*s.I*w*r)
ok('forced chain eigenvector',M*r==s.I*w*r)
ok('forced chain generalized vector',simp((M-s.I*w*s.eye(3))*g-r)==s.zeros(3,1))
e=s.Matrix([0,bm*o/(2*s.I*w),o]);ok('nonresonant eigenlift',simp(((M-s.I*w*s.eye(3))*e).subs(bp,0))==s.zeros(3,1))
ok('resonant lift impossible',((M-s.I*w*s.eye(3))*s.Matrix([hp,hm,1]))[0]==bp)
# Transported Hermitian positive form: every initial G0, exact Lyapunov equation.
t,a,b,x,y=s.symbols('t a b x y',real=True);z=x+s.I*y;N=s.Matrix([[0,1],[0,0]]);U=s.eye(2)+t*N;G0=s.Matrix([[a,z],[s.conjugate(z),b]]);Gt=s.simplify(U.inv().H*G0*U.inv());Delta=a*b-x*x-y*y
ok('allmoving form',Gt==s.Matrix([[a,z-a*t],[s.conjugate(z)-a*t,b-2*t*x+a*t*t]]))
ok('moving conservation',simp(s.diff(Gt,t)+N.H*Gt+Gt*N)==s.zeros(2))
ok('moving determinant fixed',s.simplify(Gt.det()-Delta)==0)
ok('moving conserved pullback',simp(U.H*Gt*U-G0)==s.zeros(2))
Gi=Gt.subs({a:1,b:1,x:0,y:0});ok('finite positive control minors',Gi[0,0]==1 and Gi.det()==1)
ok('Jordan singular determinant',s.simplify((U.H*U).det())==1)
ok('Jordan singular Rayleigh lower', (U.H*U)[1,1]==1+t*t)
ok('moving trace quadratic',s.expand(s.trace(Gt))==a+b-2*t*x+a*t*t)
Gstation=s.diag(0,1);Gind=s.Matrix([[0,s.I],[-s.I,0]])
ok('stationary PSD loses first vector',N.H*Gstation+Gstation*N==s.zeros(2)and Gstation*s.Matrix([1,0])==s.zeros(2,1))
ok('stationary indefinite survivor',N.H*Gind+Gind*N==s.zeros(2)and Gind.det()==-1)
ok('stationary Hermitian forces a0 realz0',N.H*G0+G0*N==s.Matrix([[0,a],[a,2*x]]))
C=s.Matrix([[0,0],[1,0]]);ok('free moving form neednot conserve interaction',simp(C.H*Gi+Gi*C)!=s.zeros(2))
A0=s.Matrix([[2,1],[0,3]]);row=s.Matrix([[s.symbols('u'),s.symbols('v')]])
ok('normalized dual current graph',row*Gt*A0.inv()*(A0*C)==row*Gt*C)
# Stationary positive frequency-mixing control: core locality is not metric locality.
k=s.symbols('k',real=True);hf=s.Function('hf')(k);of=s.Function('of')(k);TT=lambda f:-s.I*s.diff(f,k)
ok('frequency derivative commutator',s.simplify(TT(s.I*k*of)-s.I*k*TT(of)-of)==0)
ok('frequency mixing diagonal conjugacy',s.simplify(s.I*k*hf+of-TT(s.I*k*of)-s.I*k*(hf-TT(of)))==0)
# Residual-square Green restriction: full generalized oscillator control.
J=lambda f:s.diff(f,t,2)+f
om=lambda u,v:s.simplify(J(u)*s.diff(v,t)-s.diff(J(u),t)*v-J(v)*s.diff(u,t)+s.diff(J(v),t)*u)
bs=[s.cos(t),s.sin(t),t*s.cos(t),t*s.sin(t)]
O=s.Matrix([[om(u,v).subs(t,0)for v in bs]for u in bs])
expected=s.Matrix([[0,0,-2,0],[0,0,0,-2],[2,0,0,-2],[0,2,2,0]])
ok('fourthorder generalized modes',all(s.simplify(J(J(f)))==0 for f in bs))
ok('firstshell restriction zero',all(O[i,j]==0 for i in range(2)for j in range(2)))
ok('fullspace actual Green matrix',O==expected)
ok('firstshell not fullspace radical',O[0,2]==-2 and O.det()==16)
lam=s.symbols('lam');om1=lambda u,v:s.diff(u,t)*v-s.diff(v,t)*u
ok('I1 square addition unchanged',s.simplify(om1(bs[0],bs[1])+lam*om(bs[0],bs[1]))==-1)
# Exact shell needed: stationary nonzero Krein-null residual is not enough.
q0,q1,q2,eps=s.symbols('q0 q1 q2 eps');K=s.diag(1,-1);Rv=s.Matrix([1+q0*q2,1]);L=s.expand((Rv.T*K*Rv)[0]/2)
ok('null residual not zero',(s.Matrix([[1,1]])*K*s.Matrix([1,1]))[0]==0)
ok('null residual Jzero',Rv.jacobian([q0,q1,q2]).subs({q0:0,q1:0,q2:0})==s.zeros(2,3))
ok('null residual secondvariation',s.expand(L.subs({q0:eps*q0,q2:eps*q2})).coeff(eps,2)==q0*q2)
ok('null stationary Green nonzero',2*(1*s.diff(t,t)-s.diff(s.Integer(1),t)*t)==2)
# Smooth jet-dependent moving K contributes no quadratic terms on exact shell.
c,d0=s.symbols('c d0');RR=eps*q1+eps**2*q0*q2;KK=1+eps*c*q2+eps**2*d0*q0
ok('moving finitejet pairing drops on shell',s.expand(RR*KK*RR/2).coeff(eps,2)==q1*q1/2)
# First-order ordinary residual fullspace calibration.
mu=s.symbols('mu',positive=True,real=True);u=s.exp(mu*t);v=s.exp(-mu*t)
ok('firstorder residual fullspace pair',s.simplify((s.diff(u,t)-mu*u)*v-(s.diff(v,t)-mu*v)*u)==2*mu)
deps=['tests/program-focus/paired_current_probe.py','tests/program-focus/two_plus_one_resonant_current_probe.py','lab/process/fermion-response-certificates.json','explorations/conditional-build/selected-k77-stationary-two-layer-hessian-factorization-2026-08-08.md','lab/sources/selected-k77-residual-pairing-source-reinspection-2026-08-08.md','explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md']
out={'status':'PASS','new_checks':len(checks),'native_replayed_checks':len(ns['checks']),'checks':checks,'compact_detectors':edge_results,'incidence_determinants':[str(E6.det()),str(E4.det())],'moving_form':str(Gt),'oscillator_Green_matrix':str(O),'dependencies':{p:hashlib.sha256((root/p).read_bytes()).hexdigest()for p in deps},'scope':'Actual K95 Clifford/normalized temporal receiver, all-hidden compact identity and finite symbolic controls. General common cores, unbounded forms, finite-order Green derivation, conditioning inequality and source relevance are reviewed prose.'}
encoded=json.dumps(out,indent=2)+'\n'
if args.output:Path(args.output).write_text(encoded)
print(encoded)
