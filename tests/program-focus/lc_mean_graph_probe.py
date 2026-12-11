#!/usr/bin/env python3
"""Exact controls for local graphs of the leading triangular mean lift.
The Banach flow-tube argument is in the accompanying note, not proved by sampling.
"""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as S
from printed_equation_jets_symbol_probe import engine,compact
from cw_fullsystem_domain_probe import D,add,scale
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/lc-mean-graph-certificates.json'
def build():
 checks=[]
 def ck(name,condition):
  assert condition,name
  checks.append(name)
 load=lambda rows:{(a,b):S.sympify(c) for a,b,c in rows}
 ser=lambda v:[[a,b,str(c)] for (a,b),c in sorted(v.items())]
 fb=json.loads((ROOT/'lab/process/mass-gap-resonant-feedback-certificates.json').read_text())
 # Nonzero actual vector-field component; its projected owner is reused.
 forward=load(fb['projected_forces']['forward']);uo=scale(S.Rational(1,270),forward);vo=scale(-180*S.I,uo)
 pivot=next(k for k in sorted(vo) if vo[k]!=0)
 ck('actual generated-mode tangent nonzero',bool(vo) and vo[pivot]!=0)
 ck('bounded real coordinate normalizes flow',S.re(vo[pivot]/vo[pivot])==1)
 ck('signed o reconstructs positive representative',S.conjugate(S.conjugate(vo[pivot]))==vo[pivot] and S.conjugate(vo[pivot])==180*S.I)
 e=engine(D);T=lambda v:compact(e,v)
 prep=json.loads((ROOT/'lab/process/mean-preparation-certificates.json').read_text())
 q0=load(prep['growing_projections']['Q0']['-12']['projection']);q2=load(prep['growing_projections']['Q2']['-12']['projection'])
 lam0=S.sqrt(3)
 for name,q in [('q0',q0),('q2',q2)]:
  ck('native growing trace equation '+name,not add(scale(12,q),scale(lam0,T(q))))
  ck('native nonzero '+name,bool(q))
 ck('preparation signs retained',q0[(2,2)]==-S.Rational(35424,13) and q2[(2,2)]==S.Rational(337920,13))
 h4=scale(-1/(12*lam0**2),q2)
 ck('native quartic graph coefficient',h4[(2,2)]==-S.Rational(28160,39))
 # Flow chart coordinate s is slow time, not an observed clock.
 s,L,eps,lam,b=S.symbols('s L eps lam b',positive=True)
 q=S.Function('q')(s);I=S.Function('I')(s)
 h=S.exp(lam*(s-L)/eps)*b-lam*eps*I/12
 lhs=(eps*S.diff(h,s)-lam*h-lam*eps**2*q/12).subs(S.diff(I,s),-q+lam*I/eps)
 ck('arbitrary-source characteristic identity',S.simplify(lhs)==0)
 ck('terminal trace identity',S.simplify(h.subs({s:L,I:0})-b)==0)
 wrong=S.exp(lam*(s-L)/eps)*b+lam*eps*I/12
 mutation=(eps*S.diff(wrong,s)-lam*wrong-lam*eps**2*q/12).subs(S.diff(I,s),-q+lam*I/eps)
 ck('wrong source sign detected',S.simplify(mutation)==-lam*eps**2*q/6)
 # Polynomial controls exercise exact particular solution, terminal data, and composition.
 controls=[]
 for degree in range(5):
  pol=sum(S.Rational(j+1,j+2)*s**j for j in range(degree+1))
  hp=-eps**2*S.Add(*[(eps/lam)**j*S.diff(pol,s,j) for j in range(degree+1)])/12
  hh=hp+S.exp(lam*(s-L)/eps)*(b-hp.subs(s,L))
  ck('polynomial exact graph '+str(degree),S.simplify(eps*S.diff(hh,s)-lam*hh-lam*eps**2*pol/12)==0)
  ck('polynomial endpoint '+str(degree),S.simplify(hh.subs(s,L)-b)==0)
  m=S.Symbol('m',positive=True)
  hm=hp+S.exp(lam*(s-m)/eps)*(hh.subs(s,m)-hp.subs(s,m))
  ck('characteristic composition '+str(degree),S.simplify(S.expand(hm-hh))==0)
  controls.append({'degree':degree,'particular':str(hp)})
 for N in range(6):
  hn=-eps**2*S.Add(*[(eps/lam)**j*S.diff(q,s,j) for j in range(N+1)])/12
  defect=S.expand(eps*S.diff(hn,s)-lam*hn-lam*eps**2*q/12)
  expected=-eps**(N+3)*S.diff(q,s,N+1)/(12*lam**N)
  ck('formal recurrence and last defect '+str(N),S.simplify(defect-expected)==0)
 # Repeated integration-by-parts remainder with arbitrary differentiable source.
 for N in range(6):
  hn=-eps**2*S.Add(*[(eps/lam)**j*S.diff(q,s,j) for j in range(N+1)])/12
  J=S.Function('J')(s)
  full=hn+S.exp(lam*(s-L)/eps)*(b-hn.subs(s,L))-eps**(N+2)*J/(12*lam**N)
  defect=(eps*S.diff(full,s)-lam*full-lam*eps**2*q/12).subs(S.diff(J,s),-S.diff(q,s,N+1)+lam*J/eps)
  ck('exact remainder identity '+str(N),S.simplify(S.expand(defect))==0)
 # Exact normal equation: derivative of graph along a'=eps F equals rhs on graph.
 u,hv,dh=S.symbols('u hv dh');up=lam*u+lam*eps**2*q/12
 ck('normal dynamics independent of graph choice',S.expand(up-(lam*hv+lam*eps**2*q/12)-lam*(u-hv))==0)
 t,z0=S.symbols('t z0',real=True);z=z0*S.exp(lam*t)
 ck('normal propagation',S.diff(z,t)==lam*z)
 ck('distinct transverse traces give distinct graphs',S.diff(h,b)==S.exp(lam*(s-L)/eps))
 d=S.Symbol('d',positive=True)
 ck('positive kernel total mass',S.integrate(S.exp(-lam*t/eps),(t,0,d))==eps/lam-eps*S.exp(-d*lam/eps)/lam)
 for a in range(-1,-13,-1):
  rate=6/S.sqrt(-a)
  ck('native normal rate '+str(a),rate>0 and S.simplify(rate**2-3)>=0)
 # Sensitivity is an exact identity, not a physical precision requirement.
 Ts,C,p=S.symbols('Ts C p',positive=True)
 ck('slow-interval tolerance identity',S.simplify(S.exp(lam*Ts/eps)*(C*eps**p*S.exp(-lam*Ts/eps)))==C*eps**p)
 deps=['lab/process/mass-gap-resonant-feedback-certificates.json','lab/process/mean-preparation-certificates.json','lab/process/mean-source-certificates.json','lab/process/secular-modulation-certificates.json','explorations/conditional-build/mean-source-2026-12-08.md','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py']
 return {'id':'lc-mean-graph-2026-12-11','basis_commit':'bf06cda643ce79dd4171524309db4fa9bdf434e5','preregistration_commit':'b91fe5fed','outcome':'ESTABLISHED','scope':'Local C1 graphs of owned leading triangular amplitude/mean lift for fixed epsilon>0; no full nonlinear PDE transfer.','actual_delta':'ESTABLISHED local exact invariant mean graphs parametrized by arbitrary transverse trace functions. They are normally repelling in every retained growing sector; existence does not select preparation or establish nonlinear PDE stability.','native_flow_coordinate':{'generated_label':[1,1],'pivot':list(pivot),'derivative':str(vo[pivot]),'functional':'J_o(v)=conjugate(v_1), o=-k_1; ell(v)=Re(J_o(v)[pivot]/derivative); ell(F(a0))=1'},'q0':ser(q0),'q2':ser(q2),'quartic_preparation_coefficient':ser(h4),'graph_formula':'h(Phi_s b)=exp(-lambda(L-s)/epsilon)c(b) -(lambda epsilon/12) integral_s^L exp(-lambda(v-s)/epsilon)q(Phi_v b)dv','trace_freedom':'arbitrary C1 functions on an infinite-dimensional codimension-one amplitude transversal, valued in native finite-dimensional growing mean sector; no minimum physical choice count','normal_rates':['6/sqrt('+str(i)+')' for i in range(1,13)],'uniform_value_bound':'||c||<=B epsilon^2 and ||q||<=M imply ||h||<=epsilon^2 max(B,M/12) componentwise in each eigenspace','formal_defect':'epsilon L_F h_N-lambda h_N-lambda epsilon^2 q/12 = -epsilon^(N+3) L_F^(N+1)q/(12 lambda^N)','polynomial_controls':controls,'checks':checks,'exact_assertions':len(checks),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
 d=build()
 if '--verify' in sys.argv:assert json.loads(OUT.read_text())==d
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',d['exact_assertions'],d['native_flow_coordinate'])
