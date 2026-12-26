#!/usr/bin/env python3
"""True-background enclosures for h times the full native image generator."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
import argparse,hashlib,json
from d2_kernel_inverse_probe import KernelInverse,mn,ma,ms,ALL,mserial
ROOT=Path(__file__).resolve().parents[2]

class ImageGenerator:
 def __init__(self):
  self.z=KernelInverse();self.Sbound=self.z.symbol_bounds[0]
  self.Lbound=self.z.lower_bound+2*self.z.Bnew*self.z.C
 def S(self,v):return self.z.tr.symbol(v,(F(1),)+(F(0),)*13)
 def finite(self,r,h,n=0,terms=1,progress=False):
  h=F(h);z=self.z
  assert 0<h<=z.hmax and n>=0 and terms>=1
  assert z.tr.invariant(r) and not z.pi(r)
  t,eps=z.background(h,n);dv=2*z.Bnew*eps;cinv=h/(1-h*z.Rbound)
  def L(v):return ma(z.tr.lower(v),z.interaction(t,v))
  lr=L(r);sr=self.S(r);ss=[z.pi(lr),z.pi(sr)]
  if progress:print('native image sources assembled',flush=True)
  # Factor h powers before costly native polynomial actions; linearity is exact.
  q=[];lq=[];sq=[];qlq=[];qsq=[];eq=[];res=[]
  for j,source in enumerate(ss):
   power=source;parts=[];lparts=[];sparts=[];qlparts=[];qsparts=[];piparts=[]
   for k in range(terms):
    c=-h*(-h)**k;lp=L(power);sp=self.S(power);plp=z.pi(lp)
    parts.append(ms(power,c));lparts.append(ms(lp,c));sparts.append(ms(sp,c))
    qlparts.append(ms(z.group_inverse(lp),c));qsparts.append(ms(z.group_inverse(sp),c));piparts.append(ms(plp,c))
    if k+1<terms:power=plp
   a=ma(*parts);q.append(a);lq.append(ma(*lparts));sq.append(ma(*sparts));qlq.append(ma(*qlparts));qsq.append(ma(*qsparts))
   residual=ma(ms(a,1/h),ma(*piparts),source);res.append(residual)
   # True Cq+s residual: one projection factor suffices on the kernel input.
   eq.append(cinv*(mn(residual)+z.pibound*dv*(mn(a)+(mn(r)if j==0 else 0))))
   if progress:print('kernel reconstruction coefficient',j,'assembled',flush=True)
  qr=z.group_inverse(r);qlr=z.group_inverse(lr);qsr=z.group_inverse(sr)
  b=[ma(ms(qr,-1),ms(qlr,-h),ms(qlq[0],-h)),ma(ms(qsr,-h),ms(qlq[1],-h),ms(qsq[0],-h)),ms(qsq[1],-h)]
  e=[h*z.gibound*(self.Lbound*eq[0]+dv*(mn(r)+mn(q[0]))),h*z.gibound*(self.Lbound*eq[1]+dv*mn(q[1])+self.Sbound*eq[0]),h*z.gibound*self.Sbound*eq[1]]
  # Original approximate image-row sources, not the eliminated formula alone.
  x=[ma(r,ms(lr,h),ms(lq[0],h)),ms(ma(sr,lq[1],sq[0]),h),ms(sq[1],h)]
  return dict(coefficients=b,errors=e,kernel=q,kernel_errors=eq,kernel_residual=res,image_sources=x,background_error=eps,interaction_error=dv,h=h,n=n,terms=terms)
 def apply(self,r,h,tolerance):
  tolerance=F(tolerance);assert tolerance>0
  n=0;terms=1
  while True:
   out=self.finite(r,h,n,terms)
   if max(out['errors']+out['kernel_errors'])<=tolerance:return out
   n+=1;terms+=1

def run():
 a=ImageGenerator();z=a.z;checks=[]
 def ck(name,v):assert bool(v),name;checks.append(name)
 ident={(i,j):{(i,1<<j):F(1)}for i,j in ALL};r=z.P(z.P(ident));h=z.hmax/2
 ck('full owned image seed',z.tr.invariant(r)and not z.pi(r))
 # Recording cap is approximation accuracy only, not a change of physical input.
 out=None
 for n,m in [(0,1),(1,2),(2,3)]:
  candidate=a.finite(r,h,n,m,True)
  if any(max((abs(c)for v in candidate['coefficients'][j].values()for c in v.values()),default=0)>candidate['errors'][j]for j in [1,2]):out=candidate;break
 if out is None:raise AssertionError('recording cap reached without nonconstant coefficient enclosure')
 b=out['coefficients'];e=out['errors'];q=out['kernel'];eq=out['kernel_errors']
 print('all image coefficients assembled',flush=True)
 for j in range(3):
  ck('image equivariance '+str(j),z.tr.invariant(b[j]))
  ck('image subspace '+str(j),not z.pi(b[j]))
  ck('approximate native image descriptor residual '+str(j),not ma(z.P(b[j]),out['image_sources'][j],ms(z.pi(out['image_sources'][j]),-1)))
  ck('real image carrier '+str(j),all(M.bit_count()%4 in(1,2)for v in b[j].values()for i,M in v))
 for j in range(2):
  ck('reconstructed real equivariant kernel '+str(j),z.tr.invariant(q[j])and not z.P(q[j]))
  ck('kernel residual enclosure nonnegative '+str(j),eq[j]>=0)
 ck('kernel time compression retained',all(not z.pi(a.S(v))for v in q))
 ck('normal group inverse matches owned seed',z.group_inverse(r)==z.P(ident))
 ck('geometric lower not discarded',bool(z.tr.lower(r)))
 ck('background error explicitly retained',out['interaction_error']>0)
 witnesses=[]
 for j in range(3):
  if b[j]:
   ij,key,value=max(((ij,key,value)for ij,col in b[j].items()for key,value in col.items()),key=lambda row:abs(row[2]))
   witnesses.append(dict(degree=j,label=list(ij),coordinate=list(key),value=str(value),error=str(e[j]),nonzero_certified=abs(value)>e[j]))
 ck('nonconstant actual coefficient certified',any(w['degree']>0 and w['nonzero_certified']for w in witnesses))
 # Comparison to the cheap a priori tail illustrates the residual improvement.
 c=h/(1-h*z.Rbound);t,eps=z.background(h,out['n']);lr=ma(z.tr.lower(r),z.interaction(t,r));s0=z.pi(lr);s1=z.pi(a.S(r))
 prior=[h*mn(s)*(h*z.Rbound)**out['terms']/(1-h*z.Rbound)+h*h*z.pibound**2*2*z.Bnew*eps*mn(s)/(1-h*z.Rbound)**2+(c*z.pibound*out['interaction_error']*mn(r)if j==0 else 0)for j,s in enumerate([s0,s1])]
 ck('residual enclosure improves one kernel bound',any(eq[j]<prior[j]for j in range(2)))
 # Frequency combination bound and exact mass term are part of the interface.
 ck('mass term retained at zero frequency',bool(z.group_inverse(r)))
 deps=['lab/process/d2-image-generator-preregistration-2026-12-22.json','tests/program-focus/d2_kernel_inverse_probe.py','tests/program-focus/d2_label_transport_probe.py','tests/program-focus/d2_background_oracle_probe.py','explorations/conditional-build/d2-frequency-connection-2026-12-21.md']
 return dict(id='d2-image-generator-2026-12-22',outcome='ESTABLISHED',checks=checks,check_count=len(checks),h=str(h),picard_updates=out['n'],neumann_terms=out['terms'],errors=list(map(str,e)),kernel_errors=list(map(str,eq)),prior_kernel_errors=list(map(str,prior)),coefficient_support=[sum(map(len,v.values()))for v in b],coefficient_digests=[hashlib.sha256(json.dumps(mserial(v)).encode()).hexdigest()for v in b],kernel_residual_norms=[str(mn(v))for v in out['kernel_residual']],witnesses=witnesses,background_error=str(out['background_error']),scope='Certified hA0,hA1,hA2 on actual full stationary background; not integrated output, propagator or nonlinear coupled convergence.',dependencies={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in deps})

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();d=run();target=ROOT/'lab/process/d2-image-generator-certificates.json'
 if args.write:target.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(target.read_text())==d
 print(json.dumps({k:d[k]for k in ['outcome','check_count','picard_updates','neumann_terms','coefficient_support']}))
