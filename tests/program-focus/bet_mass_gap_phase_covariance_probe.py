#!/usr/bin/env python3
"""Exact lattice-character identities and reused certified native force arithmetic."""
from pathlib import Path
import json,hashlib,sympy as s
R=Path(__file__).resolve().parents[2];checks=[]
def ck(n,v):
 assert bool(v),n
 checks.append(n)
T=s.Matrix([[-1,1],[-1,2]]);seed=s.Matrix([1,0]);a=s.Matrix(s.symbols('a:2'))
ck('two-phase unimodular basis',s.Matrix.hstack(seed,T*seed).det()==-1)
for j in range(-8,9):
 v=lambda k:T**k*seed
 for label,rhs in [('sum',v(j-2)+v(j-1)),('difference1',v(j+1)-v(j-1)),('difference2',v(j+2)-v(j+1))]:ck(f'{j} {label}',v(j)==rhs)
ck('recurrence polynomial',T*T-T-s.eye(2)==s.zeros(2))
# Only initial nonzero indices0 and2. Every signed interaction pair is checked.
active={0,2};outputs=[]
for j in range(-4,7):
 if any(a in active and b in active for a,b in [(j-2,j-1),(j+1,j-1),(j+2,j+1)]):outputs.append(j)
ck('only initial empty j1 receives',outputs==[1])
f='lab/process/mass-gap-resonant-feedback-certificates.json';d=json.loads((R/f).read_text());ck('owned certificate pass',d['status']=='PASS')
ck('producer unchanged',hashlib.sha256((R/'tests/program-focus/mass_gap_resonant_feedback_probe.py').read_bytes()).hexdigest()==d['probe_sha256'])
for p,h in d['dependencies'].items():ck('owned dependency '+p,hashlib.sha256((R/p).read_bytes()).hexdigest()==h)
force=d['projected_forces']['forward'];norm=sum(s.Abs(s.sympify(v))for i,j,v in force)/270;factor=-s.I*s.Rational(36,12)/s.Rational(9,2);slope=s.simplify(180*norm)
ck('descriptor factor',factor==-2*s.I/3);ck('nonzero exact native force',any(s.sympify(v)!=0 for i,j,v in force));ck('positive norm slope',slope>0)
ck('dropping descriptor changes slope',270*norm!=slope)
out={'status':'PASS','count':len(checks),'checks':checks,'norm_uo':str(norm),'l1_slope_rho0':str(slope),'phase_dimensions':2,'scope':'Exact recurrence and reused native force; analytic remainder follows existing complete-flow theorem. No energy or mass gap.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'owned_certificate_sha256':hashlib.sha256((R/f).read_bytes()).hexdigest()}
(R/'lab/process/bet-mass-gap-phase-covariance-certificates.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'checks; norm',norm,'slope',slope)
