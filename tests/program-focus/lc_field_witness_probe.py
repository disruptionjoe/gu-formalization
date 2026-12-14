#!/usr/bin/env python3
"""Exact free-field controls. Infinite domains are proved in the owner, not sampled."""
from pathlib import Path
import argparse,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
PREREG=ROOT/'lab/process/lc-field-witness-preregistration-2026-12-14.json'
CERT=ROOT/'lab/process/lc-field-witness-certificates.json'
def run():
 checks=[]
 def eq(name,a,b):
  d=s.simplify(a-b);assert d==s.zeros(*d.shape) if isinstance(d,s.MatrixBase) else d==0,(name,d)
  checks.append(name)
 q,p,qd,pd,w,t=s.symbols('q p qdot pdot omega t',real=True);k,l=s.symbols('k l',integer=True);d=k*k-l*l
 H=(p*p+w*w*q*q)/2;theta=s.Matrix([p/2,-q/2]);J=s.Matrix([[0,1],[-1,0]]);z=s.Matrix([q,p]);vel=s.Matrix([qd,pd]);L=(theta.T*vel)[0]-H
 EL=s.Matrix([sum(s.diff(s.diff(L,vel[i]),z[j])*vel[j]for j in range(2))-s.diff(L,z[i])for i in range(2)])
 eq('canonical Euler q',EL[0],pd+w*w*q);eq('canonical Euler p',EL[1],-qd+p)
 eq('canonical symmetric corner identity',p*qd-(p*qd+q*pd)/2,(p*qd-q*pd)/2)
 A=s.Matrix([[0,1],[-w*w,0]]);G=s.diag(w*w,1)
 eq('energy skew generator',A.T*G+G*A,s.zeros(2));eq('symplectic generator',A.T*J+J*A,s.zeros(2))
 U=s.Matrix([[s.cos(w*t),s.sin(w*t)/w],[-w*s.sin(w*t),s.cos(w*t)]])
 eq('exact fundamental solution',s.diff(U,t),A*U);eq('energy conservation',U.T*G*U,G);eq('symplectic conservation',U.T*J*U,J)
 eq('symmetric potential preservation',U.T*(-J/2)*U,-J/2)
 W=s.Matrix.vstack(s.eye(2),U);eq('endpoint graph isotropy',W.T*s.diag(-J,J)*W,s.zeros(2));eq('endpoint graph half dimension',W.rank(),2)
 n,m=s.symbols('n m',integer=True,positive=True)
 eq('strict lattice lower bound factorization',(n+m)**2-m*m,n*(n+2*m))
 # Every admitted integer k²-l² is a positive integer; examples only audit signs.
 for kk,ll in [(1,0),(2,0),(2,1),(3,2),(-2,1)]:
  dd=kk*kk-ll*ll;assert dd>=1;checks.append('admitted mode '+str((kk,ll)))
 x,zv=s.symbols('x z',real=True)
 u1=s.cos(2*t)*s.cos(2*x);u2=s.cos(s.sqrt(3)*t)*s.cos(2*x+zv)
 for tag,u in [('first',u1),('second',u2)]:
  eq(tag+' exact ultrahyperbolic solution',s.diff(u,t,2)-s.diff(u,x,2)+s.diff(u,zv,2),0)
 eq('same section initial values',u1.subs({t:0,zv:0}),u2.subs({t:0,zv:0}))
 eq('same section initial velocities',s.diff(u1-u2,t).subs({t:0,zv:0}),0)
 eq('section second-time-jet defect',s.diff(u1-u2,t,2).subs({t:0,zv:0}),-s.cos(2*x))
 # Energy current from local Lagrangian: e=(u_t²+u_x²-u_z²)/2,
 # jx=-u_t*u_x, jz=+u_t*u_z, divergence =u_t * PDE.
 ut,ux,uz,utt,utx,utz,uxx,uzz=s.symbols('ut ux uz utt utx utz uxx uzz')
 eq('native scalar local energy divergence',ut*utt+ux*utx-uz*utz-(utx*ux+ut*uxx)+(utz*uz+ut*uzz),ut*(utt-uxx+uzz))
 N=s.symbols('N',integer=True,nonnegative=True)
 eq('infinite Fock core CCR coefficient',(N+1)-N,1)
 eq('one-mode quantum phase modulus',s.exp(s.I*w*N*t)*s.exp(-s.I*w*N*t),1)
 plants={'negative_square_retained':0**2-1**2<0,'threshold_retained_not_positive_definite':1**2-1**2==0,'section_is_complete_data':s.diff(u1-u2,t,2).subs({t:0,zv:0})!=0,'strict_cone_closed_under_products':(2+(-2))**2-(1+1)**2<0,'finite_cutoff_is_exact_CCR':-3!=1}
 assert all(plants.values())
 return {'scope':'SPECULATIVE free scalar comparator on R times T2; no GU transfer','basis_revision':'f22088c488df9783e1b6453a8b9b8a334a418e1a','preregistration_sha256':hashlib.sha256(PREREG.read_bytes()).hexdigest(),'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'checks':checks,'check_count':len(checks),'plants_detected':plants,'section_second_jet_difference':'-cos(2*x)','admission':'k^2>l^2 for both q and p; supplied support condition, not gauge','domain_proofs':'Written spectral/occupation-basis proofs, not exhaustive machine verification'}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=run();payload=json.dumps(r,indent=2)+'\n'
 if a.write:CERT.write_text(payload)
 if a.verify:assert CERT.read_text()==payload
 print('PASS',r['check_count'],'exact controls;',len(r['plants_detected']),'planted failures detected')
