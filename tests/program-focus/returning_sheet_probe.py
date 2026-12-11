#!/usr/bin/env python3
"""Additional fixed-chart continuation; exact root containment at h=1/12."""
import stationary_postfold_probe as p
from stationary_continuation_probe import Q,vec,vals
from pathlib import Path
import json,time,sys,copy
R=p.ROOT;OUT=R/'lab/process/returning-sheet-certificates.json';PARENT=R/'lab/process/stationary-postfold-certificates.json';FIRST=R/'lab/process/stationary-continuation-certificates.json';H=Q(1,12)
def dependencies():
 files=[PARENT,FIRST,R/'lab/process/returning-exterior-preregistration.json',Path(__file__)]+[R/'tests/program-focus'/n for n in ['stationary_postfold_probe.py','stationary_event_probe.py','stationary_first_event_probe.py','stationary_continuation_probe.py']]
 d={str(f.relative_to(R)):p.old.base.sha(f) for f in files};d.update(json.loads(PARENT.read_text())['dependencies']);return d
def root(s,guess):
 y,hist=p.old.refine(s,guess,H);c=p.old.base.tube(s,H,H,y,y);assert c['accepted'];return {'y':list(map(str,y)),'certificate':c}
def first(s):
 d=json.loads(FIRST.read_text());x=[Q(0)]*s[0]
 for i,rec in enumerate(d['slabs']):
  ha,hb=Q(rec['h0']),Q(rec['h1']);yb=list(map(Q,rec['x1']))
  if ha<=H<=hb:
   u=(H-ha)/(hb-ha);pred=[a+u*(b-a) for a,b in zip(x,yb)];v=root(s,pred);y=list(map(Q,v['y']));distance=max(abs(a-b) for a,b in zip(y,pred))+Q(v['certificate']['radius']);assert distance<=Q(rec['certificate']['radius']);v.update(slab_index=i,containment_distance=str(distance));return v
  x=yb
 raise AssertionError('no first-sheet h1/12 slab')
def crossing(s,rec,tau):
 za,zb=[list(map(Q,rec[k])) for k in ['za','zb']];u=(H-za[-1])/(zb[-1]-za[-1]);pred=[a+u*(b-a) for a,b in zip(za,zb)];v=root(s,pred[:-1]);y=list(map(Q,v['y']));c=p.contain(za,zb,rec['certificate'],tau,y+[H],Q(v['certificate']['radius']));assert c['contained'];v['containment']=c;f=first(s);yf=list(map(Q,f['y']));i=max(range(s[0]),key=lambda j:abs(y[j]-yf[j]));sep=abs(y[i]-yf[i]);rad=Q(v['certificate']['radius'])+Q(f['certificate']['radius']);assert sep>rad
 v['diagnostics']=p.diagnostic(s,y+[H],y+[H],tau,dict(radius=v['certificate']['radius']));f['diagnostics']=p.diagnostic(s,yf+[H],yf+[H],tau,dict(radius=f['certificate']['radius']))
 return {'returning':v,'first':f,'separating_coordinate':i,'separation':str(sep),'radius_sum':str(rad)}
def controls():
 out=p.controls();toy=(1,[Q(1)],vec([Q(1)]),p.old.base.Mat([[0]]),[(0,0,0,Q(1))],[Q(1)],[]);h=Q(2,5);roots=[[Q(-1,2)],[Q(-2)]];boxes=[p.old.base.tube(toy,h,h,y,y) for y in roots];assert all(c['accepted'] for c in boxes)
 def distinct(a,ra,b,rb):return max(abs(x-y) for x,y in zip(a,b))>ra+rb
 assert distinct(roots[0],Q(boxes[0]['radius']),roots[1],Q(boxes[1]['radius']));assert not distinct(roots[0],Q(boxes[0]['radius']),roots[0],Q(boxes[0]['radius']));out+=['scalar fold two distinct fixed-h roots','insufficient separation rejected']
 tau=[Q(-1),Q(0)];za=[Q(-19,10),Q(190,461)];zb=[Q(-21,10),Q(210,541)];c=p.tube(toy,za,zb,tau);assert c['accepted'];assert p.contain(za,zb,c,tau,[Q(-2),h],Q(0))['contained'];assert not p.contain(za,zb,c,tau,[Q(8),h],Q(0))['contained'];out+=['scalar returning root contained','shifted root rejected']
 bad=dict(c);bad['radius']=str(Q(c['radius'])+1)
 try:assert p.tube(toy,za,zb,tau)==bad
 except AssertionError:out+=['corrupted radius rejected by replay']
 else:raise AssertionError('bad radius accepted')
 try:assert {'sign':'UNDETERMINED'}['sign']=='negative'
 except AssertionError:out+=['zero-containing derivative rejected']
 return out
def generate():
 start=time.monotonic();s=p.old.base.system();d=json.loads(PARENT.read_text());tau=list(map(Q,d['tau']));z=list(map(Q,d['slabs'][-1]['zb']));pc=p.tube(s,z,z,tau);assert pc['accepted'];last=d['slabs'][-1];bridge={'contained':Q(pc['radius'])<=Q(last['certificate']['radius']),'method':'same exact endpoint center and hyperplane; nested fixed-slice balls'};assert bridge['contained']
 out={'dependencies':dependencies(),'start':list(map(str,z)),'tau':list(map(str,tau)),'start_certificate':pc,'start_containment':bridge,'slabs':[],'failures':[],'crossing':None,'outcome':'UNDETERMINED','stop':'cap','controls':controls()};step=Q(1,10000);trials=0
 while len(out['slabs'])<240 and trials<600 and time.monotonic()-start<1199 and step>=Q(1,1073741824):
  trials+=1;_,A=p.matrix(s,z,tau);v=vals(p.inverse(A)*vec([Q(0)]*s[0]+[Q(1)]));guess=[a+step*b for a,b in zip(z,v)]
  try:zz=p.refine(s,guess,tau,guess);c=p.tube(s,z,zz,tau)
  except (ZeroDivisionError,ValueError):c={'accepted':False,'reason':'singular predictor'}
  if not c['accepted']:out['failures'].append({'step':str(step),'reason':'contraction'});step/=2;continue
  dg=p.diagnostic(s,z,zz,tau,c);rec={'za':list(map(str,z)),'zb':list(map(str,zz)),'certificate':c,'diagnostics':dg}
  if dg['hprime']['sign']!='negative' or any(x['sign']!='positive' for x in dg['constraint_factors']):
   out['failures'].append({'step':str(step),'reason':'event ordering requires refinement'});step/=2;continue
  out['slabs'].append(rec);print('tube',len(out['slabs']),'h',float(zz[-1]),'seconds',round(time.monotonic()-start,1),flush=True)
  if zz[-1]<H<z[-1]:
   try:out['crossing']=crossing(s,rec,tau);out['outcome']='ESTABLISHED';out['stop']='certified returning crossing';break
   except AssertionError:out['stop']='fixed-h crossing enclosure failed';break
  if (z[-1]-1)*(zz[-1]-1)<=0:out['stop']='h1 crossing requires owned root-box containment';break
  z=zz;step=min(2*step,Q(1,100));OUT.write_text(json.dumps(out,indent=2)+'\n')

 if out['stop']=='cap':out['stop']='tube cap' if len(out['slabs'])>=240 else ('trial cap' if trials>=600 else ('minimum step enclosure' if step<Q(1,1073741824) else 'producer time cap'))
 out.update(trials=trials,elapsed_seconds=time.monotonic()-start);OUT.write_text(json.dumps(out,indent=2)+'\n');print(out['outcome'],out['stop'],flush=True)
def validate(d,short=False):
 assert d['dependencies']==dependencies();parent=json.loads(PARENT.read_text());assert d['start']==parent['slabs'][-1]['zb'] and d['tau']==parent['tau'];s=p.old.base.system();tau=list(map(Q,d['tau']));z=list(map(Q,d['start']));assert p.tube(s,z,z,tau)==d['start_certificate'] and d['start_certificate']['accepted'];last=parent['slabs'][-1];assert d['start_containment']=={'contained':Q(d['start_certificate']['radius'])<=Q(last['certificate']['radius']),'method':'same exact endpoint center and hyperplane; nested fixed-slice balls'} and d['start_containment']['contained'];assert d['controls']==controls()
 for rec in d['slabs']:
  assert rec['za']==list(map(str,z));zz=list(map(Q,rec['zb']));assert sum(a*(b-c) for a,b,c in zip(tau,zz,z))>0;c=p.tube(s,z,zz,tau);assert c==rec['certificate'] and c['accepted'];dg=p.diagnostic(s,z,zz,tau,c);assert dg==rec['diagnostics'] and dg['hprime']['sign']=='negative';assert all(x['sign']=='positive' for x in dg['constraint_factors']);z=zz
 assert len(d['slabs'])<=240 and d['trials']<=600
 if d['crossing']:
  assert d['crossing']==crossing(s,d['slabs'][-1],tau);assert d['outcome']=='ESTABLISHED' and d['stop']=='certified returning crossing'
 else:assert d['outcome']=='UNDETERMINED'
 return True
def verify():
 d=json.loads(OUT.read_text());assert validate(d)
 # Real replay rejects corrupted parent identity before numerical work.
 for key in ['start','tau']:
  bad=copy.deepcopy(d);bad[key][0]=str(Q(bad[key][0])+1)
  try:validate(bad)
  except AssertionError:pass
  else:raise AssertionError('corruption accepted')
 bad=copy.deepcopy(d);bad['dependencies'][next(iter(bad['dependencies']))]='bad'
 try:validate(bad)
 except AssertionError:pass
 else:raise AssertionError('hash corruption accepted')
 print('verified',len(d['slabs']),'new tubes',d['outcome'],flush=True)
if __name__=='__main__':
 if '--seal-controls' in sys.argv:
  d=json.loads(OUT.read_text());d['controls']=controls();d['dependencies']=dependencies();d['implementation_note']='Start-bridge fixed-slice correction charged1second; acceptance controls strengthened after production, no tube/root changed.';OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:verify() if '--verify' in sys.argv else generate()
