#!/usr/bin/env python3
"""Error-certified own-wedge invariant background; no W2 residual transfer."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from functools import lru_cache
from math import prod
import argparse,json,hashlib
import source_action_deep_geometry as g
from source_action_deep_algebra import Engine,add,scale
ROOT=Path(__file__).resolve().parents[2]
def norm(t):return sum(map(abs,t.values()),Q(0))
def serial(t):return [[e,c,str(v)]for(e,c),v in sorted(t.items())if v]

class BackgroundOracle:
 def __init__(self):
  self.e=Engine(g);e=self.e
  phi3={((1<<a)|(1<<b)|(1<<c),(1<<a)|(1<<b)|(1<<c)):Q(1)for a,b,c in combinations(range(14),3)}
  self.theta=e.star(phi3)
  self.J=scale(-1,e.star_inverse(add(e.wedge(self.theta,e.curvature()),e.wedge(e.curvature(),self.theta))))
  M=prod(max(Q(1),abs(x))for x in e.d)
  S=max(norm(e.star_inverse({(e.full^(1<<a),0):Q(1)}))for a in range(14))
  spin=sum(norm(x)for x in e.spin)
  bracket=max(sum(abs(g.mbracket(i,j).get(k,Q(0)))for i,j in combinations(range(14),2))for k in range(14))
  A=2*M*spin+bracket;L=2*S*norm(self.theta)*M*A;B=2*S*norm(self.theta)*M*M;j=norm(self.J)
  self.bounds=dict(M=M,S=S,theta=norm(self.theta),spin_sum=spin,bracket=bracket,A=A,L=L,B=B,j=j)
  self.h0=1/(2*(j+L+2*B))
 def P(self,t):
  e=self.e;dt=e.D(t)
  return scale(-1,e.star_inverse(add(e.wedge(self.theta,dt),e.wedge(dt,self.theta))))
 def N(self,t):
  e=self.e;tt=e.wedge(t,t)
  return scale(-Q(2,3),e.star_inverse(add(e.wedge(self.theta,tt),e.wedge(tt,self.theta),scale(-1,e.wedge(e.wedge(t,self.theta),t)))))
 def step(self,t,h):return scale(-h,add(self.J,self.P(t),self.N(t)))
 def error(self,h,n):
  assert 0<h<=self.h0 and n>=0
  b=self.bounds;q=h*(b['L']+2*b['B'])
  return q**n*h*b['j']/(1-q)
 def coefficients(self,h,epsilon):
  """Return finite rational array and certified absolute l1 error <=epsilon."""
  h=Q(h);epsilon=Q(epsilon);assert 0<h<=self.h0 and epsilon>0
  t={};n=0
  while self.error(h,n)>epsilon:t=self.step(t,h);n+=1
  return t,self.error(h,n),n


def frame_transport():
 import sympy as s
 from d2_native_lower_probe import NativePoint
 from d2_principal_order_probe import PAIRS,BASIS
 p=NativePoint();eta=s.diag(*g.eta)
 L=s.zeros(4);L[0,3]=1;L[1,0]=s.Rational(1,2);L[2,1]=s.Rational(1,3);L[3,2]=s.Rational(1,4)
 li=L.inv();V=s.Matrix.hstack(*[s.Matrix([(-2*eta*s.Matrix(A))[i,j]for i,j in PAIRS])for A in g.A])
 fibre=s.Matrix.hstack(*[s.Matrix([(li.T*b*li)[i,j]for i,j in PAIRS])for b in BASIS])
 H=p.frame.inv()*s.diag(L,fibre)*s.diag(s.eye(4),V)
 assert li.T*eta*li==p.y and H.T*p.gram*H==s.diag(*g.d)
 hi=H.inv();cols=[{i:Q(H[i,j])for i in range(14)if H[i,j]}for j in range(14)]
 @lru_cache(None)
 def blade(mask):
  out={0:Q(1)}
  for j in range(14):
   if mask>>j&1:
    nxt={}
    for old,v in out.items():
     for i,c in cols[j].items():
      if old>>i&1:continue
      sign=(-1)**((old>>(i+1)).bit_count());key=old|(1<<i)
      nxt[key]=nxt.get(key,Q(0))+v*c*sign
    out={k:v for k,v in nxt.items()if v}
  return out
 def transport(t):
  out={}
  for (f,c),v in t.items():
   assert f.bit_count()==1;a=f.bit_length()-1
   for i in range(14):
    if hi[a,i]:
     for mask,z in blade(c).items():
      key=(1<<i,mask);out[key]=out.get(key,Q(0))+v*Q(hi[a,i])*z
  return {k:v for k,v in out.items()if v}
 C=max(sum(abs(Q(hi[a,i]))for i in range(14))for a in range(14))*prod(max(Q(1),norm(col))for col in cols)
 return p,H,transport,C


def run():
 checks=[]
 def ck(name,c):assert bool(c),name;checks.append(name)
 o=BackgroundOracle();e=o.e;b=o.bounds;h=o.h0/2;q=h*(b['L']+2*b['B'])
 ck('native source directly from curvature',o.J=={(1<<a,1<<a):Q(-21,4)if a<5 else Q(-15,4)for a in range(14)})
 ck('source coefficient norm sixty',b['j']==60)
 ck('native geometry signature',sum(x>0 for x in e.d)==9 and sum(x<0 for x in e.d)==5)
 ck('all Clifford overlap products bounded',max(abs(e.dprod(m))for m in range(1<<14))<=b['M'])
 ck('strict contraction on full declared interval',o.h0*(b['L']+2*b['B'])<Q(1,2))
 ck('unit ball self mapping',o.h0*(b['j']+b['L']+b['B'])<1)
 ck('held coupling not certified',o.h0<Q(1,12))
 ck('mass and geometric source norms finite positive',all(v>0 for v in b.values()))
 phi=e.phi1
 ck('parallel canonical one-form derivative',not e.D(phi)and not o.P(phi))
 # Controls exercise own residual; no Engine.K, Engine.N or W2 roots used.
 U={(1,1):Q(2),(16,16):Q(-1)};V={(2,2):Q(3),(32,48):Q(1)}
 def polar(u,v):return scale(Q(1,4),add(o.N(add(u,v)),scale(-1,o.N(add(u,scale(-1,v))))))
 ck('quadratic homogeneity',o.N(scale(3,U))==scale(9,o.N(U)))
 ck('quadratic cross polarization',o.N(add(U,V))==add(o.N(U),o.N(V),scale(2,polar(U,V))))
 ck('linear derivative bound on controls',norm(o.P(U))<=b['L']*norm(U)and norm(o.P(V))<=b['L']*norm(V))
 ck('quadratic bound on controls',norm(o.N(U))<=b['B']*norm(U)**2 and norm(polar(U,V))<=b['B']*norm(U)*norm(V))
 rows=[];t={}
 for n in range(4):
  pt=o.P(t);nt=o.N(t);res=add(o.J,scale(1/h,t),pt,nt);tn=scale(-h,add(o.J,pt,nt));err=o.error(h,n)
  ck('native residual equals fixed point defect '+str(n),res==scale(1/h,add(t,scale(-1,tn))))
  ck('native Picard stays in unit ball '+str(n),norm(t)<=1 and norm(tn)<=1)
  ck('own residual enclosed '+str(n),norm(res)<=(1/h+b['L']+2*b['B'])*err)
  rows.append(dict(n=n,support=len(t),norm=str(norm(t)),error_bound=str(err),residual_norm=str(norm(res)),interaction_operator_error_bound=str(2*b['B']*err),coefficients=serial(t)))
  print('native Picard',n,'support',len(t),flush=True)
  if n==3:final=t
  t=tn
 ck('nontrivial own background beyond leading iterate',rows[3]['coefficients']!=rows[1]['coefficients'])
 ck('real coefficient grades retained',all(c.bit_count()%4 in(1,2)for f,c in final))
 ck('a priori tail decreases at fixed coupling',all(Q(rows[n+1]['error_bound'])<Q(rows[n]['error_bound'])for n in range(3)))
 # Zero-step tolerance control tests the API without extra Picard execution.
 zero,ze,zn=o.coefficients(h,o.error(h,0));ck('oracle explicit tolerance contract',zero=={}and zn==0 and ze==o.error(h,0))
 p,H,tr,C=frame_transport();image=tr(final)
 ck('full array transported within certified norm',norm(image)<=C*norm(final))
 ck('Clifford one-form transported identically',tr(e.phi1)=={(1<<a,1<<a):Q(1)for a in range(14)})
 ck('source transported to B496 frame',tr(o.J)=={(1<<a,1<<a):Q(-21,4)if a<4 or a==7 else Q(-15,4)for a in range(14)})
 ck('nontrivial frame map required',H!=__import__('sympy').eye(14))
 ck('tail transport positive',C>=1 and C*o.error(h,3)>0)
 Mnew=prod(max(Q(1),abs(x))for x in p.metric);Bnew=2*max(map(abs,p.metric))*norm(p.th)*Mnew*Mnew
 interaction_error_new=2*Bnew*C*o.error(h,3)
 ck('transported interaction error positive',interaction_error_new>0)
 deps=['lab/process/d2-background-oracle-preregistration-2026-12-21.json','tests/program-focus/source_action_deep_geometry.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/d2_native_lower_probe.py','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md']
 return dict(id='d2-background-oracle-2026-12-21',outcome='ESTABLISHED',checks=checks,check_count=len(checks),bounds={k:str(v)for k,v in b.items()},h0=str(o.h0),evaluated_h=str(h),q=str(q),iterations=rows,transport_matrix=[[str(x)for x in H.row(i)]for i in range(14)],transport_norm_bound=str(C),transported_coefficients=serial(image),transported_error_bound=str(C*o.error(h,3)),transported_quadratic_bound=str(Bnew),transported_interaction_error_bound=str(interaction_error_new),dependencies={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in deps},scope='Native invariant stationary background oracle with coefficient l1 error, at fixed small h. Not a full W196 descriptor,1/12 result,frequency estimate or nonlinear coupled solution.')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');a=ap.parse_args();d=run();p=ROOT/'lab/process/d2-background-oracle-certificates.json'
 if a.write:p.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(p.read_text())==d
 print(json.dumps({k:d[k]for k in ['check_count','h0','evaluated_h','q','outcome']}))
