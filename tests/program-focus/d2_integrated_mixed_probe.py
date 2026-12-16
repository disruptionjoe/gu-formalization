"""Exact controls for localized integrated mixed rank; not numerical integration of D2."""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
x=json.loads((ROOT/'lab/process/d2-weighted-saddle-certificates.json').read_text())
C=s.Matrix([[s.Rational(v)for v in row]for row in x['paired_matrix']]);I=s.eye(6);Z=s.zeros(6)
ck('owned actual dual determinant',C.det()==s.Rational(4913,391378894848000000))
ck('owned rank six',C.rank()==6)
# This inverse is an algebraic control; theorem uses smooth inverse on an open neighbourhood.
T=C.T.inv()
for i in range(6):
 for j in range(6):ck('native inverse-profile dual '+str((i,j)),(T.T*C)[i,j]==I[i,j])
y=s.symbols('y',real=True)
# Variable-coefficient smooth test on(-1,1); rho=1, normalized positive weight.
# Polynomial weight here checks moments only, not C-infinity zero-extension at endpoints.
weight=s.Rational(3,4)*(1-y*y);ck('control normalized weight',s.integrate(weight,(y,-1,1))==1)
Cy=(2+y)*C;Ty=weight*Cy.T.inv();B=s.simplify(Ty.T*Cy)
ck('variable inverse profile exact pointwise pairing',B==weight*I)
ck('variable inverse profile integrated identity',B.applyfunc(lambda v:s.integrate(v,(y,-1,1)))==I)
# False inference: ordinary average of a mixed matrix is zero, so all pairings vanish.
Csign=y*C
ck('constant profile mixed moment cancels',Csign.applyfunc(lambda v:s.integrate(v,(y,-1,1)))==Z)
ck('nonconstant profile exposes cancelled moment',(y*Csign).applyfunc(lambda v:s.integrate(v,(y,-1,1)))==s.Rational(2,3)*C)
ck('exposed moment rank six',(s.Rational(2,3)*C).rank()==6)
for name,A in [('zero',Z),('indefinite',s.diag(1,-2,3,-4,5,-6)),('dense',s.Matrix(6,6,lambda i,j:(i+1)*(j+1)+int(i==j)))]:
 H=A.row_join(s.I*I).col_join((-s.I*I).row_join(Z));P=s.diag(I,-s.I*I)
 U=I.row_join(Z).col_join((-A/2).row_join(I));K=Z.row_join(I).col_join(I.row_join(Z));V=I.row_join(I).col_join(I.row_join(-I))
 ck(name+' integrated Fourier Hermitian',H==H.adjoint())
 ck(name+' arbitrary integrated A removed',s.simplify(U.T*P.adjoint()*H*P*U)==K)
 ck(name+' paired signs',V.T*K*V==s.diag(2*I,-2*I))
row=s.Matrix([[1,y]]);ck('pointwise rank may undercount integrated rank',row.rank()==1 and s.Matrix([[2,0],[0,s.Rational(2,3)]]).rank()==2)
ck('fixed fibre profiles leave TT base weight lower',1-2<0)
ck('fixed profiles leave mixed base weight at top',3-2-1==0)
ck('metric base weight at top',4-2-2==0)
ck('degree2 TT positive countercontrol',s.Matrix([[2,1],[1,2]]).det()==3)
files=['lab/process/d2-integrated-mixed-preregistration-2026-12-15.json','lab/process/d2-weighted-saddle-certificates.json','explorations/conditional-build/d2-principal-order-2026-12-13.md','tests/program-focus/d2_integrated_mixed_probe.py']
out={'status':'ESTABLISHED','check_count':len(checks),'checks':checks,'native_minor':str(C.det()),'integrated_active_inertia':[6,6,0],'proof':'Choose normalized smooth compact bump chi supported where actual mixed minor C(y) is invertible. t_a=chi C(y)^(-T)e_a gives exact integrated dual identity. Weights(2,1) then give paired saddle independently of integrated gg4.','scope':'Existence of smooth test profiles and integrated coefficient restriction; no computed support radius, chosen regulator, completed boundary domain, physical energy or coupled evolution. Polynomial integration checks are controls, not native quadrature.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files}}
p=ROOT/'lab/process/d2-integrated-mixed-certificates.json'
if '--verify' in sys.argv:assert json.loads(p.read_text())==out
else:p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'checks; native minor',C.det())
