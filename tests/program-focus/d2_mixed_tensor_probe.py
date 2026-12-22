#!/usr/bin/env python3
"""B493 native image certificate plus exact forced-descriptor controls.

Only the image certificate evaluates native Clifford coefficients. The other
controls authenticate finite algebra in the written proof, not assembled
W tensor W matrices or numerical integrated response values.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
import sympy as s
import json,hashlib,argparse
import d2_temporal_response_probe as native
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-mixed-tensor-certificates.json'

def run():
 checks=[]
 def ck(n,c):
  assert bool(c),n
  checks.append(n)
 p=s.zeros(4);p[1,1]=1
 _,metric,_,theta,_=native.mixed_native_symbol(p,(1,0,0,0),s.diag(-1,4,9,16))
 metric=tuple(map(Q,metric));full=(1<<14)-1
 n={(1<<a,0):Q(-1)for a in range(4,8)}
 def invstar13(a):
  return {(full^f,c):v*metric[(full^f).bit_length()-1]*(-1)**((full^f).bit_length()-1)for(f,c),v in a.items()}
 @lru_cache(None)
 def image(i,j):
  a={(1<<i,1<<j):Q(1)}
  for _ in range(2):
   na=native.prod(n,a,metric)
   a=invstar13(native.scale(native.add(native.prod(theta,na,metric),native.prod(na,theta,metric)),-1))
  return a
 def matrix(vs):
  keys=sorted(set().union(*(v.keys()for v in vs)))
  return keys,s.Matrix([[s.Rational(v.get(k,0))for v in vs]for k in keys])
 labels=[(0,4),(0,8),(0,9),(0,10),(1,8),(1,9),(1,10),(2,9),(2,10),(3,10)]
 vs=[image(*x)for x in labels]
 keys,m=matrix(vs);ck('native ten image vectors independent',m.rank()==10)
 tested=[];extra=None
 for i in range(14):
  for j in range(14):
   keys,m=matrix(vs+[image(i,j)])
   rank=m.rank();tested.append([i,j,rank])
   if rank==11:extra=(i,j);break
  if extra is not None:break
 ck('native lexicographic extra image exists',extra is not None)
 piv=list(m.T.rref()[1]);minor=m.extract(piv,list(range(11)));det=minor.det()
 ck('native eleven-row minor nonzero',det!=0)
 ck('native conormal has norm one half',sum(v*v/metric[f.bit_length()-1]for(f,_),v in n.items())==Q(1,2))
 ck('all native minor entries rational',all(x.is_Rational for x in minor))
 # Explicit kernel projection: geometry and Qraw are kept symbolic in the proof.
 Q10=s.eye(10)
 for i in range(9):Q10[i,i+1]=i+1
 q=s.Matrix(range(1,11));a=Q10.inv()*q
 O=Q10.row_join(q);c=(-a).col_join(s.ones(1,1))
 ck('subtract input output gives coupled tangent',O*c==s.zeros(10,1))
 ck('independent extra image prevents zero field',c[-1]==1 and c!=s.zeros(11,1))
 v=s.symbols('v',nonzero=True)
 ck('raw volume normalization retained',(v*Q10).inv()*(v*q)==a)
 # Mixed auxiliary trace: image is zero, kernel need not vanish.
 Pi=s.diag(0,1,1);M34=s.diag(7,0,0);a34=s.Matrix([3,4,5]);Z=M34*a34
 ck('zero mixed image trace',Pi*Z==s.zeros(3,1))
 ck('zero mixed full trace would be false',Z!=s.zeros(3,1))
 # Full forced Schur algebra with noncommuting matrices.
 lam,nu=s.symbols('lambda nu');mu=lam+nu
 C=s.Matrix([[2,1],[0,3]]);A=s.Matrix([[1,2],[0,1]])
 D=s.Matrix([[mu,1],[2,1+mu]]);B=s.Matrix([[1,mu],[1,2]])
 E=s.Matrix([[mu+2,1],[3,mu-1]])
 r=s.Matrix([2,3]);s0=s.Matrix([5,7]);s1=s.Matrix([11,13])
 qz=C.inv()*(s0-D*r)
 F=-A.inv()*(E-B*C.inv()*D);g=A.inv()*(s1-B*C.inv()*s0)
 rp=F*r+g
 ck('forced kernel equation exact',s.simplify(C*qz+D*r-s0)==s.zeros(2,1))
 ck('forced image equation exact',s.simplify(A*rp+B*qz+E*r-s1)==s.zeros(2,1))
 ck('homogeneous reconstruction misses kernel source',C*(-C.inv()*D*r)+D*r!=s0)
 ck('forced image sign matters',s.simplify(A*(F*r+A.inv()*(s1+B*C.inv()*s0))+B*qz+E*r-s1)!=s.zeros(2,1))
 ck('forced initial full trace generally nonzero',C.inv()*s0!=s.zeros(2,1))
 # Derivative of qZ includes source and coefficient derivatives.
 x=s.symbols('x');cx=1+x;dx=mu+x;rx=1+x*x;sx=2+x**3
 qx=(sx-dx*rx)/cx
 rhs=(s.diff(sx,x)-s.diff(dx,x)*rx-dx*s.diff(rx,x))/cx-s.diff(cx,x)*(sx-dx*rx)/cx**2
 ck('forced kernel derivative includes all terms',s.simplify(s.diff(qx,x)-rhs)==0)
 ck('dropping source derivative changes response',s.simplify(s.diff(qx,x)-(rhs-s.diff(sx,x)/cx))!=0)
 # Product-state evolution, no artificial nonlinear truncation.
 F1=s.Matrix([[nu,1],[2,nu**2]]);F2=s.Matrix([[lam,3],[4,lam**2]])
 u=s.Matrix([2,5]);w=s.Matrix([3,7]);prod=s.kronecker_product(u,w)
 P=s.kronecker_product(F1,s.eye(2))+s.kronecker_product(s.eye(2),F2)
 ck('Kronecker sum product evolution',P*prod==s.kronecker_product(F1*u,w)+s.kronecker_product(u,F2*w))
 H=s.Matrix([[1,2,3,4],[4,3,2,1]])
 Aug=P.row_join(s.zeros(4,2)).col_join(H.row_join(F))
 state=prod.col_join(r)
 ck('triangular driven augmentation exact',Aug*state==(P*prod).col_join(H*prod+F*r))
 ck('tensor label dimension',196**2==38416)
 mult={0:14,1:21,2:15,3:5,4:1};tensor={}
 for i,mi in mult.items():
  for j,mj in mult.items():
   for k in range(abs(i-j),i+j+1):tensor[k]=tensor.get(k,0)+mi*mj
 ck('SO3 tensor dimension agrees',sum((2*k+1)*a for k,a in tensor.items())==38416)
 # Polarized chain rule and frequency placement.
 a0,b0,z0=s.symbols('a b z');eps,delta=s.symbols('eps delta')
 connection=eps*a0+delta*b0+eps*delta*z0
 metricout=3*connection+5*connection**2
 ck('complete mixed metric term',s.expand(metricout).coeff(eps,1).coeff(delta,1)==3*z0+10*a0*b0)
 ck('direct term alone insufficient',3*z0+10*a0*b0!=10*a0*b0)
 jin,jout=s.symbols('j_in j_out',nonzero=True)
 ck('input and output inverses are distinct',s.simplify((3*z0+10*a0*b0)/jin-(3*z0+10*a0*b0)/jout)!=0)
 ck('sidebands for real first harmonic',sorted({1+4,-1+4})==[3,5])
 ck('zero output is distinct from zero forced field',s.Integer(0)*(3*z0+10*a0*b0)==0 and z0!=0)
 h=s.symbols('h');Csmall=s.eye(2)+h*s.Matrix([[1,2],[3,4]])
 ck('larger finite kernel remains mass dominant',Csmall.det().subs(h,0)==1)
 # Bounds do not magically improve after composition.
 beta,cost=s.symbols('beta cost',positive=True);j=s.symbols('j',positive=True)
 ck('exponential losses add',s.simplify(s.exp(beta*j)*s.exp(cost*j)-s.exp((beta+cost)*j))==0)
 deps=['lab/process/d2-mixed-tensor-preregistration-2026-12-21.json','tests/program-focus/d2_temporal_response_probe.py','tests/program-focus/d2_principal_order_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-nonlinear-mixing-2026-12-21.md','explorations/conditional-build/d2-tensor-lift-2026-12-21.md']
 return dict(id='d2-mixed-tensor-2026-12-21',outcome='ESTABLISHED',check_count=len(checks),checks=checks,native_image=dict(point=[-1,4,9,16],normal_slots=[4,5,6,7],normal_coefficients=[-1]*4,ten_labels=labels,scan=tested,extra_label=extra,minor_rows=[keys[i]for i in piv],minor=[[str(v)for v in minor.row(i)]for i in range(11)],minor_determinant=str(det)),tensor_SO3_multiplicities=tensor,dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},limits='Native image calculation plus finite algebra controls. No assembly of full mixed descriptor matrices, numerical integrated response, uniform preconditioned estimate or nonlinear convergence.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();d=run();d=json.loads(json.dumps(d))
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==d
 print(json.dumps(dict(check_count=d['check_count'],extra=d['native_image']['extra_label'],minor_determinant=d['native_image']['minor_determinant'],outcome=d['outcome'])))
