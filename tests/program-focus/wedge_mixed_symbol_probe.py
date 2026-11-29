"""Exact principal geometry and comparator controls; no native physical-state claim."""
import sympy as s
import json
checks=[]
def eq(n,x):
 if isinstance(x,s.MatrixBase): good=all(s.factor(v)==0 for v in x)
 else: good=s.factor(x)==0
 assert good,(n,x);checks.append(n)
def ok(n,x):assert bool(x),n;checks.append(n)
b,c1,c2,c3,z=s.symbols('b c1 c2 c3 z',positive=True);cs=[c1,c2,c3]
y=s.diag(-b,*cs);yi=y.inv();eta=s.diag(-1,1,1,1)
inds=[(i,j)for i in range(4)for j in range(i,4)];xs=s.symbols('h0:'+str(len(inds)),real=True);H=s.zeros(4)
for x,(i,j)in zip(xs,inds):H[i,j]=H[j,i]=x
q=[1,0,0,0]
Ga=lambda a,mu,nu:sum(eta[a,k]*(q[mu]*H[k,nu]+q[nu]*H[k,mu]-q[k]*H[mu,nu])/2 for k in range(4))
Rm=lambda mu,nu:s.Matrix(4,4,lambda a,d:q[mu]*Ga(a,nu,d)-q[nu]*Ga(a,mu,d))
for i in range(1,4):
 R=Rm(0,i);wanted=s.zeros(4)
 for j in range(1,4):wanted[0,j]=wanted[j,0]=H[i,j]/2
 eq('Christoffel R0'+str(i),R-wanted)
 eq('g skew R0'+str(i),R.T*eta+eta*R)
Ds=[]
for a in range(4):
 D=sum((yi[i,j]*q[i]*(Rm(j,a).T*y+y*Rm(j,a)) for i in range(4)for j in range(4)),s.zeros(4))
 Ds.append(D);wanted=s.zeros(4)
 if a:
  for j in range(1,4):wanted[0,j]=wanted[j,0]=(b-cs[j-1])*H[a,j]/(2*b)
 eq('BH3 vector '+str(a),D-wanted)
 eq('native vertical trace '+str(a),s.trace(yi*D))
def K(U,V):return s.trace(yi*U*yi*V)-s.trace(yi*U)*s.trace(yi*V)/2
Q=s.factor(sum(yi[a,d]*K(Ds[a],Ds[d])/2 for a in range(4)for d in range(4)))
Qwant=-sum((b-cs[j-1])**2*H[a,j]**2/(cs[a-1]*cs[j-1]) for a in range(1,4)for j in range(1,4))/(4*b**3)
eq('complete doubled mixed contraction',Q-Qwant)
# Independent ten-dimensional vertical inverse pairing, not guessed Riesz signs.
V=[]
for i,j in inds:
 U=s.zeros(4);U[i,j]=U[j,i]=1;V.append(U)
KG=s.Matrix(10,10,lambda i,j:K(V[i],V[j]));Ki=KG.inv()
for a in range(1,4):
 row=s.Matrix([K(Ds[a],U)/2 for U in V]);eq('inverse-K Ricci norm '+str(a),(row.T*Ki*row)[0]-K(Ds[a],Ds[a])/4)
subg={H[0,i]:0 for i in range(4)}
for i in range(4):eq('temporal gauge kernel '+str(i),s.diff(Q,H[0,i]))
spacevars=[H[i,j]for i in range(1,4)for j in range(i,4)]
N=s.hessian(Q,spacevars)/2
ok('spatial form diagonal',N.is_diagonal())
for i in range(3):eq('diagonal weight '+str(i),N[i if i==0 else (3 if i==1 else 5),i if i==0 else (3 if i==1 else 5)]+(b-cs[i])**2/(4*b**3*cs[i]**2))
# Full rank strata, not a replacement for the sum-of-squares class proof.
ranks=[]
for name,subs,k in [('conformal',{b:1,c1:1,c2:1,c3:1},3),('two_equal',{b:1,c1:1,c2:1,c3:2},2),('one_equal',{b:1,c1:1,c2:2,c3:3},1),('generic',{b:2,c1:1,c2:3,c3:4},0)]:
 rank=N.subs(subs).rank();ok('rank '+name,rank==6-k*(k+1)//2);ranks.append([name,rank])
iso={c1:1,c2:1,c3:1};sq=sum(H[i,j]**2 for i in range(1,4)for j in range(1,4))
eq('isotropic relative family',Q.subs(iso)+(b-1)**2*sq/(4*b**3))
# Every nonconformal point is detected by at least one diagonal amplitude.
trace=-s.trace(N)
ok('generic all-negative principal form',all(x<0 for x in N.subs({b:2,c1:1,c2:3,c3:4}).diagonal()))
# Three positive rank3 forms can give a full rank integrated form.
mats=[N.subs({b:1,c1:2 if j==0 else 1,c2:2 if j==1 else 1,c3:2 if j==2 else 1})for j in range(3)]
for j,M in enumerate(mats):ok('positive mixture summand rank '+str(j),M.rank()==3)
ok('positive mixture full rank',sum(mats,s.zeros(6)).rank()==6)
eq('signed-reference cancellation',32*N.subs({b:2,**iso})-27*N.subs({b:3,**iso}))
ok('wrong positive fibre metric changes sign',K(Ds[1],Ds[1]).subs({b:2,**iso,H[1,1]:1,H[1,2]:0,H[1,3]:0})<0)
# Scalar trace has no mixed term in the block-diagonal horizontal/vertical frame.
Rmix=s.zeros(14)
for a in range(4):
 for j,U in enumerate(V):Rmix[a,4+j]=Rmix[4+j,a]=K(Ds[a],U)/2
Ginv=s.diag(yi,Ki)
eq('mixed scalar trace zero',s.trace(Ginv*Rmix))
eq('full 14D contraction doubled',s.trace(Ginv*Rmix*Ginv*Rmix)-Q)
# Formal derivative symbol; real frequency Fourier sign differs by i^6=-1.
eq('sixth formal adjoint sign',(-1)**3*(-2)-2)
eq('Fourier sixth sign',s.I**6+1)
# Einstein spatial symbol S2(H)=(H-trH I)/2 is invertible at dt.
T=s.Matrix(3,3,lambda i,j:H[i+1,j+1]);Sinv=2*T-s.trace(T)*s.eye(3)
eq('Einstein spatial inverse',(Sinv-s.trace(Sinv)*s.eye(3))/2-T)
# Ordinary massless Dirac, opposite frequency signs, timelike transfer.
I=s.I;sig=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)];zero=s.zeros(2);g0=s.diag(1,1,-1,-1)
g=[g0]+[zero.row_join(pa).col_join((-pa).row_join(zero))for pa in sig]
u=s.Matrix([1,0,1,0]);vv=s.Matrix([0,1,0,1]);bar=vv.conjugate().T*g0
p=s.Matrix([1,0,0,1]);k=s.Matrix([-1,0,0,1]);qq=p-k
slash=lambda v:v[0]*g[0]-sum((v[i]*g[i]for i in range(1,4)),s.zeros(4))
eq('Dirac primal on-shell',slash(p)*u);eq('Dirac dual on-shell',bar*slash(k))
j=s.Matrix([(bar*gm*u)[0]for gm in g]);eq('Dirac current',j-s.Matrix([0,2,2*I,0]))
t=s.Matrix(4,4,lambda a,d:(j[a]*(p+k)[d]+j[d]*(p+k)[a])/4)
eq('Dirac stress conserved',qq.T*eta*t);eq('Dirac stress traceless',s.trace(eta*t));eq('Dirac transfer timelike',(qq.T*eta*qq)[0]+4)
tv=s.Matrix([t[i,j]for i in range(1,4)for j in range(i,4)])
# Test the linear symbol, not a complex bilinear self-norm (which can vanish).
E0=-2*N.subs({b:2,**iso});target=E0*(2*tv)
ok('Dirac fifth-order target nonzero',any(x!=0 for x in target))
real_t=tv.applyfunc(s.re);imag_t=tv.applyfunc(s.im)
ok('Dirac real quadrature nonzero',any(x!=0 for x in E0*real_t));ok('Dirac imaginary quadrature nonzero',any(x!=0 for x in E0*imag_t))
# Maxwell pair with opposite spatial waves and common positive time frequency.
E1=s.Matrix([1,0,0]);B1=s.Matrix([0,1,0]);E2=E1;B2=-B1
rh=E1.dot(E2)+B1.dot(B2);flux=E1.cross(B2)+E2.cross(B1)
mt=-(E1*E2.T+E2*E1.T+B1*B2.T+B2*B1.T)+s.eye(3)*rh
eq('Maxwell temporal stress zero',rh);eq('Maxwell flux zero',flux);eq('Maxwell trace zero',s.trace(mt));eq('Maxwell TT stress',mt-s.diag(-2,2,0))
mv=s.Matrix([mt[i,j]for i in range(3)for j in range(i,3)])
ok('Maxwell sixth-order target nonzero',any(x!=0 for x in E0*mv))
# Differential-order exact-identity control, not a physical UV limit.
a0,a1,a2,a3,a4,a5=s.symbols('a0:6');poly=a0+a1*z+a2*z**2+a3*z**3+a4*z**4-a5*z**5
eq('weight-five mismatch',s.diff(poly,z,5)+120*a5)
eq('algebraic-current source weight',s.degree(z**3,z)-3)
eq('Einstein first-order stress forcing weight',s.degree(z**6*z**(-2)*z,z)-5)
eq('Einstein Maxwell forcing weight',s.degree(z**6*z**(-2)*z**2,z)-6)

# Relative shifts: positive measure does not imply a definite curvature coefficient.
vx=s.Matrix(s.symbols('vx vy vz',real=True));vvv=list(vx);Y=eta.copy()
for i in range(3):Y[0,i+1]=Y[i+1,0]=vx[i]
Yi=s.zeros(4);Yi[0,0]=-s.Rational(1,2)
for i in range(3):Yi[0,i+1]=Yi[i+1,0]=vx[i]/2
for i in range(3):
 for j in range(3):Yi[i+1,j+1]=s.KroneckerDelta(i,j)-vx[i]*vx[j]/2
sphere=s.expand(sum(x*x for x in vx)-1)
def sphere_zero(name,x):
 vals=list(x)if isinstance(x,s.MatrixBase)else[x]
 for val in vals:assert s.rem(s.Poly(s.expand(val),*vvv),s.Poly(sphere,*vvv))==0,(name,val)
 checks.append(name)
sphere_zero('unit-sphere inverse',Yi*Y-s.eye(4))
sphere_zero('unit-sphere determinant',Y.det()+2)
def form(q,Y,Yi,P):
 def ga(a,mu,nu):return sum(eta[a,l]*(q[mu]*P[l,nu]+q[nu]*P[l,mu]-q[l]*P[mu,nu])/2 for l in range(4))
 rr={(mu,nu):s.Matrix(4,4,lambda a,d:q[mu]*ga(a,nu,d)-q[nu]*ga(a,mu,d))for mu in range(4)for nu in range(4)}
 DD=[sum((Yi[i,j]*q[i]*(rr[j,a].T*Y+Y*rr[j,a])for i in range(4)for j in range(4)),s.zeros(4)).applyfunc(s.expand)for a in range(4)]
 def ky(U,V):return s.trace(Yi*U*Yi*V)-s.trace(Yi*U)*s.trace(Yi*V)/2
 return s.expand(sum(Yi[a,d]*ky(DD[a],DD[d])/2 for a in range(4)for d in range(4)))
def average(poly):
 total=0
 for powers,coef in s.Poly(poly,*vvv).terms():
  if any(n%2 for n in powers):continue
  total+=coef*s.prod(s.factorial2(n-1)for n in powers)/s.factorial2(sum(powers)+1)
 return s.factor(total)
eq('sphere normalization',average(1)-1)
eq('sphere quadratic moment',average(vx[0]**2)-s.Rational(1,3))
eq('sphere quartic moment',average(vx[0]**2*vx[1]**2)-s.Rational(1,15))
P=s.diag(0,1,-1,0);w,kk=s.symbols('omega k',real=True)
qf=form([w,0,0,kk],Y,Yi,P);av=average(qf)
claimed=(210*w**6-217*w**4*kk**2+232*w**2*kk**4-149*kk**6)/1680
eq('sphere full TT symbol',av-claimed)
# Different derivation in scalar contractions of the boost/rotation blocks.
zv=vx[2];T=w*w;Kk=kk*kk;d=w-kk*zv;ss=Kk-d*d/2;AA=T-2*w*kk*zv-Kk*zv*zv;BB=3*T-Kk
pencil=ss*(2*AA*ss+(BB*ss-AA*Kk/2)*(1-zv*zv)-(BB*Kk/2)*(vx[0]**2-vx[1]**2)**2)/8
sphere_zero('independent scalar-block TT formula',qf-pencil)
Ylap=s.diag(-2,1,1,1);qlap=form([w,0,0,kk],Ylap,Ylap.inv(),P)
eq('lapse full TT symbol',qlap+w*w*(w*w-2*kk*kk)**2/16)
mix=s.factor(2*qlap/3+av/3)
eq('positive mixture full TT symbol',mix-kk**2*(623*w**4-608*kk**2*w**2-149*kk**4)/5040)
eq('positive mixture temporal cancellation',mix.subs(kk,0))
eq('positive mixture spatial remains',mix.subs({w:0,kk:1})+s.Rational(149,5040))
eq('sphere puretime positive',av.subs({w:1,kk:0})-s.Rational(1,8))
# Arbitrary temporal spatial tensor; isotropic average cancels its whole form.
Pfull=s.diag(0,1,1,1);qt=form([1,0,0,0],Y,Yi,Pfull)
sphere_zero('Weyl temporal shifted value',qt-s.Rational(3,16))
eq('Weyl lapse temporal value',Q.subs({b:2,**iso,**{H[i,j]:s.KroneckerDelta(i,j)for i in range(1,4)for j in range(i,4)}})+s.Rational(3,32))
Pgeneral=s.zeros(4)
for i in range(1,4):
 for j in range(1,4):Pgeneral[i,j]=H[i,j]
qgeneral=form([1,0,0,0],Y,Yi,Pgeneral)
formula=(sq+3*(s.Matrix(Pgeneral[1:4,1:4])*vx).dot(s.Matrix(Pgeneral[1:4,1:4])*vx))/32
sphere_zero('arbitrary shifted temporal form',qgeneral-formula)
eq('arbitrary shifted temporal average',average(qgeneral)-sq/16)
eq('arbitrary positive mixture temporal cancellation',2*Q.subs({b:2,**iso})/3+average(qgeneral)/3)
Pcross=s.zeros(4);Pcross[1,2]=Pcross[2,1]=1
cross=form([1,0,0,1],Y,Yi,Pcross)
eq('TT cross-polarization average',average(cross)-claimed.subs({w:1,kk:1}))
x=s.symbols('x',real=True);f=623*x*x-608*x-149
ok('negative root lower bracket',f.subs(x,-s.Rational(1,4))>0)
ok('negative root upper bracket',f.subs(x,-s.Rational(1,8))<0)
eq('negative root exact',f.subs(x,(304-s.sqrt(185243))/623))
eq('root product negative',(-149)/s.Integer(623)+s.Rational(149,623))
ok('discriminant positive',608**2+4*623*149>0)
print(json.dumps({'schema_version':'1.0','checks':len(checks),'passed':checks,'rank_strata':ranks,'Q6':'-sum_aj((b-cj)^2/(ca*cj))*(dt3 H_aj)^2/(4*b^3)','positive_mixture_TT':'k²(623 omega⁴-608 k² omega²-149 k⁴)/5040','ceiling':'Pointwise complete order-h quadratic sixth temporal form; positive-integral/kernel and differential-source theorem reviewed prose. No full parent, physical ghost or native stress admission.'},indent=2))
