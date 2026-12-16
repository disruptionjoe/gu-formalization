"""Exact audit of the already-owned oscillator pair; no native PDE transfer."""
import ast,hashlib,json,sys
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2];checks=[]
def check(name,ok):
    assert ok,name
    checks.append(name)
def zero(M):return all(s.cancel(v)==0 for v in M)
# Reuse the actual existing oscillator constructor without executing unrelated tests.
source=ROOT/'tests/program-focus/admission_readout_reference_check.py'
node=next(n for n in ast.parse(source.read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='osc')
ns={'s':s};exec(compile(ast.Module(body=[node],type_ignores=[]),str(source),'exec'),ns)
A,O=ns['osc']([1,4]);R=O.col_join(O*A);I=s.eye(2);Z=s.zeros(2);a,z=s.symbols('a z',real=True)
J=(1-a)*I.col_join(Z)+a*Z.col_join(I)
L=s.Matrix.hstack(-a*I,(1-a)*I);T=R.col_join(L)
check('right inverse family',R*J==I)
check('hidden extraction annihilates J',L*J==Z)
check('coordinate transform determinant',s.factor(T.det())==1)
M=s.simplify(T*A*T.inv());D=M[:2,:2];C=M[:2,2:];F=M[2:,:2];B=M[2:,2:]
b=4-3*a;d=1+3*a;g=9*a*(1-a)
check('D exact',D==s.Matrix([[0,1],[-d,0]]))
check('B exact',B==s.Matrix([[0,1],[-b,0]]))
check('C exact',C==s.Matrix([[0,0],[-3,0]]))
check('F exact',zero(F-s.Matrix([[0,0],[-3*a*(1-a),0]])))
H=s.simplify(C*(z*I-B).inv());K=s.simplify(H*F)
check('memory map formula',zero(K-s.Matrix([[0,0],[g/(z*z+b),0]])))
check('initial-data map formula',zero(H-s.Matrix([[0,0],[-3*z/(z*z+b),-3/(z*z+b)]])))
S=z*I-D-K
check('Schur determinant full characteristic',s.factor((z*I-B).det()*S.det())==(z*z+1)*(z*z+4))
full=R*(z*s.eye(4)-A).inv()
check('all-initial-data Laplace reconstruction',zero(S.inv()*s.Matrix.hstack(I,H)*T-full))
check('observable hidden subsystem for every split',C.col_join(C*B).rank()==2)
jet=s.Matrix.vstack(O,O*A,O*A**2,O*A**3)
check('full output jet rank4',jet.rank()==4)
check('jet determinant9',jet.det()==9)
check('Cauchy pair rank2',R.rank()==2)
companion=s.Matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[-4,0,-5,0]])
check('jet companion realization',jet*A==companion*jet)
check('inherited order4 annihilator',zero(O*(A**4+5*A**2+4*s.eye(4))))
check('two added coordinates recover q2',-(jet[2,:]+jet[0,:])/3==s.Matrix([[0,0,1,0]]))
check('two added coordinates recover p2',-(jet[3,:]+jet[1,:])/3==s.Matrix([[0,0,0,1]]))
rows=[]
for av in [s.Integer(0),s.Rational(1,2),s.Integer(1),s.Integer(2)]:
    bv=B.subs(a,av);cv=C;fv=F.subs(a,av);kv=s.simplify(K.subs(a,av));hv=s.simplify(H.subs(a,av))
    reach=s.Matrix.hstack(fv,bv*fv).rank();obs=cv.col_join(cv*bv).rank()
    hankel=(cv*fv).row_join(cv*bv*fv).col_join((cv*bv*fv).row_join(cv*bv**2*fv))
    expected=0 if av in [0,1] else 2
    check(f'memory reachable and Hankel rank a={av}',reach==hankel.rank()==expected)
    check(f'initial channel observable rank a={av}',obs==2)
    check(f'total transfer unchanged a={av}',zero((S.inv()*s.Matrix.hstack(I,H)*T).subs(a,av)-full))
    rows.append({'a':str(av),'B':str(bv),'memory':str(kv),'hidden_initial':str(hv),'memory_minimal_states':expected,'initial_channel_minimal_states':2,'full_prediction_states':4})
check('generic reachable determinant',s.factor(s.Matrix.hstack(F[:,0],B*F[:,0]).det())==-9*a*a*(a-1)**2)
check('split2 hidden growing poles',s.factor((z*I-B.subs(a,2)).det())==z*z-2)
check('full system only oscillatory poles',s.factor((z*s.eye(4)-A).det())==(z*z+1)*(z*z+4))
t=s.symbols('t',real=True);r=s.cos(2*t)-s.cos(t);x0=s.Matrix([-1,0,1,0])
check('same observed initial pair',R*x0==s.zeros(2,1))
check('hidden state changes acceleration',O*A*A*x0==s.Matrix([-3]))
check('exact r solution initial forcing inherited split',s.simplify(s.diff(r,t,2)+r+3*s.cos(2*t))==0)
check('erasing initial forcing fails',s.diff(r,t,2).subs(t,0)==-3)
check('normal transfer rank not state count',H.rank()==1 and C.col_join(C*B).rank()==2)
# No new minimal-order theorem: this is a certificate of the inherited pair.
files=['lab/process/memory-two-map-preregistration-2026-12-16.json','tests/program-focus/admission_readout_reference_check.py','lab/process/admission-readout-assessment-2026-12-14.md','tests/program-focus/memory_two_map_probe.py']
out={'status':'ESTABLISHED','scope':'Owned finite oscillator pair with fixed summed Cauchy readout; algebraic splitting family only','check_count':len(checks),'checks':checks,'splits':rows,'jet_determinant':'9','memory_generic':str(K),'initial_generic':str(H),'full_initial_transfer':str(full),'result':'Memory realization dimension0 at a=0,1 and2 otherwise; initial-data channel needs2 and full predictive realization needs4 (two beyond y), independent of split.','limits':'Old order4 theorem reused; no native domain/current or quantum inference.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}}
p=ROOT/'lab/process/memory-two-map-certificates.json'
if '--verify' in sys.argv:assert json.loads(p.read_text())==out
else:p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'exact controls; two additional predictive coordinates; splitting-dependent memory')
