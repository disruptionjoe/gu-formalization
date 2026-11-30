#!/usr/bin/env python3
"""Native full-CW coefficient record; no joint physical-state admission."""
from pathlib import Path
from fractions import Fraction as R
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
import numpy as np
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
from printed_equation_jets_symbol_probe import engine
import dirac_dressed_quotient_probe as o
ROOT=Path(__file__).resolve().parents[2]
def cs(c,A):return {b:s.simplify(c*t)for b,t in A.items()if s.simplify(c*t)!=0}
def os(c,A):return {ab:cs(c,cl)for ab,cl in A.items()if cs(c,cl)}
def clean(A):return os(1,A)

def setup():
 n,red,F,O,ops=o.native(ROOT);comp=n['qcomp'];g,I,qs,qm=n['qg'],n['qI'],n['qs'],n['qm']
 J={(a,a):I for a in range(4)};J[14,4]=I;J[4,6]=I;J[5,7]=I;J[6,5]=g[6];J[6,6]=qs(qm(g[6],g[4]),R(-1,2));J[6,7]=qs(qm(g[6],g[5]),R(-1,2))
 assert comp(O,J)=={(a,a):I for a in range(8)}
 NN={a:n['qinv'](n['qraw'](a))for a in range(14)};roots=[s.sqrt(abs(d))for d in n['signs']]
 def vertex(T):
  native={}
  for (form,blade),c in T.items():
   assert form.bit_count()==1
   a=form.bit_length()-1;native[a,blade]=s.simplify(c*roots[a]/s.prod(roots[b]for b in range(14)if blade>>b&1))
  out={}
  for a in range(14):
   rho={b:c for (row,b),c in native.items()if row==a}
   if rho:out=n['qoadd'](out,os(-1,comp(NN[a],{(j,j):rho for j in range(15)})))
  return clean(out)
 def mode(x,kappa=1):
  e=engine(D);cov=lambda a:{(1<<j,0):c for j,c in a.items()};P=lambda a,T:e.Phi(e.wedge(cov(a),T))
  q=sum(D[j]*c*c for j,c in x.items());N=sum(D[j]*c*c for j,c in x.items()if j)
  assert q==s.Rational(kappa*kappa,4) and all(N+s.Rational(kappa*kappa,4*f)>0 for f in FACTORS)
  h=lambda i:{a:s.Integer(a==i)-D[i]*x.get(i,0)*x.get(a,0)/q for a in range(14)};h4,h5=h(4),h(5)
  beta={(1<<a,1<<b):s.expand(D[b]*(h4[a]*h5[b]-h5[a]*h4[b]))for a in range(14)for b in range(14)};beta={a:c for a,c in beta.items()if c};z={a:s.I*c for a,c in x.items()};v=add(scale(kappa,beta),scale(-1,P(z,beta)))
  assert not add(scale(kappa,v),P(z,v))
  assert all(e.real_skew({a:fn(c)for a,c in v.items()if fn(c)!=0})for fn in [s.re,s.im])
  VR=vertex({a:s.re(c)for a,c in v.items()if s.re(c)!=0});VI=vertex({a:s.im(c)for a,c in v.items()if s.im(c)!=0})
  rr={}
  for name,V in [('R',VR),('I',VI)]:
   rr[name]=clean(comp(comp(O,V),J))
   diff=clean(n['qoadd'](comp(O,V),os(-1,comp(rr[name],O))))
   assert not diff,('O8closure',name,len(diff))
  return v,rr
 return n,red,F,O,ops,J,mode

def entries(op,signs):
 # Exact Q(i,sqrt2,sqrt3) -> owned rational radical entry representation.
 from sympy import QQ_I
 out={}
 for d in [1,2,3,6]:
  part={}
  for ab,cl in op.items():
   z={}
   for mask,c in cl.items():
    c=s.expand(s.simplify(c));cc=c.coeff(s.sqrt(d)) if d!=1 else s.expand(c-sum(c.coeff(s.sqrt(k))*s.sqrt(k)for k in [2,3,6]))
    if cc:z[mask]=cc
   if z:part[ab]=z
  if not part:continue
  en=o.exact_entries(part,signs)
  for ab,cl in en.items():
   for e,c in cl.items():
    re=s.sqrt(d*e);ee=next(k for k in [1,2,3,6]if s.sqrt(d*e/s.Integer(k)).is_Integer);fac=int(s.sqrt(d*e/s.Integer(ee)));t=out.setdefault(ab,{});t[ee]=t.get(ee,QQ_I.zero)+fac*c
 return {ab:{d:c for d,c in cl.items()if c}for ab,cl in out.items()if any(cl.values())}

def reconnaissance():
 from scipy.sparse.csgraph import connected_components
 from scipy.sparse import csr_matrix
 n,red,F,O,ops,J,mode=setup();modes={}
 for name,x in [('travel',{0:s.Rational(23,108),1:s.Rational(1,12),4:s.Rational(29,54)}),('homogeneous',{0:s.Rational(9999,400),4:s.Rational(10001,400)})]:
  v,r=mode(x);modes[name]=r;print('PASS full shell and O8closure',name,flush=True)
 for name,r in modes.items():
  print(name,{a:len(V)for a,V in r.items()},flush=True)
 M=n['qoadd'](red['L'],os(-s.I,red['N1']))
 ens={a:entries(A,n['signs'])for a,A in {'M':M,'F':F,**modes['homogeneous']}.items()}
 dense=lambda en,rows,cols:np.array([[0]])
 mats={}
 for name,en in ens.items():
  A=np.zeros((128 if name=='F'else 1024,1024),complex)
  for(i,j),v in en.items():A[i,j]=complex(o.val(v))
  mats[name]=A
 nc,labels=connected_components(csr_matrix(abs(mats['M'])+abs(mats['R'])+abs(mats['I'])),directed=False)
 print('joint components',nc,np.bincount(labels).tolist(),flush=True)
 nc0,l0=connected_components(csr_matrix(mats['M']),directed=False);ids=np.flatnonzero(l0==0);A=mats['M'][np.ix_(ids,ids)]
 ev,X=np.linalg.eig(A);vals=sorted({(round(z.real,7),round(z.imag,7))for z in ev});print('M0components',nc0,len(ids),'norm',np.linalg.norm(A,np.inf),'spectrum',vals,flush=True)
 for side in [-1,1]:
  idx=[j for j,z in enumerate(ev)if abs(z-(side*.73493205418446+.142618151581387j))<.01];Y=X[:,idx]
  G=mats['F']@mats['R'][:,ids]@Y
  print('baseline R receiver singular values',side,np.linalg.svd(G,compute_uv=False).tolist(),flush=True)
 np.savez(ROOT/'_local/cw-driven-recon.npz',**mats)


def baseline_graph(A,ae,center):
 """Verified spectral graph for the zero-coupling native record only."""
 from scipy.linalg import schur
 import dirac_threshold_memory_probe as b
 up,norm,pe=b.up,b.norm,b.product_error
 _,T,r=schur(A,output='complex',sort=lambda z:abs(z-center)<.01);assert r==4
 Y=T.conj().T;eta=b.inverse_defect(Y,T);assert eta<1;dy=up(eta*norm(Y)/(1-eta))
 bs=[];be=[]
 for tt in [T[:,:r],T[:,r:]]:
  at=A@tt;eat=up(pe(A,tt)+ae*norm(tt));bb=Y@at
  ee=up(dy*(norm(at)+eat)+norm(Y)*eat+pe(Y,at));bs.append(bb);be.append(ee)
 B=np.column_stack(bs);err=be[1]
 DD=B[r:,r:]-center*np.eye(len(A)-r);RR=np.linalg.inv(DD)
 defect=up(b.inverse_defect(RR,DD)+norm(RR)*(err+b.gamma(len(A))*(norm(B[r:,r:])+abs(center))));assert defect<1
 rn=up(norm(RR)/(1-defect));rho=1e-5
 b11=up(norm(B[:r,:r]-center*np.eye(r))+be[0]+b.gamma(r)*(norm(B[:r,:r])+abs(center)))
 b21=up(norm(B[r:,:r])+be[0]);b12=up(norm(B[:r,r:])+err)
 contraction=up(rn*(b11+2*b12*rho));image=up(rn*(b21+b11*rho+b12*rho*rho));radius=up(b11+b12*rho)
 isolation=up(rn*(radius+rho*b12))
 assert contraction<1 and image<rho and radius<.001 and isolation<1,(contraction,image,radius,isolation,rn,be)
 return T[:,:r],up(norm(T[:,r:])*rho),{'rank':r,'coordinate_radius':rho,'contraction_upper':contraction,'graph_image_upper':image,'generator_disk_radius':radius,'center':[center.real,center.imag],'basis_inverse_defect_upper':eta,'complement_inverse_defect_upper':defect,'complement_resolvent_norm_upper':rn,'spectral_isolation_budget':isolation}

def certify():
 import mpmath as mp
 import dirac_threshold_memory_probe as b
 from scipy.sparse.csgraph import connected_components
 from scipy.sparse import csr_matrix
 mp.mp.dps=80;mp.iv.dps=80
 checks=[]
 def ck(name,yes):assert yes,name;checks.append(name)
 n,red,F,O,ops,J,mode=setup();comp=n['qcomp'];modes={}
 for name,x in [('travel',{0:s.Rational(23,108),1:s.Rational(1,12),4:s.Rational(29,54)}),('homogeneous',{0:s.Rational(9999,400),4:s.Rational(10001,400)})]:
  v,rr=mode(x);modes[name]=rr;ck('native complete shell and O8 closure '+name,True)
  # No spinor or form slot was discarded to obtain the record relation.
  ck('R/I quadratures nonzero '+name, bool(rr['R']) and bool(rr['I']))
 # Exact baseline coefficient intertwiner at each propagation direction.
 for k in [-1,1]:
  M=n['qoadd'](red['L'],os(-s.I*k,red['N1']));Dop={(0,0):cs(-s.I*k,n['qm'](n['qg'][0],n['qg'][1]))}
  ck('F M0 = D F k'+str(k),not clean(n['qoadd'](comp(F,M),os(-1,comp(Dop,F)))))
 ck('rational entry adapter agrees with native serializer',entries(F,n['signs'])==o.exact_entries(F,n['signs']))
 test=entries({(0,0):{32:1+s.I*s.sqrt(2)}},n['signs']);base=o.exact_entries({(0,0):{32:1}},n['signs'])
 exactval=lambda z:sum((s.Rational(int(c.x.numerator),int(c.x.denominator))+s.I*s.Rational(int(c.y.numerator),int(c.y.denominator)))*s.sqrt(d)for d,c in z.items())
 ck('radical entry adapter direct matrix scalar control',set(test)==set(base)and all(s.simplify(exactval(test[k])-(1+s.I*s.sqrt(2))*exactval(base[k]))==0 for k in base))
 # Waveform signs and exact Fourier sidebands; one initial hidden input excites both shifts.
 K={(5,0):n['qI'],(6,0):cs(s.Rational(-1,2),n['qm'](n['qg'][6],n['qg'][5]))};K8=comp(O,K)
 rr=modes['travel'];Wplus=os(s.Rational(1,2),n['qoadd'](rr['R'],os(s.I,rr['I'])));Wminus=os(s.Rational(1,2),n['qoadd'](rr['R'],os(-s.I,rr['I'])))
 ck('both traveling sidebands expose hidden input',bool(clean(comp(comp(F,Wplus),K8)))and bool(clean(comp(comp(F,Wminus),K8))))
 rr=modes['homogeneous'];ens={a:entries(A,n['signs'])for a,A in {'F':F,'R':rr['R'],'I':rr['I']}.items()};Fm,fe=b.dense(ens['F'],128,1024);V,ve=b.dense(ens['R'],1024,1024);Vi,vie=b.dense(ens['I'],1024,1024)
 freq=s.Rational(9999,400);certs=[]
 for k in [-1,1]:
  M=n['qoadd'](red['L'],os(-s.I*k,red['N1']));em=entries(M,n['signs']);A,ae=b.dense(em,1024,1024)
  nblocks,labels=connected_components(csr_matrix(A),directed=False);ck('two exact baseline blocks k'+str(k),nblocks==2)
  ck('baseline block dimensions512 k'+str(k),list(np.bincount(labels))==[512,512])
  ck('exact baseline block support k'+str(k),all(labels[i]==labels[j]for i,j in em))
  nc,_=connected_components(csr_matrix(abs(A)+abs(V)+abs(Vi)),directed=False);ck('interaction joins old blocks k'+str(k),nc==1)
  bound=b.up(b.norm(A)+ae);ck('fast admissible frequency excludes all temporal aliases k'+str(k),2*bound<float(freq))
  X=np.zeros((1024,8),complex);xe=0;graphs=[]
  for ib in range(2):
   ids=np.flatnonzero(labels==ib);T,err,g=baseline_graph(A[np.ix_(ids,ids)],ae,.73493205418446+.142618151581387j);X[np.ix_(ids,np.arange(4*ib,4*ib+4))]=T;xe=max(xe,err);graphs.append(g)
  common_radius=max(g['generator_disk_radius']for g in graphs)
  common_budgets=[b.up(g['spectral_isolation_budget']+g['complement_resolvent_norm_upper']*(common_radius-g['generator_disk_radius']))for g in graphs]
  ck('common cluster disk isolated in both blocks k'+str(k),max(common_budgets)<1)
  FV=Fm@V;efv=b.up(b.product_error(Fm,V)+fe*(b.norm(V)+ve)+b.norm(Fm)*ve)
  G=FV@X;eg=b.up(b.product_error(FV,X)+efv*b.norm(X)+(b.norm(FV)+efv)*xe)
  left=np.linalg.solve(G.conj().T@G,G.conj().T);defect=b.up(b.inverse_defect(left,G)+b.norm(left)*eg)
  ck('rank8 receiver on entire repeated cluster k'+str(k),defect<1)
  certs.append({'k':k,'generator_norm_upper':bound,'frequency':str(freq),'period':'800*pi/9999','baseline_graphs':graphs,'common_disk_radius':common_radius,'common_spectral_isolation_budgets':common_budgets,'receiver_columns':8,'receiver_error_upper':eg,'receiver_left_inverse_defect_upper':defect,'receiver_left_inverse_norm_upper':b.up(b.norm(left)/(1-defect)),'record_cluster_growth_real_lower':min(.73493205418446-g['generator_disk_radius']for g in graphs),'epsilon_scope':'There exists epsilon0>0; no numerical value certified. For 0<abs(epsilon)<epsilon0, unstable periodic cluster and nonzero output-period norm follow by analytic continuity.'})
  print('PASS baseline cluster and joint receiver k',k,'defect',defect,flush=True)
 # Controls for the periodic proof: nonzero state growth alone need not be observed.
 t,ep=s.symbols('t ep',real=True);u=s.exp(s.I*t+ep*s.sin(t))
 ck('stable commuting periodic control has unit multiplier',s.simplify(s.diff(u,t)-(s.I+ep*s.cos(t))*u)==0 and u.subs(t,2*s.pi)==u.subs(t,0))
 N=s.Matrix([[1,0],[0,-1]]);Ftoy=s.Matrix([[0,1]]);Vtoy=s.zeros(2)
 ck('invisible unstable comparator fails receiver',Ftoy*Vtoy*s.Matrix([1,0])==s.zeros(1,1))
 # Positive receiver control, a growing hidden state drives y through cos(t).
 t=s.symbols('t',real=True);y=s.exp(t)*(s.cos(t)+s.sin(t))/2-s.Rational(1,2)
 ck('periodic visible-growth comparator',s.simplify(s.diff(y,t)-s.exp(t)*s.cos(t))==0 and y.subs(t,0)==0)
 deps=['tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/dirac_threshold_memory_probe.py','tests/program-focus/cw_fermion_admission_probe.py','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py']
 out={'status':'PASS','checks':len(checks),'check_names':checks,'periodic_certificates':certs,'source_revision':'dd6f0a7258ccb2e3a02be0e4b5e5e74718450ca8','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'limits':['Native finite record, declared tangential completion, not full ambient fermion PDE.','No numeric epsilon radius or finite-strength monodromy certified. Analytic existence argument in report.','Generic spatially traveling wave requires the infinite sideband system.','Admitted bosonic coefficient does not establish common coupled action/background or physical fermion admission.']}
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path);p.add_argument('--recon',action='store_true');a=p.parse_args()
 if a.recon:reconnaissance()
 else:
  out=json.dumps(certify(),indent=2)+'\n'
  if a.output:a.output.write_text(out)
  else:print(out,end='')
