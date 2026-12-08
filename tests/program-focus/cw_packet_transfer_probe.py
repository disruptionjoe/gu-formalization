#!/usr/bin/env python3
"""Exact full-carrier controls for the written finite-horizon packet theorem.

No spatial grid, Fourier cutoff, fitted norm, physical bar or ambient-domain claim.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import argparse,hashlib,json,sys
sys.dont_write_bytecode=True
import sympy as s
import cw_driven_fermion_probe as cw
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
from printed_equation_jets_symbol_probe import engine
ROOT=Path(__file__).resolve().parents[2]

def run():
 checks=[]
 def ck(name,yes):
  assert bool(yes),name
  checks.append(name)
 prior_path='lab/process/cw-finite-window-certificates.json';prior=json.loads((ROOT/prior_path).read_text())
 ck('finite-window certificate PASS',prior['status']=='PASS')
 for p,h in prior['dependencies'].items():ck('inherited hash '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
 ck('finite-window probe hash',hashlib.sha256((ROOT/'tests/program-focus/cw_finite_window_probe.py').read_bytes()).hexdigest()==prior['probe_sha256'])
 n,red,F,O,ops,J,mode=cw.setup();comp,plus,sc=n['qcomp'],n['qoadd'],n['qos'];identity={(j,j):n['qI'] for j in range(15)}
 N={j:n['qinv'](n['qraw'](j)) for j in [1,2,3,10,13]}
 def dagger(A):
  return {(c,r):{m:v*(-1)**(m.bit_count()*(m.bit_count()-1)//2+sum(1 for j in range(14) if m>>j&1 and n['signs'][j]<0)) for m,v in z.items()} for (r,c),z in A.items()}
 for j in [1,2,3]:ck('full E1920 base square '+str(j),comp(N[j],N[j])==identity)
 for i,j in combinations([1,2,3],2):ck('full base anticommutator '+str((i,j)),not plus(comp(N[i],N[j]),comp(N[j],N[i])))
 G=identity
 for j in [1,2,3]:G=sc(plus(G,comp(comp(dagger(N[j]),G),N[j])),Q(1,2))
 ck('full G Hermitian',dagger(G)==G)
 for j in [1,2,3]:ck('full G principal symmetry '+str(j),comp(dagger(N[j]),G)==comp(G,N[j]))
 products=[identity]
 for j in [1,2,3]:products+= [comp(P,N[j]) for P in list(products)]
 S={}
 for P in products:S=plus(S,comp(dagger(P),P))
 ck('eight squares identity with identity summand',len(products)==8 and sc(S,Q(1,8))==G)
 ck('lower not auxiliary skew',bool(plus(comp(dagger(ops['L']),G),comp(G,ops['L']))))
 for j in [10,13]:ck('negative normal square retained '+str(j),comp(N[j],N[j])==sc(identity,Q(1,n['signs'][j])))
 print('PASS full-carrier base identities',flush=True)
 e=engine(D);cov=lambda x:{(1<<j,0):c for j,c in x.items()};P=lambda x,A:e.Phi(e.wedge(cov(x),A))
 def shell(x):
  q=sum(D[j]*c*c for j,c in x.items());r2=sum(D[j]*c*c for j,c in x.items() if j)
  ck('shell q quarter '+str(len(x)),q==s.Rational(1,4));ck('strict all19 core '+str(len(x)),all(r2+s.Rational(1,4)/f>0 for f in FACTORS))
  h=lambda i:{a:s.Integer(a==i)-D[i]*x.get(i,0)*x.get(a,0)/q for a in range(14)};h4,h5=h(4),h(5)
  beta={(1<<a,1<<b):s.expand(D[b]*(h4[a]*h5[b]-h5[a]*h4[b])) for a in range(14) for b in range(14)};beta={ab:c for ab,c in beta.items() if c};ix={a:s.I*c for a,c in x.items()}
  ck('transverse A1 square '+str(len(x)),P(ix,P(ix,beta))==beta)
  v=add(beta,scale(-1,P(ix,beta)));ck('complete native shell '+str(len(x)),not add(v,P(ix,v)))
  for fn in [s.re,s.im]:ck('primary-minus quadrature '+str(len(x))+' '+str(fn),e.real_skew({a:fn(c) for a,c in v.items() if fn(c)!=0}))
  return v
 omega=s.Rational(9999,400);nn=s.Rational(10001,400);center={0:omega,4:nn};v0=shell(center);owned,rr=mode(center);ck('center equals owned full shell',v0==owned)
 r=s.Rational(1,10000);rot={0:omega,2:nn*2*r/(1+r*r),4:nn*(1-r*r)/(1+r*r)};vr=shell(rot)
 ck('rotated mode actually has base2 dependence',rot[2]!=0)
 hh=s.Rational(1,100);dist2=rot[2]**2+(rot[4]-nn)**2;ck('fixed transverse witness within core ball',dist2<hh*hh)
 low=nn*nn-2*nn*hh-hh*hh
 ck('whole declared ball in all19 core',all(low+s.Rational(1,4)/f>0 for f in FACTORS))
 ck('smooth positive frequency sheet',low>s.Rational(1,4))
 ck('positive and conjugate supports disjoint',nn>hh)
 # Same full native vertex adapter, no O8 closure imposed on perturbed packets.
 roots=[s.sqrt(abs(d)) for d in n['signs']];NN={a:n['qinv'](n['qraw'](a)) for a in range(14)}
 def vertex(v):
  native={}
  for (form,blade),c in v.items():
   assert form.bit_count()==1
   a=form.bit_length()-1;native[a,blade]=s.simplify(c*roots[a]/s.prod(roots[b] for b in range(14) if blade>>b&1))
  out={}
  for a in range(14):
   rho={b:c for (row,b),c in native.items() if row==a}
   if rho:out=n['qoadd'](out,cw.os(-1,comp(NN[a],{(j,j):rho for j in range(15)})))
  return cw.clean(out)
 for label,fn in [('R',s.re),('I',s.im)]:
  V=vertex({a:fn(c) for a,c in v0.items() if fn(c)!=0})
  ck('full center vertex intertwines '+label,not cw.clean(plus(comp(O,V),cw.os(-1,comp(rr[label],O)))))
 ck('perturbed full vertex exists without Fourier closure',bool(vertex({a:s.re(c) for a,c in vr.items() if s.re(c)!=0})))
 ck('F full compatible with O8',comp(F,O)==n['Fop'])
 # Independent exact scalar controls of Fourier normalization, support and cone transport.
 z,h=s.symbols('z h',positive=True);u=s.symbols('u',real=True);b=s.Rational(15,16)*(1-u*u)**2
 ck('compact polynomial calibration integral1',s.integrate(b,(u,-1,1))==1)
 ck('compact polynomial calibration L2 factor',s.integrate(b*b,(u,-1,1))==s.Rational(5,7))
 ck('13D approximate delta L2 exponent',s.simplify((h**-13)**2*h**13)==h**-13)
 ck('bounded norm amplitude decays exponent',s.simplify(s.sqrt(h**13))==h**s.Rational(13,2))
 t,x=s.symbols('t x',real=True);f=s.Function('f');adv=f(x-t)
 ck('speed1 transport control',s.diff(adv,t)+s.diff(adv,x)==0)
 ell,vol,T=s.symbols('ell vol T',positive=True)
 ck('local integrated readout factor',s.integrate((s.sqrt(vol)*t/(4*ell*s.sqrt(8)))**2,(t,0,T))==vol*T**3/(384*ell**2))
 def digest(A):return hashlib.sha256(json.dumps([[a,b,m,str(v)] for (a,b),cl in sorted(A.items()) for m,v in sorted(cl.items())]).encode()).hexdigest()
 deps=[prior_path,'tests/program-focus/cw_driven_fermion_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/eve_causal_triage_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py']
 return {'status':'PASS','checks':len(checks),'check_names':checks,'principal':{'carrier_dimension':1920,'base_dimensions':3,'G_positive_lower_bound':'I/8','G_sha256':digest(G),'G_block_count':len(G),'lower_G_skew':False,'negative_normal_squares':{'10':'-1/2','13':'-1/4'}},'shell':{'center_omega':str(omega),'center_normal':str(nn),'declared_ball_radius':str(hh),'spatial_square_lower_bound':str(low),'rotated_point':{str(k):str(v) for k,v in rot.items()},'rotated_distance_squared':str(dist2),'polarization_coefficient_norm_squared_at_center':str(s.expand(sum(s.conjugate(c)*c for c in v0.values())))},'packet':{'spatial_dimension':13,'profile':'fixed nonnegative smooth compact unit-ball bump, integral1','L2_squared_asymptotic':'(2*pi)^13/2 * h^-13 * ||b||2^2 * ||v(eta0)||2^2','fixed_norm_point_amplitude_bound':'O(h^(13/2))','scope':'Connection spatial-L2 on R13; fermion initial data compactly supported on observed R3; held completed base PDE only.'},'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'limits':['Written finite-propagation/Duhamel proof not replaced by finite tests.','No ambient fermion normal-jet or nonlinear coupled-domain consistency.','No physical positive energy; auxiliary base estimate retains lower growth.','Finite-window inherited interval is tiny; no long-time uniform or practical detection claim.','Fixed local amplitude costs divergent auxiliary connection norm as bandwidth shrinks.']}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path);p.add_argument('--verify',type=Path);a=p.parse_args();out=run()
 if a.verify:assert out==json.loads(a.verify.read_text()),'certificate mismatch'
 if a.output:a.output.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({k:out[k] for k in ['status','checks','principal','shell','packet']},indent=2))
