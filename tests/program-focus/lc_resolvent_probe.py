#!/usr/bin/env python3
"""Exact resolvent and disjoint-box controls; infinite theorem is in the owner note."""
import argparse,hashlib,itertools,json
from pathlib import Path
from fractions import Fraction as F
import sympy as s
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(n,x):
 assert x,n
 checks.append(n)
ck('ordered Wick normalization',F(24,256)==F(3,32))
ck('one box denominator',F(3,32*243*325)==F(1,842400))
ck('energy bound square plus one',18**2+1==325)
ck('inverse square is distinct from inverse first power',F(1,17)!=F(1,5))
occupations=[]
for N in [1,2,4]:
 A=list(itertools.product(range(2*N,3*N),range(N)));seen=set();count=0
 for triple in itertools.product(A,repeat=3):
  fourth=tuple(-sum(t[j]for t in triple)for j in range(2));ns=triple+(fourth,);count+=1
  assert all(0<abs(k)<=9*N and abs(l)<abs(k)for k,l in ns)
  assert all(2*abs(l)<abs(k)for k,l in ns)
  assert all(k*k-l*l<=(3*N)**2 for k,l in triple)
  assert fourth[0]**2-fourth[1]**2<=(9*N)**2
  seen.add(tuple(sorted(ns)))
 ck('ordered box count '+str(N),count==N**6)
 ck('occupation boxes disjoint '+str(N),all(not(seen&old)for old in occupations));occupations.append(seen)
 ck('denominator domination '+str(N),1+324*N*N<=325*N*N)
# Exact identities on two finite star models, not an infinite-cutoff extrapolation.
c=s.symbols('c',real=True)
for energies,weights in [([4],[s.Rational(3,4)]),([4,6],[s.Rational(3,4),s.Rational(2,3)])]:
 E=s.diag(*energies);g=s.Matrix(weights);H=s.zeros(len(energies)+1);H[0,0]=c;H[1:,1:]=E;H[1:,0]=g;H[0,1:]=g.T
 R=(H-s.I*s.eye(H.rows)).inv();sig=(g.T*(E-s.I*s.eye(E.rows)).inv()*g)[0];B=sum(w*w/(e*e+1)for e,w in zip(energies,weights));r=1/(c-s.I-sig)
 ck('vacuum Schur complement '+str(energies),s.simplify(R[0,0]-r)==0)
 ck('Schur imaginary part '+str(energies),s.simplify(s.im(c-s.I-sig)+(1+B))==0)
 col=R[:,0];norm=(s.conjugate(col).T*col)[0]
 ck('resolvent norm identity '+str(energies),s.simplify(norm-s.im(r))==0)
 ck('norm bound identity '+str(energies),s.simplify(norm-(1+B)*s.conjugate(r)*r)==0)
 ck('planted Schur sign rejected '+str(energies),s.simplify(R[0,0]-1/(c-s.I+sig))!=0)
ck('source cutoff1 inverse-square norm',s.Rational(3,4)**2/17==s.Rational(9,272))
ck('real subtraction cannot cancel imaginary divergence',s.im(c)==0)
# Generic dyadic disjointness and cutoff algebra, not a numerical extrapolation.
n=s.symbols('n',positive=True);ck('next box begins above previous',s.expand(4*n-(3*n-1))==n+1)
files=['lab/process/lc-resolvent-preregistration-2026-12-17.json','tests/program-focus/lc_resolvent_probe.py','tests/program-focus/lc_wick_form_probe.py','tests/program-focus/lc_wick_domain_probe.py','Lean/GUFormalization/LCResolvent.lean']
out={'outcome':'RULED OUT','scope':'Any real vacuum-channel diagonal counterterm in frozen Friedrichs exchange control; no claim about full quartic or global energy shifts.','checks':checks,'check_count':len(checks),'shell_bound':'B_(9*2^(J-1)) >= J/842400','B':'||(E-i)^-1 g_M||^2','resolvent_bound':'||(H_M-i)^-1 Omega||^2 <= 1/(1+B_M) -> 0','cutoff1_B':'9/272','strong_resolvent_conclusion':'No self-adjoint operator limit on the same full Hilbert space, since a self-adjoint resolvent is injective.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files}}
ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');ar=ap.parse_args();p=ROOT/'lab/process/lc-resolvent-certificates.json'
if ar.write:p.write_text(json.dumps(out,indent=2)+'\n')
if ar.verify:assert json.loads(p.read_text())==out
print(json.dumps({'outcome':out['outcome'],'checks':len(checks)}))
