#!/usr/bin/env python3
"""Exact native lift tangency and full-lower canonical algebra controls.
The finite canonical matrices are controls, not evaluated GU coefficients.
"""
from pathlib import Path
import sympy as s,json,hashlib
R=Path(__file__).resolve().parents[2];checks=[]
def ck(n,v):
 assert bool(v),n
 checks.append(n)
for n in (3,4):
 aa=s.symbols('a:'+str(n*n));A=s.Matrix(n,n,aa);ys=s.symbols('y:'+str(n*(n+1)//2));Y=s.zeros(n);idx=0
 for i in range(n):
  for j in range(i,n):Y[i,j]=Y[j,i]=ys[idx];idx+=1
 Z=-A.T*Y-Y*A;eq=[]
 for i in range(n):
  face=s.Poly(s.expand(Z[i,i].subs(Y[i,i],-2 if i==0 else 1)),*[y for y in ys if y!=Y[i,i]])
  eq+=face.coeffs()
 mat=s.linear_eq_to_matrix(eq,aa)[0]
 ck(f'n{n} all Jacobian entries killed',mat.rank()==n*n)
 ck(f'n{n} translations converse',Z.subs({a:0 for a in aa})==s.zeros(n))
 E=s.zeros(n);E[0,0]=1;V=-E.T*Y-Y*E
 ck(f'n{n} temporal dilation survives base closure as fibre flux',V[0,0].subs(Y[0,0],-2)==4)
 E=s.zeros(n);E[1,0]=1;V=-E.T*Y-Y*E
 ck(f'n{n} tilt face motion',V[0,1].subs({Y[i,j]:(-2 if i==j==0 else 1 if i==j else 0)for i in range(n)for j in range(i,n)})==-1)
# Torus Fourier IBP exact algebra for periodic conjugate modes.
k=s.symbols('k',integer=True);x=s.symbols('x',real=True)
ck('Fourier boundary endpoints coincide',s.simplify(s.exp(2*s.pi*s.I*k)-1)==0)
# Fully coupled finite canonical control, two theta rows and one spatial row.
w=s.Matrix(s.symbols('w:2'));q0=s.Matrix(s.symbols('q0_0:3'));q1=s.Matrix(s.symbols('q1_0:3'));p0=s.Matrix(s.symbols('p0_0:3'));p1=s.Matrix(s.symbols('p1_0:3'));theta=s.Matrix(s.symbols('theta:2'));v=s.symbols('v')
z=w.col_join(q0).col_join(q1);J=s.Matrix([[0,-s.Rational(1,2)],[s.Rational(1,2),0]])
K=s.Matrix(8,8,lambda i,j:(i+1)*(j+1)+(1 if i==j else 0));Ls=s.Matrix([[2,-1,3,1,-2,1,4,-3]]);Lt=s.Matrix([[1,2,3,4,1,-2,1,3],[-2,3,1,-1,2,5,2,-1]]);D=s.Integer(7)
V0=(z.T*K*z)[0]/2;ell=Lt*z;rs=p1[2]-(Ls*z)[0]
V=V0+v*(Ls*z)[0]+D*v*v/2+(theta.T*ell)[0]
H=(p0.T*q1)[0]+p1[2]*v+(theta.T*p1[:2,0])[0]-V
H0=(p0.T*q1)[0]-V0+rs*rs/(2*D)
psi=p1[:2,0]-ell
ck('full spatial elimination',s.expand(H.subs(v,rs/D)-H0-(theta.T*psi)[0])==0)
def pb(f,g):
 return s.expand(sum(s.diff(f,q)*s.diff(g,p)-s.diff(f,p)*s.diff(g,q)for q,p in zip(list(q0)+list(q1),list(p0)+list(p1)))+(s.Matrix([s.diff(f,t)for t in w]).T*J*s.Matrix([s.diff(g,t)for t in w]))[0])
Om=s.Matrix(2,2,lambda a,b:pb(psi[a],psi[b]));E=Lt[:,5:7];expected=E.T-E+Lt[:,:2]*J*Lt[:,:2].T
ck('exact Omega all terms',Om==expected)
chi=s.Matrix([pb(t,H0)for t in psi]);expectedchi=-s.Matrix([s.diff(H0,t)for t in q1[:2,0]])-Lt[:,:2]*J*s.Matrix([s.diff(H0,t)for t in w])-Lt[:,2:5]*q1-Lt[:,7:8]*s.Matrix([rs/D])
ck('exact chi all lower and spatial feedback',all(s.expand(t)==0 for t in chi-expectedchi))
ck('preservation chi plus Omega theta',all(s.expand(t)==0 for t in s.Matrix([pb(t,H0+(theta.T*psi)[0])for t in psi])-chi-Om*theta))
ck('omitting w bracket detected',Om!=E.T-E)
ck('omitting spatial feedback detected',any(s.expand(t)!=0 for t in Lt[:,7:8]*s.Matrix([rs/D])))
ck('Omega skew',Om+Om.T==s.zeros(2))
paths=['explorations/conditional-build/dirac-residual-boundary-2026-12-03.md','explorations/conditional-build/dirac-integrated-chain-2026-12-03.md']
out={'status':'PASS','checks':checks,'count':len(checks),'native_box_ranks':{'n3':9,'n4':16},'control_Omega':str(Om),'ceiling':'Exact native lift algebra and finite canonical controls; actual native lower coefficients and boundary domain not evaluated.','dependency_sha256':{p:hashlib.sha256((R/p).read_bytes()).hexdigest()for p in paths},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(R/'lab/process/boundary-closed-base-certificates.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'checks')
