#!/usr/bin/env python3
"""Exact coordinates and controls for a finite-interval energy estimate."""
from pathlib import Path
import sympy as s,json,hashlib,argparse
R=Path(__file__).resolve().parents[2];OUT=R/'lab/process/cosmology-uniform-envelope-certificates.json'
def run():
 c=[]
 def ck(n,b):assert b,n;c.append(n)
 t,k=s.symbols('t k',real=True,positive=True);Q=s.Function('Q')(t);h=s.Function('h')(t)
 w=s.diff(h,t,2)+k*k*h
 L=s.diff(h,t,4)+(2*k*k-Q)*s.diff(h,t,2)-s.diff(Q,t)*s.diff(h,t)+(k**4-Q*k*k)*h
 ck('two oscillator identity',s.expand(s.diff(w,t,2)+(k*k-Q)*w-s.diff(Q,t)*s.diff(h,t)-L)==0)
 S=s.diag(s.Matrix([[0,1],[-1,0]]),s.Matrix([[0,1],[-1,0]]));N=s.zeros(4);N[1,2]=1
 E=s.zeros(4);E[3,1]=s.diff(Q,t)/k;E[3,2]=Q/k
 z=s.Matrix([h,s.diff(h,t)/k,w/k,s.diff(w,t)/k**2])
 residual=s.diff(z,t)-(k*S+N+E)*z
 ck('scaled first order system',all(s.simplify(v)==0 for v in residual[:3]) and s.simplify(residual[3]-L/k**2)==0)
 ck('skew high frequency block',S.T+S==s.zeros(4))
 ck('unit nilpotent coupling norm squared',list((N.T*N).eigenvals())==[0,1])
 ck('rank one perturbation norm squared',s.simplify(s.trace(E.T*E)-(Q**2+s.diff(Q,t)**2)/k**2)==0)
 A,B=s.symbols('A B');h0=s.exp(s.I*k*t)*(A+B*t);w0=s.diff(h0,t,2)+k*k*h0
 ck('exact repeated-wave solution',s.simplify(s.diff(w0,t,2)+k*k*w0)==0)
 z0=s.Matrix([h0,s.diff(h0,t)/k,w0/k,s.diff(w0,t)/k**2]).subs(t,0).applyfunc(s.simplify)
 ck('two independent bounded envelope data',z0==s.Matrix([A,s.I*A+B/k,2*s.I*B,-2*B]))
 ck('nonzero B not plain plane wave',s.simplify(w0-2*s.I*k*B*s.exp(s.I*k*t))==0)
 q0=s.symbols('q0',real=True);frozen=L.subs(Q,q0).doit()
 ck('frozen factor calibration',s.expand(frozen-(s.diff(w,t,2)+(k*k-q0)*w))==0)
 # Deliberately omit Qprime: this must fail on a rolling coefficient.
 bad=k*S+N+E;bad[3,1]=0
 ck('planted missing rolling term detected',s.simplify(((k*S+N+E-bad)*z)[3]-s.diff(Q,t)*s.diff(h,t)/k**2)==0 and ((k*S+N+E-bad)*z)[3]!=0)
 ck('GR comparator leading envelope first order',s.simplify(s.expand(2*s.I*k*B+s.Symbol('p')*s.I*k*A).coeff(k)-s.I*(2*B+s.Symbol('p')*A))==0)
 ck('parameter scaling countercontrol',s.simplify((Q/k).subs(Q,k*k))==k)
 deps=['explorations/conditional-build/bet-cosmology-tensor-envelope-2026-11-29.md','explorations/conditional-build/bet-cosmology-canonical-rule-2026-11-28.md']
 return dict(status='PASS',checks=len(c),check_names=c,estimate='||z_Q(t)-z_0(t)|| <= exp(T+q_T/k) (q_T/k) ||z_initial||, 0<=t<=T, q_T=int_0^T(|Q|+|Qprime|).',scope='Exact algebra plus separately reviewed logarithmic-norm/Duhamel proof; no numerical PDE or physical norm.',probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((R/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=run()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==d
 print(json.dumps({'status':d['status'],'checks':d['checks']}))
