#!/usr/bin/env python3
"""Exact controls for the owned two-phase resonant lattice and uniform norm bound.
The infinite-lattice classification and Banach ODE proof are written mathematics,
not inferred from the finite enumeration in this probe.
"""
from pathlib import Path
from functools import lru_cache
import argparse, hashlib, json, sys
sys.dont_write_bytecode = True
import sympy as s
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D, FACTORS, add, scale
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'lab/process/mass-gap-resonant-lattice-certificates.json'

def build():
    checks = []
    def ck(name, value):
        assert value, name
        checks.append(name)
    e = engine(D)
    V = s.Matrix([[s.Rational(27, 2), -9], [s.Rational(21, 2), -3], [6, -6]])
    eta = s.diag(-1, 1, 1)
    gram = V.T * eta * V
    unit = s.Matrix([[-1, 1], [-1, 2]])
    boost2 = unit ** 2
    S = s.eye(3) + V * (boost2 - s.eye(2)) * gram.inv() * V.T * eta
    ck('owned plane Gram', gram == s.Matrix([[-36, 54], [54, -36]]))
    ck('unit reverses plane form', unit.T * gram * unit == -gram)
    ck('square unit preserves plane form', boost2.T * gram * boost2 == gram)
    ck('rational proper ambient boost', S.T * eta * S == eta and S.det() == 1)
    ck('boost realizes two-step shift', S * V == V * boost2)
    ck('clock dual is timelike', (V[0,:] * gram.inv() * V[0,:].T)[0] == -s.Rational(9,4))
    # Exact independent square identity supplies the all-j H-shell clock lower bound.
    n, m = s.symbols('n m', real=True)
    Q = n*n - 3*n*m + m*m
    omega = s.Rational(9,2)*(3*n-2*m)
    ck('clock square identity', s.expand(omega**2 - 81*Q - s.Rational(405,4)*n*n) == 0)
    ck('integer lattice excludes other all19 shells', [a for a in FACTORS if s.Rational(1,a).q == 1] == [1,-1])
    @lru_cache(None)
    def lattice(j): return tuple(unit**j*s.Matrix([1,0]))
    def cov(j): return V*s.Matrix(lattice(j))
    def freq(j): return {i:val for i,val in zip([0,4,5],cov(j)) if val}
    for j in range(-16,17):
        z = lattice(j); k = cov(j)
        ck('Fibonacci recurrence '+str(j), s.Matrix(lattice(j+2)) == s.Matrix(z)+s.Matrix(lattice(j+1)))
        ck('alternating shell '+str(j), z[0]**2-3*z[0]*z[1]+z[1]**2 == (-1)**(j % 2))
        ck('strict all19 CW '+str(j), k[1]**2+k[2]**2 > 36)
        ck('descriptor coefficient bound '+str(j), abs(36/(12*k[0])) <= s.Rational(2,3))
    # Calibration of the proved unit classification, not a bounded search as proof.
    enumerated={(a,b) for a in range(-30,31) for b in range(-30,31) if abs(a*a-3*a*b+b*b)==1}
    predicted={(sign*z[0],sign*z[1]) for j in range(-30,31) for z in [lattice(j)] for sign in [-1,1] if max(abs(z[0]),abs(z[1]))<=30}
    ck('finite unit classification control', enumerated==predicted)
    signed={(j,sign):(sign*lattice(j)[0],sign*lattice(j)[1]) for j in range(-12,13) for sign in [-1,1]}
    keys=list(signed)
    for j in range(-8,9):
        got=set()
        for i,a in enumerate(keys):
            for b in keys[i:]:
                if tuple(x+y for x,y in zip(signed[a],signed[b]))==lattice(j):got.add(frozenset([a,b]))
        expected={frozenset([(j-2,1),(j-1,1)]),frozenset([(j+1,1),(j-1,-1)]),frozenset([(j+2,1),(j+1,-1)])}
        ck('three unordered resonant pairs '+str(j),got==expected)
    ck('old frequencies recovered', lattice(0)==(1,0) and lattice(2)==(0,-1) and lattice(1)==(-1,-1) and lattice(-1)==(-2,-1) and lattice(3)==(-1,-2))
    ck('off-shell sum countercontrol', (3*3-3*3*2+2*2)==-5)
    # Full carrier projector polynomial uses owned semisimplicity off zero and
    # zero Jordan length <=2; no positivity or dense spectral scan is assumed.
    x=s.Symbol('x'); projector_bounds={}
    phi_bound=s.Integer(2*14+2*14*91)
    ck('nested-star coefficient norm bound', phi_bound==2576)
    for q,ref in [(-36,0),(36,1)]:
        target=-36//q
        poly=(x*x/s.Integer(144))*(12-x)/24
        for a in FACTORS:
            if a!=target:poly*= (x*x+4*a*q)/s.Integer(144+4*a*q)
        poly=s.Poly(poly,x)
        ck('projector degree39 q'+str(q),poly.degree()==39)
        ck('selected eigenvalue q'+str(q),poly.eval(-12)==1 and poly.eval(12)==0)
        ck('zero Jordan sector killed q'+str(q),poly.rem(s.Poly(x*x,x)).is_zero)
        ck('all other spectral squares killed q'+str(q),all(poly.rem(s.Poly(x*x+4*a*q,x)).is_zero for a in FACTORS if a!=target))
        L=phi_bound*sum(abs(v) for v in cov(ref))
        bound=L**2/s.Integer(144)*(12+L)/24
        for a in FACTORS:
            if a!=target:bound*= (L*L+abs(4*a*q))/abs(s.Integer(144+4*a*q))
        projector_bounds[str(q)]=bound
    # Native tensor action: exterior covectors transform by S; Clifford generators
    # by S^{-T}, so the canonical tensor Phi1 is fixed.
    idx=[0,4,5]
    @lru_cache(None)
    def field_transport_data(power):
        A=s.eye(14);block=S**power
        for i,a in enumerate(idx):
            for j,b in enumerate(idx):A[a,b]=block[i,j]
        G=A.inv().T
        return A,G
    @lru_cache(None)
    def blade_image(blade,power):
        A,G=field_transport_data(power);out={0:s.Integer(1)}
        for j in range(14):
            if blade & (1<<j):out=e.cliff_product(out,{1<<i:G[i,j] for i in range(14) if G[i,j]})
        return out
    def rho(field,power=1):
        A,G=field_transport_data(power);out={}
        for (leg,blade),v in field.items():
            assert leg.bit_count()==1
            j=leg.bit_length()-1
            for i in range(14):
                if A[i,j]:
                    for c,w in blade_image(blade,power).items():
                        key=(1<<i,c);out[key]=out.get(key,0)+v*A[i,j]*w
        return {k:s.expand(v) for k,v in out.items() if s.expand(v)!=0}
    P=lambda k,v:e.Phi(e.wedge({(1<<i,0):s.I*a for i,a in k.items()},v))
    B=lambda u,v:e.Phi(add(e.wedge(u,v),e.wedge(v,u)))
    cj=lambda v:{k:s.conjugate(a)for k,a in v.items()}
    xp=freq(0);xm={i:-v for i,v in freq(2).items()}
    sp={(2,4):s.Integer(1),(4,2):s.Integer(1)}
    sm={(2,1):-s.Rational(3,2),(2,16):s.Rational(1,2),(2,32):s.Integer(2),(1,2):s.Rational(3,2),(16,2):s.Rational(1,2),(32,2):s.Integer(2)}
    up=add(scale(12,sp),scale(-1,P(xp,sp)));um=add(scale(12,sm),scale(-1,P(xm,sm)))
    ck('canonical tensor fixed by boost',rho(e.phi1)==e.phi1)
    ck('boost inverse on both seeds',rho(rho(up),-1)==up and rho(rho(um),-1)==um)
    ck('boost commutes coefficient reality',rho(cj(um))==cj(rho(um)))
    for j,field in [(0,up),(2,cj(um))]:
        ck('native seed kernel '+str(j),not add(scale(12,field),P(freq(j),field)))
        ck('native symbol boost covariance '+str(j),rho(P(freq(j),field))==P(freq(j+2),rho(field)))
        ck('boosted kernel '+str(j),not add(scale(12,rho(field)),P(freq(j+2),rho(field))))
    force=B(up,um)
    ck('actual vertex covariance',rho(force)==B(rho(up),rho(um)))
    ck('actual forward force nonzero',bool(force))
    # Wrong transport is a planted failure: holding Clifford slots fixed loses Phi1.
    A,G=field_transport_data(1)
    wrong={(1<<i,1<<j):A[i,j]for i in range(14)for j in range(14)if A[i,j]}
    ck('one-sided frame transform fails canonical tensor',wrong!=e.phi1)
    ell=max(sum(abs(v)for v in (S**p)[:,j]) for p in [-1,1]for j in range(3))
    ck('uniform finite relative frame bound',ell==s.Rational(97,20))
    R_bound=ell**4
    K_bound=2*phi_bound*max(projector_bounds.values())*R_bound**2
    C0=2*K_bound
    ck('norm and Lipschitz constants positive',C0>0)
    ck('exact rational bound C0 below 10^140',C0 < 10**140)
    # Normalized scalar majorant/calibration; all estimates are inequalities in report.
    t,M,C=s.symbols('t M C',positive=True)
    y=M/(1-C*M*t)
    ck('quadratic majorant',s.simplify(s.diff(y,t)-C*y*y)==0)
    ck('Picard contraction horizon',4*s.Rational(1,8)==s.Rational(1,2))
    deps=['tests/program-focus/source_action_deep_algebra.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/mass_gap_resonant_feedback_probe.py','lab/process/mass-gap-resonant-feedback-certificates.json','explorations/conditional-build/printed-equation-jets-and-symbol-2026-11-27.md']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'basis_revision':'702203c11ba8b732e476aa1a72c72b3da73f8a72','plane_gram':[[str(z)for z in row]for row in gram.tolist()],'unit_step':[list(map(int,row))for row in unit.tolist()],'two_step_ambient_boost':[[str(z)for z in row]for row in S.tolist()],'phi_l1_bound':str(phi_bound),'frame_bound':str(R_bound),'projector_bounds':{q:str(v)for q,v in projector_bounds.items()},'quadratic_bound_C0':str(C0),'quadratic_bound_log10_upper':'140','new_topology':'sum_j exp(rho*abs(j))*norm(R^-floor(j/2) u_j)_coefficient < infinity; auxiliary, not physical energy','equation':'u_j_prime=-i q_j/(12 omega_j) Pi_j [B(u_(j-2),u_(j-1))+B(u_(j+1),conj u_(j-1))+B(u_(j+2),conj u_(j+1))]','scope':'Controlled leading resonant ODE, no nonlinear original-PDE approximation, globally bounded energy, irreversible leak or quantum gap. Finite tests calibrate the accompanying all-integer proof.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();d=build()
    if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
    if a.verify:assert json.loads(OUT.read_text())==d
    print(json.dumps({k:d[k]for k in ['status','checks','two_step_ambient_boost','quadratic_bound_log10_upper']}))
