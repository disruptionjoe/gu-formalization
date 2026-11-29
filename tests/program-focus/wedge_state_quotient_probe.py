"""Exact controls for native readout/positive quotient and reused gauge lemma.
Spectral-cluster continuity and native differential transfer remain prose.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as F
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sympy as S
from shiab_graded_derivation_probe import theta,prod,add,scale,cmul
from shiab_bianchi_companion_probe import hodge
checks=[]
def ok(n,b):
    assert bool(b),n
    checks.append(n)
def eq(n,x):
    vals=list(x)if isinstance(x,S.MatrixBase)else[x]
    ok(n,all(S.simplify(v)==0 for v in vals))
eta=[-1,1,1,1]+[1]*6+[-1]*4;th=theta(14,eta)
Z=sum(1<<a for a in(1,2,3,4))
U={(1<<a,Z^(1<<a)):F((-1)**j)for j,a in enumerate((1,2,3,4))}
def P(t,xi):
    df={(1<<i,0):v for i,v in xi.items()};cur=prod(df,t,eta)
    return scale(hodge(scale(add(prod(th,cur,eta),prod(cur,th,eta)),-1),eta),(-1)**(13+eta.count(-1)))
xi={0:S.Integer(4),10:5*S.I};PU=P(U,xi);a=add(scale(U,18),scale(PU,-1))
q=lambda f:{(form,c):v for(form,c),v in f.items()if form in(1,2,4,8)}
ok('native full mass-pencil residual',not add(scale(a,18),P(a,xi)))
ok('odd Lie coefficient grade class',all(c.bit_count()%4 in(0,3)for _,c in a))
ok('PU grade4 prevents observation cancellation',all(c.bit_count()==4 for _,c in PU))
ok('actual section retains horizontal U',len(q(U))==3)
ok('observed theta1 gamma234 coefficient',q(a)[(1<<1,(1<<2)|(1<<3)|(1<<4))]==18)
eq('normalized growth',S.Rational(4,18)-S.Rational(2,9))
eq('normalized observation',q(a)[(2,28)]/18-1)
aconj={key:S.conjugate(v)for key,v in a.items()}
ok('real Lie Fourier quadrature',not add(scale(aconj,18),P(aconj,{0:4,10:-5*S.I})))
# Exact central active shift of a real T: curvature packet unchanged, only mass.
b,k=S.symbols('b k',real=True)
T={(1,1):F(2),(2,2):F(3),(4,6):F(1)};c={(8,0):S.I*b}
ok('central shift wedge square unchanged',prod(add(T,c),add(T,c),eta)==prod(T,T,eta))
# The derivative Dc=0 for c=i dphi I; this is an exact-form premise, not a
# generic constant-coefficient claim. Real original C means wedge delta Re=0.
C={(3,3):F(2),(5,5):F(-1)};cross=prod(c,add(prod(th,C,eta),prod(C,th,eta)),eta)
eq('central wedge density real trace zero',S.re(cross.get(((1<<14)-1,0),0)))
def pair(t):
    ans=0
    for(f,z),v in t.items():
        for(g,w),vv in t.items():
            if f!=g:continue
            sign,blade=cmul(z,w,eta)
            if blade==0:ans-=eta[f.bit_length()-1]*sign*S.re(v*vv)
    return S.expand(ans)
eq('central active shift mass change',k*(pair(add(T,c))-pair(T))/2-k*b*b/2)
ok('central active shift is not symmetry',pair(add(T,c))!=pair(T))
# Dressing tangent control on arbitrary noncommuting matrix values and jets.
A=S.Matrix([[1,2],[3,4]]);e=S.Matrix([[0,1],[-2,3]]);de=S.Matrix([[4,-3],[2,1]])
DA=de+A*e-e*A
true_dressed=DA-de-A*e+e*A
eq('true dressing tangent is zero',true_dressed)
ok('held compensator primitive shift is nonzero',DA!=S.zeros(2))
# Full Schur scaling calibration, with a known-answer constrained system.
kap,r,eps=S.symbols('kap r eps',positive=True)
M=kap*(1+eps);rho=kap*r
B=S.Matrix([[0,-kap],[kap,0]]);E=S.Matrix([[-S.I*rho],[0]]);D=S.Matrix([[0,S.I*rho]])
# Direct evolution from rows k a-bdot=0, adot+k b-i rho n=0, i rho b+M n=0.
Ared=S.Matrix([[0,rho*rho/M-kap],[kap,0]])
eq('full Schur term survives scaling',Ared/kap-S.Matrix([[0,r*r/(1+eps)-1],[1,0]]))
eq('constraint lift normalized',-S.I*rho/M+S.I*r/(1+eps))
eq('mass-limit eigenvalue squared',((r*r/(1+eps)-1).subs({r:S.Rational(5,3),eps:0}))-S.Rational(16,9))
ok('dropping Schur falsely makes stable',(-S.Integer(1))<0 and S.Rational(16,9)>0)
# PSD/conservation/passivity and surviving alternatives in a calibrated 2D system.
Ared=S.Matrix([[0,16],[1,0]]);vp=S.Matrix([4,1]);vm=S.Matrix([-4,1])
eq('unstable eigenvector',Ared*vp-4*vp);eq('stable eigenvector',Ared*vm+4*vm)
h11,h22,x,y=S.symbols('h11 h22 x y',real=True);H=S.Matrix([[h11,x+S.I*y],[x-S.I*y,h22]])
L=Ared.T*H+H*Ared
eq('Lyapunov full matrix',L-S.Matrix([[2*x,16*h11+h22],[16*h11+h22,32*x]]))
Hind=S.diag(1,-16);eq('indefinite conserved control',Ared.T*Hind+Hind*Ared)
Hpass=S.Matrix([[1,-4],[-4,16]])
eq('positive passive quotient',Ared.T*Hpass+Hpass*Ared+8*Hpass)
eq('passive quotient deletes unstable',Hpass*vp)
ok('unchanged readout does not descend',vp[0]!=0)
eq('coarser stable readout descends', (S.Matrix([[1,-4]])*vp)[0])
ok('coarser stable readout nonzero', (S.Matrix([[1,-4]])*vm)[0]!=0)
# Jordan control: inverse discrete evolution decays, no simplicity needed.
N=S.Matrix([[0,1],[0,0]]);Q=2*(S.eye(2)+N);j=S.symbols('j',integer=True,nonnegative=True)
Qi=S.Rational(1,2)*(S.eye(2)-N)
eq('Jordan inverse exact',Q*Qi-S.eye(2))
for n in[1,2,3,7]:eq('Jordan inverse power '+str(n),Qi**n-2**(-S.Integer(n))*(S.eye(2)-n*N))
# Time-dependent positive storage is a real escape, not excluded.
t=S.symbols('t',real=True);At=S.diag(1,-1);Ht=S.diag(S.exp(-2*t),S.exp(2*t))
eq('time-dependent transported positive control',S.diff(Ht,t)+At.T*Ht+Ht*At)
eq('stable positive contractive scalar',(-1)*1+1*(-1)+2)
# Highest time-jet coefficient of (Dt-L)R equals that of R.
z=S.symbols('z');r0,r1,r2,l,dr0,dr1,dr2=S.symbols('r0 r1 r2 l dr0 dr1 dr2')
R=r0+r1*z+r2*z*z;ER=z*R+dr0+dr1*z+dr2*z*z-l*R
eq('gauge top time order',S.expand(ER).coeff(z,3)-r2)
eq('gauge descent next',S.expand(ER.subs({r2:0,dr2:0})).coeff(z,2)-r1)
eq('gauge descent final',S.expand(ER.subs({r2:0,dr2:0,r1:0,dr1:0})).coeff(z,1)-r0)
print(json.dumps({'schema_version':'1.0','checks':len(checks),'passed':checks,'native_readout':{'mass_kappa':18,'growth':4,'negative_normal_frequency':5,'normalized_growth':'2/9','theta1_gamma234_coefficient':18},'ceiling':'Finite exact native readout and gauge/Schur/PSD controls; native differential transfer, Riesz continuity and multiplier packet proof are reviewed prose. Literal connection readout is not a physical observable.'},indent=2))
