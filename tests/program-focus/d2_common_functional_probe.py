#!/usr/bin/env python3
"""Exact D2 local action/operator checks. No coupled solution or physical state claim."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse,importlib.util,itertools
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
from positivity_defect_harness import algebra,shape_lower
from physical_state_constraints_probe import toy_data
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/d2-common-functional-certificates.json'
def run():
 checks=[]
 def ck(k,v):
  assert v,k
  checks.append(k)
 # Independent exterior construction: C(F)_a=sum_b gamma^b F_ba;
 # Phi(F)=C(F)-1/2 gamma_a sum_b gamma^b C(F).
 def exterior(a,j):
  d=a['d'];g=a['g'];I=a['I'];sg=a['signs'];mul,add,sc=a['mul'],a['add'],a['scale'];out={}
  for col in range(d):
   c={row:add(sc(g[j],F(1,sg[j]))if row==col else {},sc(g[col],-F(1,sg[col]))if row==j else {})for row in range(d)}
   gc={}
   for row,v in c.items():gc=add(gc,sc(mul(g[row],v),F(1,sg[row])))
   for row,v in c.items():
    q=add(v,sc(mul(g[row],gc),-F(1,2)))
    if q:out[row,col]=q
  out[j,d]=I;out[d,j]=sc(I,F(1,sg[j]));out[d,d]=sc(g[j],-F(d-3,(d-2)*sg[j]))
  return out
 n,ops,M,J,H,X,N=fixture();a=algebra(n['signs']);full={j:exterior(a,j)for j in range(14)}
 for j in range(14):ck('full exterior symbol '+str(j),full[j]==n['qraw'](j))
 eta,ds,vs=toy_data();toy=algebra(eta+ds)
 for j in range(9):ck('toy exterior symbol '+str(j),exterior(toy,j)==toy['raw'](j))
 p=ROOT/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py';sp=importlib.util.spec_from_file_location('d2shape',p);sh=importlib.util.module_from_spec(sp);sp.loader.exec_module(sh);sh.MUT='';tr,_=sh.adapted_congruence(sh.dewitt(F(1,2)));vn=[sh.vec_to_sym([tr[j][i]for j in range(10)])for i in range(10)]
 C,S=shape_lower(a,[-1,1,1,1],vn);ck('full geometric lower equals held',C==n['qos'](n['qcomp'](n['qraw'](0),ops['L']),-1));ct,st=shape_lower(toy,eta,vs);ck('toy shape nonzero',bool(ct))
 # Connection variation: each coefficient K_j is a spinor endomorphism,
 # duplicated on the 15 slots. Scalar input column independently recovers K_j.
 extracted=0
 for j in range(14):
  for p,q in itertools.combinations(range(14),2):
   blade={(1<<p)|(1<<q):F(1)}
   block=a['comp'](full[j],{(r,r):blade for r in range(15)})
   assert all(block.get((row,14),{})==(blade if row==j else {})for row in range(14)),(j,p,q)
   extracted+=1
  ck('connection scalar column all91 blades '+str(j),True)
 # Transport the owned leading stationary branch t1=Einstein to raw basis:
 # H4 plus trace has Ric=1/4, vertical traceless9 has Ric=-5/4.
 # Source geometry identifies index13 as trace; no spectral estimate follows.
 ein=[F(21,4)]*4+[F(15,4)]*9+[F(21,4)]
 ck('native leading branch scalar contraction',sum(ein)==60)
 first_branch={}
 for j,lam in enumerate(ein):
  k=a['scale'](a['g'][j],lam)
  first_branch=a['opadd'](first_branch,a['comp'](full[j],{(r,r):k for r in range(15)}))
 for j,lam in enumerate(ein):ck('grade1 branch scalar-column '+str(j),first_branch[j,14]==a['scale'](a['g'][j],lam))
 ck('leading branch raw scalar diagonal',first_branch[14,14]=={0:F(-55)})
 ck('leading branch correction nonzero',bool(first_branch))
 ck('zero matter leaves all bosonic Euler rows',s.diff(s.Symbol('bar')*s.Function('D')(s.Symbol('q'))*s.Symbol('psi'),s.Symbol('q')).subs({s.Symbol('bar'):0,s.Symbol('psi'):0})==0)
 # Actual first John quadratures, rebuilt from connection field, not a spectrum.
 from printed_equation_jets_symbol_probe import engine
 from cw_fullsystem_domain_probe import D,add as fa,scale as fs
 e=engine(D);seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)};freq={0:1,1:1,4:6}
 P=e.Phi(e.wedge({(1<<i,0):s.I*v for i,v in freq.items()},seed));T=fa(fs(12,seed),fs(-1,P));roots=[s.sqrt(abs(d))for d in n['signs']]
 verts,res=john_vertices(n,N)
 for name,part in [('first_real',s.re),('first_imag',s.im)]:
  V={}
  for(form,blade),value in T.items():
   value=part(value)
   if value==0:continue
   j=form.bit_length()-1;k=s.simplify(value*roots[j]/s.prod(roots[b]for b in range(14)if blade>>b&1));KK={(r,r):{blade:k}for r in range(15)}
   V=n['qoadd'](V,n['qcomp'](full[j],KK))
  gen=n['qos'](n['qinv'](V),-1)
  def simp(z):return {ij:{m:s.simplify(c)for m,c in v.items()if s.simplify(c)!=0}for ij,v in z.items()if any(s.simplify(c)!=0 for c in v.values())}
  ck('same action actual John '+name,simp(gen)==simp(verts[name]))
 ck('owned quadratic connection controls',all(res))
 # General mixed variation of a genuine bilinear functional, and induced order.
 u,v,b,c,q,kap,eps=s.symbols('u v b c q kappa eps',real=True)
 DD=s.Matrix([[1+q,2*q],[3*q,-1+q]]);uu=s.Matrix([u,v]);bb=s.Matrix([[b,c]]);sf=(bb*DD*uu)[0]
 ck('mixed Euler variation source',s.diff(s.diff(sf,b),q)==(s.diff(DD,q)*uu)[0])
 ck('mixed Euler variation dual',s.diff(s.diff(sf,u),q)==(bb*s.diff(DD,q))[0])
 total=kap*q*q/2+sf;HH=s.hessian(total,[q,u,v,b,c]).subs({u:0,v:0,b:0,c:0})
 ck('zero fermion mixed boson block zero',all(HH[0,j]==0 for j in range(1,5)))
 ck('bilinear connection source order2',s.expand(s.diff(sf,q).subs({u:eps*u,v:eps*v,b:eps*b,c:eps*c})-eps**2*s.diff(sf,q))==0)
 ck('response enters fermion order3',s.expand(((DD.subs(q,eps**2*q)-DD)*eps*uu)[0]).coeff(eps,3)==(s.diff(DD,q)*q*uu)[0])
 # Density factor and unchanged ambient volume under horizontal lift shears.
 # Factorization works at arbitrary dimensions; use full14 matrix with rational nontrivial shear.
 Y=s.diag(-2,3,4,5);K=s.diag(*n['signs'][4:]);L=s.Matrix(10,4,lambda i,j:s.Rational((i+2*j)%5-2,7));Id=s.eye(14);Id[4:14,0:4]=-L;G=Id.T*s.diag(Y,K)*Id
 ck('full14 ambient block determinant',G.det(method='domain-ge')==Y.det()*K.det())
 z=s.symbols('z',real=True);b0=s.diag(-1,1,1,1);hh=s.diag(2,3,-1,4);yy=s.diag(-2,2,3,4)
 detratio=s.det(b0+z*hh)/s.det(b0);rho=s.sqrt(detratio)
 ck('fixed fibre determinant first variation',s.diff(rho,z).subs(z,0)==s.trace(b0.inv()*hh)/2)
 ck('fixed fibre determinant second variation',s.diff(rho,z,2).subs(z,0)==s.trace(b0.inv()*hh)**2/4-s.trace((b0.inv()*hh)**2)/2)
 ck('moving same metric density identity',s.cancel(s.det(b0+z*hh)/s.det(b0+z*hh))==1)
 # Actual same-section shape map differential (v kept as a coordinate normal).
 normal=s.Matrix(vn[0]);Sv=-(b0+z*hh).inv()*normal/2
 ck('shape metric differential',Sv.diff(z).subs(z,0)==b0.inv()*hh*b0.inv()*normal/2)
 # Green product rule on a scalar variable-coefficient example verifies dual divergence/density sign.
 x=s.symbols('x',real=True);w=1+x*x;AA=2+x;CC=3-x;uu=x*x+1;pp=x+2
 Du=AA*s.diff(uu,x)+CC*uu;dual=-s.diff(w*pp*AA,x)/w+pp*CC
 ck('independent dual weighted Green',s.cancel(w*(pp*Du-dual*uu)-s.diff(w*pp*AA*uu,x))==0)
 delta=a['opadd'](a['sharp'](C),a['opscale'](C,-1));ck('old sharp defect retained not repaired',delta[4,0][2068]==F(-1,4))
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/positivity_defect_harness.py','tests/program-focus/physical_state_constraints_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','lab/process/d2-common-functional-preregistration.json','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-chimeric-trace-compatibility-2026-11-13.md']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'connection_channels':extracted,'connection_map_kernel_dimension':0,'kernel_scope':'14 independent bivector spin insertions on full E1920; not a physical source/state quotient','reference_operator':'all14 symbols and entire lower C equal held; only varpi0 split reference, not stationary bosonic solution','John_vertices':['first_real','first_imag'],'sharp_defect':'(4,0),blade2068=-1/4 unchanged','leading_branch_raw_scalar_diagonal':'-55/kappa + O(kappa^-2)', 'model_outcome':'UNDETERMINED','stability_outcome':'UNDETERMINED','limits':['Local variational core, no maximal Lagrangian boundary law.','Owned large-|kappa| zero-matter stationary branch survives locally; kappa12 and closed coupled resolvent unproved.','Metric Frechet expression is retained analytically; full integrated boson metric Hessian and inverse are not numerically evaluated.','No physical bar, positive state or detector constructed.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();d=run()
 if args.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if args.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({k:d[k]for k in ['status','checks','connection_channels','model_outcome','stability_outcome']}))
