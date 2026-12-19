"""Exact variational-elimination controls and a native surviving-face flux witness.
Scalar action is a verification control, not a new GU candidate.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
from shiab_graded_derivation_probe import prod,add,scale,wedge
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,v):
  assert v,name
  checks.append(name)
 def zero(name,v):ck(name,s.cancel(s.expand(v))==0)
 t,y=s.symbols('t y',real=True)
 p,r,q=[s.Function(z)(t,y)for z in ['p','r','q']]
 a=2+t*t+y*y;b=1+t*y;d=1+y
 T=b*s.diff(r,y)+d*s.diff(p,t,2);Q=-T/a
 L=a*q*q/2+q*T+s.diff(r,t)**2/2+s.diff(p,t,2)**2/2
 red=s.diff(r,t)**2/2+s.diff(p,t,2)**2/2-T*T/(2*a)
 def euler(L,f):return s.diff(L,f)-s.diff(s.diff(L,s.diff(f,t)),t)-s.diff(s.diff(L,s.diff(f,y)),y)+s.diff(s.diff(L,s.diff(f,t,2)),t,2)
 def sub(expr):return expr.subs(q,Q).doit()
 zero('eliminated density exact',sub(L)-red)
 zero('kernel Euler row identity',sub(euler(L,q)))
 for label,f in [('metric-control',p),('image-control',r)]:zero(label+' Euler Schur identity',euler(red,f)-sub(euler(L,f)))
 # The native proof keeps actual higher jets; this control exposes their role.
 ps=[s.Function('p'+str(i))(t,y)for i in [1,2]];rs=[s.Function('r'+str(i))(t,y)for i in [1,2]]
 qs=[-(b*s.diff(rr,y)+d*s.diff(pp,t,2))/a for pp,rr in zip(ps,rs)]
 As=[s.diff(pp,t,2)+d*qq for pp,qq in zip(ps,qs)]
 omega_t=s.diff(rs[0],t)*rs[1]-s.diff(rs[1],t)*rs[0]+As[0]*s.diff(ps[1],t)-As[1]*s.diff(ps[0],t)-s.diff(As[0],t)*ps[1]+s.diff(As[1],t)*ps[0]
 omega_y=b*(qs[0]*rs[1]-qs[1]*rs[0])
 ep=euler(red,p);er=euler(red,r)
 def on(expr,i):return expr.subs({p:ps[i],r:rs[i]},simultaneous=True).doit()
 green=ps[0]*on(ep,1)+rs[0]*on(er,1)-ps[1]*on(ep,0)-rs[1]*on(er,0)
 zero('reconstructed current Green identity',s.diff(omega_t,t)+s.diff(omega_y,y)-green)
 # Direct reduced density momenta independently recover the pulled-back potential.
 zero('reduced second-jet momentum',s.diff(red,s.diff(p,t,2))-(s.diff(p,t,2)+d*Q))
 zero('reduced tangential momentum',s.diff(red,s.diff(r,y))-b*Q)
 zero('reduced first-time momentum',s.diff(red,s.diff(r,t))-s.diff(r,t))
 ck('inverse derivatives cannot be dropped',s.cancel(s.diff(Q,t)+s.diff(T,t)/a)!=0)
 # Identical zeroth and first normal p traces at t=0, different q trace.
 q0=Q.subs({p:s.Integer(0),r:s.Integer(0)}).doit()
 q1=Q.subs({p:t*t,r:s.Integer(0)}).doit()
 zero('same value control', (t*t).subs(t,0))
 zero('same velocity control',s.diff(t*t,t).subs(t,0))
 ck('second normal metric jet changes reconstructed trace',s.cancel((q1-q0).subs(t,0))!=0)
 # Two polynomial variation directions exhibit the retained face flux.
 pol={ps[0]:t*t,rs[0]:y,ps[1]:t,rs[1]:1+t*y}
 wt=s.cancel(omega_t.subs(pol,simultaneous=True).doit());wy=s.cancel(omega_y.subs(pol,simultaneous=True).doit())
 ck('face current nonzero',wy!=0)
 ck('discarding face flux breaks Green identity',s.cancel(s.diff(wy,y))!=0)
 ck('discarding metric concomitant changes normal current',s.cancel(wt-(s.diff(rs[0],t)*rs[1]-s.diff(rs[1],t)*rs[0]).subs(pol,simultaneous=True).doit())!=0)
 # Native14D orthonormal coefficient current from the owned potential.
 metric=tuple(map(F,[-1]+[1]*9+[-1]*4));full=(1<<14)-1;H={}
 for inds in combinations(range(14),3):
  mask=sum(1<<i for i in inds);co,_=wedge(mask,full^mask)
  for i in inds:co=F(co)/metric[i]
  H[full^mask,mask]=co
 def K(v,j):
  dv=prod({(1<<j,0):F(1)},v,metric)
  return scale(add(prod(H,dv,metric),prod(dv,H,metric)),-1)
 def pair(u,v,j):return prod(u,K(v,j),metric).get((full,0),F())
 def curl(u,v):
  hu=add(prod(H,u,metric),scale(prod(u,H,metric),-1));hv=add(prod(H,v,metric),scale(prod(v,H,metric),-1))
  return scale(add(prod(v,hu,metric),scale(prod(u,hv,metric),-1)),F(1,2))
 qnative={(1,1):F(1)};unative={(1<<5,(1<<4)|(1<<5)):F(1)}
 ck('native q and dual are c-negative real grades',all(c.bit_count()in [1,2]for f,c in qnative|unative))
 ck('native normal kernel input',not K(qnative,0))
 ck('native normal current q-dual zero',pair(unative,qnative,0)==0 and pair(qnative,unative,0)==0)
 val=pair(unative,qnative,4)
 ck('native fibre-tangent current survives',val!=0)
 for j in [0,4]:
  zero('native potential curl orientation '+str(j),prod({(1<<j,0):F(1)},curl(unative,qnative),metric).get((full,0),F())-pair(unative,qnative,j))
  ck('native alternating flux '+str(j),pair(qnative,unative,j)==-pair(unative,qnative,j))
 ck('planted delete-kernel-all-faces false',K(qnative,4)!={})
 deps=['explorations/conditional-build/d2-reduced-symbol-2026-12-16.md','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','explorations/conditional-build/d2-connection-kinetic-2026-12-16.md','explorations/conditional-build/d2-boundary-realization-2026-12-11.md','tests/program-focus/shiab_graded_derivation_probe.py','lab/process/d2-schur-current-preregistration-2026-12-19.json']
 return dict(outcome='ESTABLISHED',check_count=len(checks),checks=checks,native_fibre_flux=str(val),native_normal_flux='0',native_q=[[1,1,'1']],native_u=[[32,48,'1']],scalar_reconstruction=str(Q),scalar_trace_difference=str(s.cancel((q1-q0).subs(t,0))),scalar_omega_t=str(wt),scalar_omega_y=str(wy),scope='Local quadratic-action current pullback under actual algebraic reconstruction; no domain existence or completed physical current.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 out=run();p=ROOT/'lab/process/d2-schur-current-certificates.json'
 if '--write'in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
 if '--verify'in sys.argv:assert json.loads(p.read_text())==out
 print(out['outcome'],out['check_count'],'exact controls; native normal/fibre flux',out['native_normal_flux'],out['native_fibre_flux'])
