#!/usr/bin/env python3
"""Exact ordered metric-source identities, not evaluated native moment matrices."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from fractions import Fraction as F
import argparse, json
import sympy as s
import wedge_shiab_action_recheck_probe as w

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/d2-metric-quadratic-certificates.json'

def run():
    checks = []
    def ck(name, value):
        assert bool(value), name
        checks.append(name)
    L, A, M, S = w.letter, w.add, w.mul, w.scale
    T, v, z, H, Ha, B, b, Fb, Fba, Y, Dv, Dz = map(L,
        ['T','v','z','H','Ha','B','b','F','Fa','Y','Dv','Dz'])
    anti = w.anti
    density = M(H, A(anti(Fb,T), S(F(1,2),anti(Y,T)), S(F(2,3),M(T,T,T))))
    # Direct metric derivative, then two connection derivatives /2.
    metric = w.vary(density, {'H':Ha, 'F':Fba, 'Y':anti(b,T)})
    vary_v = {'T':v, 'Y':Dv}
    direct = S(F(1,2), w.vary(w.vary(metric,vary_v),vary_v))
    source = A(
        M(Ha, S(F(1,2),anti(Dv,v))),
        M(Ha, S(F(2,3), A(M(T,v,v),M(v,T,v),M(v,v,T)))),
        M(H, S(F(1,2), A(M(b,v,v),S(2,M(v,b,v)),M(v,v,b)))))
    ck('ordered quadratic metric source equals independent differentiation', direct == source)
    ck('reference curvature variation absent at quadratic connection order', not any('Fa' in x for x in source))
    ck('background derivative absent at quadratic connection order', not any('Y' in x for x in source))
    ck('moving insertion retained', any('Ha' in x for x in source))
    ck('reference connection response retained', any('b' in x for x in source))
    ck('central reference term has unit coefficient', source[('H','v','b','v')] == 1)
    ck('three background cubic positions retained', all(('Ha',)+x in source for x in [('T','v','v'),('v','T','v'),('v','v','T')]))
    # Independent expansion using a commuting amplitude and noncommuting letters.
    e = s.symbols('e')
    tt,vv,zz,hh,haa,bb,ff,ffa,yy,dv,dz = s.symbols('T v z H Ha b F Fa Y Dv Dz',commutative=False)
    te = tt+e*vv+e**2*zz; de=yy+e*dv+e**2*dz
    expr = haa*(ff*te+te*ff+(de*te+te*de)/2+s.Rational(2,3)*te**3)
    expr += hh*(ffa*te+te*ffa+((bb*te+te*bb)*te+te*(bb*te+te*bb))/2)
    symbols = {str(x):x for x in [tt,vv,zz,hh,haa,bb,ff,ffa,yy,dv,dz]}
    def sym(poly):
        return s.Add(*[s.Rational(c.numerator,c.denominator)*s.Mul(*[symbols[x] for x in word]) for word,c in poly.items()])
    linear_z = w.vary(metric, {'T':z,'Y':Dz})
    ck('actual epsilon squared correction splits into Hessian plus source', s.expand(s.expand(expr).coeff(e,2)-sym(A(linear_z,source))) == 0)
    # Hodge is a linear operator; Z_a is an independent variation, not a scalar.
    Z, Za, kap = s.symbols('Z Za kap',commutative=False)
    mass = s.expand(te*Za*te/2).coeff(e,2)
    ck('mass metric source and linear correction', s.expand(mass-(vv*Za*vv+tt*Za*zz+zz*Za*tt)/2)==0)
    ck('omitting mass metric variation changes coefficient', vv*Za*vv/2 != 0)
    no_b = {x:c for x,c in source.items() if 'b' not in x}
    no_h = {x:c for x,c in source.items() if 'Ha' not in x}
    ck('reference omission detected before trace simplification', no_b != direct)
    ck('insertion omission detected before trace simplification', no_h != direct)
    # Polarization and factorial convention.
    u, du = L('u'), L('Du')
    cross = w.vary(source, {'v':u,'Dv':du})
    merged = {}
    for word,c in cross.items():
        word=tuple('v' if x=='u' else 'Dv' if x=='Du' else x for x in word)
        merged[word]=merged.get(word,F(0))+c
    ck('polarized source at equal tangents is twice quadratic coefficient', merged == S(2,source))
    ck('source contains no metric third-derivative symbol Fa', all('Fa' not in k for k in cross))
    # Base integration-by-parts multiplier: genuine polynomial frequency factors.
    q=s.symbols('q0:4'); c=s.symbols('c0:4'); d=s.symbols('d0:16')
    residual=sum(-s.I*q[i]*c[i] for i in range(4))+sum(-q[i]*q[j]*d[4*i+j] for i in range(4) for j in range(4))
    ck('zero output momentum kills quadratic source', residual.subs(dict.fromkeys(q,0)) == 0)
    ck('nonzero momentum does not automatically kill quadratic source', residual.subs({q[0]:0,q[1]:1,q[2]:0,q[3]:0}) != 0)
    ck('source derivative order at most two in metric test', s.Poly(residual,*q).total_degree()==2)
    # Generic response-image controls are not native matrix evaluations.
    Q=s.Matrix.vstack(s.eye(6),s.zeros(4,6)); b0=s.zeros(10,1);b0[9]=1
    ck('rank six is not ten-row forced surjectivity', Q.rank()==6 and Q.row_join(b0).rank()==7)
    good=Q*s.ones(6,1)
    ck('rank augmented criterion detects compatibility', Q.row_join(good).rank()==Q.rank())
    left=s.Matrix.hstack(*Q.T.nullspace()).T
    ck('left annihilator gives four remaining tests in rank-six control', left.shape==(4,10) and left*Q==s.zeros(4,6))
    ck('left annihilator detects bad forcing', left*b0 != s.zeros(4,1))
    ck('left annihilator accepts good forcing', left*good == s.zeros(4,1))
    shift=s.Matrix(range(6))
    ck('particular response shift leaves cokernel class unchanged', left*(b0+Q*shift)==left*b0)
    # A nonzero next source need not obstruct when added response columns fill it.
    full=Q.row_join(s.eye(10)[:,6:10])
    ck('enlarged correction family can repair finite countercontrol', full.rank()==10)
    # The common-domain construction uses the already-owned rank30 source and
    # two codimension-at-most10 tangent compatibility conditions, chosen after V.
    bilinear=s.diag(*([1]*30+[0]*3))
    k1=s.eye(33)[:,10:33]
    k2=s.eye(33)[:,list(range(20))+[30,31,32]]
    restricted=k1.T*bilinear*k2
    ck('two codimension-ten restrictions can attain the rank-ten lower bound',
       bilinear.rank()==30 and k1.rank()==23 and k2.rank()==23 and restricted.rank()==10)
    ck('rank loss bound remains positive for owned dimensions',30-10-10==10)
    ck('complex tangent parameters realify to 132 real coordinates',2*33*2==132)
    words=[{'word':list(k),'coefficient':str(c)}for k,c in sorted(source.items())]
    return dict(id='d2-metric-quadratic-2026-12-21',checks=checks,check_count=len(checks),
        ordered_quadratic_wedge_words=words,mass_source='kappa/2 tr(v S_a v)',
        native_integrated_metric_residual='UNEVALUATED',native_response_image='UNCLASSIFIED',
        cancellation_outcome='UNDETERMINED',scope='Exact ordered variational identities and algebra controls; no native moment values, full response rank, boundary admission or coupled nonlinear cancellation certificate.')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args()
    result=run()
    if args.write:OUT.write_text(json.dumps(result,indent=2)+'\n')
    elif OUT.exists():assert json.loads(OUT.read_text())==result
    print(json.dumps({'checks':result['check_count'],'outcome':result['cancellation_outcome']}))
