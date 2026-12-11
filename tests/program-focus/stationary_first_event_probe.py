#!/usr/bin/env python3
"""Centered verified derivative solves on the owned stationary59 chart."""
import stationary_event_probe as old
from stationary_event_probe import Q,Mat,vec,vals
from flint import arb,arb_mat,ctx
from pathlib import Path
import json,sys,time,signal
ROOT=old.ROOT;OUT=ROOT/'lab/process/stationary-first-event-certificates.json';PREV=ROOT/'lab/process/stationary-event-certificates.json'
sys.set_int_max_str_digits(0);ctx.prec=256

def upper(x):return x.abs_upper().fmpq()
def am(A):return arb_mat([[arb(A[i,j]) for j in range(A.ncols())] for i in range(A.nrows())])
def verified_solve(A,b,R,steps=20):
 n=A.nrows();RA=am(R);M=arb_mat([[int(i==j) for j in range(n)] for i in range(n)])-RA*A
 q=max(sum(upper(M[i,j]) for j in range(n)) for i in range(n))
 if q>=1:return None,{'status':'UNDETERMINED contraction','q':str(q)}
 bm=Mat([[b[i,0].mid().fmpq()] for i in range(n)]);w0=am(R*bm);d=RA*(b-A*w0);e=max(upper(d[i,0]) for i in range(n));rad=e/(1-q)
 X=arb_mat([[w0[i,0]+arb(0,arb(rad))] for i in range(n)])
 for _ in range(steps):
  Y=w0+d+M*(X-w0)
  X=arb_mat([[X[i,0].intersection(Y[i,0])] for i in range(n)])
 return X,{'status':'ESTABLISHED','q':str(q),'initial_error_radius':str(rad),'iterations':steps}

def coefficients(s,c,pivot):
 n=s[0];keep=[i for i in range(n) if i!=pivot];ya=list(map(Q,c['ya']));yb=list(map(Q,c['yb']));ha=Q(c['ha']);hb=Q(c['hb']);r=Q(c['certificate']['radius']);m=[(a+b)/2 for a,b in zip(ya,yb)];hm=(ha+hb)/2
 y=[arb(m[i])+arb(0,arb(abs(yb[i]-ya[i])/2+(0 if i==pivot else r))) for i in range(n)];h=arb(hm)+arb(0,arb(abs(hb-ha)/2+r))
 P=[arb(v) for v in vals(s[2])];B=[[arb(s[3][i,j]) for j in range(n)] for i in range(n)]
 for i in range(n):
  for j in range(n):P[i]+=arb(s[3][i,j])*y[j]
 for k,i,j,c0 in s[4]:
  c0=arb(c0);P[k]+=(1 if i==j else 2)*c0*y[i]*y[j];B[k][i]+=2*c0*y[j]
  if i!=j:B[k][j]+=2*c0*y[i]
 J=[[arb(int(i==j))+h*B[i][j] for j in range(n)] for i in range(n)];A=arb_mat([[J[i][j] for j in keep]+[P[i]] for i in range(n)])
 _,Jm,Pm,_=old.eval_native(s,m,hm);Ac=Mat([[Jm[i,j] for j in keep]+[Pm[i,0]] for i in range(n)]);R=Ac.inv()
 return n,keep,h,B,J,A,R

def curvature(s,c,pivot):
 n,keep,h,B,J,A,R=coefficients(s,c,pivot);w,one=verified_solve(A,arb_mat([[-J[i][pivot]] for i in range(n)]),R)
 if w is None:return {'status':'UNDETERMINED first derivative','first':one}
 yp=[arb(0)]*n;yp[pivot]=arb(1)
 for k,j in enumerate(keep):yp[j]=w[k,0]
 hp=w[n-1,0];rhs=[-2*hp*sum(B[i][j]*yp[j] for j in range(n)) for i in range(n)]
 for k,i,j,c0 in s[4]:rhs[k]-=2*h*(1 if i==j else 2)*arb(c0)*yp[i]*yp[j]
 two,info=verified_solve(A,arb_mat([[v] for v in rhs]),R)
 if two is None:return {'status':'UNDETERMINED second derivative','first':one,'second':info}
 hpp=two[n-1,0];lo=hpp.lower().fmpq();hi=hpp.upper().fmpq();return {'status':'negative' if hi<0 else ('positive' if lo>0 else 'UNDETERMINED sign'),'hprime':str(hp),'hsecond':str(hpp),'hsecond_lower':str(lo),'hsecond_upper':str(hi),'first':one,'second':info}

def controls():
 names=[]
 # Exact derivative equations for F=x+h*(1+x*x) at x=-1,h=1/2.
 for sign in (1,-1):
  A=arb_mat([[2*sign]]);R=Mat([[Q(sign,2)]]);first,_=verified_solve(A,arb_mat([[0]]),R);second,_=verified_solve(A,arb_mat([[-sign]]),R)
  assert first[0,0].contains(0) and second[0,0].contains(Q(-1,2));names.append('scalar fold derivative '+str(sign))
 X,_=verified_solve(arb_mat([[1]]),arb_mat([[2]]),Mat([[1]]));assert X[0,0].contains(2);names.append('exact solve')
 X,info=verified_solve(arb_mat([[arb(0,1)]]),arb_mat([[1]]),Mat([[1]]));assert X is None;names.append('uncertain singular solve rejected')
 # Opposite curvature test on the same scalar solve, not a native model.
 X,_=verified_solve(arb_mat([[2]]),arb_mat([[1]]),Mat([[Q(1,2)]]));assert X[0,0]>0;names.append('positive curvature control')
 # Exercise the complete native derivative assembly, including its mixed term.
 for sign,x,h,expected in [(1,Q(-1),Q(1,2),Q(-1,2)),(1,Q(-1,2),Q(2,5),Q(-176,125)),(-1,Q(-1),Q(-1,2),Q(1,2))]:
  toy=(1,[Q(1)],vec([Q(sign)]),Mat([[0]]),[(0,0,0,Q(sign))],[Q(1)],[])
  c={'ya':[str(x)],'yb':[str(x)],'ha':str(h),'hb':str(h),'certificate':{'radius':'0'}}
  cv=curvature(toy,c,0);assert Q(cv['hsecond_lower'])<=expected<=Q(cv['hsecond_upper']);assert cv['status']==('negative' if expected<0 else 'positive');names.append('end-to-end scalar curvature '+str((sign,x)))
 return names

def coverage(patches,parent,pivot):
 if not patches or patches[0]['ya']!=parent['ya'] or patches[0]['ha']!=parent['ha'] or patches[-1]['yb']!=parent['yb'] or patches[-1]['hb']!=parent['hb']:return False
 direction=Q(parent['yb'][pivot])-Q(parent['ya'][pivot]);assert direction
 for i,c in enumerate(patches):
  if (Q(c['yb'][pivot])-Q(c['ya'][pivot]))*direction<=0:return False
  if i and (c['ya']!=patches[i-1]['yb'] or c['ha']!=patches[i-1]['hb']):return False
  if not c['certificate']['accepted'] or not c['parent_containment']['contained']:return False
 return True

def generate():
 start=time.monotonic();s=old.base.system();d=json.loads(PREV.read_text());parent=d['chart'];pivot=d['pivot'];out={'controls':controls()+old.controls(),'previous_sha256':old.base.sha(PREV),'bank_sha256':old.base.sha(old.base.BANK),'trials':[],'method':'exact midpoint preconditioner; outward Arb residual contraction;20intersections;256bits'}
 known={x['count']:x['patches'] for x in d['curvature_subdivisions']};known[1]=[parent];pa=list(map(Q,parent['ya']));pb=list(map(Q,parent['yb']));ha=Q(parent['ha']);hb=Q(parent['hb'])
 for count in (1,2,4,8,16,32,64,128):
  if count in known:patches=json.loads(json.dumps(known[count]))
  else:
   nodes=[(pa,ha)]
   for k in range(1,count):
    u=Q(k,count);y=[a+u*(b-a) for a,b in zip(pa,pb)];hh=ha+u*(hb-ha);nodes.append(old.chart_refine(s,y,hh,pivot,y[pivot]))
   nodes.append((pb,hb));patches=[]
   for (ya,h0),(yb,h1) in zip(nodes,nodes[1:]):
    c={'ya':list(map(str,ya)),'ha':str(h0),'yb':list(map(str,yb)),'hb':str(h1)};c['certificate']=old.chart_tube(s,ya,h0,yb,h1,pivot);patches.append(c)
  for i,c in enumerate(patches):
   c['parent_containment']=old.chart_inside(c,parent,pivot);c['centered_curvature']=curvature(s,c,pivot) if c['certificate']['accepted'] and c['parent_containment']['contained'] else {'status':'UNDETERMINED tube'}
   print(count,i,c['centered_curvature']['status'],c['centered_curvature'].get('hsecond',''),flush=True)
  covered=coverage(patches,parent,pivot);signs={c['centered_curvature']['status'] for c in patches};good=covered and signs in ({'negative'},{'positive'});out['trials'].append({'count':count,'patches':patches,'coverage':covered,'uniform_sign':next(iter(signs)) if good else None})
  if good:break
 out['outcome']='ESTABLISHED' if out['trials'][-1]['uniform_sign'] else 'UNDETERMINED';out['elapsed_seconds']=time.monotonic()-start
 out['dependencies']={p:old.base.sha(ROOT/p) for p in ['tests/program-focus/stationary_first_event_probe.py','tests/program-focus/stationary_event_probe.py','tests/program-focus/stationary_continuation_probe.py','lab/process/stationary-first-event-preregistration.json']};OUT.write_text(json.dumps(out,indent=2)+'\n')
 return out

def verify():
 s=old.base.system();d=json.loads(PREV.read_text());out=json.loads(OUT.read_text());assert out['previous_sha256']==old.base.sha(PREV) and out['bank_sha256']==old.base.sha(old.base.BANK);assert out['controls']==controls()+old.controls();pivot=d['pivot'];parent=d['chart']
 for p,h in out['dependencies'].items():assert h==old.base.sha(ROOT/p)
 assert d['connection_status']=='ESTABLISHED' and d['event_in_chart']['contained'] and d['anchor_in_chart']['contained']
 # Recheck the reused chart and augmented event anchors; prior fixed-h chain is hash-pinned/replayed by its owner.
 z=list(map(Q,d['event']['z']));assert old.aug_certificate(s,z,pivot)==d['event']['certificate']
 for trial in out['trials']:
  assert len(trial['patches'])==trial['count'];patches=trial['patches']
  for c in patches:
   cc=old.chart_tube(s,list(map(Q,c['ya'])),Q(c['ha']),list(map(Q,c['yb'])),Q(c['hb']),pivot);assert cc==c['certificate'] and cc['accepted'];assert old.chart_inside(c,parent,pivot)==c['parent_containment'];cv=curvature(s,c,pivot);assert cv==c['centered_curvature']
   corrupted=dict(cv);corrupted['hsecond_upper']='0';assert corrupted!=cv
  assert coverage(patches,parent,pivot)==trial['coverage'];signs={c['centered_curvature']['status'] for c in patches};assert trial['uniform_sign']==(next(iter(signs)) if trial['coverage'] and signs in ({'negative'},{'positive'}) else None)
  corrupt=json.loads(json.dumps(patches));corrupt[0]['ya'][pivot]=str(Q(corrupt[0]['ya'][pivot])+1);assert not coverage(corrupt,parent,pivot)
 assert (out['outcome']=='ESTABLISHED')==bool(out['trials'][-1]['uniform_sign']);print('verified',out['outcome'],[x['count'] for x in out['trials']])
if __name__=='__main__':
 signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('1200second cap')));signal.alarm(1200)
 if '--verify' in sys.argv:verify()
 else:print(generate()['outcome'])
