#!/usr/bin/env python3
"""Exact normalization controls; native separator is reused by pinned reference."""
from pathlib import Path
import json,hashlib,sys
import sympy as s
R=Path(__file__).resolve().parents[2];OUT=R/'lab/process/lc-geometric-symbol-certificates.json'
DEPS=['explorations/conditional-build/d2-common-functional-2026-12-08.md','lab/process/lc-current-frame-certificates.json','tests/program-focus/lc_current_frame_probe.py','lab/process/returning-exterior-preregistration.json','tests/program-focus/lc_geometric_symbol_probe.py']
def build():
 checks=[]
 for n in (3,4):
  A=[s.eye(n)+s.Matrix(n,n,lambda i,j:s.Rational((i+1)*(j+2)+(k+1)*(i-j),17+k)) for k in range(3)]
  A[0]=s.diag(*range(1,n+1))+s.ones(n);Sin=s.Matrix(n,n,lambda i,j:i+2*j);Sout=Sin.T+s.eye(n);N=[A[0].inv()*x for x in A]
  c=s.Matrix(3,3,lambda i,j:s.Rational(2*i-j+1,7));dA=[Sout*x-x*Sin+sum((c[b,a]*A[b] for b in range(3)),s.zeros(n)) for a,x in enumerate(A)]
  for a in (1,2):
   direct=-A[0].inv()*dA[0]*N[a]+A[0].inv()*dA[a]
   expected=Sin*N[a]-N[a]*Sin+sum((c[b,a]*N[b]-c[b,0]*N[b]*N[a] for b in range(3)),s.zeros(n))
   assert direct==expected;checks.append(f'n{n} normalized derivative {a}')
   wrong=expected+sum((c[b,0]*(N[b]*N[a]-N[a]*N[b]) for b in range(3)),s.zeros(n));assert direct!=wrong;checks.append(f'n{n} reversed product rejected {a}')
  lam=s.Rational(3,7);assert -A[0].inv()*(lam*A[0])*N[1]+A[0].inv()*(lam*A[1])==s.zeros(n);checks.append(f'n{n} scalar density cancels')
 old=json.loads((R/DEPS[1]).read_text());assert old['coordinate_count']==372 and 'separator annihilates all372 columns' in old['checks'];checks.append('native372 separator referenced unchanged')
 return {'outcome':'ESTABLISHED','checks':checks,'dependencies':{p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in DEPS},'scope':'pointwise geometric principal tangent containment; fixed evolution and readout insertion comparison only; written naturality argument supplies ownership bridge, not machine formalized'}
if __name__=='__main__':
 d=build()
 if '--verify' in sys.argv:assert d==json.loads(OUT.read_text());print('verified',len(d['checks']))
 else:OUT.write_text(json.dumps(d,indent=2)+'\n');print('produced',len(d['checks']))
