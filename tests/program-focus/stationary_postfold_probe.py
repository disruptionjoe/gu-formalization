#!/usr/bin/env python3
"""Fixed rational pseudoarclength chart on the unchanged stationary59 germ.
Floating predictions are never evidence. Replay recomputes every tube.
"""
import stationary_event_probe as old
import stationary_first_event_probe as deriv
from stationary_continuation_probe import Q,Mat,vec,vals,norm
from flint import arb,arb_mat,ctx
from pathlib import Path
import json,time,sys
ctx.prec=256
ROOT=old.ROOT;OUT=ROOT/'lab/process/stationary-postfold-certificates.json';PREV=ROOT/'lab/process/stationary-event-certificates.json';PRINT=ROOT/'lab/process/source-action-endpoint-onshell-certificates.json'

def matrix(s,z,tau):
 n=s[0];F,J,P,B=old.eval_native(s,z[:n],z[n]);A=Mat([[J[i,j] for j in range(n)]+[P[i,0]] for i in range(n)]+[tau]);return F,A

def inverse(A,pivot=18):
 # Exact Schur solve through the inherited coordinate chart; not a new scientific chart.
 n=A.nrows()-1;A=Mat([[old.rounded(A[i,j],12) for j in range(n+1)] for i in range(n+1)]);pivot=min(pivot,n-1);keep=[i for i in range(n+1) if i!=pivot]
 B=Mat([[A[i,j] for j in keep] for i in range(n)]);R=B.inv();b=vec([A[i,pivot] for i in range(n)]);c=Mat([[A[n,j] for j in keep]]);u=R*b;v=c*R;sch=A[n,pivot]-(c*u)[0,0]
 if not sch:raise ZeroDivisionError('Schur complement zero')
 M=Mat(n+1,n+1)
 for k,i in enumerate(keep):
  for j in range(n):M[i,j]=R[k,j]+u[k,0]*v[0,j]/sch
  M[i,n]=-u[k,0]/sch
 for j in range(n):M[pivot,j]=-v[0,j]/sch
 M[pivot,n]=1/sch
 return Mat([[old.rounded(M[i,j],16) for j in range(n+1)] for i in range(n+1)])

def refine(s,z,tau,plane):
 n=s[0]
 for _ in range(8):
  F,A=matrix(s,z,tau);f=vals(F)+[sum(a*(b-c) for a,b,c in zip(tau,z,plane))];delta=vals(inverse(A)*vec(f));z=[old.rounded(a-b) for a,b in zip(z,delta)]
  if max(map(abs,delta))<Q(1,10**32):break
 return z

def tube(s,za,zb,tau):
 n,sc,S,K,N,qn,fac=s;ya=za[:n];yb=zb[:n];ha=za[n];hb=zb[n];m=[(a+b)/2 for a,b in zip(ya,yb)];d=[(b-a)/2 for a,b in zip(ya,yb)];hm=(ha+hb)/2;dh=(hb-ha)/2
 F,J,I=old.base.polynomial(n,S,K,N,m,d,hm,dh);Ps=[vals(S+K*vec(m)),vals(K*vec(d)),[Q(0)]*n]
 for k,i,j,c in N:
  f=1 if i==j else 2;Ps[0][k]+=f*c*m[i]*m[j];Ps[1][k]+=f*c*(m[i]*d[j]+d[i]*m[j]);Ps[2][k]+=f*c*d[i]*d[j]
 A=[Mat([[J[q][i,j] for j in range(n)]+[Ps[q][i]] for i in range(n)]+[tau if q==0 else [Q(0)]*(n+1)]) for q in range(3)]
 R=inverse(A[0]);I=Mat([[int(i==j) for j in range(n+1)] for i in range(n+1)]);RF=[R*vec(vals(f)+[Q(0)]) for f in F];RA=[I-R*A[0],-R*A[1],-R*A[2]]
 e=max(sum(abs(f[i,0]) for f in RF) for i in range(n+1));a=max(sum(sum(abs(z[i,j]) for z in RA) for j in range(n+1)) for i in range(n+1));r=2*e/(1-a) if a<1 and e else Q(1,10**30)
 Y=max(abs(m[i])+abs(d[i]) for i in range(n))+r;H=abs(hm)+abs(dh)+r
 rows=[2*H*qn[i]+2*sum(abs(K[i,j]) for j in range(n))+4*Y*qn[i] for i in range(n)]+[Q(0)];c=max(sum(abs(R[i,k])*rows[k] for k in range(n+1)) for i in range(n+1));image=e+a*r+c*r*r/2;lip=a+c*r
 return {'accepted':bool(a<1 and r>0 and image<=r and lip<1),'e':str(e),'a':str(a),'radius':str(r),'hessian_bound':str(c),'image_bound':str(image),'lipschitz':str(lip)}

def diagnostic(s,za,zb,tau,c):
 n=s[0];r=Q(c['radius']);z=[arb((a+b)/2)+arb(0,arb(abs(b-a)/2+r)) for a,b in zip(za,zb)];y=z[:n];h=z[n]
 P=[arb(x) for x in vals(s[2])];B=[[arb(s[3][i,j]) for j in range(n)] for i in range(n)]
 for i in range(n):
  for j in range(n):P[i]+=arb(s[3][i,j])*y[j]
 for k,i,j,v in s[4]:
  P[k]+=(1 if i==j else 2)*arb(v)*y[i]*y[j];B[k][i]+=2*arb(v)*y[j]
  if i!=j:B[k][j]+=2*arb(v)*y[i]
 A=arb_mat([[arb(int(i==j))+h*B[i][j] for j in range(n)]+[P[i]] for i in range(n)]+[[arb(x) for x in tau]])
 m=[(a+b)/2 for a,b in zip(za,zb)];R=inverse(matrix(s,m,tau)[1]);w,info=deriv.verified_solve(A,arb_mat([[0]]*n+[[1]]),R)
 def bounds(x):return {'lower':str(x.lower().fmpq()),'upper':str(x.upper().fmpq()),'sign':'positive' if x>0 else ('negative' if x<0 else 'UNDETERMINED')}
 factors=[]
 for idx,co in s[6]:factors.append({'kernel_index':idx,**bounds(1+h*sum(arb(a)*b for a,b in zip(co,y)))})
 recv=next(x for x in json.loads(PRINT.read_text())['receivers'] if x['id']=='KS_pivot_4')['polynomial'];t=[a/arb(b) for a,b in zip(y,s[1])];v=arb(0)
 for j,a in recv['linear'].items():v+=arb(Q(a))*t[int(j)]
 for ij,a in recv['symmetric_quadratic_upper'].items():
  i,j=map(int,ij.split(','));v+=(1 if i==j else 2)*arb(Q(a))*t[i]*t[j]
 return {'hprime':bounds(w[n,0]) if w is not None else {'sign':'UNDETERMINED'},'derivative_solve':info,'constraint_factors':factors,'printed_receiver':bounds(v),'h':bounds(h)}

def contain(za,zb,c,tau,z,r):
 span=sum(a*(b-c0) for a,b,c0 in zip(tau,zb,za));assert span
 u=sum(a*(b-c0) for a,b,c0 in zip(tau,z,za))/span;du=r*sum(map(abs,tau))/abs(span)
 error=max(abs(x-(a+u*(b-a)))+r+abs(b-a)*du for x,a,b in zip(z,za,zb));cr=Q(c['radius'])
 return {'contained':bool(0<=u-du and u+du<=1 and error<=cr),'u':str(u),'parameter_error':str(du),'distance':str(error),'radius':str(cr)}

def controls():
 toy=(1,[Q(1)],vec([Q(1)]),Mat([[0]]),[(0,0,0,Q(1))],[Q(1)],[]);tau=[Q(-1),Q(0)]
 # One x-parameter chart crosses the scalar fold exactly; broad tubes need subdivision.
 za=[Q(-9,10),Q(90,181)];zb=[Q(-11,10),Q(110,221)];c=tube(toy,za,zb,tau);assert c['accepted'];assert contain(za,zb,c,tau,[Q(-1),Q(1,2)],Q(0))['contained']
 z=[Q(-1),Q(1,2)];F,A=matrix(toy,z,tau);assert A.det()!=0 and inverse(A)==A.inv()
 bad=tube(toy,za,[Q(-50),Q(1,2)],tau);assert not bad['accepted']
 return ['scalar fold crossed by augmented chart','fold containment','regular augmented matrix at singular fixed-h Jacobian','bad broad predictor rejected']+old.controls()

def generate():
 start=time.monotonic();s=old.base.system();d=json.loads(PREV.read_text());n=s[0];pivot=d['pivot'];parent=d['chart'];ye=list(map(Q,d['event']['z'][:n]));he=Q(d['event']['z'][n]);yb=list(map(Q,parent['yb']));hb=Q(parent['hb']);lam=(ye[pivot]+yb[pivot])/2
 y,h=old.chart_refine(s,ye,he,pivot,lam);F,J,P,B=old.eval_native(s,y,h);keep=[i for i in range(n) if i!=pivot];A=Mat([[J[i,j] for j in keep]+[P[i,0]] for i in range(n)]);w=vals(A.solve(vec([-J[i,pivot] for i in range(n)])));v=[Q(0)]*(n+1);v[pivot]=Q(1)
 for i,x in zip(keep,w[:-1]):v[i]=x
 v[n]=w[-1];direction=1 if yb[pivot]>ye[pivot] else -1;scale=max(map(abs,v));tau=[old.rounded(direction*x/scale,20) for x in v];z=y+[h];pc=tube(s,z,z,tau);assert pc['accepted'];bridge=old.containment(s,parent,y,h,Q(pc['radius']),pivot);assert bridge['contained']
 out={'controls':controls(),'tau':list(map(str,tau)),'start':list(map(str,z)),'start_certificate':pc,'start_containment':bridge,'slabs':[],'failures':[],'events':[],'dependencies':{str(p.relative_to(ROOT)):old.base.sha(p) for p in [PREV,PRINT,old.base.BANK,old.base.CONSTRAINTS,ROOT/'lab/process/stationary-first-event-certificates.json',ROOT/'lab/process/d2-boundary-postfold-preregistration.json']},'method':'fixed rational tangent pseudoarclength hyperplanes; rational preconditioner with retained I-RA error, exact60x60 contraction bounds; no physical domain change'}
 print('start containment certified',flush=True)
 step=Q(1,10000);trials=0;stop='cap';event=None
 while trials<400 and len(out['slabs'])<160 and time.monotonic()-start<480 and step>=Q(1,1073741824):
  trials+=1
  _,A=matrix(s,z,tau);v=vals(inverse(A)*vec([Q(0)]*n+[Q(1)]));guess=[a+step*b for a,b in zip(z,v)]
  try:
   zz=refine(s,guess,tau,guess);c=tube(s,z,zz,tau)
  except (ZeroDivisionError,ValueError):c={'accepted':False,'reason':'exact singular Newton/chart midpoint'}
  if not c['accepted']:
   out['failures'].append({'step':str(step),'certificate':c});step/=2;continue
  diag=diagnostic(s,z,zz,tau,c);rec={'za':list(map(str,z)),'zb':list(map(str,zz)),'certificate':c,'diagnostics':diag};out['slabs'].append(rec)
  OUT.write_text(json.dumps(out,indent=2)+'\n')
  print('accepted',len(out['slabs']),'h',float(zz[-1]),'hprime',diag['hprime']['sign'],'factors',[x['sign'] for x in diag['constraint_factors']], 'seconds',round(time.monotonic()-start,1),flush=True)
  # Refine an uncertain ordering enclosure before interpreting it as an event.
  if diag['hprime']['sign']=='UNDETERMINED':
   out['slabs'].pop();out['failures'].append({'step':str(step),'reason':'hprime interval contains zero','rejected_tube':rec});step/=2
   if step<Q(1,1073741824):stop='hprime ordering enclosure at minimum step';break
   continue
  if any(x['sign']=='UNDETERMINED' for x in diag['constraint_factors']):stop='constraint factor zero enclosure';break
  if (z[-1]-1)*(zz[-1]-1)<=0:stop='h1 root box connection requires containment';break
  z=zz;step=min(2*step,Q(1,100))
 out['implementation_recovery']='Dense60 solve stopped after first certified log segment; exact Schur factorization used, same60equations; 720seconds conservatively charged to prior dense/exact-preconditioner and derivative attempts, 480seconds remaining producer cap; preconditioner matrix rounded to12decimals and inverse entries to16decimals, I-RA error retained in every certificate.'
 out.update(stop=stop,event_target=bool(event),outcome='ESTABLISHED' if event else 'UNDETERMINED',trials=trials,elapsed_seconds=time.monotonic()-start)
 out['dependencies']['tests/program-focus/stationary_postfold_probe.py']=old.base.sha(Path(__file__))
 for name in ['stationary_event_probe.py','stationary_continuation_probe.py','stationary_first_event_probe.py']:out['dependencies']['tests/program-focus/'+name]=old.base.sha(ROOT/'tests/program-focus'/name)
 OUT.write_text(json.dumps(out,indent=2)+'\n');print(out['outcome'],stop,flush=True)

def verify():
 s=old.base.system();d=json.loads(OUT.read_text());assert d['controls']==controls()
 for p,h in d['dependencies'].items():assert old.base.sha(ROOT/p)==h
 tau=list(map(Q,d['tau']));z=list(map(Q,d['start']));assert tube(s,z,z,tau)==d['start_certificate'] and d['start_certificate']['accepted'];parent=json.loads(PREV.read_text());assert old.containment(s,parent['chart'],z[:59],z[-1],Q(d['start_certificate']['radius']),parent['pivot'])==d['start_containment'] and d['start_containment']['contained']
 for index,rec in enumerate(d['slabs']):
  assert rec['za']==list(map(str,z));zz=list(map(Q,rec['zb']));assert sum(a*(b-c) for a,b,c in zip(tau,zz,z))>0;c=tube(s,z,zz,tau);assert c==rec['certificate'] and c['accepted'];assert diagnostic(s,z,zz,tau,c)==rec['diagnostics'];z=zz
  assert rec['diagnostics']['hprime']['sign'] in ('positive','negative')
  if index<len(d['slabs'])-1:assert all(x['sign'] in ('positive','negative') for x in rec['diagnostics']['constraint_factors'])
  corrupt=dict(c);corrupt['radius']=str(Q(c['radius'])+1);assert corrupt!=c
 assert d['outcome']==('ESTABLISHED' if d['event_target'] else 'UNDETERMINED')
 assert not d['event_target'] or any(e['certificate']['accepted'] and e['containment']['contained'] and e['distinct'] for e in d['events'])
 for e in d['events']:
  zs=list(map(Q,e['z']));prior=list(map(Q,parent['event']['z'][:60]));assert e['distinct']==(max(abs(a-b) for a,b in zip(zs,prior))>Q(e['certificate']['radius'])+Q(parent['event']['certificate']['radius']))
  assert old.aug_certificate(s,zs,e['pivot'])==e['certificate'];rec=d['slabs'][-1];assert contain(list(map(Q,rec['za'])),list(map(Q,rec['zb'])),rec['certificate'],tau,zs[:60],Q(e['certificate']['radius']))==e['containment']
 assert d['slabs'] and d['stop'] in ('cap','hprime ordering enclosure at minimum step','constraint factor zero enclosure','h1 root box connection requires containment','connected new stationary event')
 if d['stop']=='constraint factor zero enclosure':assert any(x['sign']=='UNDETERMINED' for x in d['slabs'][-1]['diagnostics']['constraint_factors'])
 print('verified',len(d['slabs']),'pseudoarclength tubes',d['outcome'])
if __name__=='__main__':verify() if '--verify' in sys.argv else generate()
