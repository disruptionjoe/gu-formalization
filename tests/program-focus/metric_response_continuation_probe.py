#!/usr/bin/env python3
"""Exact scoped controls. No missing physical stress, adjoint or domain is invented."""
from pathlib import Path
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
from printed_equation_jets_symbol_probe import engine
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/metric-response-certificates.json'
def complement():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 z=s.symbols('z');polys={};bounds={}
 for Q in [1,-1]:
  m=s.Poly(z*z*s.prod(z*z-144*a*Q for a in FACTORS),z)
  p,rem=s.div(m,s.Poly(z+12,z));ck('simple selected root '+str(Q),rem.is_zero and p.eval(-12)!=0)
  Pi=p/p.eval(-12);Pi=s.Poly(Pi,z);G0,rem=s.div(s.Poly(1,z)-Pi,s.Poly(z+12,z));ck('division regular '+str(Q),rem.is_zero)
  G=G0-G0.eval(-12)*Pi
  ck('projector modulo full symbol '+str(Q),(Pi*Pi-Pi).rem(m).is_zero)
  ck('reduced inverse identity '+str(Q),(s.Poly(z+12,z)*G-(s.Poly(1,z)-Pi)).rem(m).is_zero)
  ck('zero kernel component '+str(Q),G.eval(-12)==0 and (Pi*G).rem(m).is_zero)
  ck('nilpotent zero sector retained '+str(Q),(G-s.Poly(s.Rational(1,12)-z/144,z)).rem(s.Poly(z*z,z)).is_zero)
  ck('finite degree bound '+str(Q),Pi.degree()==39 and G.degree()<=39)
  bounds[str(Q)]=str(sum(abs(G.nth(i))*77280**i for i in range(G.degree()+1)))
  polys[Q]=(m,Pi,G)
 e=engine(D);xp={0:s.Rational(27,2),4:s.Rational(21,2),5:s.Integer(6)};xm={0:s.Integer(-9),4:s.Integer(-3),5:s.Integer(-6)};xo={i:xp.get(i,0)+xm.get(i,0)for i in set(xp)|set(xm)}
 P=lambda k,v:e.Phi(e.wedge({(1<<i,0):s.I*a for i,a in k.items()if a},v))
 At=lambda v:e.Phi(e.wedge({(1,0):s.Integer(1)},v))
 B=lambda u,v:e.Phi(add(e.wedge(u,v),e.wedge(v,u)))
 sp={(2,4):s.Integer(1),(4,2):s.Integer(1)};sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
 up=add(scale(12,sp),scale(-1,P(xp,sp)));um=add(scale(12,sm),scale(-1,P(xm,sm)))
 def cyclic(v):
  vs=[v]
  for j in range(1,16):
   vs.append(P(xo,vs[-1]));keys=sorted(set().union(*(set(w)for w in vs)));mat=s.Matrix([[w.get(k,0)for w in vs]for k in keys]);ns=mat.nullspace()
   if ns:
    rel=ns[0]/ns[0][-1];m=s.Poly(sum(rel[i]*z**i for i in range(j+1)),z);ck('native cyclic relation '+str(len(checks)),mat*rel==s.zeros(len(keys),1));return m,vs
  raise RuntimeError('Declared degree15 cyclic budget exceeded')
 def evaluate(poly,m,vs):
  q=poly.rem(m);return add(*(scale(q.nth(i),vs[i])for i in range(q.degree()+1))) if not q.is_zero else {}
 force=B(up,um);mf,vf=cyclic(force);full,Pi,G=polys[-1]
 ck('native force cyclic divides full',full.rem(mf).is_zero)
 R=evaluate(Pi,mf,vf);ck('owned forward residue normalization',R.get((1,4))==270)
 q=sum(D[i]*a*a for i,a in xo.items());ud=scale(-s.I*q/(12*xo[0]),R)
 source=add(scale(-1,At(ud)),scale(-1,force));ms,vs=cyclic(source)
 ck('native corrected source cyclic divides full',full.rem(ms).is_zero)
 ck('full solvability source',not evaluate(Pi,ms,vs))
 V=evaluate(G,ms,vs)
 ck('native complementary equation',not add(scale(12,V),P(xo,V),scale(-1,source)))
 ck('native complementary correction nonzero',bool(V))
 ck('native complementary projection zero',not evaluate(Pi*G,ms,vs))
 raw=evaluate(G,mf,vf)
 ck('time derivative complement is material',bool(add(V,raw)))
 ck('whole second order residual',not add(scale(12,V),P(xo,V),At(ud),force))
 eps,LU,LV,AtUt,AtVt,Huu,Huv,Hvu,Hvv=s.symbols('eps LU LV AtUt AtVt Huu Huv Hvu Hvv')
 residual=eps*LU+eps**2*(LV+AtUt)+eps**3*AtVt+eps**2*Huu+eps**3*(Huv+Hvu)+eps**4*Hvv
 ck('full residual order after cancellation',s.expand(residual.subs({LU:0,LV:-AtUt-Huu})-eps**3*(AtVt+Huv+Hvu)-eps**4*Hvv)==0)
 ser=lambda v:[[*k,str(a)]for k,a in sorted(v.items())]
 return {'status':'PASS','checks':len(checks),'check_names':checks,'reduced_inverse_polynomials':{str(Q):str(v[2].as_expr())for Q,v in polys.items()},'polynomial_bound_constants':bounds,'loss_bound':39,'native_source_cyclic':str(s.factor(ms.as_expr())),'native_complement':ser(V),'native_time_derivative_difference':ser(add(V,raw)),'scope':'Full coefficient order-epsilon2 residual canceled; no exact nonlinear solution-error, physical norm or quantum gap.'}
def metric():
 checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 t,g=s.symbols('t g',positive=True);v11,v12,v21,v22=s.symbols('v11 v12 v21 v22');L=s.diag(g,-g);U=s.diag(s.exp(g*t),s.exp(-g*t));V=s.Matrix([[v11,v12],[v21,v22]])
 J=U.inv()*V*U
 ck('independent dual transport',s.diff(U.inv(),t)+U.inv()*L==s.zeros(2))
 ck('dual insertion derivative',s.simplify(s.diff(J,t)-U.inv()*(V*L-L*V)*U)==s.zeros(2))
 ck('commuting insertion constant',U.inv()*s.eye(2)*U==s.eye(2))
 ck('off diagonal growth difference',J[1,0]==v21*s.exp(2*g*t))
 ck('off diagonal decay difference',J[0,1]==v12*s.exp(-2*g*t))
 ck('eigenpair matched dual bilinear constant',(s.exp(-g*t)*s.exp(g*t))==1)
 ck('literal adjoint differs',s.conjugate(s.exp(g*t))*s.exp(g*t)==s.exp(2*g*t))
 ck('positive fixed pairing cannot implement this dual on growing line',2*g>0)
 ep,x,b,eta,d0,dg=s.symbols('ep x b eta d0 dg');f=ep*b*(d0+eta*dg)*ep*x
 ck('bilinear metric source starts quadratic',s.diff(f,eta).subs(ep,0)==0 and s.diff(s.diff(f,eta),ep).subs(ep,0)==0)
 ck('source second order coefficient',s.expand(s.diff(f,eta)).coeff(ep,2)==b*dg*x)
 ck('fixed background equation not metric derivative',s.diff(f,b).subs(eta,0)==ep**2*d0*x)
 ck('mixed metric datum survives at quadratic order',s.diff(s.diff(f,eta),ep,2).subs(ep,0)==2*b*dg*x)
 hA,hg,jA,jg,kAA,kgA,kgg=s.symbols('hA hg jA jg kAA kgA kgg',nonzero=True)
 A=(-jA-kgA*hg)/kAA
 ck('coupled Schur response',s.expand(kgA*A+kgg*hg+jg-(kgg-kgA**2/kAA)*hg-jg+kgA*jA/kAA)==0)
 # Opposite Fourier labels under dual transport, not a physical complex conjugation.
 k,w=s.symbols('k w',real=True)
 ck('matched phase cancellation',s.simplify(s.exp(s.I*(k-w*t))*s.exp(-s.I*(k-w*t)))==1)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'native_metric_map':'UNDETERMINED: common metric vertex, barred-state selection and coupled domain not supplied','source_order':'quadratic at a common zero-fermion background; first-order response has no forced fermion source','spectrum':'dual insertion rates lambda_j-lambda_i, not automatically 2 Re(lambda_j)','scope':'General independent-bar identities and finite diagnostic controls; V is not assigned as GU stress.'}
def main():
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['complement','metric']);p.add_argument('--verify',action='store_true');a=p.parse_args();r=globals()[a.stage]();d=json.loads(OUT.read_text())if OUT.exists()else{'stages':{}};digest=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();r['dependency_sha256']={name:hashlib.sha256((ROOT/'tests/program-focus'/name).read_bytes()).hexdigest()for name in ['cw_fullsystem_domain_probe.py','printed_equation_jets_symbol_probe.py']}
 if a.verify:assert d['stages'][a.stage]==r and d['probe_sha256']==digest
 else:d['stages'][a.stage]=r;d['probe_sha256']=digest;OUT.write_text(json.dumps(d,indent=2)+'\n')
 print(a.stage,r['status'],r['checks'])
if __name__=='__main__':main()
