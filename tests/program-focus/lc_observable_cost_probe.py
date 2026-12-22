#!/usr/bin/env python3
"""Exact finite controls; observable averaging theorem is the written proof."""
from pathlib import Path
import argparse,hashlib,json
import sympy as S
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(n,b):
 assert bool(b),n
 checks.append(n)
def z(A):return all(S.simplify(x)==0 for x in A) if isinstance(A,S.MatrixBase) else S.simplify(A)==0
t=S.symbols('t',real=True)
# Observable pair of views: each cost fixed while cross-covariance rotates.
L=S.diag(S.I,2*S.I);U=S.diag(S.exp(S.I*t),S.exp(2*S.I*t));Sig0=S.Matrix([[1,S.Rational(1,3)],[S.Rational(1,3),1]])
Sig=U*Sig0*U.conjugate().T
q1=S.Matrix([[1,0]]);q2=S.Matrix([[0,1]])
ck('initial covariance strictly positive',Sig0.is_positive_definite)
ck('transport covariance equation',z(S.diff(Sig,t)-L*Sig-Sig*L.conjugate().T))
for i,q in enumerate([q1,q2]):ck('individual fixed cost '+str(i),z(q*Sig*q.T-S.ones(1)))
ck('cross covariance need not be fixed',not z(S.diff(Sig[0,1],t)))
G=S.simplify(Sig.inv());ck('moving form conservation',z(S.diff(G,t)+L.conjugate().T*G+G*L))
av=Sig.applyfunc(lambda x:S.integrate(x,(t,0,2*S.pi))/(2*S.pi))
ck('positive averaged covariance',av==S.eye(2))
ck('averaged stationarity',z(L*av+av*L.conjugate().T))
ck('observability of stacked views',q1.col_join(q2).rank()==2)
# Quotient with hidden growth and mixing into the hidden state.
Lh=S.Matrix([[0,0],[1,1]]);Uh=S.Matrix([[1,0],[S.exp(t)-1,S.exp(t)]])
pi=S.Matrix([[1,0]]);j=pi.T;KN=S.diag(0,2);ext=j*j.T+KN
ck('hidden flow exact',z(S.diff(Uh,t)-Lh*Uh))
ck('quotient intertwining',pi*Lh==S.zeros(1,2))
ck('quotient time intertwining',pi*Uh==pi)
ck('positive extension',ext.is_positive_definite and pi*ext*pi.T==S.ones(1))
Sh=Uh*ext*Uh.T;Gh=S.simplify(Sh.inv())
ck('hidden moving form conservation',z(S.diff(Gh,t)+Lh.T*Gh+Gh*Lh))
ck('hidden growth preserves fixed visible cost',pi*Sh*pi.T==S.ones(1))
a,b,c=S.symbols('a b c',real=True);H=S.Matrix([[a,b],[b,c]]);stat=Lh*H+H*Lh.T
sol=S.solve(list(stat),(a,b,c));ck('no static full positive covariance',sol=={a:c,b:-c})
ck('static full candidates singular',H.subs(sol).det()==0)
Obs=pi.col_join(pi*Lh);ck('invisible invariant kernel',Obs.nullspace()==[S.Matrix([0,1])] and Lh*S.Matrix([0,1])==S.Matrix([0,1]))
# Finite-time reconstruction on an observable rotating state.
J=S.Matrix([[0,-1],[1,0]]);R=S.Matrix([[S.cos(t),-S.sin(t)],[S.sin(t),S.cos(t)]])
O=q1.col_join(q1*J);ck('single-view observability via derivatives',O.det()!=0)
Ot=q1.col_join(q1*R.subs(t,S.pi/2));ck('finite-time observation injective',Ot.det()!=0)
rows=(q1*R).col_join(q1*R.subs(t,t+S.pi/2));ck('finite-time left inverse reconstructs evolution',z(Ot.inv()*rows-R))
# Spectral boundedness alone is not prescribed-cost compatibility.
sigma=S.symbols('sigma',real=True)
ck('duplicate views incompatible costs',S.solve([sigma-1,sigma-2],[sigma])==[])
# Joint pair observability cannot be substituted for fixed-combination observability.
N=S.Matrix([[0,1],[1,0]]);C=N;combined=N-C
ck('pair observable',q1.col_join(q1*N).rank()==2)
ck('fixed combination not observable',q1.col_join(q1*combined).rank()==1)
ck('wrong full-state averaging detected',S.limit(Sh[1,1],t,S.oo)==S.oo)
# Native operator/view provenance only; no sampled native feasibility assertion.
p='lab/process/lc-connection-merge-certificates.json';native=json.loads((ROOT/p).read_text())
ck('owned natural pair present',bool(native['natural_N']) and bool(native['natural_C']))
paths=['lab/process/lc-observable-cost-preregistration-2026-12-21.json',p,'explorations/conditional-build/lc-moving-merge-2026-12-21.md','explorations/conditional-build/lc-merge-family-2026-12-21.md']
record=dict(id='lc-observable-cost-2026-12-21',outcome='ESTABLISHED',check_count=len(checks),checks=checks,coverage='Exact finite transport, covariance extension, observability and countercontrols. Averaging theorem is a written finite-dimensional proof. Native fixed-lambda quotient and feasibility are not computed.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
assert len(checks)<=35
p=ROOT/'lab/process/lc-observable-cost-certificates.json';ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args()
if args.write:p.write_text(json.dumps(record,indent=2)+'\n')
else:assert json.loads(p.read_text())==record
print('PASS',len(checks),'exact controls; native amplitude classification uncomputed')
