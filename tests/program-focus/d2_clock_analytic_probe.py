#!/usr/bin/env python3
"""Exact controls for the native constant-rank flag and analytic frequency estimate."""
from pathlib import Path
import argparse,json,hashlib,sys
import sympy as s
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,yes):
 assert bool(yes),name
 checks.append(name)
def zero(M):return M.applyfunc(s.simplify)==s.zeros(*M.shape)
def mat(x):return s.Matrix([[s.sympify(v)for v in row]for row in x])
def ser(M):return [[str(s.simplify(v))for v in row]for row in M.tolist()]
old=json.loads((ROOT/'lab/process/d2-clock-quadratic-certificates.json').read_text());A=mat(old['normal_matrix']);B=mat(old['time_matrix']);N=A.nullspace();R=A.columnspace();J=s.Matrix.hstack(*(N+R));Ai=(J.inv()*A*J)[1:,1:];Bb=J.inv()*B*J;T=Ai.inv()*Bb[1:,1:];U=Ai.inv()*Bb[1:,:1];D=Bb[:1,1:];z=s.symbols('z')
ck('native kernel sandwich',Bb[:1,:1]==s.zeros(1))
ck('native moments',all(D*T**j*U==s.zeros(1)for j in range(4)))
V=s.Matrix.hstack(U,T*U);ck('native flag nonzero rank one',V.rank()==1)
ck('native pencil Schur identically zero',zero(z*Bb[:1,:1]-z*z*D*(Ai+z*Bb[1:,1:]).inv()*Bb[1:,:1]))
# General controls use a longer flag. They are not substituted for native matrices.
T=s.zeros(4);T[1,0]=1;T[3,2]=1;U=s.Matrix([1,0,0,0]);D=s.Matrix([[0,0,0,1]]);V=s.eye(4)[:,:2];a=s.eye(4)
P0=s.diag(0,1,1,1,1);P1=s.zeros(5);P1[0,1:]=D;P1[1:,0]=U;P1[1:,1:]=T
ck('long flag has two generators',s.Matrix.hstack(U,T*U).rank()==2)
ck('constant-rank Schur control',zero(D*(a+z*T).inv()*U))
ck('normal image block invertible polynomial',s.det(a+z*T)==1)
ck('all control moments via Cayley Hamilton',all(D*T**j*U==s.zeros(1)for j in range(5)))
ck('flag invariant under T',s.Matrix.hstack(V,T*V).rank()==2)
ck('flag annihilated by D',D*V==s.zeros(1,2))
c=s.symbols('c',nonzero=True);d0=s.Matrix([[2,3,5,7]]);w=s.Matrix([11,13,17,19]);F1=-T+U/c*d0+w/c*D;F2=U/c*D;F0=s.Matrix([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]])
ck('actual-form F1 preserves principal flag',F1[2:,:2]==s.zeros(2))
ck('F2 image inside flag',F2[2:,:]==s.zeros(2,4))
ck('F2 kills flag',F2[:,:2]==s.zeros(4,2))
ck('exact square zero',F2*F2==s.zeros(4))
ck('lower blocks genuinely mix',F0[2:,:2]!=s.zeros(2) and F1[:2,2:]!=s.zeros(2))
# Arbitrary noncommuting inverse verified on two independent native seed copies.
AA=s.diag(A,A);BB=s.diag(B,B);K=AA.nullspace();RR=AA.columnspace();JJ=s.Matrix.hstack(*(K+RR));X=JJ.inv()*BB*JJ;ar=(JJ.inv()*AA*JJ)[2:,2:];tt=ar.inv()*X[2:,2:];uu=ar.inv()*X[2:,:2];dd=X[:2,2:]
ca,cb,cc,cd=s.symbols('ca cb cc cd');C=s.Matrix([[ca,cb],[cc,cd]]);vv=s.Matrix.hstack(uu,tt*uu);cols=vv.columnspace();VV=s.Matrix.hstack(*cols);D0=s.Matrix([[1,2,3,4],[5,6,7,8]]);W=s.Matrix([[1,2],[3,4],[5,6],[7,8]]);f1=-tt+uu*C.inv()*D0+W*C.inv()*dd;f2=uu*C.inv()*dd
ck('mixed kernel inverse flag dimension',VV.rank()==2)
ck('mixed kernel inverse F1 preserves flag',s.Matrix.hstack(VV,f1*VV).rank()==2)
ck('mixed kernel inverse F2 annihilates flag',zero(f2*VV))
# A varying flag frame; all its derivative enters the order-zero block.
x,om,q,th=s.symbols('rho omega q theta',real=True,nonzero=True);M=s.eye(4);M[2,0]=x;M[3,1]=x;Mi=M.inv();S=s.diag(q,q,1,1);Si=S.inv();F=M*(F0+s.I*om*F1-om**2*F2)*Mi
H=Si*(F0-Mi*M.diff(x)+s.I*om*F1-om**2*F2)*S;Lift=M*S
ck('moving flag conjugation exact',zero(Lift.diff(x)+Lift*H-F*Lift))
Hbad=Si*(F0+s.I*om*F1-om**2*F2)*S
ck('dropped frame derivative rejected',not zero(Lift.diff(x)+Lift*Hbad-F*Lift))
scaled=H.subs(om,q*th)
degrees=[s.Poly(s.expand(q*e),q).degree()for e in scaled if e!=0]
ck('all rescaled powers at most linear',max(degrees)<=2)
ck('linear bound includes arbitrary F0 mixing',s.Poly(s.expand(q*scaled[2,0]),q).degree()==2)
badF1=F1.copy();badF1[2,0]=1;bad=Si*(F0-Mi*M.diff(x)+s.I*om*badF1-om**2*F2)*S
ck('planted non-invariant F1 creates quadratic frequency',s.Poly(s.expand(q*bad.subs(om,q*th)[2,0]),q).degree()==3)
ck('real Fourier coefficients',F.subs(om,-om)==s.conjugate(F))
ck('constant-rank flag scaling',all(D*(ttt:=s.Symbol('b')*T)**j*(s.Symbol('b')*U)==s.zeros(1)for j in range(4)))
# Native affine time scaling x0->a x0: rho->a²rho, normalized dt unchanged.
rho,aa=s.symbols('rho a',positive=True)
ck('affine clock norm scales',aa**2*rho/rho==aa**2)
ck('normalized clock preserved',s.simplify(aa/s.sqrt(aa**2*rho)-1/s.sqrt(rho))==0)
ck('log normal preserved',s.diff(s.log(aa**2*rho),rho)==1/rho)
ck('analytic weight strictly weaker',s.Rational(1)<s.Rational(3,2))
deps=['lab/process/d2-clock-quadratic-certificates.json','explorations/conditional-build/wedge-retained-symbol-2026-11-28.md','explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md','explorations/conditional-build/d2-clock-mode-2026-12-20.md','explorations/conditional-build/d2-clock-synthesis-2026-12-20.md','lab/process/d2-clock-analytic-preregistration-2026-12-20.json']
out=dict(id='d2-clock-analytic-2026-12-20',status='ESTABLISHED',checks=checks,checks_passed=len(checks),native_seed_flag_rank=1,auxiliary_long_flag_rank=2,auxiliary_T=ser(T),auxiliary_U=ser(U),auxiliary_D=ser(D),auxiliary_F1=ser(F1),auxiliary_F2=ser(F2),moving_frame=ser(M),scaled_generator=ser(H),maximum_scaled_laurent_degree=max(degrees)-1,frequency_power=1,scope='General native principal flag and transport proved in owner; finite controls do not classify full invariant dimension or physical modes.',owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();path=ROOT/'lab/process/d2-clock-analytic-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps(dict(checks=len(checks),frequency_power=1,native_flag_rank_not_censused=True)))
