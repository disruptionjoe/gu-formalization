"""Exact native BH curvature coefficients and product-reference controls.
Finite algebra only; no physical gauge, mass, or source-GU inference.
"""
import json
import sympy as S
checks=[]
def eq(n,x):
 vals=list(x) if isinstance(x,S.MatrixBase) else [x]
 assert all(S.factor(v)==0 for v in vals),(n,x)
 checks.append(n)
def ok(n,x):
 assert bool(x),n
 checks.append(n)
eta=S.diag(-1,1,1,1)
inds=[(i,j) for i in range(4) for j in range(i,4)]
V=[]
for i,j in inds:
 U=S.zeros(4);U[i,j]=U[j,i]=1;V.append(U)
def curvature(q,P):
 def ga(a,mu,nu):return sum(eta[a,l]*(q[mu]*P[l,nu]+q[nu]*P[l,mu]-q[l]*P[mu,nu])/2 for l in range(4))
 R={(mu,nu):S.Matrix(4,4,lambda a,d:q[mu]*ga(a,nu,d)-q[nu]*ga(a,mu,d)) for mu in range(4) for nu in range(4)}
 Ric=S.Matrix(4,4,lambda d,nu:sum(R[(a,nu)][a,d] for a in range(4)))
 return R,Ric
# Independent full vertical inverse and fourteen-dimensional block contraction.
def block_test(label,y,q,P):
 yi=y.inv()
 def K(U,W):return S.trace(yi*U*yi*W)-S.trace(yi*U)*S.trace(yi*W)/2
 KG=S.Matrix(10,10,lambda i,j:K(V[i],V[j]));Ki=KG.inv()
 R,Ric=curvature(q,P);Om={(i,j):R[i,j].T*y+y*R[i,j] for i in range(4) for j in range(4)}
 O=sum(yi[i,j]*yi[k,l]*K(Om[i,k],Om[j,l]) for i in range(4) for j in range(4) for k in range(4) for l in range(4))
 HH=S.Matrix(4,4,lambda i,j:-sum(yi[k,l]*K(Om[i,k],Om[j,l]) for k in range(4) for l in range(4))/2)
 A=[yi*S.Matrix(4,4,lambda i,j:K(Om[i,j],U))/2 for U in V]
 VV=S.Matrix(10,10,lambda i,j:-S.trace(A[i]*A[j]))
 tr=[S.trace(yi*U) for U in V]
 RV0=-S.Rational(5,4)*KG-S.Rational(3,8)*S.Matrix(10,10,lambda i,j:tr[i]*tr[j])
 e=S.symbols('e');Ginv=S.diag(yi,Ki)
 Ric14=S.diag(y/4+e*Ric+e**2*HH,RV0+e**2*VV)
 RR=S.trace(Ginv*Ric14)
 FF=S.trace(Ginv*Ric14*Ginv*Ric14)+S.Rational(5,2)*RR**2
 r=S.trace(yi*Ric);rn=S.trace(yi*Ric*yi*Ric)
 eq(label+' horizontal trace',S.trace(yi*HH)+O/2)
 eq(label+' vertical trace',S.trace(Ki*VV)-O/4)
 # Vector coordinates of y use independent symmetric entries, no factor two.
 eq(label+' trace A zero',sum((y[i,j]*A[k] for k,(i,j) in enumerate(inds)),S.zeros(4)))
 eq(label+' R0',RR.subs(e,0)+10)
 eq(label+' F0',FF.subs(e,0)-S.Rational(2115,8))
 eq(label+' F linear',S.diff(FF,e).subs(e,0)+S.Rational(99,2)*r)
 q4=S.diff(FF,e,2).subs(e,0)/2
 eq(label+' Q4',q4-rn-S.Rational(5,2)*r*r-S.Rational(93,8)*O)
 return S.factor(q4),S.factor(r),S.factor(O)
P=S.Matrix([[2,1,0,-1],[1,3,1,2],[0,1,-2,1],[-1,2,1,4]])
for label,y,q in [('conformal',2*eta,[1,2,0,1]),('diagonal',S.diag(-2,1,3,4),[1,2,0,1]),('shifted',S.Matrix([[-1,1,0,0],[1,1,0,0],[0,0,1,0],[0,0,0,1]]),[2,0,1,1])]:block_test(label,y,q,P)
b,c=S.symbols('b c',positive=True)
x=S.symbols('x0:6',real=True);H=S.Matrix([[x[0],x[1],x[2]],[x[1],x[3],x[4]],[x[2],x[4],x[5]]]);P=S.diag(0,H)
R,Ric=curvature([1,0,0,0],P);y=S.diag(-b,c,c,c);yi=y.inv()
def K(U,W):return S.trace(yi*U*yi*W)-S.trace(yi*U)*S.trace(yi*W)/2
Om={(i,j):R[i,j].T*y+y*R[i,j] for i in range(4) for j in range(4)}
O=sum(yi[i,i]*yi[j,j]*K(Om[i,j],Om[i,j]) for i in range(4) for j in range(4))
sq=S.trace(H*H);th=S.trace(H)
eq('temporal Omega norm',O-(b-c)**2*sq/(b*b*c*c))
eq('temporal Ricci',Ric-S.diag(-th/2,H/2))
Ac=1/(4*c*c)+S.Rational(93,8)*(b-c)**2/(b*b*c*c)
Bc=1/(4*b*b)+S.Rational(5,8)*(1/b+1/c)**2
Q4=S.trace(yi*Ric*yi*Ric)+S.Rational(5,2)*S.trace(yi*Ric)**2+S.Rational(93,8)*O
eq('temporal complete Q4',Q4-Ac*sq-Bc*th**2)
u,s=S.symbols('u s',positive=True)
A=(2*u**8+93*(u**4-1)**2)/(8*u**6)
B=(2+5*(u**4+1)**2)/(8*u**6)
C=(u**4-1)**2/(4*u**9)
eq('fixed determinant',(-s*u**3)*(s/u)**3+s**4)
eq('shape A',s*s*Ac.subs({b:s*u**3,c:s/u})-A)
eq('shape B',s*s*Bc.subs({b:s*u**3,c:s/u})-B)
eq('shape Q6',s*s*((b-c)**2/(4*b**3*c*c)).subs({b:s*u**3,c:s/u})-C/s)
f=u-u**-3;g=130*u-127*u**-3
D=(u-1)**2*(u**3+u*u+u+1)*(130*u**3+127*u*u+127*u+127)/u**6
eq('ratio defect',B-11*A+f*g)
eq('positive factor',f*(g-3)-D)
eq('pointwise identity',B-11*A+D+3*f)
eq('conformal A',A.subs(u,1)-S.Rational(1,4));eq('conformal B',B.subs(u,1)-S.Rational(11,4));eq('conformal Q6',C.subs(u,1))
for val in [S.Rational(1,2),S.Rational(255,256),S.Integer(1),S.Rational(5,4),S.Integer(2)]:
 ok('A positive '+str(val),A.subs(u,val)>0);ok('B positive '+str(val),B.subs(u,val)>0)
 ok('D correct zero '+str(val),(D.subs(u,val)==0)==(val==1))
# Positive fixed-scale measure restores first moment, but not Q4 ratio or Q6.
av=lambda z:S.factor(S.Rational(4,5)*z.subs(u,2)+S.Rational(1,5)*z.subs(u,S.Rational(1,2)))
eq('isotropic EH control',av(f));eq('EH common moment',av(u)-S.Rational(17,10))
eq('strict integrated defect',av(B)-11*av(A)+av(D));ok('old ratio not restored',av(B)<11*av(A));ok('sixth coefficient retained',av(C)>0)
# Correlated scale/shape is a genuine escape from the product-reference theorem.
um=S.Rational(255,256);up=S.Rational(5,4);fm=f.subs(u,um);fp=f.subs(u,up);gm=g.subs(u,um);gp=g.subs(u,up)
w=-fm*gm/(fp*gp);sp=gp/gm
ok('correlated weight positive',w>0);ok('correlated scale positive',sp>0)
eq('correlated Einstein balance',fm+w*sp*fp)
eq('correlated Q4 balance',(B-11*A).subs(u,um)+w*(B-11*A).subs(u,up))
ok('correlated sixth remains',C.subs(u,um)+w*C.subs(u,up)/sp>0)
# Local base Weyl variation p=phi eta, q nonnull; not vertical gauge deletion.
q=S.Matrix([1,2,0,0]);_,Ric=curvature(list(q),eta);qq=(q.T*eta*q)[0]
eq('Weyl Ricci',Ric+q*q.T+eta*qq/2)
eq('Weyl Ricci norm',S.trace(eta*Ric*eta*Ric)-3*qq**2)
eq('Weyl scalar',S.trace(eta*Ric)+3*qq)
eq('Weyl curvature-square',S.trace(eta*Ric*eta*Ric)+S.Rational(5,2)*S.trace(eta*Ric)**2-S.Rational(51,2)*qq**2)
ok('planted 17/2 fails',S.Rational(51,2)!=S.Rational(17,2))
ok('planted common shape factor fails',av(B)/av(A)!=11)
print(json.dumps({'schema_version':'1.0','checks':len(checks),'passed':checks,'formula_Q4':'Ric_y^2+(5/2)r_y^2+(93/8)Omega_y^2','product_control':{'A':str(av(A)),'B':str(av(B)),'D':str(av(D)),'C':str(av(C))},'correlated_control':{'u_minus':str(um),'u_plus':str(up),'weight_plus':'-f(u_minus)g(u_minus)/(f(u_plus)g(u_plus))','scale_plus':'g(u_plus)/g(u_minus)'},'ceiling':'Exact finite algebra; positive-integral equality and full geometric/source applicability are reviewed prose; no physical mode or hierarchy verdict.'},indent=2))
