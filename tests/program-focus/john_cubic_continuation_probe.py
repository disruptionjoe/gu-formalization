#!/usr/bin/env python3
"""Exact next-order test for the existing real John history. No physical selection.
Full-carrier obstruction additionally uses the owned nonzero-symbol semisimplicity.
"""
from pathlib import Path
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D,FACTORS,add as fa,scale as fs
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/john-cubic-continuation-certificates.json'
def build():
 e=engine(D);f={0:s.Integer(1),1:s.Integer(1),4:s.Integer(6)};seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
 def P(n,T):return e.Phi(e.wedge({(1<<j,0):s.I*n*v for j,v in f.items()},T))
 def B(T,U):return fa(e.Phi(e.wedge(T,U)),e.Phi(e.wedge(U,T)))
 def cj(T):return {k:s.conjugate(v)for k,v in T.items()}
 def act(poly,n,F):
  poly=s.Poly(poly,x);v=F;out={}
  for j in range(poly.degree()+1):out=fa(out,fs(poly.nth(j),v));v=P(n,v)
  return out
 def L(n,V):return fa(fs(12,V),P(n,V))
 checks=[]
 def ck(name,ok):assert ok,name;checks.append(name)
 x=s.Symbol('x');T=fa(fs(12,seed),fs(-1,P(1,seed)));Tm=cj(T)
 ck('actual first mode',not L(1,T));ck('actual conjugate first mode',not L(-1,Tm))
 ck('K95 nonnull square36',sum(D[j]*v*v for j,v in f.items())==36)
 ck('mixed quadratic zero',not B(T,Tm))
 force=e.Phi(e.wedge(T,T));m=x*(x*x-48*144)*(x*x+4*144);den=m.subs(x,-12)
 U=act(s.div(m-den,x+12,x)[0]/den,2,force)
 ck('owned quadratic denominator',den==58475520)
 ck('owned quadratic size59',len(U)==59)
 ck('owned exact quadratic residual',not fa(L(2,U),force))
 ck('quadratic conjugate residual',not fa(L(-2,cj(U)),e.Phi(e.wedge(Tm,Tm))))
 # Full nonnull symbol factors: x=0 and x²=-4 a q, a in FACTORS.
 ck('no full-carrier second harmonic kernel',all(144+4*a*144!=0 for a in FACTORS))
 ck('zero-frequency operator12I',not P(0,T) and bool(fs(12,T)))
 F1=B(Tm,U);F3=B(T,U);vs={};polys={};ranks={}
 for n,F in [(1,F1),(3,F3)]:
  v=[F]
  for j in range(3):v.append(P(n,v[-1]))
  keys=sorted(set().union(*(set(a)for a in v)));mat=s.Matrix([[a.get(k,0)for a in v]for k in keys]);polys[n]=x*(x*x-144*n*n);ranks[n]=mat[:,:3].rank();vs[n]=v
  ck('actual cubic cyclic identity '+str(n),not fa(v[3],fs(-144*n*n,v[1])))
  ck('cyclic degree exactly3 '+str(n),ranks[n]==3)
 R=fa(fs(s.Rational(1,288),vs[1][2]),fs(s.Rational(-1,24),vs[1][1]));rho=s.Rational(109248,235);mu=rho/12
 ck('nonzero resonant projection proportional to T',bool(R) and not fa(R,fs(-rho,T)))
 ck('projected vector eigenvalue minus12',not L(1,R))
 ck('residue coefficient witness',R[64,128]==s.Rational(1310976,235))
 ck('spectral projection polynomial',s.rem((x+12)*(x*x/288-x/24),polys[1],x)==0)
 inv=s.interpolate([(-12,0),(0,-s.Rational(1,12)),(12,-s.Rational(1,24))],x)
 V1=act(inv,1,F1);V3=act(s.div(polys[3]-polys[3].subs(x,-12),x+12,x)[0]/polys[3].subs(x,-12),3,F3)
 ck('fundamental regular complement solved',not fa(L(1,V1),fa(F1,fs(-1,R))))
 ck('third harmonic solved',not fa(L(3,V3),F3))
 ck('third harmonic inverse denominator',polys[3].subs(x,-12)==13824)
 # z=f.x: derivative of z contributes Phi(f wedge T)=P(if)T/i.
 dzT=fs(-s.I,P(1,T))
 ck('secular derivative is12iT',not fa(dzT,fs(-12*s.I,T)))
 ck('secular coefficient cancels residue',not fa(fs(s.I*mu,dzT),R))
 ck('regular plus secular fundamental residual',not fa(fa(L(1,V1),F1),fs(s.I*mu,dzT)))
 ck('uniform phase shift real and forced in this ansatz',mu==s.Rational(9104,235) and s.im(mu)==0)
 ck('shifted-frequency fundamental residual',not fa(fa(L(1,V1),F1),fs(mu,P(1,T))))
 ck('negative fundamental cubic reality',not fa(B(T,cj(U)),fs(-1,cj(F1))))
 ck('negative third harmonic cubic reality',not fa(B(Tm,cj(U)),fs(-1,cj(F3))))
 ck('conjugate secular residual',not fa(fa(L(-1,cj(V1)),cj(F1)),fs(-s.I*mu,cj(dzT))))
 # A negative control: cubic spectral projector is not a full-carrier projector.
 arbitrary={(2,0):s.Integer(1)}
 ck('cyclic polynomial not claimed universal',bool(act(polys[1],1,arbitrary)))
 deps=['tests/program-focus/native_graph_variation_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md']
 return dict(status='PASS',checks=len(checks),check_names=checks,frequency={str(k):str(v)for k,v in f.items()},terms={'T':len(T),'U':len(U),'F1':len(F1),'F3':len(F3),'R':len(R),'V1':len(V1),'V3':len(V3)},cyclic_polynomials={str(n):str(polys[n])for n in [1,3]},rho=str(rho),uniform_phase_shift=str(mu),residue_witness={'form_mask':64,'clifford_blade':128,'value':str(R[64,128])},scope='K95 selected frozen printed low-Phi operator kappa12, same real single-frequency John seed. Through cubic only. Full-carrier no regular fixed-frequency continuation uses owned semisimplicity at nonzero eigenvalue. No claim of physical dispersion, global L2, convergence or long-time boundedness.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d,indent=2))
