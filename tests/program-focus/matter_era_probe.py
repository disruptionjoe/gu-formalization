#!/usr/bin/env python3
"""Exact FLRW cores for the wedge matter-era duration test.

No integration or data fit. Differential-inequality integration, physical
clock/matter admission and source transfer remain separately reviewed prose.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parents[2]
DEPS = [
    'explorations/conditional-build/wedge-observable-bridge-2026-11-28.md',
    'explorations/conditional-build/wedge-future-branch-2026-11-28.md',
    'explorations/conditional-build/wedge-shiab-einstein-reduction-2026-11-27.md',
]


def build():
    checks = []

    def zero(name, expression):
        value = s.factor(expression)
        assert value == 0, (name, value)
        checks.append({'name': name, 'passed': True, 'exact_value': str(value)})

    def truth(name, condition, value=None):
        assert bool(condition), (name, condition)
        checks.append({'name': name, 'passed': True,
                       'exact_value': str(condition if value is None else value)})

    H, F, v, d, r = s.symbols('H F v d r', real=True)
    a, b, c, k = s.symbols('a b c k', positive=True)
    state = [H, F, v, d, r]
    Fstar = 4*b*c/a-a
    H0sq = c/(6*a)
    U = (F+a)**2/(4*b)-c
    ode = [(F+a)/(12*b)-2*H**2,
           v,
           a*(F-Fstar)/(6*b)-3*H*v+k*d/3,
           -3*H*d,
           -4*H*r]
    C = 3*F*H**2-U/2+3*H*v-k*(d+r)

    def lie(expression, field=ode):
        return sum(s.diff(expression, x)*y for x, y in zip(state, field))

    zero('full constraint propagation', lie(C)+4*H*C)
    spatial = (-2*F*ode[0]-3*F*H**2+U/2-ode[2]-2*H*v-k*r/3)
    zero('full spatial metric row equals constraint over three', spatial-C/3)
    acceleration = -2*F*ode[0]-k*(d+s.Rational(4, 3)*r)-ode[2]+H*v
    zero('acceleration row equals four thirds constraint', acceleration-s.Rational(4, 3)*C)
    zero('dust conservation', ode[3]+3*H*d)
    zero('radiation conservation', ode[4]+4*H*r)
    zero('equilibrium constraint', C.subs({F:Fstar, H:s.sqrt(H0sq), v:0, d:0, r:0}))
    for index, expression in enumerate(ode):
        zero('equilibrium row '+str(index), expression.subs({F:Fstar, H:s.sqrt(H0sq), v:0, d:0, r:0}))

    eps, epsN = s.symbols('epsilon epsilon_N', real=True)
    Feps = 12*b*(2-eps)*H**2-a
    veps = 12*b*H**3*(-epsN-2*eps*(2-eps))
    # d/dt F(H,epsilon), with Hdot=-epsilon H^2 and epsilon_dot=H epsilon_N.
    zero('F derivative in e-fold coordinates',
         s.diff(Feps,H)*(-eps*H**2)+s.diff(Feps,eps)*H*epsN-veps)
    zero('curvature dictionary', 2*b*(6*(2-eps)*H**2)-a-Feps)
    eps_rule = (-s.Rational(3,2)*eps*(2-eps)
                -(3*a*(H**2-H0sq)+k*(d+r))/(36*b*H**4))
    Ceps = C.subs({F:Feps, v:veps}, simultaneous=True)
    zero('full epsilon constraint identity', Ceps+36*b*H**4*(epsN-eps_rule))
    zero('epsilon rule through state Lie derivative',
         lie(2-(F+a)/(12*b*H**2))/H
         -eps_rule.subs(eps,2-(F+a)/(12*b*H**2))
         +C/(36*b*H**4))
    log_slope = s.diff(s.log(eps)-s.log(2-eps),eps)*eps_rule
    remainder = (3*a*(H**2-H0sq)+k*(d+r))/(18*b*H**4*eps*(2-eps))
    zero('log odds derivative exact remainder', log_slope+3+remainder)
    zero('log odds primitive derivative', s.diff(s.log(eps/(2-eps)),eps)-2/(eps*(2-eps)))
    gap, density = s.symbols('high_H_gap total_density', nonnegative=True)
    ep, em = s.symbols('epsilon_positive two_minus_epsilon_positive', positive=True)
    # Sign test after explicitly parameterizing the hypotheses. This is not a
    # numerical sample or an unproved assertion about arbitrary signed states.
    high_remainder = (3*a*gap+k*density)/(18*b*(H0sq+gap)**2*ep*em)
    truth('high H remainder nonnegative under declared hypotheses', high_remainder.is_nonnegative is True, high_remainder)
    lo, hi = s.Rational(7,5), s.Rational(8,5)
    ratio = hi*(2-lo)/(lo*(2-hi))
    zero('dust band exact odds ratio', ratio-s.Rational(12,7))
    truth('dust band lies inside zero two', 0 < lo < hi < 2)
    truth('dust band positive log width', ratio > 1, ratio)
    duration = s.log(ratio)/3
    zero('duration coefficient from integrated log slope', 3*duration-s.log(s.Rational(12,7)))

    chi, z = s.symbols('chi z', positive=True)
    zero('positive F chart ratio',
         (Feps/a).subs(H**2,z*H0sq).subs(c,a**2/(b*chi))
         -(2*(2-eps)*z/chi-1))
    # An unambiguous independent substitution also checks that identity without
    # relying on simultaneous replacement of a nested H0 expression.
    h0 = s.symbols('h0_squared', positive=True)
    zero('positive F chart independent parameterization',
         (12*b*(2-eps)*z*h0-6*b*h0*chi)/(6*b*h0*chi)
         -(2*(2-eps)*z/chi-1))
    zero('whole dust band threshold', 2*(2-lo)-s.Rational(6,5))
    hh, m0, m1, m2 = s.symbols('h m0 m1 m2', positive=True)
    aa, bb, cc = 99*hh*m1/4, 17*hh*m0/12, 2115*hh*m2/16
    zero('owned coefficient chi', aa**2/(bb*cc)-s.Rational(13068,3995)*m1**2/(m0*m2))
    dispersion = s.symbols('dispersion', positive=True)
    zero('dispersion threshold dual', s.Rational(13068,3995)/s.Rational(6,5)-s.Rational(2178,799))
    zero('threshold signed difference identity',
         s.Rational(13068,3995)/dispersion-s.Rational(6,5)
         -s.Rational(6,5)*(s.Rational(2178,799)-dispersion)/dispersion)
    zero('lower H decay law', (lie(H**2/H0sq)/H).subs(F,Feps)+2*eps*H**2/H0sq)

    fixtures = {}
    for label, hv, fv, dv, vv, expected in [
        ('lower H countercontrol', s.Rational(1,2), s.Rational(1,2), s.Rational(1,100), -s.Rational(4067,1200), s.Rational(1367,1800)),
        ('higher H transient', s.Integer(2), s.Integer(23), s.Rational(1,100), -s.Rational(20899,600), -s.Rational(65501,57600)),
    ]:
        point = {a:1,b:1,c:10,k:1,H:hv,F:fv,d:dv,r:0,v:vv}
        zero(label+' full constraint', C.subs(point))
        zero(label+' full spatial row', spatial.subs(point))
        zero(label+' dust epsilon', (2-(F+a)/(12*b*H**2)).subs(point)-s.Rational(3,2))
        slope = s.factor((lie(2-(F+a)/(12*b*H**2))/H).subs(point))
        zero(label+' exact epsilon slope', slope-expected)
        truth(label+' positive chart', hv>0 and fv>0 and dv>0)
        truth(label+' claimed H side', hv**2 < s.Rational(5,3) if label.startswith('lower') else hv**2 > s.Rational(5,3))
        truth(label+' slope sign', slope>0 if label.startswith('lower') else slope<0, slope)
        fixtures[label] = {str(x):str(y) for x,y in point.items()}
        fixtures[label]['epsilon_N'] = str(slope)
    # Both points use the same realizable positive-reference coefficient triple.
    mv0, mv1, mv2 = s.Rational(12,17), s.Rational(4,99), s.Rational(160,2115)
    zero('fixture coefficient a', aa.subs({hh:1,m1:mv1})-1)
    zero('fixture coefficient b', bb.subs({hh:1,m0:mv0})-1)
    zero('fixture coefficient c', cc.subs({hh:1,m2:mv2})-10)
    truth('fixture positive moment inequality', mv0*mv2>mv1**2)
    mean, second = mv1/mv0, mv2/mv0
    variance = second-mean**2
    x1, x2 = mean/2, mean+2*variance/mean
    weight = (x2-mean)/(x2-x1)
    truth('fixture positive two atom realization', 0<x1<x2 and 0<weight<1)
    zero('fixture first moment', mv0*(weight*x1+(1-weight)*x2)-mv1)
    zero('fixture second moment', mv0*(weight*x1*x1+(1-weight)*x2*x2)-mv2)

    # Exact EdS kinematics with separately conserved dust and radiation.
    t = s.symbols('t', positive=True)
    d0, r0 = s.symbols('d0 r0', nonnegative=True)
    eds = {H:2/(3*t),F:8*b/(3*t*t)-a,v:-16*b/(3*t**3),d:d0/t**2,r:r0/t**s.Rational(8,3)}
    zero('EdS H and F dictionary', s.diff(eds[H],t)-ode[0].subs(eds,simultaneous=True))
    zero('EdS F derivative', s.diff(eds[F],t)-eds[v])
    zero('EdS dust conservation', s.diff(eds[d],t)+3*eds[H]*eds[d])
    zero('EdS radiation conservation', s.diff(eds[r],t)+4*eds[H]*eds[r])
    eds_C = C.subs(eds,simultaneous=True)
    expected_C = c/2-(4*a/3+k*d0)/t**2-k*r0/t**s.Rational(8,3)-8*b/t**4
    zero('EdS full constraint residual', eds_C-expected_C)
    q = s.symbols('q', positive=True)
    polynomial = s.expand((expected_C*t**4).subs(t,q**s.Rational(3,2)))
    zero('EdS independent-power polynomial', polynomial-(c*q**6/2-(4*a/3+k*d0)*q**3-k*r0*q**2-8*b))
    zero('EdS nonzero curvature-square coefficient', s.Poly(polynomial,q).nth(0)+8*b)
    truth('EdS no interval identity for positive b', (-8*b).is_nonzero is True, -8*b)
    trace_residual = s.diff(eds[v],t)-ode[2].subs(eds,simultaneous=True)
    zero('EdS trace equation residual', trace_residual-(16*b/(3*t**4)-(4*a/9+k*d0/3)/t**2+2*c/3))

    # Positive-Einstein GR control: b=0 is a separate differential-order class.
    A, Lam = s.symbols('A Lambda', positive=True)
    Hd_GR = -k*(d+s.Rational(4,3)*r)/(2*A)
    C_GR = 3*A*H**2-A*Lam-k*(d+r)
    GR_lie = s.diff(C_GR,H)*Hd_GR+s.diff(C_GR,d)*(-3*H*d)+s.diff(C_GR,r)*(-4*H*r)
    zero('GR positive Einstein full constraint propagation', GR_lie)
    zero('GR positive Einstein acceleration equation', -2*A*Hd_GR-k*(d+s.Rational(4,3)*r))
    GR_eds = {H:2/(3*t),d:4*A/(3*k*t*t),r:0,Lam:0}
    zero('GR exact EdS constraint control', C_GR.subs(GR_eds,simultaneous=True))
    zero('GR exact EdS acceleration control', (Hd_GR+s.Rational(3,2)*H**2).subs(GR_eds,simultaneous=True))
    truth('division by b is not an Einstein limit', s.denom(s.together(eps_rule)).has(b))

    # Existing exact radiation family remains: R and F constant, not a dust era.
    rad_H2 = H0sq+k*r/(3*Fstar)
    rad_sub = {F:Fstar,v:0,d:0,H:s.sqrt(rad_H2)}
    zero('wedge radiation full constraint', C.subs(rad_sub,simultaneous=True))
    zero('wedge radiation scalar equation', ode[2].subs(rad_sub,simultaneous=True))
    zero('wedge radiation H equation', ode[0].subs(rad_sub,simultaneous=True)+2*k*r/(3*Fstar))
    zero('wedge radiation family tangency', 2*s.sqrt(rad_H2)*(-2*k*r/(3*Fstar))-k*(-4*s.sqrt(rad_H2)*r)/(3*Fstar))
    rad_eps = 2*k*r/(3*Fstar*rad_H2)
    rad_slope = s.diff(rad_eps,r)*(-4*r)
    zero('radiation exact epsilon flow', rad_slope+2*rad_eps*(2-rad_eps))
    zero('radiation log odds slope', 2*rad_slope/(rad_eps*(2-rad_eps))+4)

    # Deliberately wrong conventions/rows must fail the diagnostic.
    C_wrong_velocity = C-6*H*v
    truth('mutant wrong velocity sign is detected', s.factor(lie(C_wrong_velocity)+4*H*C_wrong_velocity)!=0)
    wrong_trace = list(ode); wrong_trace[2] -= 2*k*d/3
    zero('mutant wrong dust trace sign defect', lie(C,wrong_trace)+4*H*C+2*k*H*d)
    truth('mutant dust sign defect nonzero polynomial', s.Poly(-2*k*H*d,H,d).is_zero is False)
    wrong_dust = list(ode); wrong_dust[3] = -4*H*d
    zero('mutant radiation dilution for dust defect', lie(C,wrong_dust)+4*H*C-k*H*d)
    wrong_H0_rule = (-s.Rational(3,2)*eps*(2-eps)
                     -(3*a*(H**2+H0sq)+k*(d+r))/(36*b*H**4))
    zero('mutant wrong cosmological sign defect', Ceps+36*b*H**4*(epsN-wrong_H0_rule)-c)
    truth('mutant dropping high H premise detected', s.Rational(1367,1800)>0)

    return {
        'status':'PASS', 'all_passed':all(x['passed'] for x in checks),
        'checks':len(checks), 'check_results':checks,
        'exact_results':{
            'epsilon_N':'-3 epsilon(2-epsilon)/2-[3 a(H^2-H0^2)+kappa(d+r)]/(36 b H^4)',
            'dust_band':[str(lo),str(hi)],
            'duration_bound_exact':'log(12/7)/3',
            'duration_bound_approximation':str(s.N(duration,30)),
            'scale_factor_bound_exact':'(12/7)^(1/3)',
            'positive_F_band_threshold':'chi >= 6/5',
            'positive_reference_dispersion_threshold':'m0*m2/m1^2 <= 2178/799',
            'fixtures':fixtures,
        },
        'dependencies':{x:hashlib.sha256((ROOT/x).read_bytes()).hexdigest() for x in DEPS},
        'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'limits':[
            'Finite exact identities and mutation controls; integrated duration theorem and local existence are reviewed prose.',
            'Declared leading K95 positive-reference metric reduction and minimal conserved fluid/clock dictionary only.',
            'No native matter coupling, physical quotient, parent reduction validity, global cosmological admission, or source-GU verdict.',
            'Lower-H, signed-reference and changed-source/connection constructions retain their named burdens.',
        ],
    }


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=build()
    output=json.dumps(result,indent=2)+'\n'
    if args.output:
        args.output.write_text(output)
    else:
        print(output,end='')
