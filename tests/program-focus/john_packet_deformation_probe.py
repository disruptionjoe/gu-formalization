#!/usr/bin/env python3
"""Native symbolic force and small forced block; packet/covariance proofs in report."""
from pathlib import Path
import argparse, hashlib, itertools, json, sys
sys.dont_write_bytecode=True
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D,add,scale
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/john-packet-deformation-certificates.json'

def build():
    checks=[]
    def ck(n,v):
        assert v,n
        checks.append(n)
    e=engine(D);seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
    pi={(1<<j,1<<j):s.Integer(1) for j in range(14) if j not in (6,7)}
    def P(f,T):return e.Phi(e.wedge({(1<<i,0):s.I*v for i,v in f.items() if v},T))
    def freq(a,b,r,h=6):return {0:a-b*r,1:a+b*r,2:b-a*r,10:b+a*r,4:h}
    a,b,r,c,d,z=s.symbols('a b r c d z',real=True)
    x,Q=s.symbols('x Q');m=x*(x*x-48*Q)*(x*x+4*Q)
    divisor=m.subs(x,-12)
    numerator=s.div(m-divisor,x+12,x)[0]
    # v=-numerator/m(-12), so (x+12)v = 1-m(x)/m(-12).
    ck('polynomial Bezout identity',s.expand((x+12)*numerator-(m-divisor))==0)
    ck('only forced denominators',s.expand(divisor-2304*(Q-3)*(Q+36))==0)
    # Check the invariant diagonal source at one unit covector. The report
    # proves extension on W=span(e6,e7)^perp by covariance and homogeneity.
    vs=[pi]
    for _ in range(5):vs.append(P({1:1},vs[-1]))
    ck('diagonal-source quintic identity',not add(vs[5],scale(-44,vs[3]),scale(-192,vs[1])))
    # Do NOT extend that identity to arbitrary grade-one sources.
    other=[{(1,4):s.Integer(1)}]
    for _ in range(5):other.append(P({1:1},other[-1]))
    ck('arbitrary-grade-one extension fails',bool(add(other[5],scale(-44,other[3]),scale(-192,other[1]))))
    for h,j in [(6,6),(6,-6),(-6,6),(-6,-6)]:
        f,g=freq(a,b,r,h),freq(c,d,z,j)
        T=add(scale(12,seed),scale(-1,P(f,seed)))
        U=add(scale(12,seed),scale(-1,P(g,seed)))
        ck('free symbolic John '+str(h),not add(scale(12,T),P(f,T)))
        N=add(e.Phi(e.wedge(T,U)),e.Phi(e.wedge(U,T)))
        v={i:s.expand(f.get(i,0)+g.get(i,0)) for i in set(f)|set(g)}
        q=s.expand(sum(D[i]*v[i]**2 for i in v))
        ck('all-symbol force16QPi '+str((h,j)),not add(N,scale(-16*q,pi)))
    # Two genuinely forced resonances, using +6 input spectator momenta.
    witnesses=[]
    for qstar,zz in [(3,-s.Rational(141,4)),(-36,s.Integer(-45))]:
        f,g=freq(1,0,0),freq(0,1,zz)
        v={i:f.get(i,0)+g.get(i,0) for i in set(f)|set(g)}
        q=sum(D[i]*v[i]**2 for i in v)
        ck('resonant Q '+str(qstar),q==qstar)
        N=scale(16*q,pi);vs=[N]
        for _ in range(5):vs.append(P(v,vs[-1]))
        mq=m.subs(Q,q);keys=sorted(set().union(*(set(w) for w in vs)))
        mat=s.Matrix([[w.get(k,0) for w in vs] for k in keys])
        rel=s.Matrix([mq.expand().coeff(x,i) for i in range(6)])
        ck('actual cyclic minimal degree5 '+str(qstar),mat*rel==s.zeros(len(keys),1) and mat[:,:5].rank()==5)
        hpoly=s.div(mq,x+12,x)[0];den=hpoly.subs(x,-12)
        R={}
        for i in range(5):R=add(R,scale(hpoly.expand().coeff(x,i)/den,vs[i]))
        ck('nonzero forced eigenprojection '+str(qstar),bool(R) and not add(scale(12,R),P(v,R)))
        # The full nonnull native symbol has simple nonzero roots (owned).
        # Hence this eigenprojection, not merely a scalarizer root, obstructs
        # regular inversion on the full carrier; see the written proof.
        ff,gg=freq(a,b,r),freq(c,d,z)
        out={i:ff.get(i,0)+gg.get(i,0) for i in set(ff)|set(gg)}
        square=s.expand(sum(D[i]*out[i]**2 for i in out))
        chart=s.Matrix([out[1],out[2],out[10],square]).jacobian([a,b,r,c,d,z])
        at={a:1,b:0,r:0,c:0,d:1,z:zz}
        minor=s.factor(chart[:,[0,1,2,4]].det().subs(at))
        ck('fixed-spatial-output transverse resonance '+str(qstar),minor!=0)
        jac=s.factor(s.Matrix([ff[1],ff[2],ff[10]]).jacobian([a,b,r]).det())
        ck('single John spatial chart '+str(qstar),s.expand(jac-2*(a-b*r))==0)
        witnesses.append({'Q':str(qstar),'second_r':str(zz),'output_time':str(v[0]),'chart_minor_a_b_r_d':str(minor),
                          'cyclic_minimal_polynomial':str(s.factor(mq)),'projection_first_row':[list(next(iter(R))),str(next(iter(R.values())))],
                          'projection_rows':len(R),'N00':str(N[(1,1)])})
    ck('source H3 supplies C1',3>s.Rational(3,2)+1)
    deps=['tests/program-focus/source_action_deep_algebra.py','tests/program-focus/printed_equation_jets_symbol_probe.py',
          'lab/process/printed-equation-jets-symbol-certificates.json','lab/process/structural-wave-certificates.json']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'polarized_force':'16 Q Pi; actual quadratic diagonal is half',
            'forced_polynomial':str(s.factor(m)),'inverse_numerator':str(numerator),'inverse_denominator':str(s.factor(divisor)),
            'resonances':witnesses,'claim_ceiling':'Native first quadratic deformation on localized weighted John packet charts. Covariance and packet estimates reviewed in prose; no nonlinear closure or physical rule.',
            'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();d=build()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d
    print(json.dumps({'status':d['status'],'checks':d['checks'],'resonances':d['resonances']}))
