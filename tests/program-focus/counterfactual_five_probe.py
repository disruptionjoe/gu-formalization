#!/usr/bin/env python3
"""Five fixed counterfactual controls. No modified dynamics or state law adopted."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from positivity_defect_harness import algebra
from physical_state_constraints_probe import toy_data
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/counterfactual-five-certificates.json'

def run():
 checks=[];out={}
 def ck(name,p):
  assert p,name
  checks.append(name)
 # CF1: complete the massless control's constraint chain, not a full GU action.
 q,w,kap=s.symbols('q w kap',nonzero=True,real=True)
 z0,z1,z2,x,y,p0,p1,p2,px,py=s.symbols('z0 z1 z2 x y p0 p1 p2 px py')
 zs=[z0,z1,z2,x,y];ps=[p0,p1,p2,px,py]
 def pb(a,b):return s.expand(sum(s.diff(a,z)*s.diff(b,p)-s.diff(a,p)*s.diff(b,z)for z,p in zip(zs,ps)))
 phi=[p2-w*x,px+q*w*y,py-q*w*x];chi=phi[0]-phi[2]/(2*q)
 hc=p0*z1+p1*z2-kap*w*(x*x-q*y*y)/2
 psi=pb(chi,hc);ck('CF1 massive secondary',s.simplify(psi+p1-kap*w*y/2)==0)
 D=s.Matrix(4,4,lambda i,j:pb((phi+[psi])[i],(phi+[psi])[j]))
 ck('CF1 massive rank4 determinant',s.factor(D.det())==kap**2*w**4/4)
 h0=hc.subs(kap,0);psi0=pb(chi,h0);theta=pb(psi0,h0)
 ck('CF1 zero-mass secondary',psi0==-p1);ck('CF1 zero-mass tertiary',theta==p0);ck('CF1 chain terminates',pb(theta,h0)==0)
 cons=phi+[psi0,theta];D0=s.Matrix(5,5,lambda i,j:pb(cons[i],cons[j]));ck('CF1 zero-mass constraint rank2',D0.rank()==2)
 for i,f in enumerate([chi,psi0,theta]):ck('CF1 first-class combination '+str(i),all(pb(f,g)==0 for g in cons))
 ck('CF1 second-class pair',pb(phi[1],phi[2])==2*q*w)
 ck('CF1 all five independent',s.Matrix(cons).jacobian(zs+ps).rank()==5)
 # Gauge-chain calibration: G=e'' chi+e' p1+e p0; time derivative plus bracket is primary.
 e,ed,edd,eddd=s.symbols('e ed edd eddd');gen=edd*chi+ed*p1+e*p0
 ck('CF1 gauge-chain identity',s.simplify(pb(gen,h0)+eddd*chi+edd*p1+ed*p0-eddd*chi)==0)
 # Direct Lagrangian variation: delta z2=e'', delta y=-e''/(2q).
 vx,vy,vz2=s.symbols('vx vy vz2');lag0=w*x*vz2+q*w*(x*vy-y*vx)
 dl=s.diff(lag0,y)*(-edd/(2*q))+s.diff(lag0,vy)*(-eddd/(2*q))+s.diff(lag0,vz2)*eddd
 ck('CF1 massless variation boundary',s.expand(dl-w*(vx*edd+x*eddd)/2)==0)
 mass=kap*w*(x*x-q*y*y)/2
 ck('CF1 mass breaks this gauge chain',s.simplify(s.diff(mass,y)*(-edd/(2*q))-kap*w*y*edd/2)==0)
 # Independence of constraints and bracket ranks suffice for the finite control count; no parent gauge claim.
 out['CF1']={'massive':{'constraints':4,'second_class':4,'canonical_dof':3},'zero_mass':{'constraints':5,'first_class':3,'second_class':2,'canonical_dof':1},'scope':'Highest-mixed plus mass coefficient action only; omitted lower/direct-metric terms not classified.'}
 # CF2: selecting trace as time leaves other negative-square derivatives.
 eta,ds,vs=toy_data();a=algebra(eta+ds);d=a['d'];I={(j,j):a['I']for j in range(d+1)}
 comp,sc=a['comp'],a['opscale'];N={j:a['inv'](a['raw'](j))for j in range(d)}
 ck('CF2 original time normalization',N[0]==I);tr=d-1;invNt=sc(N[tr],a['signs'][tr]);ck('CF2 trace inverse',comp(invNt,N[tr])==I)
 squares={}
 for j in range(d):
  if j==tr:continue
  Z=comp(invNt,N[j]);sq=F(-a['signs'][tr],a['signs'][j]);ck('CF2 trace-time square '+str(j),comp(Z,Z)==sc(I,sq));squares[str(j)]=str(sq)
 ck('CF2 negatives remain',sum(F(v)<0 for v in squares.values())==3)
 fullsigns=[-1,1,1,1,2,2,2,2,6,12,-2,-2,-2,-4]
 out['CF2']={'toy_trace_time_squares':squares,'toy_negative_remaining':3,'K95_negative_remaining':sum(F(-fullsigns[-1],v)<0 for v in fullsigns[:-1]),'scope':'Frozen principal time reselection; no lower/action/domain transport.'}
 ck('CF2 K95 inertia control',out['CF2']['K95_negative_remaining']==4)
 # CF3: vary trace reversal; the traceless time-space block does not change.
 lam=s.symbols('lam',real=True);results={}
 for n in [3,4]:
  g=s.diag(-1,*([1]*(n-1)));basis=[]
  for i in range(n):
   for j in range(i,n):
    H=s.zeros(n);H[i,j]=H[j,i]=1;basis.append(H)
  def K(H,J):return s.trace(g*H*g*J)-lam*s.trace(g*H)*s.trace(g*J)
  gram=s.Matrix(len(basis),len(basis),lambda i,j:K(basis[i],basis[j]));ck('CF3 trace norm '+str(n),s.expand(K(g,g))==n-lam*n*n)
  def inertia(A):
   ev=A.eigenvals();return [sum(mult for val,mult in ev.items()if val>0),sum(mult for val,mult in ev.items()if val<0),sum(mult for val,mult in ev.items()if val==0)]
  results[str(n)]={'plain':inertia(gram.subs(lam,0)),'held':inertia(gram.subs(lam,F(1,2))),'degenerate':inertia(gram.subs(lam,F(1,n)))}
  ck('CF3 one trace sign change '+str(n),results[str(n)]['plain'][1]==n-1 and results[str(n)]['held'][1]==n)
  ck('CF3 degeneracy only trace '+str(n),results[str(n)]['degenerate'][2]==1)
  for j in range(1,n):
   H=s.zeros(n);H[0,j]=H[j,0]=1;ck('CF3 tilt remains negative '+str(n)+','+str(j),K(H,H)==-2)
  # A traceless diagonal and off-diagonal calibration are orthogonal to trace.
  Z=s.zeros(n);Z[0,0]=Z[1,1]=1;ck('CF3 trace-traceless orthogonal '+str(n),K(g,Z)==0)
 out['CF3']={'fiber_inertia':results,'scope':'Counterfactual trace coefficient only; not source-selected alternative.'}
 # CF4: principal negative direction on its exact two-mode normal form.
 eps,nu,gamma,rate=s.symbols('eps nu gamma rate',positive=True);J=s.Matrix([[0,-1],[1,0]]);ck('CF4 calibration negative square',J*J==-s.eye(2))
 A=-s.I*eps*nu*J-gamma*s.eye(2);r=s.symbols('r');ck('CF4 growth polynomial',s.expand(A.charpoly(r).as_expr()-((r+gamma)**2-eps**2*nu**2))==0)
 ck('CF4 arbitrary prescribed growth',s.simplify((eps*nu-gamma).subs(nu,(rate+gamma)/eps))==rate)
 ck('CF4 exact zero decoupling',A.subs(eps,0)==-gamma*s.eye(2))
 # Native toy N6 has square -I/2; normal wave number therefore divided by sqrt2.
 ck('CF4 native negative square',comp(N[6],N[6])==sc(I,F(-1,2)))
 out['CF4']={'max_real_part':'epsilon*abs(eta)/sqrt(2)-gamma for native toy tilt N6','fixed_bandwidth_condition':'gamma >= epsilon*Lambda/sqrt(2)','unbounded_frequency':'unbounded growth at every epsilon>0 and finite gamma','scope':'Frozen principal control plus scalar damping; not actual dissipation or a native bandlimit.'}
 # CF5: future forcing plus terminal hidden condition; initial-dual current tested both fixed and reselected.
 r0,T,tm,f=s.symbols('r0 T tm f',positive=True);tt=s.symbols('tt',real=True)
 integral=s.integrate(s.exp(-r0*tt)*f,(tt,tm,T));hinit=-integral
 ck('CF5 future selected initial hidden component',s.simplify(hinit+f*(s.exp(-r0*tm)-s.exp(-r0*T))/r0)==0)
 U=s.Matrix([[1,0],[s.exp(r0*T)*integral,s.exp(r0*T)]]);Jfuture=s.Matrix([1,hinit]);M=s.Matrix([[1,0]]);C=s.Matrix([[0,1],[0,0]])
 ck('CF5 terminal condition',s.simplify((U*Jfuture)[1])==0)
 ck('CF5 initial insertion equals selected hidden data',(M*C*Jfuture)[0]==hinit)
 past=s.symbols('past',positive=True);Up=s.diag(1,s.exp(r0*past));Jfixed=s.Matrix([1,s.symbols('hfixed')]);jp=(M*Up.inv()*C*Up*Jfixed)[0]
 ck('CF5 fixed past is future insensitive',s.diff(jp,f)==0)
 jselected=(M*Up.inv()*C*Up*Jfuture)[0]
 ck('CF5 reselected data sensitivity',s.simplify(s.diff(jselected,f)+s.exp(r0*past)*(s.exp(-r0*tm)-s.exp(-r0*T))/r0)==0)
 ck('CF5 explicit nonzero earlier difference',s.simplify(jselected.subs({r0:1,tm:1,T:2,past:F(1,2),f:1}))!=0)
 out['CF5']={'fixed_initial_data':'future insensitive','future_selected_hidden_initial_data':'earlier insertion changes by -exp(r*t)*f*(exp(-r*tm)-exp(-r*T))/r','native_status':'UNDETERMINED: actual coupled admitted intervention map absent','scope':'Two-coordinate coefficient comparator; changing future selection changes past initial data, not a signalling experiment.'}
 deps=['tests/program-focus/positivity_defect_harness.py','tests/program-focus/physical_state_constraints_probe.py','explorations/conditional-build/physical-state-constraints-2026-12-03.md','explorations/conditional-build/ctp-initial-dual-current-2026-12-01.md','explorations/conditional-build/eve-causal-fg-2026-12-03.md']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'results':out,'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks'],'results':d['results']}))
