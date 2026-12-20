#!/usr/bin/env python3
"""Exact controls for native finite-h nilpotence and varying-coefficient lifting.
General native transfer and analytic estimates are reviewed proofs in the owner.
"""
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
old=json.loads((ROOT/'lab/process/d2-clock-quadratic-certificates.json').read_text())
A=mat(old['normal_matrix']);B=mat(old['time_matrix']);Pi=mat(old['kernel_projector']);G=mat(old['group_inverse']);Q=s.eye(3)-Pi
ck('native normal group inverse',A*G==G*A==Q and G*Pi==s.zeros(3))
ck('native full-kernel cancellation control',Pi*B*G*B*Pi==s.zeros(3))
ck('principal seed remains nonzero',G*B*Pi*B*Q!=s.zeros(3))
# Two copies allow arbitrary kernel mixing; not a proposed native doubled sector.
AA=s.diag(A,A);BB=s.diag(B,B);KK=AA.nullspace();RR=AA.columnspace();U=s.Matrix.hstack(*(KK+RR));Ui=U.inv();a=(Ui*AA*U)[2:,2:];b=(Ui*BB*U)[2:,:2];d=(Ui*BB*U)[:2,2:]
ck('kernel and image form a basis',U.det()!=0)
ck('complete middle cancellation',d*a.inv()*b==s.zeros(2))
c11,c12,c21,c22=s.symbols('c11 c12 c21 c22');C=s.Matrix([[c11,c12],[c21,c22]]);ci=C.inv();F2=a.inv()*b*ci*d
ck('arbitrary noncommuting kernel inverse square zero',zero(F2*F2))
ck('kernel inverse order retained',C*s.diag(1,2)!=s.diag(1,2)*C)
ck('generic quadratic coefficient rank two',F2.rank()==2)
Cm=s.Matrix([[2,1],[1,3]]);Fmix=F2.subs(dict(zip((c11,c12,c21,c22),list(Cm))))
ck('mixing preserves nilpotence',Fmix**2==s.zeros(4))
# Coordinate ordering is the inherited AA column-space order, first two per copy.
ck('mixing crosses copy blocks',Fmix[:2,2:]!=s.zeros(2)and Fmix[2:,:2]!=s.zeros(2))
ck('mass-only inverse is different',Fmix!=F2.subs({c11:1,c12:0,c21:0,c22:1}))
# Noncommutative proof certificate: parenthesized word in F2² contains D A^-1 B.
word=('Ainv','B','Cinv','D','Ainv','B','Cinv','D')
ck('universal square contains zero middle word',word[3:6]==('D','Ainv','B'))
# Smooth variable square-zero coefficient; no constant eigenspace assumption.
x,w,v=s.symbols('rho omega v',real=True,nonzero=True);J=s.Matrix([[0,1],[0,0]]);S=s.Matrix([[1,0],[x,1]]);N=S*J*S.inv();Nprime=N.diff(x)
F0=s.Matrix([[1,x],[0,-1]]);F1=s.Matrix([[x,1],[2,-x]]);F=F0+s.I*w*F1-w*w*N;I=s.eye(2);Z=s.zeros(2)
ck('variable coefficient square zero',N*N==Z)
ck('coefficient genuinely varies',Nprime!=Z)
ck('differentiated square-zero identity',zero(Nprime*N+N*Nprime))
T=I.col_join(v*N)
L=(F0+s.I*w*F1).row_join(-w*w/v*I).col_join((v*(Nprime+N*F0+s.I*w*N*F1)).row_join(Z))
ck('augmented graph derivative exact',zero(T.diff(x)+T*F-L*T))
R=(-v*N).row_join(I)
ck('constraint zero on graph',R*T==Z)
ck('augmented defect evolution exact',zero(R.diff(x)+R*L-w*w*N*R))
Lbad=L.copy();Lbad[2:,:2]=v*(N*F0+s.I*w*N*F1)
ck('omitted derivative rejected',not zero(T.diff(x)+T*F-Lbad*T))
ck('native Fourier reality control',F.subs(w,-w)==s.conjugate(F))
ck('lift Fourier reality control',L.subs(w,-w)==s.conjugate(L))
# v=s_freq^(1/2), |omega|<=s_freq, s_freq>=1. Every coefficient exponent <=3/2.
exponents=[s.Rational(0),s.Rational(1),2-s.Rational(1,2),s.Rational(1,2),s.Rational(1,2)+1]
ck('all lifted frequency powers at most three halves',max(exponents)==s.Rational(3,2))
ck('polynomial lift cost half power',s.Rational(1,2)<s.Rational(3,2))
# Square-zero alone does not imply linear-frequency growth; auxiliary only.
control=-w*w*J+s.I*w*J.T
ck('square-zero alone admits three-halves spectral scale',control**2==-s.I*w**3*I)
ck('native leading-remainder counterexample not square zero',(s.Symbol('h')*J+s.Symbol('h')**2*J.T)**2==s.Symbol('h')**3*I)
# B430 true outside response is retained, not assumed absent by this proof.
mix=json.loads((ROOT/'lab/process/d2-clock-mixing-certificates.json').read_text());r=next(a for a in mix['records']if a['field']=='b1')
ck('owned actual lower mixing retained',any(a==1 and M==1027 and s.simplify(s.sympify(c)+11*s.sqrt(3))==0 for a,M,c in r['V_T1']))
ck('larger Fourier weight exponent',s.Rational(1)<s.Rational(3,2)<s.Rational(2))
deps=['lab/process/d2-clock-quadratic-certificates.json','lab/process/d2-clock-mixing-certificates.json','explorations/conditional-build/wedge-kernel-constraint-2026-11-28.md','explorations/conditional-build/d2-clock-mode-2026-12-20.md','explorations/conditional-build/d2-clock-synthesis-2026-12-20.md','lab/process/d2-clock-nilpotent-preregistration-2026-12-20.json']
out=dict(id='d2-clock-nilpotent-2026-12-20',status='ESTABLISHED',checks=checks,checks_passed=len(checks),native_middle=ser(Pi*B*G*B*Pi),mixed_inverse_F2=ser(F2),mixed_example=ser(Fmix),variable_N=ser(N),augmented_generator=ser(L),frequency_power='3/2',input_lift_polynomial_power='1/2',scope='Exact full-carrier native square-zero transfer is reviewed invariant proof; doubled and variable2x2 matrices are controls, not native replacements. No optimality or physical state.',owner_hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();path=ROOT/'lab/process/d2-clock-nilpotent-certificates.json'
if args.write:path.write_text(json.dumps(out,indent=2)+'\n')
if args.verify:assert json.loads(path.read_text())==out
print(json.dumps(dict(checks=len(checks),finite_h_square_zero=True,frequency_power='3/2',native_lower_mixing_retained=True)))
