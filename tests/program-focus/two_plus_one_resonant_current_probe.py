#!/usr/bin/env python3
"""Exact current detector on the accepted native resonant hidden image.
Run serialized. Output is a reproducible exact control record.
No net physical-current, physical-family, or on-shell source-action claim.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse, hashlib, importlib.util, json
import sympy as s

ap=argparse.ArgumentParser()
ap.add_argument('--repo',default=str(Path(__file__).resolve().parents[2]))
ap.add_argument('--output')
args=ap.parse_args()
root=Path(args.repo).resolve()
checks={}
def ok(name,c):
    checks[name]=bool(c)
    if not c: raise AssertionError(name)
def simp(x):
    return x.applyfunc(s.simplify) if isinstance(x,s.MatrixBase) else s.simplify(x)
def van(x):
    return all(s.simplify(a)==0 for a in x)
def zero(): return s.zeros(128,1)
def add(vs): return sum(vs,zero())
def norm(v): return s.simplify((v.H*v)[0])

cert=json.loads((root/'lab/process/fermion-response-certificates.json').read_text())
for path,digest in cert['dependencies'].items():
    ok('accepted dependency '+path,
       hashlib.sha256((root/path).read_bytes()).hexdigest()==digest)

geometry=root/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py'
spec=importlib.util.spec_from_file_location('current_native_geometry',geometry)
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g);g.MUT=''
T,D=g.adapted_congruence(g.dewitt(F(1,2)))
normal=[g.vec_to_sym([T[j][i] for j in range(10)]) for i in range(10)]
eta=[-1,1,1,1]
ds=[s.Rational(D[i][i]) for i in range(10)]
ok('native K95 normal Gram',ds==[2,2,2,2,6,12,-2,-2,-2,-4])
I2=s.eye(2);X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-s.I],[s.I,0]]);Z=s.diag(1,-1)
scales=[s.I,1,1,1]+[s.sqrt(2)]*4+[s.sqrt(6),2*s.sqrt(3)]+[s.I*s.sqrt(2)]*3+[2*s.I]
gam=[]
for pos in range(7):
    for pauli in (X,Y):
        gam.append(s.SparseMatrix(s.kronecker_product(*([Z]*pos+[pauli]+[I2]*(6-pos))))*scales[len(gam)])
signs=eta+ds
psi=zero()
for j,val in cert['spinor_support']:
    psi[j]=s.sympify(val,locals={'I':s.I,'sqrt':s.sqrt})
ok('cached accepted spinor nonzero',not van(psi))
b=[psi,psi,zero(),zero()]
An=[simp(add(-s.Rational(1,2)*eta[h]*eta[j]*s.Rational(normal[n][j][h])*gam[h]*b[j]
             for h in range(4) for j in range(4))) for n in range(10)]
G=simp(add(gam[n+4]*An[n]/ds[n] for n in range(10)))
ok('accepted raw forcing normal gamma trace',van(G))
Cn=[simp(An[n]-gam[n+4]*G) for n in range(10)]
u=[simp(gam[n+4]*Cn[n]/ds[n]) for n in range(10)]
avg=simp(add(u)/10)
B=[simp(gam[0]*(u[n]-avg)) for n in range(9)]
alpha=-gam[0]*gam[1]
ok('alpha coefficient Hermitian',alpha.H==alpha)
ok('alpha involution',alpha*alpha==s.eye(128))
p=[simp((v+alpha*v)/2) for v in B]
ok('accepted exact resonant receiver',
   s.simplify(p[3][1]-s.sympify(cert['resonant_receiver'],locals={'I':s.I,'sqrt':s.sqrt}))==0)
ok('accepted nine-copy norm',
   s.simplify(sum(norm(v) for v in p)-s.Rational(32,3))==0)
p.append(simp(-add(p)))
R=[simp(gam[n+4]*p[n]) for n in range(10)]
ok('reconstructed hidden trace zero',van(add(gam[n+4]*R[n]/ds[n] for n in range(10))))
ok('accepted R3 nonzero',not van(R[3]))
for n in range(10):
    ok('covariant resonant characteristic '+str(n),van(alpha*R[n]-R[n]))

# Actual S1-S4 response decomposition at a horizontal and a normal primitive.
for a in (2,7):
    v=s.I*psi
    zh=[v if j==a else zero() for j in range(4)]
    zn=[v if n+4==a else zero() for n in range(10)]
    beta=simp(add(eta[j]*gam[j]*zh[j] for j in range(4)))
    cn=simp(add(gam[n+4]*zn[n]/ds[n] for n in range(10)))
    tau=beta+cn; imp=simp(beta-s.Rational(2,7)*tau)
    rh=[simp(zh[j]-gam[j]*beta/4) for j in range(4)]
    kn=[simp(zn[n]-gam[n+4]*cn/10) for n in range(10)]
    ok('S4 imposter amplitude '+str(a),van(imp-s.Rational(5,7)*beta+s.Rational(2,7)*cn))
    ok('S1 horizontal RS kernel '+str(a),van(add(eta[j]*gam[j]*rh[j] for j in range(4))))
    ok('S1 normal RS kernel '+str(a),van(add(gam[n+4]*kn[n]/ds[n] for n in range(10))))
    ok('S1 horizontal reconstruction '+str(a),
       all(van(zh[j]-(s.Rational(2,7)*gam[j]*tau/4+gam[j]*imp/4+rh[j])) for j in range(4)))
    ok('S1 normal reconstruction '+str(a),
       all(van(zn[n]-(s.Rational(5,7)*gam[n+4]*tau/10-gam[n+4]*imp/10+kn[n])) for n in range(10)))

# The accepted resonant image is not the imposter: beta=tau=eta=0.
tauR=simp(add(gam[n+4]*R[n]/ds[n] for n in range(10)))
ok('actual imposter extractor vanishes on R',van(-s.Rational(2,7)*tauR))
# Actual Ihat has nonzero normal gamma trace.
Ih=[gam[j]*psi/4 for j in range(4)]
In=[-gam[n+4]*psi/10 for n in range(10)]
ok('imposter normal trace minus input',van(add(gam[n+4]*In[n]/ds[n] for n in range(10))+psi))
ok('imposter ambient trace zero',van(add(eta[j]*gam[j]*Ih[j] for j in range(4))+add(gam[n+4]*In[n]/ds[n] for n in range(10))))

# Both owned forms, transported to this adapted Clifford order.
unit=[s.SparseMatrix(gam[a]/s.sqrt(abs(signs[a]))) for a in range(14)]
def prod(indices):
    out=s.SparseMatrix(s.eye(128))
    for a in indices: out=out*unit[a]
    return s.SparseMatrix(simp(out))
Kplus=prod([a for a in range(14) if signs[a]>0])
Kminus=s.I*prod([a for a in range(14) if signs[a]<0])
results={}
for label,K,eps in [('primary_minus',Kminus,-1),('comparator_plus',Kplus,1)]:
    K=s.SparseMatrix(simp(K))
    ok(label+' Hermitian',K.H==K)
    ok(label+' involution',K*K==s.eye(128))
    for a in range(14):
        ok(label+' vector adjoint '+str(a),van(gam[a].H*K-eps*K*gam[a]))
    ok(label+' alpha is Krein-skew',van(alpha.H*K+K*alpha))
    ok(label+' central iI allowed',van((s.I*s.eye(128)).H*K+K*(s.I*s.eye(128))))
    selfpair=s.simplify(sum((R[n].H*K*R[n])[0]/ds[n] for n in range(10)))
    ok(label+' resonant selfpair zero',selfpair==0)
    n=3
    nu=simp(K*R[n])
    opposite=s.simplify(s.I*(R[n].H*K*nu)[0]/ds[n])
    same=s.simplify(s.I*(R[n].H*K*R[n])[0]/ds[n])
    ok(label+' nu opposite characteristic',van(alpha*nu+nu))
    ok(label+' same characteristic central NE zero',same==0)
    ok(label+' opposite central NE exact norm identity',
       s.simplify(opposite-s.I*norm(R[n])/ds[n])==0)
    ok(label+' opposite central NE nonzero',opposite!=0)
    # Independent complex field phase: no reality law is imposed. This
    # prevents an imaginary-coordinate coefficient being confused with
    # vanishing under an explicitly requested real-part diagnostic.
    phase_nu=s.I*nu
    phase_ne=s.simplify(s.I*(R[n].H*K*phase_nu)[0]/ds[n])
    ok(label+' phase rotation follows complex linearity',s.simplify(phase_ne-s.I*opposite)==0)
    ok(label+' phase rotated NE real',s.im(phase_ne)==0)
    ok(label+' phase rotated NE real-part nonzero',s.re(phase_ne)!=0)

    # Unit weights: unforced observed free branch o=(0,0,0,0,v,10v),
    # actual nu=10v. It also contains a normal gamma-trace zeta.
    v=nu/10
    free=[zero(),zero(),zero(),zero(),v,10*v]
    V=s.Matrix([[1,1,1,1,20,0],[0,0,0,0,12,1],
                [1,-1,1,1,10,-1],[1,1,-1,1,10,-1],
                [1,1,1,-1,10,-1],[1,-1,-1,-1,-10,1]])
    N1=V.inv()*s.diag(1,1,-1,1,1,-1)*V
    ok(label+' free observed opposite mode',
       all(van(add(N1[a,j]*alpha*free[j] for j in range(6))+free[a]) for a in range(6)))
    ok(label+' actual scalar coordinate',van(free[5]-nu))
    ok(label+' free branch has nonzero normal trace',not van(10*v))
    # Full unit-wedge reference zeta-row vertex, with bar-nu=0 at the
    # tested time. A_w=c_xi-e_xi Gamma-J(i_xi-c_xi Gamma).
    # This particular NW member is not selected by the printed source.
    zeta=[zero(),zero(),zero(),zero()]+[simp(gam[j+4]*v) for j in range(10)]
    Gamma_zeta=simp(add(gam[j]*zeta[j]/signs[j] for j in range(14)))
    ok(label+' free branch full ambient trace',van(Gamma_zeta-10*v))
    total_vertices={}
    for a in (7,1):
        cxi=gam[a]/signs[a]
        ixi=zeta[a]/signs[a]
        nw=[simp(cxi*zeta[j]-(Gamma_zeta if j==a else zero())
                 -gam[j]*(ixi-cxi*Gamma_zeta)) for j in range(14)]
        ne=[nu if j==a else zero() for j in range(14)]
        nw_pair=s.simplify(s.I*sum((R[j].H*K*nw[j+4])[0]/ds[j] for j in range(10)))
        ne_pair=s.simplify(s.I*sum((R[j].H*K*ne[j+4])[0]/ds[j] for j in range(10)))
        total=s.simplify(nw_pair+ne_pair)
        if a==7:
            ok(label+' full normal vertex exactly one fifth NE',s.simplify(total-opposite/5)==0)
            ok(label+' normal NW cancels four fifths NE',s.simplify(nw_pair+4*opposite/5)==0)
            ok(label+' full normal current nonzero',total!=0)
            predicted=s.simplify(2*s.I*(R[3].H*K*v)[0]/ds[3])
            ok(label+' full normal wedge current factor two',s.simplify(total-predicted)==0)
            phase_total=s.simplify(s.I*total)
            ok(label+' phase rotated full current real',s.im(phase_total)==0)
            ok(label+' phase rotated full current real-part nonzero',s.re(phase_total)!=0)
        else:
            ok(label+' full horizontal current zero',total==0)
        total_vertices[str(a)]={'NW':str(nw_pair),'NE':str(ne_pair),'total':str(total)}
    results[label]={
        'normal_index':n,'normal_Gram':str(ds[n]),
        'R_component_norm_squared':str(norm(R[n])),
        'NE_opposite_character_coefficient':str(opposite),
        'NE_same_character_coefficient':str(same),
        'phase_i_NE_coefficient':str(phase_ne),
        'phase_i_full_normal_coefficient':str(s.simplify(s.I*opposite/5)),
        'primitive_covector':'adapted normal coframe component n=3 / ambient a=7; c(xi)=gamma_7/2',
        'R_selfpair':str(selfpair),
        'full_unit_wedge_vertex':total_vertices,
        'nu_support':[[i,str(z)] for i,z in enumerate(nu) if z!=0],
    }

out={
    'status':'PASS','count':len(checks),'checks':checks,'detectors':results,
    'scope':'Actual accepted K95 resonant hidden image, full-parent primitive central NE bilinear, fixed nondegenerate pointwise tensor forms. Independent barred assignment; unforced opposite observed scalar-containing branch at unit weights.',
    'limits':[
        'Raw full-parent spanning result was already implied by Nov13; this is a new witness/pairing binding, not a new class kill.',
        'Resonant packet alone has nu=0; NE detector requires an independently supplied scalar input.',
        'Full NW+NE current is calculated only for the declared unit-wedge completed reference; its particular NW member is not source-selected.',
        'A paired barred assignment is not a proved complete on-shell adjoint trajectory or physical state.',
        'An explicit real-part phase control does not identify the source complex Euler covector with a measured real charge.',
        'No weak-only, physical current, family, positivity or hidden-to-observed feedback claim.'
    ],
    'input_sha256':{
        p:hashlib.sha256((root/p).read_bytes()).hexdigest()
        for p in ['lab/process/fermion-response-certificates.json',
                  'tests/program-focus/fermion_response_probe.py',
                  'tests/program-focus/source_adjoint_spinless_probe.py',
                  'explorations/conditional-build/source-prescription-current-2026-11-13.md']
    }
}
encoded=json.dumps(out,indent=2)+'\n'
if args.output:
    Path(args.output).write_text(encoded)
print(encoded)
