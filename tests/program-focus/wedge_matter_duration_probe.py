"""Exact full-row and inequality cores; no cosmological fit or numerical history."""
import json
import sympy as s

checks=[]
def eq(name,x):
    z=s.factor(x);assert z==0,(name,z);checks.append(name)
def ok(name,x):
    assert bool(x),name;checks.append(name)
H,F,v,rho,p=s.symbols('H F v rho p',real=True)
a,b,c,k=s.symbols('a b c k',positive=True)
U=(F+a)**2/(4*b)-c;Fs=4*b*c/a-a
state=[H,F,v,rho]
ode=[(F+a)/(12*b)-2*H**2,v,a*(F-Fs)/(6*b)-3*H*v+k*(rho-3*p)/3,-3*H*(rho+p)]
C=3*F*H**2-U/2+3*H*v-k*rho
def lie(x):return sum(s.diff(x,q)*f for q,f in zip(state,ode))
eq('general-fluid constraint propagation',lie(C)+4*H*C)
space=-2*F*ode[0]-3*F*H**2+U/2-ode[2]-2*H*v-k*p
eq('full spatial row',space-C/3)
eq('general-fluid acceleration row',-2*F*ode[0]-k*(rho+p)-ode[2]+H*v-4*C/3)
e,en=s.symbols('epsilon epsilon_N',real=True)
Fe=12*b*(2-e)*H**2-a;ve=12*b*H**3*(-en-2*e*(2-e))
eq('F dictionary derivative',s.diff(Fe,H)*(-e*H**2)+s.diff(Fe,e)*H*en-ve)
ff=s.Rational(3,2)*e*(2-e)
W=c/(72*b*H**4)-a/(12*b*H**2)-k*rho/(36*b*H**4)
eq('full epsilon constraint',C.subs({F:Fe,v:ve},simultaneous=True)+36*b*H**4*(en+ff-W))
WN=s.diff(W,H)*(-e*H)+s.diff(W,rho)*(-3*(rho+p))
X=a/(12*b*H**2)
eq('W flow with total NEC',WN-4*e*W-2*e*X-k*(rho+p)/(12*b*H**4))
d,rad=s.symbols('dust radiation',nonnegative=True)
eq('dust-radiation specialization', (k*(rho+p)/(12*b*H**4)).subs({rho:d+rad,p:rad/3})-k*(3*d+4*rad)/(36*b*H**4))
lo,hi=s.Rational(7,5),s.Rational(8,5);mn,mx=s.Rational(24,25),s.Rational(63,50)
eq('band f lower endpoint',ff.subs(e,hi)-mn)
eq('band f upper endpoint',ff.subs(e,lo)-mx)
eq('minimum polynomial factorization',ff-mn-s.Rational(3,2)*(hi-e)*(e+hi-2))
eq('maximum polynomial factorization',mx-ff-s.Rational(3,2)*(e-lo)*(e+lo-2))
low,high=s.Rational(1,3),s.Integer(3)
eq('low-stage speed',mn-low-s.Rational(47,75))
eq('high-stage speed',high-mx-s.Rational(87,50))
eq('middle-stage log rate',4*lo-s.Rational(28,5))
eq('low-stage duration',(hi-lo)/(mn-low)-s.Rational(15,47))
eq('high-stage duration',(hi-lo)/(high-mx)-s.Rational(10,87))
eq('middle-stage ratio',high/low-9)
duration=s.Rational(15,47)+5*s.log(9)/28+s.Rational(10,87)
tay=sum(s.Rational(11,5)**i/s.factorial(i)for i in range(9))
ok('exp11over5 Taylor lower bound exceeds9',tay>9)
rational_upper=s.Rational(15,47)+5*s.Rational(11,5)/28+s.Rational(10,87)
ok('certified duration below827over1000',rational_upper<s.Rational(827,1000))
ok('threshold ordering',0<low<mn<mx<high)
ok('band inside zero-two',0<lo<hi<2)

# Actual lower-H state from prior exploratory result: now a short transient.
point={a:1,b:1,c:10,k:1,H:s.Rational(1,2),F:s.Rational(1,2),v:-s.Rational(4067,1200),rho:s.Rational(1,100),p:0}
eq('lowerH full constraint',C.subs(point));eq('lowerH spatial',space.subs(point))
eq('lowerH epsilon', (2-(F+a)/(12*b*H**2)).subs(point)-s.Rational(3,2))
eq('lowerH upward epsilon retained',(W-ff).subs(point).subs(e,s.Rational(3,2))-s.Rational(1367,1800))
ok('lowerH in middle W stage',low<W.subs(point)<high)

# Exact NEC-violating EdS-like full solution. The stress is a comparator,
# not an adopted source law or ordinary dust.
rhox=(c/2-3*a*H**2-s.Rational(81,2)*b*H**4)/k
px=(-c/2-s.Rational(81,2)*b*H**4)/k
sub={F:6*b*H**2-a,v:-18*b*H**3,rho:rhox,p:px}
Hd=-s.Rational(3,2)*H**2
eq('NEC-violating H row',ode[0].subs(sub,simultaneous=True)-Hd)
eq('NEC-violating F row',s.diff(sub[F],H)*Hd-sub[v])
eq('NEC-violating trace row',s.diff(sub[v],H)*Hd-ode[2].subs(sub,simultaneous=True))
eq('NEC-violating continuity',s.diff(rhox,H)*Hd+3*H*(rhox+px))
eq('NEC-violating constraint',C.subs(sub,simultaneous=True))
eq('NEC-violating spatial row',space.subs(sub,simultaneous=True))
eq('NEC-violating sign',k*(rhox+px)+3*a*H**2+81*b*H**4)
eq('NEC-violating constant W',W.subs(rho,rhox)-s.Rational(9,8))
eq('NEC-violating constant epsilon flow',(W-ff).subs({rho:rhox,e:s.Rational(3,2)}))
eq('NEC-violating cancellation of W growth',(WN-4*e*W).subs({rho:rhox,p:px,e:s.Rational(3,2)})+s.Rational(27,4))
ok('positive rho lowH example',rhox.subs({a:1,b:1,c:10,k:1,H:s.Rational(1,10)})>0)

# Positive Einstein GR has an arbitrarily long dust epoch; b=0 is separate.
t,A=s.symbols('t A',positive=True)
hg=2/(3*t);rg=4*A/(3*k*t*t)
eq('GR dust constraint',3*A*hg**2-k*rg)
eq('GR dust acceleration',-2*A*s.diff(hg,t)-k*rg)
eq('GR dust continuity',s.diff(rg,t)+3*hg*rg)
eq('GR dust epsilon',-s.diff(hg,t)/hg**2-s.Rational(3,2))

# Exact existing wedge radiation family approaches boundary epsilon=2.
H02=c/(6*a);R=s.symbols('radiation_density',nonnegative=True)
Hs=H02+k*R/(3*Fs);rr={F:Fs,v:0,rho:R,p:R/3,H:s.sqrt(Hs)}
eq('radiation constraint',C.subs(rr,simultaneous=True));eq('radiation trace',ode[2].subs(rr,simultaneous=True));eq('radiation spatial',space.subs(rr,simultaneous=True))
er=2*k*R/(3*Fs*Hs);eq('radiation boundary flow',s.diff(er,R)*(-4*R)+2*er*(2-er))
eq('band obstruction vanishes at boundary',ff.subs(e,2))

# Mutation controls: a wrong trace/continuity sign cannot preserve full rows.
bad=list(ode);bad[2]=ode[2]-2*k*(rho-3*p)/3
eq('wrong trace source defect',sum(s.diff(C,q)*f for q,f in zip(state,bad))+4*H*C+2*k*H*(rho-3*p))
bad=list(ode);bad[3]=-3*H*rho
eq('missing pressure in continuity defect',sum(s.diff(C,q)*f for q,f in zip(state,bad))+4*H*C+3*k*H*p)
ok('Wnegative need not increase',WN.subs({a:1,b:1,c:1,k:1,H:1,rho:36,p:-36,e:s.Rational(3,2)})<0)

print(json.dumps({'schema_version':'1.0','checks':len(checks),'passed':checks,'duration_exact':'15/47+5*log(9)/28+10/87','duration_decimal':str(s.N(duration,18)),'duration_rational_upper':str(rational_upper),'exp_Taylor_lower':str(tay),'ceiling':'Finite full-row and inequality controls; threshold integration, solution interpretation and native source transfer are reviewed prose.'},indent=2))
