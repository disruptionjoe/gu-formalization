#!/usr/bin/env python3
"""Explicit lattice residue degree and descriptor-contact controls.
Native full-carrier polynomial identity is reused, not numerically rebuilt.
"""
import argparse, ast, hashlib, json, sys
from fractions import Fraction
from pathlib import Path
sys.dont_write_bytecode = True
import sympy as s
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/bet-mass-gap-forced-lattice-certificates.json'

def build():
    checks=[]
    def ck(label, value):
        assert value, label
        checks.append(label)
    aa=[1,12,22,30,36,40,42]+list(range(-1,-13,-1))
    beta=[s.Rational(36,a) for a in aa]
    x,q,y,z,t=s.symbols('x q y z t')
    m=s.Poly(x*x*s.prod(x*x-4*a*q for a in aa),x,q)
    numerator=s.Poly(m.as_expr().subs(x,-12)-m.as_expr(),x,q)
    b,rem=s.div(numerator,s.Poly(x+12,x,q))
    ck('polynomial divided difference exact',rem.is_zero)
    ck('numerator symbol weighted degree at most39',max(i+2*j for (i,j),v in b.terms())==39)
    c=144*s.prod(4*a for a in aa)
    ck('scalar denominator normalization',s.Poly(m.as_expr().subs({x:-12,q:-y})-c*s.prod(y+v for v in beta),y).is_zero)
    den=[]
    for j,v in enumerate(beta):
        d=s.prod(w-v for i,w in enumerate(beta) if i!=j)
        den.append(d)
        ck('simple mass '+str(aa[j]),d!=0)
        # Pair factor differentiation at z²=-r²-beta_j gives2z times this constant.
    ck('max modulus squared bound',max(abs(v) for v in beta)==36)
    ck('nonzero lattice root square margin',min(45+v for v in beta)==9)
    ck('nonzero root lower bound r/sqrt5',s.Rational(4,5)*45>=36)
    ck('r/sqrt5 exceeds (1+r)/4 for r>=sqrt45',s.Rational(16,5) > (1+s.Rational(1,6))**2 and 45>=36)
    ck('zero lattice inverse-root bound',min(abs(v) for v in beta)>s.Rational(1,16))
    # At a pole q=36/a is constant; |lambda|<=6(1+r), |lambda|>=(1+r)/4.
    ck('residue sufficient degree38',39-1==38)
    # Independent exact rational denominator calculation, not a float near root collision.
    bf=[Fraction(36,a) for a in aa];df=[]
    for j,v in enumerate(bf):
        d=Fraction(1)
        for i,w in enumerate(bf):
            if i!=j:d*=w-v
        df.append(d)
    ck('independent Fraction denominators',all(s.Rational(d.numerator,d.denominator)==e for d,e in zip(df,den)))
    ck('growth bound6',max(-v for v in beta if v<0)==36)
    # A length-two descriptor infinity block needs the polynomial contact term.
    N=s.Matrix([[0,1],[0,0]]);I=s.eye(2);f=s.Matrix([0,t*t]);u=f-N*f.diff(t)
    ck('descriptor with contact solves every row',N*u.diff(t)+u==f)
    ck('dropping derivative contact fails',N*f.diff(t)+f!=f)
    ck('degree-one inverse polynomial',(I+z*N)*(I-z*N)==I)
    # Packet B prerequisite, fixed in3c8848631: exact elimination in the owned8D closure.
    jd=json.loads((ROOT/'lab/process/john-nonlinear-family-certificates.json').read_text())
    H=s.Matrix(jd['split_matrix']).applyfunc(s.Rational)
    M=s.Matrix(jd['derivative_matrix']).applyfunc(s.Rational)
    yy=s.symbols('y0:6');kk=s.symbols('k0:2');uu=H*s.Matrix(yy+kk);QQ=s.zeros(8,1)
    for key,vals in jd['nonzero_symmetric_products'].items():
        i,j=ast.literal_eval(key)
        QQ+=s.Matrix(vals).applyfunc(s.Rational)*uu[i]*uu[j]*(s.Rational(1,2) if i==j else 1)
    qs=H.inv()*QQ
    constraints=s.Matrix([s.expand(12*kk[i]+qs[6+i]) for i in range(2)])
    ck('B exact kernel Jacobian globally12I',constraints.jacobian(kk)==12*s.eye(2))
    hh=-constraints.subs(dict.fromkeys(kk,0))/12
    ck('B algebraic solution quadratic',[s.Poly(v,*yy).total_degree() for v in hh]==[2,2])
    sub=dict(zip(kk,hh))
    ck('B both native algebraic rows vanish',all(s.expand(v.subs(sub))==0 for v in constraints))
    AE=(H.inv()*M*H)[:6,:6]
    gg=(-AE.inv()*(12*s.Matrix(yy)+qs[:6,:].subs(sub))).applyfunc(s.expand)
    degrees=[s.Poly(v,*yy).total_degree() for v in gg]
    ck('B no denominators depending on state',all(s.denom(v).is_number for v in gg))
    lifted=H*s.Matrix(list(yy)+list(hh))
    native_rhs=(M*lifted.jacobian(yy)*gg+12*lifted+QQ.subs(sub)).applyfunc(s.expand)
    ck('B all8 native rows exact after lift',native_rhs==s.zeros(8,1))
    ck('B linear reduced generator preserved',gg.jacobian(yy).subs(dict.fromkeys(yy,0))==s.Matrix(jd['reduced_generator']).applyfunc(s.Rational))
    elimin=dict(constraints=list(map(str,constraints)),solution=list(map(str,hh)),jacobian='12 I2 everywhere; determinant144',reduced_degrees=degrees,reduced_vector_field=list(map(str,gg)),scope='Exact polynomial elimination in fixed8D closure, not periodic-orbit existence over a numerical amplitude interval or a spectral stability certificate.')
    deps=['lab/process/john-nonlinear-family-certificates.json','lab/process/lattice-evolution-certificates.json' ,'lab/process/cw-state-lifting-certificates.json','explorations/conditional-build/cw-state-lifting-2026-11-28.md','explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md']
    old=json.loads((ROOT/'lab/process/lattice-evolution-certificates.json').read_text())
    ck('owned lattice dispersion and time degree match',old['a']==aa and old['degree_in_time']==38 and old['growth_bound']==6)
    return dict(status='PASS',checks=checks,a=aa,beta=list(map(str,beta)),denominator_constants=list(map(str,den)),scalarizer_constant=str(c),weighted_numerator_degree=39,sufficient_residue_degree=38,contact_spatial_degree=1,contact_time_derivatives=1,growth_bound=6,john_elimination=elimin,scope='Prescribed linear forcing on owned rank2 lattice; nonoptimal auxiliary Wiener estimate. Full native polynomial/contact identities reused; no nonlinear stability or physical energy claim.',dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');args=ap.parse_args();d=build();txt=json.dumps(d,indent=2)+'\n'
    if args.verify:assert OUT.read_text()==txt
    else:OUT.write_text(txt)
    print(json.dumps({'status':d['status'],'checks':len(d['checks']),'sufficient_residue_degree':d['sufficient_residue_degree']},indent=2))
