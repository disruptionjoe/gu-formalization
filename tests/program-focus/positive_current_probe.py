#!/usr/bin/env python3
"""Right current detector on the accepted native resonant image.
Serialized exact native-current and quotient controls; no physical norm is selected.
Independent scalar density-dual row, not a Riesz identification.
"""
from pathlib import Path
import argparse, hashlib, json, sys
import sympy as s

ap=argparse.ArgumentParser()
ap.add_argument('--repo',default=str(Path(__file__).resolve().parents[2]))
ap.add_argument('--output')
args=ap.parse_args()
root=Path(args.repo).resolve()
owned=root/'tests/program-focus/two_plus_one_resonant_current_probe.py'
marker='# Actual S1-S4 response decomposition at a horizontal and a normal primitive.'
text=owned.read_text()
assert text.count(marker)==1
# Reuse only accepted exact geometry/witness assembly. This prefix contains
# no output writer; do not run the old full probe or regenerate its certificate.
ns={'__file__':str(owned),'__name__':'right_current_witness'}
saved=sys.argv
sys.argv=[str(owned),'--repo',str(root)]
try:
    exec(compile(text.split(marker)[0],str(owned),'exec'),ns)
finally:
    sys.argv=saved
gam,R,ds,signs,alpha=[ns[x] for x in ('gam','R','ds','signs','alpha')]
zero,add,van,simp,norm=[ns[x] for x in ('zero','add','van','simp','norm')]
checks={}
def ok(name,c):
    checks[name]=bool(c)
    if not c: raise AssertionError(name)
ok('accepted R3 norm',s.simplify(norm(R[3])-s.Rational(8,3))==0)
fullR=[zero(),zero(),zero(),zero()]+R
ok('actual input q hidden',van(add(gam[j]*fullR[j]/signs[j] for j in range(14))))
omega=s.SparseMatrix(s.kronecker_product(*([s.diag(1,-1)]*7)))
Id=s.SparseMatrix(s.eye(128))
ok('ambient chiral involution',omega*omega==Id)
for a in range(14):
    ok('ambient chirality anticommutes '+str(a),van(omega*gam[a]+gam[a]*omega))
wp,wm=s.symbols('w_plus w_minus',real=True,nonzero=True)
W=(wp*(Id+omega)+wm*(Id-omega))/2
Ws=(wm*(Id+omega)+wp*(Id-omega))/2
ok('weights reciprocal product',van(W*Ws-wp*wm*Id))
weighted=[simp(W*z) for z in fullR]
GammaW=simp(add(gam[j]*weighted[j]/signs[j] for j in range(14)))
ok('weighted hidden gamma trace zero',van(GammaW))
results={}
for a in (7,1):
    cxi=gam[a]/signs[a]
    u=fullR[a]/signs[a]
    uw=weighted[a]/signs[a]
    nw=[simp(cxi*weighted[j]-(GammaW if j==a else zero())
             +gam[j]*(cxi*GammaW-uw)) for j in range(14)]
    ok('full NW simplified '+str(a),
       all(van(nw[j]-(cxi*weighted[j]-gam[j]*uw)) for j in range(14)))
    tau=simp(add(gam[j]*nw[j]/signs[j] for j in range(14)))
    beta=simp(add(gam[j]*nw[j]/signs[j] for j in range(4)))
    ok('right horizontal receiver '+str(a),
       all(van(nw[j]+gam[j]*W*u) for j in range(4)))
    ok('right ambient trace receiver '+str(a),van(tau+12*W*u))
    ok('right beta receiver '+str(a),van(beta+4*W*u))
    ok('right imposter amplitude '+str(a),
       van(beta-s.Rational(2,7)*tau+s.Rational(4,7)*W*u))
    for sigma in (1,-1):
        sw=sigma*u
        # Retained row ell=(0,R3^dagger) factors through q's scalar slot.
        # It annihilates every hidden vector but not V_xi R.
        j=s.simplify(s.I*(R[3].H*sw)[0])
        expected=sigma*s.Rational(4,3)*s.I if a==7 else 0
        ok('right complete detector '+str((a,sigma)),s.simplify(j-expected)==0)
        ok('right independent of weights '+str((a,sigma)),
           s.diff(j,wp)==0 and s.diff(j,wm)==0)
        realj=s.simplify(-s.I*j)
        ok('right phase gives real coefficient '+str((a,sigma)),s.im(realj)==0)
        if a==7:
            ok('right normal detector nonzero '+str(sigma),j!=0)
        else:
            ok('right horizontal variation entirely hidden '+str(sigma),
               all(van(nw[j]) for j in range(4)) and van(tau) and van(sw))
        results[str((a,sigma))]={'SW_current':str(j),'NW_current':'0 (barred one-form row is zero)',
                               'total':str(j),'phase_minus_i_total':str(realj)}
# Two forms only realize the SAME independently chosen row in vector notation.
# They are not used to identify the dynamical barred field with the column.
unit=[s.SparseMatrix(gam[a]/s.sqrt(abs(signs[a]))) for a in range(14)]
def prod(indices):
    out=Id
    for a in indices: out=out*unit[a]
    return s.SparseMatrix(simp(out))
forms={'comparator_plus':prod([a for a in range(14) if signs[a]>0]),
       'primary_minus':s.I*prod([a for a in range(14) if signs[a]<0])}
for name,K in forms.items():
    K=s.SparseMatrix(simp(K))
    ok(name+' Hermitian involution',K.H==K and K*K==Id)
    barvector=simp(K*R[3])
    ok(name+' independent scalar density row',
       van(barvector.H*K-R[3].H))
    phasebar=s.I*barvector
    ok(name+' rephased independent density row',
       van(phasebar.H*K+s.I*R[3].H))
# Exact finite controls for the written multiplier/Jordan argument.
t=s.symbols('t',real=True)
a,b,c,d=s.symbols('a b c d',real=True)
N=s.Matrix([[0,1],[0,0]]);U=s.eye(2)+t*N
G=s.Matrix([[a,b+s.I*c],[b-s.I*c,d]])
ok('Jordan Lyapunov coefficients',N.H*G+G*N==s.Matrix([[0,a],[a,2*b]]))
ok('remaining Jordan PSD determinant',G.subs({a:0,b:0}).det()==-c**2)
Gq=s.diag(0,1);qq=s.Matrix([[0,1]])
ok('nontrivial PSD quotient conserves',simp(U.H*Gq*U-Gq)==s.zeros(2))
ok('quotient retains observed coordinate',qq*U==qq)
vr=s.Matrix([[0,0],[1,0]])
ok('unchanged current not quotient faithful',qq*vr*s.Matrix([1,0])==s.Matrix([1]))
vcompatible=s.diag(0,1)
ok('changed current control descends',qq*vcompatible*s.Matrix([1,0])==s.zeros(1,1))
ok('positive nonJordan control conserves',s.diag(s.exp(-s.I*t),s.exp(s.I*t))*s.eye(2)*s.diag(s.exp(s.I*t),s.exp(-s.I*t))==s.eye(2))
Gt=(s.eye(2)-t*N).H*(s.eye(2)-t*N)
ok('time dependent positive control conserves',simp(U.H*Gt*U)==s.eye(2))
ok('time dependent control determinant',s.simplify(Gt.det())==1)
ok('one sided times kill quadratic coefficient',
   s.solve([2*b+c,4*b+4*c],[b,c])=={b:0,c:0})
w=s.symbols('omega',real=True,positive=True);rr,ll=s.symbols('receiver nonresonant')
M=s.Matrix([[s.I*w,0,rr],[0,-s.I*w,ll],[0,0,s.I*w]])
e=s.Matrix([rr,0,0]);J=s.Matrix([0,ll/(2*s.I*w),1])
ok('corrected actual Jordan pattern eigenvector',van((M-s.I*w*s.eye(3))*e))
ok('corrected actual Jordan pattern companion',van((M-s.I*w*s.eye(3))*J-e))
ok('exact Jordan trajectory solves full block pattern',
   van(s.diff(s.exp(s.I*w*t)*(J+t*e),t)-M*(s.exp(s.I*w*t)*(J+t*e))))
out={
    'status':'PASS','new_checks':len(checks),'count':len(checks)+len(ns['checks']),'checks':checks,
    'inherited_checks':ns['checks'],
    'inherited_witness_checks':len(ns['checks']),
    'normal_covector':'n=3, ambient a=7, d3=2, cxi=gamma7/2, ixiR=R3/2',
    'actual_native_port':{'sigma':1,'c':'-11/12'},
    'other_sigma_scope':'sign control only; not a transfer of native K95 geometry to K77',
    'detectors':results,
    'controls':'Actual native right detector plus finite PSD-Jordan, quotient, changed-current, ordinary oscillation and time-dependent-metric controls. The latter are declared comparators, not native completions.',
    'symbolic_weights':'all nonzero constant real w_plus,w_minus, existing ordered grammar',
    'scope':'Full reference right primitive vertex (NW,SW) on hidden resonant input, tested by retained independent scalar density-dual initial datum. No Riesz/dynamical conjugacy law.',
    'limits':['not a selected source action/norm/physical quotient',
              'no claim that the barred scalar remains isolated under dual evolution',
              'normal primitive probe may leave the background one-way connection family',
              'no baseline hidden-to-observed feedback or physical family inference'],
    'inputs_sha256':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()
       for p in [owned,root/'lab/process/fermion-response-certificates.json',
                 root/'explorations/conditional-build/bet-2plus1-local-complement-2026-11-27.md']}
}
encoded=json.dumps(out,indent=2)+'\n'
if args.output:Path(args.output).write_text(encoded)
print(encoded)
