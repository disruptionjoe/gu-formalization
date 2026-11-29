#!/usr/bin/env python3
"""Exact native cross-view receiver and quotient-memory checks. Serialized."""
from pathlib import Path
import argparse,hashlib,json,sys
import sympy as s
ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2]);ap.add_argument('--output',type=Path);ap.add_argument('--verify',action='store_true');args=ap.parse_args();root=args.repo.resolve()
p0=root/'tests/program-focus/fermion_common_module_probe.py';txt=p0.read_text();marker='# Actual compact T45?';assert txt.count(marker)==1
ns={'__file__':str(p0),'__name__':'native_partial_view_input'};argv=sys.argv;sys.argv=[str(p0),'--repo',str(root)]
try:exec(compile(txt.split(marker)[0],str(p0),'exec'),ns)
finally:sys.argv=argv
inherited=ns['checks'];gam,ds,sg,zero,simp,van,add,trace,lower,raw_channel=[ns[x]for x in ['gam','ds','signs','zero','simp','van','add','trace','lower','raw_channel']]
checks={}
def ok(n,v):
 checks[n]=bool(v)
 if not v: raise AssertionError(n)
def vv(x):return all(van(a)for a in x)
def plus(x,y):return [simp(a+b)for a,b in zip(x,y)]
def times(a,x):return [simp(a*z)for z in x]
def cat(x):return s.Matrix.vstack(*x)
def raw(j,x):
 z=x[:14];nu=x[14];X=raw_channel(j,z,'X');Y=raw_channel(j,z,'Y')
 return [simp(X[a]-Y[a]+(nu if a==j else zero()))for a in range(14)]+[simp(z[j]/sg[j]-s.Rational(11,12)*gam[j]*nu/sg[j])]
def inv(y):
 nu=y[0];z0=simp(s.Rational(11,12)*gam[0]*nu-y[14]);K=simp(add(gam[a]*gam[0]*y[a]/sg[a]for a in range(1,14)))
 return [z0]+[simp(gam[0]*y[a]-gam[a]*K/12)for a in range(1,14)]+[nu]
def N(j,x):return inv(raw(j,x))
def M(x):
 lx,ly=lower(x[:14]);lw=[simp(a-b)for a,b in zip(lx,ly)]+[zero()]
 return times(-1,inv(plus(times(s.I,raw(1,x)),lw)))
def F(x):return simp(3*trace(x[:4]+[zero()]*10)-5*x[14])
def q(x):return x[:4]+[x[14]]
T=gam[4]*gam[7]/4
Ts=gam[4]*gam[5]/4
def C(j,T,x):return N(j,[simp(T*z)for z in x])
e=ns['evec']+[zero()];g=ns['gvec']+[zero()]
ok('actual eigenvector',vv(plus(M(e),times(-s.I,e))))
ok('actual generalized vector',vv(plus(plus(M(g),times(-s.I,g)),times(-1,e))))
ok('F kills e',van(F(e)));ok('F kills g',van(F(g)))
w=C(2,T,e);u=C(2,T,g)
ok('actual horizontal image visible',not vv(q(w)))
ok('actual horizontal image still F hidden',van(F(w)))
ok('w has scalar receiver4/3',s.simplify((w[14].H*w[14])[0])==s.Rational(4,3))
ok('receiving pushforward rank2',s.Matrix.hstack(cat(w),cat(u)).rank()==2)
Mw=M(w);Mu=M(u)
A=s.Matrix.hstack(cat(w),cat(u),cat(Mw),cat(Mu))
rank=A.rank();ok('instantaneous receiving image not invariant',rank>2)
_,piv=A.T.rref();rows=list(piv);minor=A[rows,:]
# Minimum row/column nonzero rank minor certificate.
_,cols=minor.rref();cols=list(cols);square=minor[:,cols]
minor_det=s.simplify(square.det());ok('exact noninvariance minor',minor_det!=0)
# Surjective hidden gamma-kernel receiver, checked as Clifford matrices.
v=s.eye(128);R=[s.zeros(128)for _ in range(15)];R[4]=gam[7];R[5]=-gam[5]*gam[4]*gam[7]/2
trR=sum((gam[a]*R[a]/sg[a]for a in range(14)),s.zeros(128))
trTR=sum((gam[a]*T*R[a]/sg[a]for a in range(14)),s.zeros(128))
ok('hidden lift gamma trace zero',trR==s.zeros(128));ok('hidden lift compact trace identity',trTR==s.eye(128))
# Normal one-step F->F: input z5=v already lies in W. One native-vector replay.
# Universal identity is proved for arbitrary v in report section 3 by Clifford algebra;
# inv/raw use vector-shaped zero(), so this check alone is not an all-column proof.
zv=[zero()for _ in range(15)];zv[5]=ns['psi'];normal=C(4,Ts,zv)
ok('normal F receiver actual',van(F(normal)-s.Rational(3,4)*gam[0]*ns['psi']))
ok('normal F receiver matrix invertible',gam[0]*gam[0]==-s.eye(128))
# Minimal-memory finite control: q=(x0), v=(x1); total summary rank2.
q0=s.Matrix([[1,0,0]]);d=s.Matrix([[0,1,0]]);Q=q0.col_join(d)
ok('augmentation rank difference',Q.rank()-q0.rank()==1)
k=q0.nullspace();ok('defect rank',s.Matrix.hstack(*(d*z for z in k)).rank()==1)
# Algebraic quotient transfer can be unbounded: q_n=1/n, C=I, receiver=I.
n=s.symbols('n',positive=True);ok('kernel test not boundedness',s.simplify(1/(1/n))==n)
# Common-domain conserved/passive sum: positivity is separate from domain availability.
a,b=s.symbols('a b',positive=True);N0=s.Matrix([[0,1],[0,0]]);G=s.Matrix([[0,0],[0,a]])
ok('Jordan radical conserved control',N0.T*G+G*N0==s.zeros(2))
t=s.symbols('t',real=True);U=s.eye(2)+t*N0;Gt=(s.eye(2)-t*N0).T*(s.eye(2)-t*N0)
ok('moving positive full receiver control',s.simplify(U.T*Gt*U)==s.eye(2))
ok('moving positive determinant',s.simplify(Gt.det())==1)
# Countercontrol: positive output on an open receiver is possible; cannot infer autonomous passivity.
E=s.Matrix([[0,1],[-1,0]]);ok('unitary comparator norm',E.T+E==s.zeros(2))
# Smooth radial-core exact current Riesz control with native omega^2 measure.
x=s.symbols('x',positive=True,real=True);chi=(x-1)**3*(2-x)**3
Ta=lambda f:s.simplify(-s.I*(s.diff(f,x)+f/x))
abar=(1+s.I*x)*chi;bbar=(2-x+s.I)*chi;beta=(1+x)*chi;alpha0=(3-s.I*x)*chi
betaR=s.simplify(Ta(abar)+bbar);alphaR=s.simplify(abar+Ta(betaR))
ok('current representative radial boundaries',all(s.simplify(betaR.subs(x,z))==0 for z in [1,2]))
Qcurrent=s.conjugate(alphaR-Ta(betaR))*(alpha0-Ta(beta))+s.conjugate(betaR)*beta
rawcurrent=s.conjugate(abar)*alpha0+s.conjugate(bbar)*beta
ok('smooth radial current exact integral',s.simplify(s.integrate(s.expand(x*x*(Qcurrent-rawcurrent)),(x,1,2)))==0)
ok('radial current reconstructs a',s.simplify(alphaR-Ta(betaR)-abar)==0)
m=s.symbols('m',real=True)
ok('radial modulation derivative cost',s.simplify(Ta(s.exp(s.I*m*x)*chi)-s.exp(s.I*m*x)*(m*chi+Ta(chi)))==0)
deps=[p0,root/'tests/program-focus/two_plus_one_resonant_current_probe.py',root/'tests/program-focus/fermion_response_probe.py',root/'lab/process/fermion-response-certificates.json',root/'explorations/conditional-build/compact-invariant-state-2026-11-29.md']
out={'status':'PASS','checks_passed':len(checks),'checks':checks,'inherited_checks_passed':len(inherited),'inherited_checks':inherited,'native_receiver':{'rank_image':2,'rank_image_and_native_derivatives':rank,'minor_rows':rows,'minor_columns':cols,'minor_entries':[[str(s.simplify(x))for x in square.row(i)]for i in range(square.rows)],'minor_determinant':str(minor_det),'scalar_norm_squared':'4/3','normal_one_step_added_complex_dimension':128,'normal_one_step_total_rank':256,'hidden_H_dimension':1152,'horizontal_literal_receiver_rank_on_H':128},'scope':'Held completed K95 native actual axis packet and primitive vertices; algebraic quotient/memory and finite positive controls. No physical partial-view theory.','dependencies_sha256':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
encoded=json.dumps(out,indent=2)+'\n';dest=args.output or root/'lab/process/partial-view-transfer-certificates.json'
if args.verify:assert dest.read_text()==encoded,'certificate drift'
else:dest.write_text(encoded)
print('PASS',len(checks),'new;',len(inherited),'inherited; receiver rank',rank,'minor',minor_det)
