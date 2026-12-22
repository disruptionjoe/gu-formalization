import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
import ast,json,hashlib
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
import lc_merge_visibility_probe as inherited
old=inherited.run();assert old==json.loads((ROOT/'lab/process/lc-merge-visibility-certificates.json').read_text())
checks=['inherited visibility certificate replay']
def ck(n,b):
 assert bool(b),n
 checks.append(n)
src=ROOT/'tests/program-focus/joint_view_cover_probe.py';ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT};tree=ast.parse(src.read_text());exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef)and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];I=n['qI']
def unpack(A):return {(i,j):{m:F(c)for m,c in v}for i,j,v in A}
fixture=json.loads((ROOT/'lab/process/lc-connection-merge-certificates.json').read_text());C=unpack(fixture['natural_C']);N=unpack(fixture['natural_N']);Id={(j,j):I for j in range(6)};C2=comp(C,C);C4=comp(C2,C2)
P=scale(comp(add(scale(C2,8),Id),add(add(scale(C4,576),scale(C2,-98)),scale(Id,9))),F(2,23))
CP=comp(C,P)
ck('real cluster projector',comp(P,P)==P)
ck('commuting cluster',comp(C,P)==comp(P,C))
ck('squared cluster eigenvalue',comp(C2,P)==scale(P,F(1,8)))
ck('scaled involution square',scale(comp(CP,CP),8)==P)
ck('projector mixed terms',comp(P,CP)==CP and comp(CP,P)==CP)
read={(0,0):I};inj={(1,0):I};V=comp(comp(read,P),inj)
ck('visible exact Clifford block',V=={(0,0):{17:F(1,2)}})
ck('visible block square',comp(V,V)=={(0,0):{0:F(1,2)}})
ck('nonzero view cluster',bool(comp(read,P)))
ck('inherited exact N square',comp(N,N)==scale(Id,F(1,2)))
x=s.symbols('x');other=(x*x+s.Rational(1,8))*(x**4-s.Rational(49,288)*x*x+s.Rational(1,64))
ck('real roots isolated from other factors',s.rem(other,x*x-s.Rational(1,8),x)==s.Rational(23,9216))
# Projectors (P +/- CP/a)/2: coefficients in the two-dimensional algebra J²=P.
P2=s.eye(2);J=s.diag(1,-1);plus=(P2+J)/2;minus=(P2-J)/2
ck('split projector identities',plus*plus==plus and minus*minus==minus and plus*minus==s.zeros(2) and plus+minus==P2)
t=s.symbols('t',real=True);L=s.diag(1,-1);U=s.diag(s.exp(t),s.exp(-t));G=s.diag(s.exp(-2*t),s.exp(2*t));Sig=G.inv();q=s.Matrix([[1,0]])
ck('moving conservation',s.simplify(s.diff(G,t)+L.T*G+G*L)==s.zeros(2))
ck('positive covariance transport',s.simplify(Sig-U*U.T)==s.zeros(2))
ck('fixed view cost fails',s.simplify((q*Sig*q.T)[0]-s.exp(2*t))==0)
qt=q*U.inv();ck('transported view cost survives',s.simplify(qt*Sig*qt.T)==s.ones(1))
ck('wrong metric transport detected',s.simplify(s.diff(Sig,t)+L.T*Sig+Sig*L)!=s.zeros(2))
ck('growth visible already at first derivative',s.diff((q*Sig*q.T)[0],t).subs(t,0)==2)
# Invisible growth and an oscillatory fixed-cost flow are distinct surviving controls.
Ld=s.diag(0,1);Gd=s.diag(1,s.exp(-2*t));ck('invisible growth moving control',s.simplify(s.diff(Gd,t)+Ld.T*Gd+Gd*Ld)==s.zeros(2) and q*Gd.inv()*q.T==s.ones(1))
Lo=s.Matrix([[0,-1],[1,0]]);ck('compact fixed metric control',Lo.T+Lo==s.zeros(2))
B0=s.Matrix([[1,s.Rational(1,3)],[0,1]]);S0=B0*B0.T;ck('non diagonal covariance positive',S0.det()>0 and S0[0,0]>0)
ck('transport does not refit initial form',s.simplify(s.diff(U*S0*U.T,t)-L*U*S0*U.T-U*S0*U.T*L.T)==s.zeros(2))
initial=s.diag(1,s.Rational(1,2),s.Rational(1,2),1,1,1)
for sign in [1,-1]:
 view=s.Matrix([[1,0,0,0,0,0],[0,1,sign,0,0,0]])
 ck('original initial costs feasible '+str(sign),view*initial*view.T==s.eye(2))
ck('initial full positivity feasible',initial.is_positive_definite)
files=['lab/process/lc-moving-merge-preregistration-2026-12-21.json','lab/process/lc-connection-merge-certificates.json','lab/process/lc-merge-visibility-certificates.json','tests/program-focus/lc_merge_visibility_probe.py']
report=dict(id='lc-moving-merge-2026-12-21',check_count=len(checks),checks=checks,inherited_checks=old.get('check_count'),scope='Exact algebra and transport controls; large-lambda visible cluster and local-to-global covariance proof are written finite-dimensional analysis, no numerical lambda threshold.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in files},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
out=ROOT/'lab/process/lc-moving-merge-certificates.json'
if '--write' in sys.argv:out.write_text(json.dumps(report,indent=2)+'\n')
if '--verify' in sys.argv:assert json.loads(out.read_text())==report
print('PASS',len(checks),'exact controls, inherited',old.get('check_count'))
