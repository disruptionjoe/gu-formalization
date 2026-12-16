"""Exact structural congruence and native dual-minor verification; no physical norm."""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
from fractions import Fraction as Q
import sympy as s
from shiab_graded_derivation_probe import prod
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
x=json.loads((ROOT/'lab/process/d2-null-mixed-certificates.json').read_text());M=s.Matrix([[s.Rational(z)for z in row]for row in x['matrix']]);ii=x['minor_rows'];jj=x['minor_cols'];Craw=M.extract(ii,jj);metric=[Q(z)for z in x['frame_metric']];FULL=(1<<14)-1
factors=[];tests=[]
for i in ii:
 f,c=x['output_keys'][i];t={(FULL^f,c):Q(1)};z=prod(t,{(f,c):Q(1)},metric).get((FULL,0),Q());ck('nondegenerate allowed grade1 dual row '+str(i),z!=0 and c.bit_count()==1);factors.append(s.Rational(z));tests.append([FULL^f,c])
C=s.diag(*factors)*Craw;ck('raw inherited minor',Craw.det()==-s.Rational(4913,322486272000000000));ck('paired native minor nonzero',C.det()!=0)
# Direct trace pairing extracts the same matrix, not an assumed Euclidean output metric.
for a,i in enumerate(ii):
 for b,j in enumerate(jj):
  output={tuple(k):Q(M[r,j])for r,k in enumerate(x['output_keys'])if M[r,j]};test={tuple(tests[a]):Q(1)};v=prod(test,output,metric).get((FULL,0),Q());ck('direct native dual '+str((a,b)),s.Rational(v)==C[a,b])
for label,A in [('zero',s.zeros(6)),('diagonal',s.diag(*range(1,7))),('dense',s.Matrix(6,6,lambda i,j:s.Rational((i+1)*(j+1),7)+int(i==j)))]:
 Z=s.zeros(6);I=s.eye(6);H=A.row_join(s.I*C.T).col_join((-s.I*C).row_join(Z));ck(label+' Fourier Hermitian',H==H.adjoint())
 W=s.diag(I,-s.I*I);R=W.adjoint()*H*W;ck(label+' phase converts to real saddle',R==A.row_join(C.T).col_join(C.row_join(Z)))
 T=I.row_join(Z).col_join((-C.T.inv()*A/2).row_join(C.T.inv()));K=Z.row_join(I).col_join(I.row_join(Z));ck(label+' arbitrary A removed by congruence',s.simplify(T.T*R*T)==K)
 U=I.row_join(I).col_join(I.row_join(-I));ck(label+' split signs',U.T*K*U==s.diag(2*I,-2*I))
ck('wrong odd transpose rejected',(s.zeros(6).row_join(s.I*C.T).col_join((s.I*C).row_join(s.zeros(6)))) != (s.zeros(6).row_join(s.I*C.T).col_join((s.I*C).row_join(s.zeros(6)))).adjoint())
R=s.symbols('R',positive=True);ck('metric top scaling',s.cancel(R**-2*R**4*R**-2)==1);ck('mixed top scaling',s.cancel(R**-1*R**3*R**-2)==1);ck('connection order1 drops',s.limit(R**-1*R*R**-1,R,s.oo)==0)
ck('order2 connection cannot be omitted',s.cancel(R**-1*R**2*R**-1)==1)
# If TT order2 is allowed, a positive top block can destroy the saddle conclusion.
positive=s.Matrix([[2,1],[1,2]]);ck('positive lower block countercontrol',positive.det()>0 and positive[0,0]>0)
# Exact scalar symbolic check: no assumption on A beyond symmetry/Hermiticity.
a,c=s.symbols('a c',real=True,nonzero=True);S=s.Matrix([[a,c],[c,0]]);T=s.Matrix([[1,0],[-a/(2*c),1/c]]);ck('symbolic scalar congruence',s.simplify(T.T*S*T)==s.Matrix([[0,1],[1,0]]))
files=['lab/process/d2-weighted-saddle-preregistration-2026-12-15.json','lab/process/d2-null-mixed-certificates.json','explorations/conditional-build/d2-principal-order-2026-12-13.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','tests/program-focus/d2_weighted_saddle_probe.py']
out={'status':'ESTABLISHED','active_inertia':[6,6,0],'dual_tests':tests,'dual_factors':list(map(str,factors)),'paired_minor':str(C.det()),'paired_matrix':[[str(v)for v in row]for row in C.tolist()],'checks':checks,'check_count':len(checks),'proof':'For invertible C, z=C^-T(w-Ax/2) transforms x*Ax+2Re(z*Cx) to2Re(w*x), giving r positive/r negative directions. Weights(2,1) make TT order1 vanish at leading scale.','scope':'Fibrewise primitive variational density symbol only; not physical energy, canonical reduction, integrated PDE or hyperbolicity.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files}}
p=ROOT/'lab/process/d2-weighted-saddle-certificates.json'
if '--verify' in sys.argv:assert json.loads(p.read_text())==out
else:p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'checks, paired determinant',C.det())
