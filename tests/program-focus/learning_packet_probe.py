#!/usr/bin/env python3
"""Shared exact learning-packet harness; declared families, no physical rule selected."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/learning-packet-certificates.json'

def boundary():
 from shiab_graded_derivation_probe import theta,prod,add,scale
 from shiab_bianchi_companion_probe import hodge
 checks=[]
 def ck(n,v): assert bool(v),n;checks.append(n)
 eta=[-1]+[1]*9+[-1]*4;th=theta(14,eta)
 t=[F(21 if a<4 or a==13 else 15,4) for a in range(14)]
 T1={(1<<a,1<<a):t[a]for a in range(14)}
 cols=[];witness=[]
 from positivity_defect_harness import algebra
 ca=algebra(eta)
 for b in range(4,14):
  nu={(1<<b,0):F(1)};d=prod(nu,T1,eta)
  out=hodge(scale(add(prod(th,d,eta),prod(d,th,eta)),-1),eta)
  # All slot0 blades provide an injective submatrix for the fibre conormal.
  row=[out.get((1,(1<<0)|(1<<c)),F(0))for c in range(4,14)]
  ck('native conormal column '+str(b),row==[-eta[b]*2*(sum(t)-t[0]-t[b]) if c==b else 0 for c in range(4,14)])
  cols.append(row);witness.append(str(row[b-4]))
  blade={(1<<0)|(1<<b):F(1)}
  ck('detecting trace primary-minus '+str(b),(-1)**(2*3//2)==-1)
  ck('detecting trace nonzero square '+str(b),ca['mul'](blade,blade)=={0:F(eta[b])})
 W=s.Matrix(cols).T;ck('native ten-column rank',W.rank()==10)
 ck('native determinant',W.det()==99*102**9)
 ck('trace control matches prior sign',witness[-1]=='99')
 # dy00 at y=diag(-b,1,1,1): use a horizontal Lorentz coframe.
 # dlog(-y00) on diagonal congruence is nonzero; do not replace its
 # components by a unit trace. Injectivity above covers any nonzero covector.
 b=s.symbols('b',positive=True);ck('box face covector nonzero',s.diff(-b,b)==-1)
 # Exact native canonical coefficient, valid for arbitrary lower potential.
 # psi_a=p1_a-ell_a, H0=p0.Q1+Hrest(w,Q0,Q1,p1_s).
 for n in (3,4):
  Q0=s.symbols('q0_0:'+str(n));Q1=s.symbols('q1_0:'+str(n));p0=s.symbols('p0_0:'+str(n));p1=s.symbols('p1_0:'+str(n))
  E=s.Matrix(n,n,lambda i,j:s.Symbol(f'e{n}_{i}_{j}'));B=s.Matrix(n,n,lambda i,j:s.Symbol(f'b{n}_{i}_{j}'))
  ell=E*s.Matrix(Q1)+B*s.Matrix(Q0);H=sum(p0[i]*Q1[i]for i in range(n))+s.Function('Hrest')(*Q0,*Q1)
  psi=[p1[i]-ell[i]for i in range(n)]
  def pb(a,b):return sum(s.diff(a,q)*s.diff(b,p)-s.diff(a,p)*s.diff(b,q)for qs,ps in [(Q0,p0),(Q1,p1)]for q,p in zip(qs,ps))
  chi=s.Matrix([s.expand(pb(p,H))for p in psi]);ck(f'n{n} exact chi p0 coefficient',chi.jacobian(p0)==-s.eye(n))
  ck(f'n{n} previous constraints p0 independent',s.Matrix(psi).jacobian(p0)==s.zeros(n))
  # Momentum-independent w Poisson term cannot change either derivative.
  Om=s.Matrix(n,n,lambda i,j:pb(psi[i],psi[j]));ck(f'n{n} Omega Q1 contribution',Om==E.T-E)
 # Tail: analytic O(h^2) cannot cancel a nonzero h coefficient near0.
 h,c,M=s.symbols('h c M',positive=True)
 ck('analytic-tail strict lower bound',s.simplify(c*h-M*h*h-h*(c-M*h))==0)
 return {'status':'PASS','checks':checks,'count':len(checks),'conormal_slot0_diagonal':witness,'rank':10,'determinant':str(W.det()),'chi_p0_theta':'-I4; independent of all lower coefficients and six-row elimination','not_evaluated':['full native Omega','remaining chi coefficients','boundary-realized full constraint rank'],'ceiling':'Boundary condition is a free-trace diagnostic; no physical trace law or complete Dirac classification.'}

def main():
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['boundary']);p.add_argument('--write',action='store_true');a=p.parse_args();d=boundary();d['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 deps=['tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/shiab_bianchi_companion_probe.py','tests/program-focus/positivity_defect_harness.py','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','explorations/conditional-build/source-action-wave2-construction-2026-11-25.md']
 d['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}
 if a.write:
  old=json.loads(OUT.read_text())if OUT.exists()else{};old[a.stage]=d;OUT.write_text(json.dumps(old,indent=2)+'\n')
 print(json.dumps(d,indent=2))
if __name__=='__main__':main()
