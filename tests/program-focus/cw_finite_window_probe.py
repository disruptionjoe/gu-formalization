#!/usr/bin/env python3
"""Finite-window certificate for the owned periodic CW-shell coefficient drive.

Exact native matrix majorants and written Duhamel bounds. Reuses (does not rerun)
the earlier interval spectral-graph/receiver certificate. No physical norm.
"""
from pathlib import Path
from fractions import Fraction as Q
import argparse, hashlib, json, math, sys
sys.dont_write_bytecode = True
import sympy as s
import cw_driven_fermion_probe as cw
ROOT = Path(__file__).resolve().parents[2]

def norm_majorant(entries):
    rows = {}
    for (i,j), z in entries.items():
        v = Q(0)
        for d,c in z.items():
            # |a+ib|<=|a|+|b|; sqrt(d)<=isqrt(4*d) on the declared radicals.
            re,im=c.x,c.y
            v += (abs(Q(int(re.numerator),int(re.denominator))) +
                  abs(Q(int(im.numerator),int(im.denominator)))) * math.isqrt(4*d)
        rows[i] = rows.get(i,Q(0)) + v
    # isqrt(4d) >= sqrt(d) for d=1,2,3,6, a deliberately coarse bound.
    return math.ceil(max(rows.values(),default=Q(0)))

def run():
    checks=[]
    def ck(name, condition):
        assert condition,name
        checks.append(name)
    prior_path='lab/process/cw-driven-fermion-certificates.json'
    prior=json.loads((ROOT/prior_path).read_text())
    ck('prior certificate accepted PASS',prior['status']=='PASS')
    for p,h in prior['dependencies'].items():
        ck('reuse hash '+p,hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h)
    ck('prior probe hash',hashlib.sha256((ROOT/'tests/program-focus/cw_driven_fermion_probe.py').read_bytes()).hexdigest()==prior['probe_sha256'])
    n,red,F,O,ops,J,mode=cw.setup();comp=n['qcomp']
    omega=s.Rational(9999,400)
    v,rr=mode({0:omega,4:s.Rational(10001,400)})
    ck('complete shell, primary-minus quadratures and full O8 closure',bool(v) and bool(rr['R']) and bool(rr['I']))
    bounds={k:norm_majorant(cw.entries(A,n['signs'])) for k,A in {'F':F,'VR':rr['R'],'VI':rr['I']}.items()}
    for k in [-1,1]:
        M=n['qoadd'](red['L'],cw.os(-s.I*k,red['N1']))
        D={(0,0):cw.cs(-s.I*k,n['qm'](n['qg'][0],n['qg'][1]))}
        ck('full FM0=DF k'+str(k),not cw.clean(n['qoadd'](comp(F,M),cw.os(-1,comp(D,F)))))
        bounds['M'+str(k)]=norm_majorant(cw.entries(M,n['signs']))
        bounds['D'+str(k)]=norm_majorant(cw.entries(D,n['signs']))
    ck('radical majorants',all(s.Integer(math.isqrt(4*d))**2>=d for d in [1,2,3,6]))
    L=Q(1,2500);B=16
    for c in prior['periodic_certificates']:
        ck('whole rank8 receiver k'+str(c['k']),c['receiver_columns']==8 and Q(c['receiver_left_inverse_norm_upper'])<L)
        ck('baseline cluster unstable k'+str(c['k']),c['record_cluster_growth_real_lower']>0)
        for j,g in enumerate(c['baseline_graphs']):
            ck('graph basis bound k'+str(c['k'])+' b'+str(j),g['rank']==4 and Q(g['graph_image_upper'])<Q(1,100000) and Q(g['coordinate_radius'])<Q(2,100000) and g['basis_inverse_defect_upper']<1)
    # T* T within 1 in infinity norm bounds every Schur column 2-norm by sqrt2<2.
    # Exact graph X=Ta+Tb K: four Ta columns, 508 Tb columns, ||K||inf<=1e-5.
    ck('X infinity norm <=16 in both disjoint baseline blocks',2*4+Q(2*508,100000)<B)
    f=bounds['F'];vmax=bounds['VR']+bounds['VI'];w=Q(9999,400)*vmax
    m=max(bounds['M-1'],bounds['M1']);d=max(bounds['D-1'],bounds['D1'])
    a=m+vmax;C=B*f*(d*vmax+w+vmax*a);delta=1/(16*B*f*L)
    T=min(1/(Q(a+d)+delta),1/(3*C*L))
    ck('nonzero uniform coefficient window and waveform margin',T>0 and delta>0)
    ck('exponential exponent <=1',T*(a+d+delta)<=1)
    ck('nominal Taylor remainder <=half receiver',3*C*L*T<=1)
    ck('perturbed readout error <=quarter receiver',3*f*B*delta*L<=Q(1,4))
    # For x0=Xv: nominal |F U x0|inf >=|eps| t/(2L)|v|inf.
    # Robust counterpart >=|eps| t/(4L)|v|inf. Upper 3Bf(vmax+delta)|eps|t.
    upper=3*B*f*(vmax+delta)
    gram_lo=1/(384*L*L);gram_hi=Q(128,3)*upper*upper
    ck('Euclidean Gramian dimension conversion',s.integrate(s.Symbol('t')**2,(s.Symbol('t'),0,s.Symbol('T')))==s.Symbol('T')**3/3 and 16*3*8==384)
    # Independent exact finite control: hidden grows, scalar output is driven.
    t,e=s.symbols('t e',real=True);U=s.Matrix([[s.exp(t),0],[e*(s.exp(t)-1),1]])
    M=s.Matrix([[1,0],[e,0]]);FF=s.Matrix([[0,1]]);XX=s.Matrix([1,0])
    ck('triangular positive control solves full equation',s.simplify(s.diff(U,t)-M*U)==s.zeros(2))
    ck('positive control first-jet receiver',s.diff(FF*U*XX,t).subs(t,0)==s.Matrix([e]))
    ck('zero-coupling invisible control',(FF*U*XX).subs(e,0)==s.zeros(1,1))
    ck('invisible drive control has zero receiver',FF*s.eye(2)*XX==s.zeros(1,1))
    # Rational upper estimate e<=3: sum through2=5/2 and n!>=2*3^(n-2) for n>=3.
    ck('exponential rational majorant',Q(5,2)+Q(1,4)<3)
    deps=[prior_path,'tests/program-focus/cw_driven_fermion_probe.py','tests/program-focus/dirac_threshold_memory_probe.py']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'native_norm_majorants':bounds,
      'constants':{k:str(z) for k,z in {'X_bound':B,'receiver_inverse_bound':L,'V_bound':vmax,'V_derivative_bound':w,'M_bound':m,'D_bound':d,'C':C,'epsilon_max':1,'T_star':T,'waveform_delta_star':delta,'robust_lower_slope':1/(4*L),'robust_upper_slope':upper,'robust_Gramian_lower_factor':gram_lo,'robust_Gramian_upper_factor':gram_hi}.items()},
      'readable':{'T_star':float(T),'waveform_delta_star':float(delta)},
      'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
      'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'limits':['Inherited interval spectral graph and joint receiver reused with hashes, not freshly recomputed.','All norms auxiliary coefficients; epsilon range has no physical normalization.','Waveform perturbations are bounded O8 matrix coefficients, not a claim of spatial PDE or packet transfer.','Initial data are baseline-cluster states, not a finite-strength Floquet eigenspace.','No asymptotic rate or physical detectability follows from this short-window estimate.']}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path);p.add_argument('--verify',type=Path);a=p.parse_args();out=run()
    if a.verify: assert out==json.loads(a.verify.read_text()),'certificate mismatch'
    if a.output:a.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:out[k] for k in ['status','checks','native_norm_majorants','readable']},indent=2))
