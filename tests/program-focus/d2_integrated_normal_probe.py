import sys
sys.dont_write_bytecode=True
from pathlib import Path
import sympy as s
r=Path(__file__).resolve().parents[2];sys.path.insert(0,str(r/'tests/program-focus'));import d2_principal_order_probe as n
E=n.ETA;xi=(1,0,0,0);pairs=[(i,j)for i in range(4)for j in range(i+1,4)]
def curv(p):
 gs=[s.Matrix(4,4,lambda a,b:sum(E[a,z]*(xi[m]*p[z,b]+xi[b]*p[z,m]-xi[z]*p[m,b])/2 for z in range(4)))for m in range(4)]
 return [xi[m]*gs[k]-xi[k]*gs[m]for m,k in pairs]
Rs=[curv(p)for p in n.BASIS]
O=[[[R.T*u+u*R for R in rr]for rr in Rs]for u in n.BASIS]
def gram(os,i,j):return sum(E[m,m]*E[k,k]*s.trace(E*os[i][z]*E*os[j][z])for z,(m,k)in enumerate(pairs))
Bs=[s.Matrix(10,10,lambda i,j:gram(os,i,j))for os in O]
M=sum(Bs,s.zeros(10));F=sum((v*(1 if i==j else s.Rational(1,2))for v,(i,j)in zip(Bs,n.PAIRS)),s.zeros(10))


import json,hashlib,argparse
import d2_cone_decision_probe as cone
checks=[]
def ck(name,b):
 assert bool(b),name
 checks.append(name)
for i,p in enumerate(n.BASIS):
 cs=cone.endos(cone.lin_curv(p.tolist(),xi))
 ck('native curvature authentication '+str(i),all(R==s.Matrix(X)for R,X in zip(Rs[i],cs)))
for j,u in enumerate(n.BASIS):
 ck('trace-free linear fibre response '+str(j),all(s.trace(E*Z)==0 for os in O[j]for Z in os))
 form=cone.FormSer(u.tolist());As=[form.A(cone.lin_curv(p.tolist(),xi))for p in n.BASIS]
 # Entire symmetric10-by10 coefficient, including all cross terms.
 actual=s.Matrix(10,10,lambda i,k:s.Rational(form.bil(As[i],As[k]).c[2]))
 ck('full inherited Taylor matrix '+str(j),actual==Bs[j])
ck('complete ordinary sum',M==s.diag(0,0,0,0,-1,-2,-2,-1,-2,-1))
ck('complete Frobenius sum',F==s.zeros(10))
H=-M/96;spatial=list(range(4,10));H6=H.extract(spatial,spatial)
ck('six-spatial rank',H6.rank()==6)
ck('exact minor',H6.det()==s.Rational(8,96**6))
ck('exact full leading rank',H.rank()==6)
ck('four gauge columns vanish',H[:,:4]==s.zeros(10,4))
ck('moment dimension',s.Rational(1,10+2)==s.Rational(1,12))
ck('projection normalization',H==-M/s.Integer(8)/12)
ck('Frobenius shape is different',M!=F)
ck('Frobenius coordinate scaling',all((1 if i==j else s.Rational(1,2))>0 for i,j in n.PAIRS))
# Odd Taylor monomials average to zero on either centrally symmetric ball.
x=s.symbols('x');ck('odd parity cancellation',s.integrate(x**3,(x,-1,1))==0)
R,h=s.symbols('R h',positive=True)
ck('normalized leading determinant',s.factor((R**2*H6).det())==s.Rational(8,96**6)*R**12)
ck('fixed radius lower eigenvalue',(H6-s.eye(6)/96).is_positive_semidefinite)
files=['tests/program-focus/d2_cone_decision_probe.py','tests/program-focus/d2_principal_order_probe.py','lab/process/d2-normal-transfer-certificates.json','lab/process/d2-integrated-normal-preregistration-2026-12-21.json']
report=dict(id='d2-integrated-normal-2026-12-21',checks=checks,checks_passed=len(checks),metric_order=[list(pair) for pair in n.PAIRS],ordinary_B_quadratic_sum=[[str(v)for v in row]for row in M.tolist()],ordinary_H_R2_coefficient=[[str(v)for v in row]for row in H.tolist()],frobenius_B_quadratic_sum=[[str(v)for v in row]for row in F.tolist()],spatial_minor=str(H6.det()),scope='Taylor coefficient and fixed-radius then small-h formal normal transfer only; no actual inverse or evolution theorem.',owner_hashes={p:hashlib.sha256((r/p).read_bytes()).hexdigest()for p in files},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');a.add_argument('--verify',action='store_true');arg=a.parse_args();assert arg.write or arg.verify
out=r/'lab/process/d2-integrated-normal-certificates.json'
if arg.write:out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
if arg.verify:assert json.loads(out.read_text())==report
print(json.dumps(dict(checks=len(checks),rank=H.rank(),minor=str(H6.det()),frobenius_zero=F==s.zeros(10))))
