#!/usr/bin/env python3
"""Exact counterexample to identifying D2 residual zeros with coefficient zeros.
Uses the inherited native coefficient projection; a nonzero projection proves
full nonvanishing. Zero projected coordinates alone are never used to prove F=0.
"""
import argparse, json, sys
from pathlib import Path
from fractions import Fraction as F
sys.dont_write_bytecode = True
import sympy as s
import d2_cone_decision_probe as base
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/d2-zero-set-certificates.json'

def compute():
    checks = []
    def check(name, value):
        assert value, name
        checks.append(name)
    y = [[-2,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
    q = base.q_of(y)
    ell, mu = base.dot(base.ELL,q), base.dot(base.MU,q)
    check('exact native projected vector', q == [F(1,6),F(0),F(0),F(-1),F(1,2),F(0),F(-1)])
    check('split-preserving class', y[0][0] < 0 and s.Matrix(y)[1:,1:].is_positive_definite)
    check('rank-one relative to eta', (s.Matrix(y)-s.diag(-1,1,1,1)).rank() == 1)
    check('residual zero', ell == 0)
    check('full coefficient nonzero witnessed by mu', mu == F(13,2))
    check('independent co-diagonal formula', base.mu_closed_form([2,1,1,1]) == mu)
    r,t=s.symbols('r t', positive=True)
    e1=r+3*t; e2=3*r*t+3*t*t; e3=3*r*t*t+t**3; e4=r*t**3
    mu_spectral=(e1**2*e4+e1*e2*e3-16*e2*e4-e3**2)/e4
    target=2*(r-t)**2*(5*r+4*t)/r
    check('triple-eigenvalue mu identity', s.factor(mu_spectral-target)==0)
    check('spectral replay on witness', target.subs({r:s.Rational(1,2),t:1})==s.Rational(13,2))
    # Projection-zero controls are controls only, not a proof of full vanishing.
    eta=[[-1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
    check('conformal control projection', all(x==0 for x in base.q_of(eta)))
    null=s.Matrix(eta)+s.Rational(1,2)*s.Matrix([1,1,0,0])*s.Matrix([[1,1,0,0]])
    null_list=[[F(x) for x in row] for row in null.tolist()]
    check('null rank-one control lies in A', null[0,0]<0 and null[1:,1:].is_positive_definite)
    check('null control projection', all(x==0 for x in base.q_of(null_list)))
    check('planted full-zero claim rejected', any(x!=0 for x in q))
    check('planted mu sign reversal rejected', -mu != F(13,2))
    check('planted simple-square formula rejected', s.factor(mu_spectral-4*t*(r-t)**2)!=0)
    return {'basis_revision':'68e4a88bf8df4ae5008e857cf3c777830c1d3661',
      'outcome':'RULED OUT', 'criterion':'residual zeros coincide with full coefficient zeros on A',
      'metric':y,'projected_coefficients':[str(x) for x in q], 'ell':str(ell),'mu':str(mu),
      'triple_eigenvalue_mu':str(target),'checks':checks,
      'scope':'Inherited native 7-coordinate projection; nonzero projection proves full coefficient nonzero. No converse used.',
      'remaining':'Global classification of residual zero set outside the owned near-section neighbourhood remains UNDETERMINED.'}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args()
    data=compute()
    if args.write: OUT.write_text(json.dumps(data,indent=2)+'\n')
    else: assert json.loads(OUT.read_text())==data
    print('PASS',len(data['checks']),'exact checks; ell=0, mu=13/2; residual/full zero identification RULED OUT')
if __name__=='__main__':main()
