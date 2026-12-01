#!/usr/bin/env python3
"""Actual John parameter curvature of the owned transported graph/dual extension.
Finite coefficient identities and calibrated action controls; no physical bar law.
"""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/native-graph-variation-certificates.json'
def real_john_admission():
 from printed_equation_jets_symbol_probe import engine
 from cw_fullsystem_domain_probe import D,add as fa,scale as fs
 e=engine(D);f={0:s.Integer(1),1:s.Integer(1),4:s.Integer(6)};seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
 def P(k,T):return e.Phi(e.wedge({(1<<j,0):s.I*v for j,v in k.items()if v},T))
 T=fa(fs(12,seed),fs(-1,P(f,seed)));fm={j:-v for j,v in f.items()};Tm={z:s.conjugate(v)for z,v in T.items()}
 checks={'first positive-frequency mode':not fa(fs(12,T),P(f,T)),'first negative-frequency mode':not fa(fs(12,Tm),P(fm,Tm)),'conjugate reality':Tm==fa(fs(12,seed),fs(-1,P(fm,seed)))}
 x=s.Symbol('x');corrections=[]
 pairs=[({j:2*v for j,v in f.items()},e.Phi(e.wedge(T,T))),({},fa(e.Phi(e.wedge(T,Tm)),e.Phi(e.wedge(Tm,T)))),({j:2*v for j,v in fm.items()},e.Phi(e.wedge(Tm,Tm)))]
 for idx,(k,force)in enumerate(pairs):
  q=sum(D[j]*v*v for j,v in k.items());m=x*(x*x-48*q)*(x*x+4*q);den=m.subs(x,-12);h=s.div(m-den,x+12,x)[0];v=force;corr={}
  for j in range(5):corr=fa(corr,fs(h.expand().coeff(x,j)/den,v));v=P(k,v)
  checks['same-mode quadratic residual '+str(idx)]=not fa(fa(fs(12,corr),P(k,corr)),force);corrections.append(corr)
 checks['mixed zero-frequency force vanishes']=not pairs[1][1]
 checks['quadratic conjugate reality']=corrections[2]=={z:s.conjugate(v)for z,v in corrections[0].items()}
 return checks,{'double_frequency_denominator':'58475520','positive_correction_terms':len(corrections[0]),'mixed_correction_terms':len(corrections[1])}

def run():
 n,ops,M,J,H,X,N=fixture();comp,add,scale=[n[k]for k in ['qcomp','qoadd','qos']];checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 vs,res=john_vertices(n,N);Ca,Cb=vs['first_real'],vs['first_imag']
 Ba,Ca0=comp(comp(M,Ca),H),comp(comp(X,Ca),J)
 Bb,Cb0=comp(comp(M,Cb),H),comp(comp(X,Cb),J)
 curvature=add(comp(Bb,Ca0),scale(comp(Ba,Cb0),-1))
 admission,admission_data=real_john_admission()
 for name,ok in admission.items():ck(name,ok)
 ck('both coefficient vertices nonzero',bool(Ca) and bool(Cb))
 ck('record graph split',not comp(M,H) and not comp(X,J))
 ck('native endpoint witness',Ca0[0,1][210]==F(1,48))
 ck('native curvature witness gamma078',curvature[5,4][385]==F(-11,2))
 ck('native curvature witness gamma178',curvature[5,4][386]==F(-11,6))
 ck('full native curvature witness block',curvature[5,4]=={385:F(-11,2),386:F(-11,6)})
 ck('split-independent expression for curvature',curvature==add(comp(comp(M,comp(Cb,comp(H,comp(X,Ca)))),J),scale(comp(comp(M,comp(Ca,comp(H,comp(X,Cb)))),J),-1)))
 # Exact independent low-dimensional control, including a nontrivial chart.
 t,a,b,c=s.symbols('t a b c',real=True)
 U=s.exp((1+c)*t)*s.Matrix([[1,b*t],[a*t,1+a*b*t*t]])
 m=s.Matrix([[1,0]]);j=m.T;p=m*U*j;l=U*j*p.inv();e=p*m*U.inv();g=s.simplify(s.diff(U,t)*U.inv());B=s.simplify(s.diff(p,t)*p.inv())
 zero=lambda z: s.simplify(z)==s.zeros(*z.shape)
 ck('control dual left inverse',zero(e*l-s.eye(1)))
 ck('control literal chart',zero(m*l-s.eye(1)))
 ck('primal tangency action identity',zero(s.diff(l,t)-g*l+l*B))
 ck('dual tangency action identity',zero(s.diff(e,t)-B*e+e*g))
 ga=s.simplify(e*s.diff(l,a));gb=s.simplify(e*s.diff(l,b));ff=s.simplify(s.diff(gb,a)-s.diff(ga,b)+ga*gb-gb*ga)
 ck('control curved extension',ga==s.Matrix([[-b*t*t]]) and gb==s.zeros(1) and ff==s.Matrix([[t*t]]))
 for par in [a,b,c]:
  k=s.simplify(s.diff(p,par)*p.inv())
  ck('reduced variation '+str(par),zero(s.diff(B,par)-s.diff(k,t)-k*B+B*k))
 # Fixed original endpoint variation cannot be absorbed in the record if M dl=0.
 ck('endpoint normal motion despite unchanged literal record',zero(m*s.diff(l,a)) and not zero(s.diff(l,a)))
 # Changing extension really changes curvature: not invariant under ALL bar laws.
 ck('alternative extension flat control',zero(m*l-s.eye(1)) and zero(m*s.diff(l,a)) and zero(m*s.diff(l,b)))
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/native_graph_current_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/compact_invariant_state_probe.py']
 return dict(status='PASS',checks=len(checks),check_names=checks,real_history_admission=admission_data,native_curvature={'block':[5,4],'blade385':'-11/2','blade386':'-11/6','nonzero_blocks':len(curvature)},endpoint_witness={'block':[0,1],'blade210':'1/48'},scope='K95 actual first John quadratures, fixed transported imJ seed and E=P M U^-1. Curvature is extension-dependent, not a source invariant.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d))
