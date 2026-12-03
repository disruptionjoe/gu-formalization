#!/usr/bin/env python3
"""Exact native packet-kernel coefficients and full branch-variation controls.
Analytic L2 convergence and positive-metric similarity are proved in the report,
not by this finite certificate. No physical source prescription is selected.
"""
from pathlib import Path
import argparse, hashlib, json, sys
sys.dont_write_bytecode=True
import sympy as s
from native_graph_preservation_probe import fixture,john_vertices
from native_graph_variation_probe import real_john_admission
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/native-john-preparation-kernel-certificates.json'
def run():
 checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 def zero(A):return A.applyfunc(s.simplify)==s.zeros(*A.shape)
 n,ops,M,J,H,X,N=fixture();comp=n['qcomp']
 admission,data=real_john_admission()
 for name,ok in admission.items():ck('native admission '+name,ok)
 vs,res=john_vertices(n,N)
 for i,ok in enumerate(res):ck('other owned quadratic control '+str(i),ok)
 C=comp(comp(M,vs['first_real']),J)
 tr=lambda A:s.simplify(128*sum(v.get(0,0)for(i,j),v in A.items()if i==j))
 c2=tr(comp(C,C));ck('native real John trace square',c2==492032)
 ck('native record right inverse',comp(M,J)=={(j,j):n['qI']for j in range(12)})
 x=s.symbols('x',real=True)
 w=s.exp(-x*x)/s.sqrt(s.pi)
 ck('packet probability normalized',s.integrate(w,(x,-s.oo,s.oo))==1)
 cosine=s.integrate(w*s.cos(x),(x,-s.oo,s.oo));sine=s.integrate(w*s.sin(x),(x,-s.oo,s.oo))
 ck('actual spatial cosine average',cosine==s.exp(-s.Rational(1,4)))
 ck('actual spatial sine average',sine==0)
 packet_trace=s.simplify(cosine**2*c2)
 ck('packet trace-square limit positive',packet_trace==492032*s.exp(-s.Rational(1,2)) and packet_trace.is_positive)
 # Exact coefficient-parameter variation on invertible noncommuting histories.
 a,b,t=s.symbols('a b t',real=True)
 def U(q):return s.Matrix([[1,q*t],[t,1+q*t*t]])
 m=s.eye(2);j=s.eye(2);z=U(a).inv()*U(b)
 D=s.simplify(U(a).inv()*s.diff(U(a),a))
 ck('full plus derivative',zero(s.diff(z,b).subs(b,a)-D))
 ck('full minus inverse derivative',zero(s.diff(z,a).subs(b,a)+D))
 ck('diagonal normalization',zero(z.subs(b,a)-s.eye(2)))
 ck('varying both branches cancels only diagonal derivative',zero((s.diff(z,a)+s.diff(z,b)).subs(b,a)))
 # Introduce nontrivial moving graph/bar coordinates, then vary all of them.
 mr=s.Matrix([[1,0]]);jr=mr.T
 def Ug(q):return s.exp(q*t)*s.Matrix([[1,q*t],[(q+1)*t,1+q*(q+1)*t*t]])
 P=lambda q:mr*Ug(q)*jr
 ell=lambda q:Ug(q)*jr*P(q).inv()
 E=lambda q:P(q)*mr*Ug(q).inv()
 chart=P(a).inv()*E(a)*ell(b)*P(b)
 direct=mr*Ug(a).inv()*Ug(b)*jr
 ck('nonconstant chart derivative',not zero(s.diff(P(a),a)))
 ck('nonconstant graph derivative',not zero(s.diff(ell(b),b)))
 ck('nonconstant bar extension derivative',not zero(s.diff(E(a),a)))
 ck('nonzero full plus response control',not zero(s.diff(direct,b).subs(b,a)))
 ck('full graph and bar source reconstruction',zero(chart-direct))
 ck('plus graph and endpoint derivatives retained',zero(s.diff(chart,b)-s.diff(direct,b)))
 ck('minus graph and endpoint derivatives retained',zero(s.diff(chart,a)-s.diff(direct,a)))
 # Skew-Hermitian comparator control and a deliberate incompatible control.
 skew=s.I*s.diag(1,2)
 ck('skew control trace square nonpositive',s.trace(skew*skew)==-5)
 ck('real symmetric insertion countercontrol',s.trace(s.diag(1,2)**2)==5)
 deps=['tests/program-focus/native_graph_preservation_probe.py','tests/program-focus/native_graph_variation_probe.py','tests/program-focus/dirac_dressed_quotient_probe.py']
 return dict(status='PASS',checks=len(checks),check_names=checks,native_trace_square=str(c2),gaussian_cosine=str(cosine),packet_trace_square_limit=str(packet_trace),real_history_admission=data,scope='K95 actual coefficient-real John first-amplitude variation; Gaussian packet compression, not a Fourier truncation or invariant finite mode sector. Full inverse-kernel branch variation; physical bar and ambient coupled domain unselected.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps(d))
