#!/usr/bin/env python3
"""Convention-sensitive John real-form fidelity audit; no physical bar selected."""
from pathlib import Path
import sys, json, hashlib, argparse
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D,add,scale
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/native-john-real-form-certificates.json'
def run():
 e=engine(D);checks=[]
 def ck(name,condition):
  assert condition,name
  checks.append(name)
 def sharp(A,minus=True):
  return {z:s.conjugate(v)*(-1)**(z[1].bit_count()*(z[1].bit_count()+(1 if minus else -1))//2) for z,v in A.items()}
 def P(f,A):return e.Phi(e.wedge({(1<<j,0):s.I*v for j,v in f.items()if v},A))
 seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
 f={0:1,1:1,4:6};fm={j:-v for j,v in f.items()}
 T=add(scale(12,seed),scale(-1,P(f,seed)));Tm={z:s.conjugate(v)for z,v in T.items()}
 R={z:s.re(v)for z,v in T.items()if s.re(v)};Im={z:s.im(v)for z,v in T.items()if s.im(v)}
 ck('native R is nonzero grade one',bool(R)and {z[1].bit_count()for z in R}=={1})
 ck('native I is nonzero grade two',bool(Im)and {z[1].bit_count()for z in Im}=={2})
 for name,A in [('R',R),('I',Im)]:ck(name+' primary-minus skew',not add(sharp(A),A))
 ck('Fourier reality minus frequency equals negative sharp',Tm==scale(-1,sharp(T)))
 ck('positive frequency residual',not add(scale(12,T),P(f,T)))
 ck('negative frequency residual',not add(scale(12,Tm),P(fm,Tm)))
 ck('plus pairing differs on R',not add(sharp(R,False),scale(-1,R)))
 ck('plus pairing agrees on I',not add(sharp(Im,False),Im))
 # Do not infer real-space reality from a single complex Fourier coefficient.
 ck('individual Fourier coefficient is not skew',bool(add(sharp(T),T)))
 theta=s.symbols('theta',real=True)
 A=add(scale(s.cos(theta),R),scale(-s.sin(theta),Im))
 ck('full real history is primary-minus skew',not add(sharp(A),A))
 ck('wrong pairing full history fails',bool(add(sharp(A,False),A)))
 # Same-mode quadratic completion, using the already-owned exact inverse polynomial.
 x=s.Symbol('x');corr=[]
 pairs=[({j:2*v for j,v in f.items()},e.Phi(e.wedge(T,T))),({},add(e.Phi(e.wedge(T,Tm)),e.Phi(e.wedge(Tm,T)))),({j:2*v for j,v in fm.items()},e.Phi(e.wedge(Tm,Tm)))]
 for index,(k,force) in enumerate(pairs):
  q=sum(D[j]*v*v for j,v in k.items());m=x*(x*x-48*q)*(x*x+4*q);den=m.subs(x,-12);h=s.div(m-den,x+12,x)[0];v=force;C={}
  for j in range(5):C=add(C,scale(h.expand().coeff(x,j)/den,v));v=P(k,v)
  ck('quadratic residual '+str(index),not add(add(scale(12,C),P(k,C)),force));corr.append(C)
 ck('quadratic conjugate sharp reality',corr[2]==scale(-1,sharp(corr[0])))
 ck('quadratic zero-frequency skew',not add(sharp(corr[1]),corr[1]))
 # All Clifford grades represented; finite controls supplement the written insertion proof.
 for degree in range(15):
  B={(3,(1<<degree)-1):s.Integer(1)}
  ck('Phi commutes primary-minus sharp grade '+str(degree),sharp(e.Phi(B))==e.Phi(sharp(B)))
  ck('Phi anticommutes plus control grade '+str(degree),sharp(e.Phi(B),False)==scale(-1,e.Phi(sharp(B,False))))
 # Direct induced spinor/form pairing: exact native principal and lower Green test.
 from native_graph_preservation_probe import fixture
 from fractions import Fraction as F
 n,ops,M,J,H,X,N=fixture();comp=n['qcomp'];oa=n['qoadd'];os=n['qos']
 weights=[F(1,d)for d in n['signs']]+[F(-1)]
 def slotsharp(B):
  return {(b,a):{m:c*(-1)**(m.bit_count()*(m.bit_count()+1)//2)*weights[a]/weights[b]for m,c in v.items()}for(a,b),v in B.items()}
 lam=s.symbols('lambda',real=True)
 for j in range(4):
  Aj=n['qraw'](j)
  ck('principal relative weight forced '+str(j),s.simplify(lam*n['signs'][j]*Aj[14,j][0]+Aj[j,14][0])==lam+1)
  ck('principal sharp skew all blocks '+str(j),not oa(slotsharp(Aj),Aj))
 C=os(comp(n['qraw'](0),ops['L']),-1)
 defect=oa(slotsharp(C),os(C,-1))
 ck('held lower reconstruction',os(n['qinv'](C),-1)==ops['L'])
 ck('Green lower defect witness',defect[4,0][2068]==F(-1,4))
 ck('witness blade is 2 4 11',2068==(1<<2)+(1<<4)+(1<<11))
 for j in range(4):ck('base density cannot supply witness '+str(j),not n['qraw'](j).get((4,0),{}).get(2068,0))
 # Formal-adjoint controls with compatible selfadjoint lower term and a density correction.
 Ac=s.Matrix([[0,1],[-1,0]]);Cc=s.diag(2,3);b=s.symbols('b',real=True)
 ck('formal adjoint compatible control',Ac.T==-Ac and Cc.T==Cc)
 Cweighted=Cc+b*Ac/2
 ck('density correction sign control',Cweighted.T-Cweighted==-b*Ac)
 # Kinematic real bilinear need not be positive; it is not the completed current.
 K=s.diag(1,-1);a=s.I*s.diag(1,2);current=s.I*K*a
 ck('indefinite bar control is real',current==current.conjugate().T)
 ck('real current control not positive',current.det()<0)
 # Native primary-minus connection condition alone selects no positive preparation norm.
 deps=['tests/program-focus/source_action_deep_algebra.py','tests/program-focus/native_graph_variation_probe.py','tests/program-focus/native_john_preparation_kernel_probe.py','tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/compact_invariant_state_probe.py','explorations/conditional-build/printed-nonlinear-transfer-2026-11-27.md','explorations/conditional-build/riemann-realform-transfer-2026-11-27.md','explorations/conditional-build/source-action-dynamics-and-continuation-2026-11-25.md']
 return dict(status='PASS',checks=len(checks),check_names=checks,quadrature_grades={'R':[1],'I':[2]},primary_minus_blade_sign='(-1)^(r(r+1)/2)',quadratic_terms=[len(c)for c in corr],green_test={'relative_scalar_weight':'-1','defect_block':[4,0],'blade':2068,'coefficient':'-1/4','density_coefficients':['0']*4},scope='K95 connection fidelity through same-mode quadratic order; fixed completed base operator, direct spinor/form pairing with constant real relative scalar weight, all positive C1 scalar base densities. No physical-bar selection or full ambient adjoint claim.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d))
