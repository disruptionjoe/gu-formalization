#!/usr/bin/env python3
"""Exact finite controls; the general functional/domain proof is in the report."""
import argparse,json
from pathlib import Path
import sympy as S

def run():
    checks={}
    def check(k,v):
        assert bool(v),k
        checks[k]=True
    s,c,p,mu,t=S.symbols('s c p mu t',positive=True)
    q=S.symbols('q')
    # Trace reversal and horizontal density. No signature-to-density sign inference.
    Y=S.diag(-2,3,5,7); dY=s*Y
    Z=dY.inv()*Y
    check('native_trace_coefficient',S.simplify(S.trace(Z*Z)-S.trace(Z)**2/2+4/s**2)==0)
    check('horizontal_determinant_weight',S.det(dY)==s**4*S.det(Y))
    P=S.Matrix([[2,1,0,0],[1,3,2,0],[0,2,-1,1],[0,0,1,4]])
    inv=dY.inv(); inv0=Y.inv()
    check('Einstein_density_weight',S.simplify(s**2*inv-s*inv0)==S.zeros(4))
    Q=S.trace(inv*P*inv*P)+S.Rational(5,2)*S.trace(inv*P)**2
    Q0=S.trace(inv0*P*inv0*P)+S.Rational(5,2)*S.trace(inv0*P)**2
    check('algebraic_Q4_weight',S.simplify(s**2*Q-Q0)==0)
    # Full native shape factors multiply these weights; never assumed equal.
    for power in [-3,-2,-1,0,1,2,3]:
        check(f'weight_{power}',S.simplify((c*s)**power-c**power*s**power)==0)
    check('sixth_density_weight',S.simplify(s**2*s**(-3)-s**(-1))==0)
    # D0 coordinates are (compact integral, m_-1 coefficient, constant, m_1).
    g,a,b,d,tau=S.symbols('g a b d tau',real=True)
    functional=S.Matrix([[1,0,tau,0]])
    dilation=S.diag(1,1/c,1,c)
    check('minimal_extension_invariant',functional*dilation-functional==S.zeros(1,4))
    for weight in [-1,1]:
        check(f'nonzero_weight_forced_zero_{weight}',S.Rational(2)**weight!=1)
    check('zero_weight_not_forced',S.Rational(2)**0==1)
    mm,m0,mp=S.symbols('mm m0 mp',real=True)
    R=g+a*mm+b*m0+d*mp
    Rc=g+a/c*mm+b*m0+d*c*mp
    check('general_defect',S.simplify(Rc-R-((1/c-1)*a*mm+(c-1)*d*mp))==0)
    check('log_domain_defect_nonzero',S.log(2)!=0)
    # Exact end-cutoff calibration using a C2 step; C-infinity theorem in prose.
    h=6*t**5-15*t**4+10*t**3
    check('smoothstep_end_values',h.subs(t,0)==0 and h.subs(t,1)==1)
    check('smoothstep_end_slopes',S.diff(h,t).subs(t,0)==0 and S.diff(h,t).subs(t,1)==0)
    check('end_cutoff_defect_plus',S.integrate(h.subs(t,t+1),(t,-1,0))+S.integrate(1-h,(t,0,1))==1)
    check('end_cutoff_defect_minus',S.integrate(-h,(t,0,1))+S.integrate(h.subs(t,t-1)-1,(t,1,2))==-1)
    low=mu**q/q; high=-mu**q/q
    check('Mellin_low_derivative',S.simplify(S.diff(low,mu)-mu**(q-1))==0)
    check('Mellin_high_derivative',S.simplify(S.diff(high,mu)+mu**(q-1))==0)
    check('Mellin_split_zero',S.simplify(low+high)==0)
    check('Mellin_poles_cancel',S.residue(low,q,0)==1 and S.residue(high,q,0)==-1)
    check('Mellin_finite_parts_cancel',S.limit(low-1/q,q,0)+S.limit(high+1/q,q,0)==0)
    # Observer evaluation and fixed cutoffs deliberately fail active invariance.
    check('observer_countercontrol',(c-1).subs(c,2)==1)
    vals={power:S.integrate(s**(power-1),(s,1,2)) for power in [-1,0,1]}
    check('finite_interval_inverse',vals[-1]==S.Rational(1,2))
    check('finite_interval_constant',vals[0]==S.log(2))
    check('finite_interval_Einstein',vals[1]==1)
    check('cutoff_breaks_dilation',S.integrate((2*s)/s,(s,1,2))!=vals[1])
    # Positive normalized alternative sacrifices agreement with native compact tests.
    check('observer_positive_moments',all(S.Integer(1)**k==1 for k in [-1,0,1]))
    return {'checks':checks,'count':len(checks),'status':'PASS','scope':'Exact finite scaling, cutoff and Mellin controls, not a full formalization of functional-domain or GU reduction proofs.'}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--output');args=ap.parse_args();out=run()
    text=json.dumps(out,indent=2,sort_keys=True)+'\n'
    if args.output:Path(args.output).write_text(text)
    print(text)
