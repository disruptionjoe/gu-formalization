#!/usr/bin/env python3
"""Ordered-wave exact controls; no coupled background or physical rule is invented.

The native transform check includes every quadratic harmonic of two modes and
their coefficient conjugates. It does not invert the full ambient symbol.
"""
from pathlib import Path
from fractions import Fraction as R
import argparse, hashlib, json, sys
sys.dont_write_bytecode = True
import sympy as s
import dirac_dressed_quotient_probe as fermion
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D, add, scale, FACTORS
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'lab/process/structural-wave-certificates.json'


def build():
    checks = []
    def ck(name, value):
        assert value, name
        checks.append(name)
    # Step1: the source first enters at order two, not at linear spinor order.
    eps, bar, psi = s.symbols('eps bar psi')
    ck('bilinear first sourced order', s.expand((eps*bar)*(eps*psi)) == eps**2*bar*psi)
    # Steps2--3: actual completed-member identities; inherited large algebra
    # and interval growth certificates are cited, not silently recomputed.
    n, red, F, O, ops = fermion.native(ROOT)
    co, sc, qm, qs, g = n['qcomp'], n['qos'], n['qm'], n['qs'], n['qg']
    ck('completed lower invisible to F', not co(F, red['L']))
    ck('tangential Dirac quotient', co(F, red['N1']) == co({(0,0):qm(g[0],g[1])}, F))
    z = {(5,0):n['qI']}
    ck('normal witness in F radical', not co(n['Fop'], z))
    receiver = co(co(n['Fop'], n['C45']), z)
    ck('normal vertex exact rank128 receiver', receiver == {(0,0):qs(g[0], R(3,4))})
    ck('receiver invertible Clifford square', qm(receiver[0,0],receiver[0,0]) == {0:R(-9,16)})
    # Two countercontrols: nonzero dJ alone decides neither admission outcome.
    B, J, K, DD = s.eye(2), s.eye(2), s.zeros(2), s.zeros(2)
    ck('injective current yet unrestricted joint admission', DD+K*J == s.zeros(2))
    K = s.eye(2)
    ck('same bosonic image yet trivial joint admission', (DD+K*J).det() == 1)
    ck('bounded-forward control excludes positive eigenvalue', s.diag(1,-1)*s.Matrix([0,1]) == -s.Matrix([0,1]))
    Jordan = s.Matrix([[s.I,1],[0,s.I]])
    ck('imaginary generalized vector is not bounded', (Jordan-s.I*s.eye(2))*s.Matrix([0,1]) == s.Matrix([1,0]))

    # Step4a: native A1 John lift, kappa=12, same seed and frequencies as owner.
    e = engine(D)
    seed = {(1<<6,1<<7):s.Integer(1),(1<<7,1<<6):s.Integer(-1)}
    def P(freq, T):
        return e.Phi(e.wedge({(1<<i,0):s.I*v for i,v in freq.items() if v}, T))
    fs = [{0:1,1:1,4:6},{0:1,1:-1,2:1,10:1,4:6}]
    Ts = [add(scale(12,seed),scale(-1,P(f,seed))) for f in fs]
    for i,(f,T) in enumerate(zip(fs,Ts)):
        ck('native free John mode '+str(i), not add(scale(12,T),P(f,T)))
        ck('active John null '+str(i), sum(D[j]*v*v for j,v in f.items() if j!=4)==0)
    fs += [{k:-v for k,v in f.items()} for f in fs.copy()]
    Ts += [{k:s.conjugate(v) for k,v in T.items()} for T in Ts.copy()]
    x = s.Symbol('x'); rows = []; corrections = {}; forces = {}
    for a in range(4):
        for b in range(a,4):
            f = {i:fs[a].get(i,0)+fs[b].get(i,0) for i in set(fs[a])|set(fs[b])}
            f = {i:v for i,v in f.items() if v}
            N = e.Phi(e.wedge(Ts[a],Ts[b]))
            if a != b:
                N = add(N,e.Phi(e.wedge(Ts[b],Ts[a])))
            key = tuple(sorted(f.items()))
            forces[key] = add(forces.get(key,{}),N)
            if not N:
                rows.append({'pair':[a,b],'frequency':{str(k):v for k,v in sorted(f.items())},'status':'zero forcing'})
                continue
            vs = [N]; basis = set(N)
            for degree in range(1,15):
                vs.append(P(f,vs[-1])); basis.update(vs[-1]); keys=sorted(basis)
                V = s.Matrix([[v.get(k,0) for v in vs] for k in keys])
                rels = V.nullspace()
                if rels:
                    rel = rels[0]/rels[0][-1]
                    polynomial = s.expand(sum(c*x**i for i,c in enumerate(rel)))
                    ck('cyclic annihilator '+str((a,b)), V*rel == s.zeros(len(keys),1))
                    ck('forced cyclic block nonresonant '+str((a,b)), polynomial.subs(x,-12)!=0)
                    inv = s.invert(x+12,polynomial); sol = {}
                    for i in range(degree): sol=add(sol,scale(-s.expand(inv).coeff(x,i),vs[i]))
                    ck('actual full residual cancellation '+str((a,b)), not add(add(scale(12,sol),P(f,sol)),N))
                    corrections[key]=add(corrections.get(key,{}),sol)
                    rows.append({'pair':[a,b],'frequency':{str(k):v for k,v in sorted(f.items())},'status':'exact correction',
                                 'annihilator':str(s.factor(polynomial)),'inverse':str(inv),
                                 'force_rows':len(N),'correction_rows':len(sol)})
                    break
            else: raise AssertionError('cyclic search budget')
    for key,N in forces.items():
        sol=corrections.get(key,{})
        ck('aggregate harmonic residual '+str(key), not add(add(scale(12,sol),P(dict(key),sol)),N))
        opposite=tuple((i,-v) for i,v in key)
        ck('coefficient reality of correction '+str(key), corrections.get(opposite,{}) == {k:s.conjugate(v) for k,v in sol.items()})
    cross=next(r for r in rows if r['pair']==[0,1])
    ck('cross forcing unchanged John range fails', forces[((0,2),(2,1),(4,12),(10,1))][(1,1)]==2240)
    ck('cross forced-block minimal polynomial',cross['annihilator']=='x*(x**2 - 6720)*(x**2 + 560)')
    # A full-symbol scalarizer can vanish although this forcing block is regular.
    # This arithmetic alone does NOT establish actual full-symbol singularity.
    q=s.Integer(4)
    ck('difference full-symbol scalarizer zero Aminus9',s.prod(12**2+4*A*q for A in FACTORS)==0)
    difference=next(r for r in rows if r['pair']==[0,3])
    ck('difference forcing block remains nonresonant',difference['annihilator']=='x*(x**2 - 192)*(x**2 + 16)')

    # Step4b: ADM symbol calibration; not an invented native metric equation.
    # Order: h11,h22,h33,h12,h13,h23, pi11,pi22,pi33,pi12,pi13,pi23.
    C=s.zeros(4,12);C[0,1]=C[0,2]=1;C[1,6]=-2*s.I;C[2,9]=-2*s.I;C[3,10]=-2*s.I
    ck('ADM rank four kernel eight',C.rank()==4 and len(C.nullspace())==8)
    h22=s.eye(12)[:,1];pi11=s.eye(12)[:,6]
    ck('free geometry violates ADM Hamiltonian',C*h22==s.Matrix([1,0,0,0]))
    ck('free geometry violates ADM momentum',C*pi11==s.Matrix([0,-2*s.I,0,0]))
    deps=['tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/joint_view_cover_probe.py',
          'tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py',
          'tests/program-focus/source_action_deep_algebra.py','tests/program-focus/cw_fullsystem_domain_probe.py',
          'lab/process/fermion-instability-origin-certificates.json']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'john_quadratic_pairs':rows,
            'claim_ceiling':'Exact finite harmonic deformation and quotient/ADM controls. No common condensate, physical BRST rule, nonlinear CW domain, arbitrary packet transform, or native ADM identification.',
            'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps}}


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();data=build()
    if args.write:OUT.write_text(json.dumps(data,indent=2)+'\n')
    if args.verify:assert data==json.loads(OUT.read_text())
    print(json.dumps({'status':data['status'],'checks':data['checks'],'quadratic_pairs':len(data['john_quadratic_pairs'])}))
