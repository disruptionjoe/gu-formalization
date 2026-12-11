#!/usr/bin/env python3
"""Known-answer scalar replay; no GU dynamics or scientific ledger mutation."""
from pathlib import Path
import hashlib,json,argparse
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
CERT=ROOT/'lab/process/secular-inference-control-certificates.json'
OWNER=ROOT/'explorations/conditional-build/bet-cosmology-curved-slices-2026-12-04.md'
def compute():
    e,t,z=s.symbols('e t z',positive=True);H=e*s.tanh(e*t);R=e*(z-1)/(z+1);checks={}
    def eq(k,x):
        assert s.simplify(s.expand_trig(x))==0,(k,x);checks[k]=True
    eq('ode',s.diff(H,t)-(e**2-H**2))
    eq('initial',H.subs(t,0))
    eq('rational_ode',2*e*z*s.diff(R,z)-(e**2-R**2))
    eq('rational_initial',R.subs(z,1))
    eq('bound_gap',e-R-2*e/(z+1))
    eq('rational_formula',H.rewrite(s.exp)-R.subs(z,s.exp(2*e*t)))
    series=s.series(H,e,0,8).removeO()
    eq('secular_coefficient',series.coeff(e,2)-t)
    eq('series',series-(e**2*t-e**4*t**3/3+2*e**6*t**5/15))
    eq('recursive_series_residual',s.series(s.diff(series,t)-(e**2-series**2),e,0,8).removeO())
    eq('bound_first_derivative',s.diff(e*t-H/e,t)-e*s.tanh(e*t)**2)
    # For x>=0: 0<=tanh x<=x; integration gives 0<=x-tanh x<=x^3/3.
    x=s.symbols('x',real=True)
    eq('tanh_derivative',s.diff(s.tanh(x),x)-(1-s.tanh(x)**2))
    eq('constant_drift_plant_residual',s.diff(e**2*t,t)-(e**2-(e**2*t)**2)-e**4*t**2)
    assert s.simplify(s.diff(H,t)-(e**2+H**2))!=0;checks['wrong_nonlinear_sign_rejected']=True
    assert s.simplify(s.diff(e**2*t,t)-(e**2-(e**2*t)**2))!=0;checks['constant_drift_history_rejected']=True
    text=OWNER.read_text();assert 'H*tanh(H*(t−t0))' in text and 'Hdot=q' in text;checks['owned_formula_present']=True
    return {'kind':'known_answer_replication','owner':str(OWNER.relative_to(ROOT)),'owner_sha256':hashlib.sha256(OWNER.read_bytes()).hexdigest(),'checks':checks,'series':str(series),'auxiliary_bound':'0 <= H(e,t) < e for e>0,t>=0','remainder':'0 <= e^2*t-H(e,t) <= e^4*t^3/3 for e>0,t>=0','proof_scope':'Symbolic identities checked; inequalities proved in note using positive exponential and elementary integral. No native nonlinear remainder inferred.'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');a=p.parse_args();d=compute()
    if a.verify:assert json.loads(CERT.read_text())==d
    else:CERT.write_text(json.dumps(d,indent=2)+'\n')
    print('PASS',len(d['checks']),'exact scalar control checks')
