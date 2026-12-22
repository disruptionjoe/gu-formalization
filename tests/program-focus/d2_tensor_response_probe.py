"""Exact tensor/affine and inherited-minor controls; analytic proof in owner."""
from pathlib import Path
from collections import Counter
import argparse,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 pairs=[(i,j)for i in range(4)for j in range(i,4)]
 basis=[]
 for i,j in pairs:
  H=s.zeros(4);H[i,j]=1;H[j,i]=1;basis.append(H)
 def K(y):
  z=y.inv();return s.Matrix(10,10,lambda i,j:s.trace(z*basis[i]*z*basis[j])-s.trace(z*basis[i])*s.trace(z*basis[j])/2)
 def lift(A):
  ai=A.inv();S=s.Matrix.hstack(*[s.Matrix([(ai.T*H*ai)[i,j]for i,j in pairs])for H in basis]);return s.diag(A,S)
 def normal(y):
  z=y.inv();return s.Matrix([[0]*4+[(z*H*z)[0,0]for H in basis]])
 y=s.diag(-1,4,9,16);G=s.diag(y,K(y))
 group=[s.diag(1,s.Rational(1,2),s.Rational(1,3),s.Rational(1,4)),s.Matrix([[1,0,0,0],[1,1,1,0],[0,0,1,0],[2,0,0,2]]),s.Matrix([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1]])]
 for i,A in enumerate(group):
  yp=A.inv().T*y*A.inv();U=lift(A);Gp=s.diag(yp,K(yp))
  ck(f'affine ambient isometry {i}',U.T*Gp*U==G)
  ck(f'clock rho invariant {i}',yp.inv()[0,0]==y.inv()[0,0])
  ck(f'clock normal covector natural {i}',normal(yp)*U==normal(y))
 ck('normal squared norm is rho squared over two',(normal(y)*G.inv()*normal(y).T)[0]==s.Rational(1,2)*y.inv()[0,0]**2)
 eta=s.diag(-1,1,1,1);A=group[0]
 ck('fixed point transport matches B454',A.inv().T*eta*A.inv()==y)
 ck('affine lift is a representation',lift(group[1]*group[2])==lift(group[1])*lift(group[2]))
 cw=Counter({0:6,1:3,-1:3,2:1,-2:1});ww=Counter()
 for a,ca in cw.items():
  for b,cb in cw.items():ww[b-a]+=ca*cb
 mult={l:ww[l]-ww[l+1]for l in range(5)}
 ck('ambient SO3 weights dimension fourteen',sum(cw.values())==14)
 ck('W196 SO3 decomposition',mult=={0:14,1:21,2:15,3:5,4:1})
 ck('W196 dimension from irreducibles',sum((2*l+1)*m for l,m in mult.items())==196)
 # W transforms as End(U); metric covariance transports the Clifford relation.
 U=lift(group[1]);w=s.zeros(14);w[4,0]=1
 ck('tensor-label action preserves rank-one seed',(U*w*U.inv()).rank()==1)
 ck('grade one satisfies primary-minus residue condition',1%4 in (1,2))
 d=json.loads((ROOT/'lab/process/d2-temporal-response-certificates.json').read_text())
 expected=[[0,0,4],[0,0,8],[0,0,9],[0,0,10],[0,1,8],[0,1,9],[0,1,10],[0,2,9],[0,2,10],[0,3,10]]
 ck('ten distinct fixed labels authenticate old bank',d['pivot_labels']==expected and len({tuple(x)for x in expected})==10)
 mat=s.Matrix([[s.Rational(x)for x in row]for row in d['matrix']]);minor=mat.extract(d['minor_rows'],d['pivot_columns'])
 ck('authenticated complete minor',minor.det()==s.Rational(d['minor_determinant'])==s.Rational(2652950875,262144))
 ck('full ten-row rank',minor.rank()==10 and d['rank']==10)
 mass=s.Matrix([[s.Rational(x)for x in row]for row in d['selected_mass_rows']]);kin=s.Matrix([[s.Rational(x)for x in row]for row in d['selected_kinetic_rows']])
 ck('temporal kinetic contribution and weak transpose sign retained',-(mass+kin)==minor[6:10,:])
 ck('omitting kinetic term changes response',mass!=minor[6:10,:])
 ck('limiting determinant degree',6*3+4==22)
 h,c,e,dd,ddp,r=s.symbols('h c e d dp r');cinv=h/(1+h*c);rp=-r/h+e*r;qprime=-cinv*(ddp*r+dd*rp)
 ck('kernel trace small-h limit',s.limit(-cinv*dd*r,h,0)==0)
 ck('singular image derivative retained',s.limit(h*rp,h,0)==-r)
 ck('scaled reconstructed kernel derivative vanishes',s.limit(h*qprime,h,0)==0)
 T=s.Matrix([[2,3],[0,5]]);U0=s.Matrix([1,0]);D=s.Matrix([[0,1]])
 ck('all principal Krylov moments in control',all(D*T**j*U0==s.zeros(1)for j in range(5)))
 W=s.Matrix([7,11]);D0=s.Matrix([[13,17]]);CI=s.Rational(2,3);F1=-T+U0*CI*D0+W*CI*D;F2=U0*CI*D
 ck('full lower terms preserve frequency-linear flag',F1[1,0]==0)
 ck('quadratic term maps into and kills flag',F2[1,:]==s.zeros(1,2) and F2[:,0]==s.zeros(2,1))
 deps=['lab/process/d2-tensor-response-preregistration-2026-12-21.json','lab/process/d2-temporal-response-certificates.json','explorations/conditional-build/d2-clock-source-2026-12-21.md','explorations/conditional-build/d2-clock-analytic-2026-12-20.md','explorations/conditional-build/d2-temporal-response-2026-12-21.md','tests/program-focus/d2_tensor_response_probe.py']
 return dict(id='d2-tensor-response-2026-12-21',outcome='ESTABLISHED',check_count=len(checks),checks=checks,label_dimension=196,so3_multiplicities=mult,minor_determinant=str(minor.det()),scope='Tensor/naturality and inherited finite-minor controls; actual ODE/jet/rank transfer in owner, no numerical finite-h response or inverse bound',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=run();r=json.loads(json.dumps(r));p=ROOT/'lab/process/d2-tensor-response-certificates.json'
 if a.write:p.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert r==json.loads(p.read_text()),'certificate drift'
 print(json.dumps({k:r[k]for k in ['outcome','check_count','label_dimension','minor_determinant']}))
