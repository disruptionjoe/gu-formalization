#!/usr/bin/env python3
"""Mixed-boundary action response and actual John barred-endpoint mismatch.
No physical boundary law selected; base-space smooth-core comparator only.
"""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
from native_graph_variation_probe import real_john_admission
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/native-boundary-current-certificates.json'
def run():
 n,ops,M,J,H,X,N=fixture();comp=n['qcomp'];checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 admission,_=real_john_admission()
 for name,v in admission.items():ck(name,v)
 vs,_=john_vertices(n,N);C=vs['first_real'];B=comp(comp(M,C),H)
 ck('native terminal-bar mismatch block',B[11,0]=={195:F(12)})
 ck('initial barred restriction annihilates H',not comp(M,H))
 # Independent exact finite control: arbitrary invertible U path, nonconstant chart.
 t,T,a,b,c=s.symbols('t T a b c',real=True)
 def U(z):return s.exp(c*z)*s.Matrix([[1,b*z],[a*z,1+a*b*z*z]])
 m=s.Matrix([[1,0]]);j=m.T;ut=U(t);uf=U(T);p=m*ut*j;pf=m*uf*j;l=ut*j*p.inv();et=p*pf.inv()*m*uf*ut.inv();e0=p*m*ut.inv();g=s.simplify(s.diff(ut,t)*ut.inv());br=s.simplify(s.diff(p,t)*p.inv())
 zero=lambda z:s.simplify(z)==s.zeros(*z.shape)
 ck('mixed dual left inverse',zero(et*l-s.eye(1)))
 ck('mixed final bar equals literal M',zero(et.subs(t,T)-m))
 ck('mixed dual adjoint transport',zero(s.diff(et,t)-br*et+et*g))
 ck('old extension differs at final endpoint',not zero(e0.subs(t,T)-m))
 ck('mixed initial extension depends on future endpoint',not zero(et.subs(t,0)-m))
 alpha,beta=s.symbols('alpha beta',real=True);u=ut*j*alpha;row=beta*m*uf*ut.inv();lam=beta*pf*p.inv()
 ck('initial-column solution',zero(s.diff(u,t)-g*u))
 ck('final-row adjoint solution',zero(s.diff(row,t)+row*g))
 ck('restricted barred coordinate',zero(row*l-lam))
 ck('mixed row reconstruction',zero(lam*et-row))
 ck('on-shell generating function',s.simplify((row*u)[0]-(beta*pf*alpha)[0])==0)
 # Duhamel variation controls at independent even parameters.
 for par in [a,b,c]:
  dg=s.diff(g,par);integrand=s.simplify(m*uf*ut.inv()*dg*ut*j)
  integ=integrand.applyfunc(lambda x:s.integrate(x,(t,0,T)))
  ck('full source response '+str(par),zero(s.diff(pf,par)-integ))
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/native_graph_variation_probe.py','lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md']
 return dict(status='PASS',checks=len(checks),check_names=checks,bar_endpoint_witness={'block':[11,0],'blade195':'12'},scope='K95 same moving graph; arbitrary independent initial column and terminal row data with the canonical mixed endpoint term. Comparator, not source-selected boundary.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d))
