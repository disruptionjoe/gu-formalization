"""Exact finite controls for coefficient-real own-wedge coupled-sector transfer.
Native branch uniqueness, differential Hessian and Rouche/packet proofs are prose.
"""
import sys,json,math
from pathlib import Path
from fractions import Fraction as F
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sympy as S
from shiab_graded_derivation_probe import theta,prod,add,scale,cmul
from shiab_bianchi_companion_probe import hodge
checks=[]
def ok(name,b):
    assert bool(b),name
    checks.append(name)
def eq(name,v):
    vs=list(v)if isinstance(v,S.MatrixBase)else[v]
    ok(name,all(S.simplify(x)==0 for x in vs))
eta=[-1,1,1,1]+[1]*6+[-1]*4;n=14;th=theta(n,eta)
real_grades=[k for k in range(15)if k%4 in (1,2)]
imag_grades=[k for k in range(15)if k%4 in (0,3)]
ok('real carrier dimension',sum(math.comb(14,k)for k in real_grades)==8128)
ok('imaginary carrier dimension',sum(math.comb(14,k)for k in imag_grades)==8256)
ok('complete real Lie carrier',8128+8256==2**14)
for k in range(15):
    phase=0 if k in real_grades else 1
    ok('primary-minus grade '+str(k),(-1)**(k*(k+1)//2+phase)==-1)
# Conjugation of all Clifford basis multiplication signs is exact: cmul uses
# real +/-1 eta products. A small exterior action fixture calibrates ReTr parity.
x,b=S.symbols('x b',real=True)
R={(1<<a,1<<a):S.Integer(a+1) for a in range(4)}
R[(1<<4,(1<<1)|(1<<2))]=b
I={(1<<a,((1<<0)|(1<<1)|(1<<2)|(1<<3))^(1<<a)):eta[a]*(-1)**a*S.I for a in range(4)}
I[(1<<5,0)]=2*S.I
T=add(R,scale(I,x))
DT={( (1<<4)|f,c):v for(f,c),v in T.items() if not(f&(1<<4))}
FB={((1<<a)|(1<<bb),(1<<a)|(1<<bb)):F(a+bb+1)for a in range(4)for bb in range(a+1,4)}
def trtop(a):return S.expand(a.get(((1<<14)-1,0),0))
def density(f):return S.simplify(-S.re(trtop(f)))
DT=add(DT,scale(prod({(1<<10,0):F(1)},prod(I,{(0,1<<10):F(-1)},eta),eta),x))
lin=density(prod(T,add(prod(th,FB,eta),prod(FB,th,eta)),eta))
quad=density(prod(T,add(prod(th,DT,eta),prod(DT,th,eta)),eta))/2
TT=prod(T,T,eta)
cubic=density(prod(T,add(prod(th,TT,eta),prod(TT,th,eta)),eta))/3
mass=S.Integer(0)
for(f,c),v in T.items():
    for(ff,cc),w in T.items():
        if ff!=f:continue
        sign,blade=cmul(c,cc,eta)
        if blade==0:mass-=eta[f.bit_length()-1]*S.re(v*w)*sign/2
for name,val in [('linear',lin),('quadratic',quad),('cubic',cubic),('mass',mass)]:
    eq(name+' density even in imaginary amplitude',val.subs(x,-x)-val)
    eq(name+' mixed real-imag derivative zero',S.diff(val,b,x).subs(x,0))
ok('mass fixture sees imaginary sector',S.diff(mass,x,2)!=0)
ok('linear fixture sees real curvature source',lin!=0)
ok('quadratic fixture nonvacuous',quad!=0)
ok('cubic fixture sees imaginary backreaction',S.diff(cubic,x,2)!=0)
# Real/imaginary orthogonality for every grade, not matrix-entry reality.
for k in range(15):
    c=(1<<k)-1;sg,blade=cmul(c,c,eta)
    eq('real trace one imaginary factor grade '+str(k),S.re(S.I*sg))
# Own native full sparse grade3/4 witness, including complex Fourier frequency.
inds=(1,2,3,4);mask=sum(1<<a for a in inds)
U={(1<<a,mask^(1<<a)):F(eta[a]*(-1)**j) for j,a in enumerate(inds)}
def P(t,xi):
    df={(1<<i,0):v for i,v in xi.items()}
    cur=prod(df,t,eta)
    return scale(hodge(scale(add(prod(th,cur,eta),prod(cur,th,eta)),-1),eta),(-1)**(13+eta.count(-1)))
for clock in [0,10,1]:
    V=prod(U,{(0,1<<clock):F(eta[clock])},eta) if clock not in inds else None
    if V is None:continue
    ok('native imaginary U,V grade preservation '+str(clock),all(c.bit_count()%4 in(0,3) for _,c in add(U,V)))
    ok('native full PU=-6V '+str(clock),P(U,{clock:1})==scale(V,-6))
    ok('native full PV=-6qU '+str(clock),P(V,{clock:1})==scale(U,-6*eta[clock]))
# Fourier parameter q=-(4)^2-(5i)^2=9; P²=36q=324.
xi={0:S.Integer(4),10:5*S.I};PU=P(U,xi)
ok('imaginary-sector full P square',P(PU,xi)==scale(U,324))
a=add(scale(U,18),scale(PU,-1))
ok('imaginary-sector growing amplitude nonzero',bool(a))
ok('imaginary-sector all frozen mass rows zero',not add(scale(a,18),P(a,xi)))
# Actual real Lie basis is i gamma_I. Amplitudes above are complex coordinates
# in that basis; conjugate at opposite spatial frequency for real fields.
aconj={key:S.conjugate(v) for key,v in a.items()}
ok('Fourier conjugate partner',not add(scale(aconj,18),P(aconj,{0:4,10:-5*S.I})))
# Known-answer coupled Hessian symmetry, and a symmetry-breaking countercontrol.
rho,lam,k=S.symbols('rho lam k',real=True)
D=S.Matrix([[k,-lam,0],[lam,k,-S.I*rho],[0,S.I*rho,k]])
H=S.diag(2,3,1,1,1);H[0,1]=H[1,0]=1
H[2:5,2:5]=D
sig=S.diag(1,1,-1,-1,-1)
eq('coupled comparator commutes with conjugation',sig*H-H*sig)
eq('coupled comparator invariant determinant',H.det()-5*k*(k*k+lam*lam-rho*rho))
eq('coupled comparator growing shell',H.det().subs({k:3,rho:5,lam:4}))
Hbad=H.copy();Hbad[0,2]=Hbad[2,0]=1
ok('symmetry breaking changes metric row',Hbad[0,2]!=0)
ok('symmetry breaking fails commutator',sig*Hbad-Hbad*sig!=S.zeros(5))
# Even action may have nonlinear backreaction: autonomy is only linearized.
g,u=S.symbols('g u',real=True);action=g*g+u*u+g*u*u
eq('even-action mixed Hessian at background',S.diff(action,g,u).subs(u,0))
eq('even-action nonlinear backreaction',S.diff(action,g).subs(g,0)-u*u)
ok('nonlinear truncation not inferred',S.diff(action,g).subs(g,0)!=0)
# Differential redundancy must be eliminated before the frozen diagnostic.
# D(D+t) at t0=0 has D²+1; D freeze(D+t) has only D².
t=S.symbols('t',real=True);test=S.Integer(1)
expanded=S.diff(S.diff(test,t)+t*test,t).subs(t,0)
reduced=S.diff(S.diff(test,t),t)
eq('freeze composition countercontrol',expanded-reduced-1)
ok('independent row freezing is distinct',expanded!=reduced)
print(json.dumps({'schema_version':'1.0','checks':len(checks),'passed':checks,'action_fixture':{a:str(b)for a,b in [('linear',lin),('quadratic',quad),('cubic',cubic),('mass',mass)]},'native_control':'kappa18,growth4,negative-normal Fourier5; full sparse imaginary grade3/4 wedge rows vanish','ceiling':'Finite controls only; native unique-branch symmetry, mixed differential Hessian, invariant rank/Rouche and packet transfer are reviewed prose. No physical quotient or nonlinear result.'},indent=2))
