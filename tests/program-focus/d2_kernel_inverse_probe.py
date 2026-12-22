#!/usr/bin/env python3
"""Certified full native kernel inverse; matrix-free coefficient l1 bounds."""
import sys
sys.dont_write_bytecode=True
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
from pathlib import Path
from fractions import Fraction as F
from math import prod
import argparse,json,hashlib
import sympy as s
from d2_label_transport_probe import Transport,ALL,clean,mserial
from d2_native_lower_probe import add,scale,unforms
from d2_background_oracle_probe import BackgroundOracle,frame_transport
ROOT=Path(__file__).resolve().parents[2]

def norm(v):return sum(map(abs,v.values()),F(0))
def mn(m):return sum(map(norm,m.values()),F(0))
def ms(m,c):return clean({ij:scale(v,c)for ij,v in m.items()})
def ma(*maps):return clean({ij:add(*(m.get(ij,{})for m in maps))for ij in ALL})
def rownorm(B):return max(sum(abs(F(x))for x in B.row(i))for i in range(14))
def colnorm(B):return rownorm(B.T)

class KernelInverse:
 def __init__(self):
  self.tr=tr=Transport();self.p=p=tr.p
  self.q=sum(p.n[i]**2/p.metric[i]for i in range(14));assert self.q==F(1,2)
  # Complete spectral cover from B386's even cliques and odd bipartite graphs.
  self.cover=sorted(set([k*k for k in range(1,13)]+[k*(13-k)for k in range(1,14,2)if k<13]))
  x=s.Symbol('x');self.x=x
  poly=s.Poly(prod(1-x/s.Rational(4*self.q*d)for d in self.cover),x)
  self.pi_coeff=[F(poly.nth(k))for k in range(poly.degree()+1)]
  # P^#=P g(P^2), x g(x)=1-pi(x).
  self.g_coeff=[-c for c in self.pi_coeff[1:]]
  M=prod(max(F(1),abs(d))for d in p.metric);dmin=min(map(abs,p.metric))
  self.symbol_bounds=[24*M/(abs(d)*dmin)for d in p.metric]
  self.pbound=sum(abs(n)*a for n,a in zip(p.n,self.symbol_bounds))
  self.pibound=sum(abs(c)*self.pbound**(2*k)for k,c in enumerate(self.pi_coeff))
  self.gibound=self.pbound*sum(abs(c)*self.pbound**(2*k)for k,c in enumerate(self.g_coeff))
  self.lower_bound=sum(pa*(rownorm(B)+sum(abs(F(x))for x in B)+rownorm(K)+colnorm(K))for pa,B,K in zip(self.symbol_bounds,tr.bs,tr.ks))
  self.bg=BackgroundOracle();_,H,self.transport,self.C=frame_transport()
  self.Bnew=2*max(map(abs,p.metric))*norm(p.th)*M*M
  # Every Picard iterate and the true background lie in the old unit ball.
  self.Rbound=self.pibound**2*(self.lower_bound+2*self.Bnew*self.C)
  self.hmax=min(self.bg.h0,F(1,4)/self.Rbound)
 def P(self,m):return self.tr.symbol(m,self.p.n)
 def polynomial(self,m,co):
  out={}
  for c in reversed(co):out=ma(self.P(self.P(out)),ms(m,c))
  return out
 def pi(self,m):return self.polynomial(m,self.pi_coeff)
 def group_inverse(self,m):return self.P(self.polynomial(m,self.g_coeff))
 def background(self,h,n):
  t={}
  for _ in range(n):t=self.bg.step(t,h)
  return unforms(self.transport(t)),self.C*self.bg.error(h,n)
 def interaction(self,t,m):return clean({ij:self.p.interaction(t,v)for ij,v in m.items()})
 def R(self,t,m):
  # Caller supplies kernel input. Output compressed; the two-sided norm remains safe.
  return self.pi(ma(self.tr.lower(m),self.interaction(t,m)))
 def finite(self,v,h,n,terms):
  assert 0<h<=self.hmax and n>=0 and terms>=1
  assert self.tr.invariant(v) and not self.P(v)
  t,eps=self.background(h,n);out={};term=v
  for k in range(terms):
   out=ma(out,ms(term,h))
   if k+1<terms:term=ms(self.R(t,term),-h)
  delta=self.pibound**2*2*self.Bnew*eps;r=h*self.Rbound
  tail=h*mn(v)*r**terms/(1-r)
  background=h*h*delta*mn(v)/(1-r)**2
  return out,tail+background,dict(tail=tail,background=background,delta=delta,r=r,n=n,terms=terms)
 def apply(self,v,h,tolerance):
  assert tolerance>0 and 0<h<=self.hmax
  if not v:return {},F(0),dict(n=0,terms=0)
  r=h*self.Rbound;n=0;terms=1
  while h*h*self.pibound**2*2*self.Bnew*self.C*self.bg.error(h,n)*mn(v)/(1-r)**2>tolerance/2:n+=1
  while h*mn(v)*r**terms/(1-r)>tolerance/2:terms+=1
  return self.finite(v,h,n,terms)

def run():
 z=KernelInverse();p=z.p;checks=[]
 def ck(name,v):assert bool(v),name;checks.append(name)
 ck('q half native normalization',z.q==F(1,2))
 # Whole graph-block spectral cover, rather than ranks or sample columns.
 for k in range(14):
  A=s.Matrix(13,13,lambda i,j:0 if i==j else -((-1)**k+(-1)**(int(bool(i<k))+int(bool(j<k)))))
  if k%2:ok=A**3==4*k*(13-k)*A
  else:
   sizes=[n for n in (k,13-k)if n];roots=set([2]+[-2*(n-1)for n in sizes]);R=s.eye(13)
   for root in roots:R=R*(A-root*s.eye(13))
   ok=R==s.zeros(13)
  ck('complete graph minimal polynomial size '+str(k),ok)
 for sign in [1,-1]:
  co=[c*sign**j for j,c in enumerate(z.pi_coeff)]
  ck('spectral projector values normal sign '+str(sign),co[0]==1 and all(sum(c*(sign*4*z.q*d)**j for j,c in enumerate(co))==0 for d in z.cover))
 ck('group inverse polynomial identity',all(z.g_coeff[k]==-z.pi_coeff[k+1]for k in range(len(z.g_coeff))))
 print('graph and norm setup passed',flush=True)
 # Independent native columns authenticate scaling and Hodge implementation.
 for ij in [(0,0),(0,4),(4,8),(7,7)]:
  v={ij:{(ij[0],1<<ij[1]):F(1)}};pv=z.P(v);pi=z.pi(v);gi=z.group_inverse(v)
  ck('native projector and group inverse '+str(ij),not z.P(pi) and z.P(gi)==ma(v,ms(pi,-1)) and z.group_inverse(pv)==ma(v,ms(pi,-1)))
  ck('native polynomial norm bounds '+str(ij),mn(pi)<=z.pibound*mn(v)and mn(gi)<=z.gibound*mn(v))
 ck('native independent Hodge replay',all(p.P(p.n,{ij:F(1)})==p.wedgeP(p.n,{ij:F(1)})for ij in [(0,0),(0,4),(4,8),(7,7)]))
 # Full equivariant normal-valued W map: every output is n times a Clifford vector.
 v={(i,j):{(a,1<<j):p.n[i]*p.n[a]/p.metric[i]for a in range(14)if p.n[a]}for i,j in ALL if p.n[i]}
 ck('full normal kernel map admissible',z.tr.invariant(v)and not z.P(v))
 ck('normal zero summand retained',z.pi(v)==v and not z.group_inverse(v))
 lower=z.tr.lower(v);ck('full geometric lower bound',mn(lower)<=z.lower_bound*mn(v))
 projected=z.pi(lower);ck('projected full lower stays in real equivariant kernel',not z.P(projected)and z.tr.invariant(projected)and all(M.bit_count()%4 in(1,2)for col in projected.values()for a,M in col))
 ck('projection idempotent on full lower',z.pi(projected)==projected)
 print('native projector controls passed',flush=True)
 h=z.hmax/2;t,eps=z.background(h,2)
 ck('shared interval strict',0<z.hmax<=z.bg.h0 and z.hmax*z.Rbound<=F(1,4))
 ck('actual background beyond first iterate',t!=z.background(h,1)[0])
 vv=z.interaction(t,v);ck('full background interaction bound',mn(vv)<=2*z.Bnew*norm(t)*mn(v))
 ck('background real equivariant kernel compression',z.tr.invariant(vv) and not z.P(z.pi(vv)))
 print('background and interaction controls passed',flush=True)
 out,err,meta=z.finite(v,h,2,2)
 print('finite inverse assembled',flush=True)
 # Independent finite-operator residual telescoping, including true-background error.
 residual=ma(ms(out,1/h),z.R(t,out),ms(v,-1))
 true_residual_bound=mn(residual)+meta['delta']*mn(out)
 ck('Neumann residual and inverse enclosure',h*true_residual_bound/(1-meta['r'])<=err)
 print('exact inverse residual passed',flush=True)
 ck('inverse output stays in full domain',z.tr.invariant(out)and not z.P(out))
 api,ae,am=z.apply(v,h,h*mn(v));ck('tolerance API certified',ae<=h*mn(v))
 # Wrong q=1 is a genuine normalization error on a positive spectral root.
 ck('wrong normal normalization detected',prod(1-F(4*z.q*144,4*d)for d in z.cover)!=0)
 ck('raw geometric action is nonzero',bool(lower))
 ck('background error cannot be omitted',meta['background']>0)
 ck('finite Neumann truncation error nonzero',meta['tail']>0)
 deps=['lab/process/d2-kernel-inverse-preregistration-2026-12-22.json','tests/program-focus/d2_label_transport_probe.py','tests/program-focus/d2_background_oracle_probe.py','tests/program-focus/d2_native_lower_probe.py','explorations/conditional-build/d2-normal-kernel-2026-12-16.md']
 bounds={k:str(getattr(z,k))for k in ['q','pbound','pibound','gibound','lower_bound','C','Bnew','Rbound','hmax']}
 return dict(id='d2-kernel-inverse-2026-12-22',outcome='ESTABLISHED',checks=checks,check_count=len(checks),spectral_cover=z.cover,pi_coefficients=list(map(str,z.pi_coeff)),group_inverse_coefficients=list(map(str,z.g_coeff)),bounds=bounds,evaluated_h=str(h),inverse_error=str(err),inverse_metadata={k:str(v)for k,v in meta.items()},residual_bound=str(true_residual_bound),input=mserial(v),output_digest=hashlib.sha256(json.dumps(mserial(out)).encode()).hexdigest(),output_support=sum(map(len,out.values())),dependencies={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in deps},scope='Full-domain finite-coupling kernel inverse with explicit conservative errors; no regulated output inverse, nonlinear convergence or full U01 closure.')

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');a=ap.parse_args();d=run();path=ROOT/'lab/process/d2-kernel-inverse-certificates.json'
 if a.write:path.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(path.read_text())==d
 print(json.dumps({k:d[k]for k in ['outcome','check_count','output_support']}))
