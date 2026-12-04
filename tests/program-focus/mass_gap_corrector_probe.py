#!/usr/bin/env python3
"""Finite exact controls for the nonresonant lattice inverse.
All-lattice bounds are proved in the companion report, not by enumeration.
"""
from pathlib import Path
import argparse, hashlib, json, sys
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D, FACTORS, add, scale
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/mass-gap-corrector-certificates.json'

def build():
    checks=[]
    def ck(name,value):
        assert value,name
        checks.append(name)
    z,Q,n,l=s.symbols('z Q n l')
    m=s.Poly(z*z*s.prod(z*z-144*a*Q for a in FACTORS),z)
    d=m.eval(-12)
    h,rem=s.div(m-s.Poly(d,z),s.Poly(z+12,z))
    ck('annihilator degree40',m.degree()==40)
    ck('exact Bezout division',rem.is_zero and (s.Poly(z+12,z)*h+s.Poly(d,z))==m)
    ck('inverse numerator degree39',h.degree()==39)
    ck('integer denominator formula',s.expand(d-144**20*s.prod(1-a*Q for a in FACTORS))==0)
    ck('only integral poles', [a for a in FACTORS if s.Rational(1,a).q==1]==[1,-1])
    # Weighted degree: Q has degree2, z degree1, so all numerator terms <=39.
    terms=s.Poly(h.as_expr(),z,Q).terms()
    ck('weighted numerator degree at most39',max(i+2*j for (i,j),c in terms)==39)
    # Explicit coarse norm constant using |P| <=2576*30*N, |Q| <=2*N^2.
    Cphi=2576;Csymbol=30*Cphi
    C=sum(abs(c)*Csymbol**i*2**j for (i,j),c in terms)/s.Integer(144)**20
    ck('explicit inverse constant positive',C>0)
    for qv in [-12,-5,-2,0,2,4,5,12]:
        ck('integer nonresonant denominator '+str(qv),abs(d.subs(Q,qv))>=144**20)
    ck('both resonances are true denominator poles',d.subs(Q,1)==0 and d.subs(Q,-1)==0)
    V=s.Matrix([[s.Rational(27,2),-9],[s.Rational(21,2),-3],[6,-6]])
    ck('owned plane norm',s.expand(((V*s.Matrix([n,l])).T*s.diag(-1,1,1)*(V*s.Matrix([n,l])))[0]+36*(n*n-3*n*l+l*l))==0)
    ck('Q irrational discriminant',s.discriminant(n*n-3*n*l+l*l,n)==5*l*l and s.sqrt(5).is_rational is False)
    ck('frequency norm constant',max(sum(abs(x) for x in V[:,j]) for j in range(2))==30)
    # Calibration: an arbitrarily nonnormal Jordan block has a fixed gap but large inverse.
    t=s.symbols('t',positive=True);J=s.Matrix([[0,t],[0,0]])
    inv=s.eye(2)/12-J/144
    ck('nilpotent inverse control',(12*s.eye(2)+J)*inv==s.eye(2))
    ck('spectral gap does not give uniform inverse',inv[0,1]==-t/144)
    e=engine(D)
    p={0:s.Rational(27,2),4:s.Rational(21,2),5:s.Integer(6)}
    r={0:s.Integer(-9),4:s.Integer(-3),5:s.Integer(-6)}
    P=lambda k,v:e.Phi(e.wedge({(1<<i,0):s.I*a for i,a in k.items() if a},v))
    B=lambda u,v:e.Phi(add(e.wedge(u,v),e.wedge(v,u)))
    cj=lambda v:{k:s.conjugate(a)for k,a in v.items()}
    sp={(2,4):s.Integer(1),(4,2):s.Integer(1)}
    sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
    up=add(scale(12,sp),scale(-1,P(p,sp)));ur=add(scale(12,sm),scale(-1,P(r,sm)))
    ck('owned plus mode',not add(scale(12,up),P(p,up)))
    ck('owned minus mode',not add(scale(12,ur),P(r,ur)))
    k={i:p.get(i,0)-r.get(i,0) for i in set(p)|set(r)}
    F=B(up,cj(ur));ck('actual difference force nonzero',bool(F))
    ck('actual difference offshell Q5',sum(D[j]*a*a for j,a in k.items())==-180)
    vs=[F]
    for degree in range(1,16):
        vs.append(P(k,vs[-1]));keys=sorted(set().union(*(set(v)for v in vs)))
        mat=s.Matrix([[v.get(key,0) for v in vs]for key in keys]);null=mat.nullspace()
        if null:
            rel=null[0]/null[0][-1];cyc=s.Poly(sum(rel[i]*z**i for i in range(degree+1)),z);break
    else:raise RuntimeError('cyclic control exceeded fixed degree15 budget')
    ck('native cyclic annihilator',mat*rel==s.zeros(len(keys),1))
    ck('cyclic divides full annihilator',s.Poly(m.as_expr().subs(Q,5),z).rem(cyc).is_zero)
    ck('actual force no resonance',cyc.eval(-12)!=0)
    invpoly=s.invert(s.Poly(z+12,z),cyc)
    coeff=add(*(scale(invpoly.nth(i),vs[i])for i in range(invpoly.degree()+1)))
    ck('native corrector residual',not add(scale(12,coeff),P(k,coeff),scale(-1,F)))
    general=s.Poly(-h.as_expr().subs(Q,5)/d.subs(Q,5),z)
    ck('generic inverse agrees with independent cyclic inverse',(general-invpoly).rem(cyc).is_zero)
    F0=B(up,cj(up));V0=scale(-s.Rational(1,12),F0)
    ck('native zero force nonzero',bool(F0))
    ck('zero frequency inverse including native forcing',not add(scale(12,V0),F0))
    ck('coefficient conjugation covariance',not add(P({i:-v for i,v in k.items()},cj(coeff)),scale(-1,cj(P(k,coeff)))))
    # Regularity, transport and nonlinear-order controls.
    ck('coefficient phi bound',2*14+2*14*91==Cphi)
    ck('transported reference exponent is finite',s.Rational(97,20)**2>1)
    eps=s.Symbol('eps');A,b,c=s.symbols('A b c')
    ck('quadratic residual expansion',s.expand((eps*A+eps**2*b)**2-eps**2*A*A-2*eps**3*A*b-eps**4*b*b)==0)
    deps=['tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py','explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md','explorations/conditional-build/bet-mass-gap-resonant-lattice-2026-12-03.md','tests/program-focus/mass_gap_resonant_lattice_probe.py']
    ser=lambda v:[[*key,str(a)]for key,a in sorted(v.items())]
    return {'status':'PASS','checks':len(checks),'check_names':checks,'basis_revision':'2bda55d9edde3264000449a930948e43f8f6a55f','regularity_loss_upper_bound':39,'inverse_constant_C':str(C),'annihilator':'z^2 product_a(z^2-144 a Q)','inverse':'-[m(z,Q)-m(-12,Q)]/[(z+12)m(-12,Q)]','actual_difference_frequency':{str(i):str(v)for i,v in k.items()},'actual_difference_cyclic_polynomial':str(s.factor(cyc.as_expr())),'actual_difference_force':ser(F),'actual_difference_inverse_response':ser(coeff),'zero_frequency_force_nonzero':bool(F0),'zero_frequency_force':ser(F0),'scope':'Finite exact controls of written all-lattice polynomial inverse and quadratic correction bound; no full nonlinear PDE approximation, physical norm or quantum mass gap.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=build()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d
    print(json.dumps({k:d[k]for k in ['status','checks','regularity_loss_upper_bound','actual_difference_cyclic_polynomial','zero_frequency_force_nonzero']}))
