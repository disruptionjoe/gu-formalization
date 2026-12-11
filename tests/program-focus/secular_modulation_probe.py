#!/usr/bin/env python3
"""Native secular residue decomposition, not a nonlinear existence/stability proof."""
from pathlib import Path
import sys,json,ast,hashlib
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine,compact
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/secular-modulation-certificates.json'
def build():
 e=engine(D);checks=[]
 def ck(n,b):assert b,n;checks.append(n)
 def clean(v):return {k:s.expand(a) for k,a in v.items() if s.expand(a)!=0}
 def ser(v):return [[*k,str(a)] for k,a in sorted(v.items())]
 def de(v):return {(a,b):s.sympify(c) for a,b,c in v}
 cj=lambda v:{k:s.conjugate(a) for k,a in v.items()}
 T=lambda v:compact(e,v)
 B=lambda u,v:clean(add(e.Phi(e.wedge(u,v)),e.Phi(e.wedge(v,u))))
 freq=lambda k:{0:s.Rational(27,2)*k[0]-9*k[1],4:s.Rational(21,2)*k[0]-3*k[1],5:6*(k[0]-k[1])}
 trace=json.loads((ROOT/'lab/process/mean-trace-map-certificates.json').read_text());src=json.loads((ROOT/'lab/process/error-trace-certificates.json').read_text());mean=json.loads((ROOT/'lab/process/mean-residual-certificates.json').read_text());prior=json.loads((ROOT/'lab/process/mean-bounded-response-certificates.json').read_text());x=s.Symbol('x');contrib={};native={}
 for k in [(1,0),(0,1)]:
  kv=freq(k);om=kv[0];Q=sum(D[j]*v*v for j,v in kv.items());P=lambda v:e.Phi(e.wedge({(1<<j,0):s.I*a for j,a in kv.items() if a},v))
  def ev(poly,v):
   z={}
   for a in poly.all_coeffs():z=clean(add(P(z),scale(a,v)))
   return z
  m=s.Poly(x*x*s.prod(x*x+4*a*Q for a in FACTORS),x);pp,rem=s.div(m,s.Poly(x+12,x));ck('simple resonant root '+str(k),rem.is_zero and pp.eval(-12)!=0);pi=pp/pp.eval(-12);pi=s.Poly(pi,x)
  U=de(trace['native'][str(k)]['input']);f=de(src['sources'][str(k)]);pf=ev(pi,f);a=scale(3*s.I/om,pf)
  ck('input on shell '+str(k),not clean(add(P(U),scale(12,U))))
  ck('residue on shell '+str(k),not clean(add(P(a),scale(12,a))))
  ck('resonant forcing compatibility '+str(k),not ev(pi,add(T(a),f)))
  ck('projector residue derivative '+str(k),not clean(add(ev(pi,T(pf)),scale(-s.I*om/3,pf))))
  keys=sorted(set(U)|set(a));pivot=next(j for j in keys if U.get(j,0)!=0);ratio=s.simplify(a.get(pivot,0)/U[pivot]);defect=clean(add(a,scale(-ratio,U)))
  cp=clean(add(B(cj(U),a),B(U,cj(a))));contrib[str(k)]=cp
  native[str(k)]={'omega':str(om),'resonant_cubic_jet':ser(a),'complex_parallel_to_U':not defect,'candidate_ratio':str(ratio),'nonparallel_witness':ser(defect)[:3],'mean_tangent_source':ser(cp)}
  print('RESIDUE',k,len(a),'parallel',not defect,flush=True)
 r31=de(mean['mean_residual']['R31']);amp=clean(add(*contrib.values()));total=clean(add(r31,amp))
 pp={a:s.Poly(x/(-4*a)*s.prod((x+4*b)/(4*(b-a)) for b in FACTORS if b!=a),x) for a in FACTORS}
 def grow(v):
  powers=[v]
  for _ in range(max(p.degree() for p in pp.values())):powers.append(T(T(powers[-1])))
  out={}
  for a in range(-1,-13,-1):
   p=pp[a];w=clean(add(*(scale(p.nth(j),powers[j]) for j in range(p.degree()+1))));g=clean(scale(s.Rational(1,2),add(w,scale(-1/(2*s.sqrt(-a)),T(w)))))
   ck('growing projection '+str(len(checks)),not clean(add(T(g),scale(2*s.sqrt(-a),g))))
   for key,val in g.items():out[(a,*key)]=val
  return out
 slowg=grow(r31);ampg=grow(amp);fullg=grow(total);expected={tuple(k):s.sympify(row[0]) for k,row in zip(prior['output_keys'],prior['source_slope_matrix']) if s.sympify(row[0])!=0}
 ck('all coordinates secular slope match',fullg==expected)
 ck('linearity slow plus amplitude',clean(add(slowg,ampg))==expected)
 ck('resonant amplitude named minus12 projection zero',ampg.get((-12,2,3),0)==0)
 ck('p correction is phase only',native['(1, 0)']['complex_parallel_to_U'] and s.re(s.sympify(native['(1, 0)']['candidate_ratio']))==0)
 ck('m correction changes polarization',not native['(0, 1)']['complex_parallel_to_U'])
 ck('response slope tangent sum',clean(scale(-s.Rational(1,12),fullg))=={tuple(k):s.sympify(a) for k,a in zip(prior['output_keys'],prior['response_slope']) if s.sympify(a)!=0})
 # The phase rank is independent of coefficient-space truncations.
 f1=s.Matrix([freq((1,0))[j] for j in [0,4,5]]);f2=s.Matrix([freq((0,1))[j] for j in [0,4,5]])
 ck('two independent phases',s.Matrix.hstack(f1,f2).rank()==2)
 ck('explicit two phase minor',s.det(s.Matrix.hstack(f1,f2)[:2,:])==54)
 # Exact derivative of the quadratic mean graph and a phase-only control.
 tau=s.Symbol('tau',real=True);V=s.Function('V');Q0=s.Function('Q0')
 U={(2,4):s.Integer(1)};aa={(4,2):s.Integer(2)}
 expr=clean(add(e.Phi(e.wedge(add(U,scale(tau,aa)),add(U,scale(tau,aa)))),scale(-1,e.Phi(e.wedge(U,U))),scale(-tau,B(U,aa)),scale(-tau*tau,e.Phi(e.wedge(aa,aa)))))
 ck('quadratic graph tangent identity',not expr)
 key=(-12,2,3);deps=['lab/process/error-trace-certificates.json','lab/process/mean-trace-map-certificates.json','lab/process/mean-residual-certificates.json','lab/process/mean-bounded-response-certificates.json','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py']
 return {'id':'secular-modulation-2026-12-11','basis_commit':'9ac60292735cf3f3888150124e9f1b3661f11b73','preregistration_commit':'32c90d603','outcome':'ESTABLISHED','scope':'Native resonant and mean graph jets at original two inputs, frozen printed kappa12 formal epsilon4 hierarchy; no genuine two-phase family or uniform nonlinear remainder.','actual_delta':'ESTABLISHED exact formal decomposition of the secular mean slope into slow mean-corrector and resonant amplitude-graph tangent jets. Genuine two-phase resummation and controlled nonlinear remainder remain UNDETERMINED.','native':native,'mean_source_parts':{'slow':ser(r31),'amplitude':ser(amp)},'named_output':{'key':list(key),'slow_source_slope':str(slowg.get(key,0)),'amplitude_source_slope':str(ampg.get(key,0)),'total_source_slope':str(fullg[key]),'response_slope':str(-fullg[key]/12)},'amplitude_growing_mean_projection':[[list(k),str(v)] for k,v in sorted(ampg.items())],'phase_rank':2,'single_phase_family_transfer':'RULED OUT as direct containment of these two independent leading phases','nonlinear_resummation':'UNDETERMINED','missing_object':'Common two-phase nonlinear solution family/graph with uniform residual and propagator bounds controlling the growing mean sectors on a nonzero slow-time interval','checks':checks,'exact_assertions':len(checks),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}
if __name__=='__main__':
 d=build()
 if '--verify' in sys.argv:assert json.loads(OUT.read_text())==d
 else:OUT.write_text(json.dumps(d,indent=2)+'\n')
 print('PASS',d['exact_assertions'],d['named_output'])
