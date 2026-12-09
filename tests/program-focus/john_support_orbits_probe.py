#!/usr/bin/env python3
"""Native John shift witnesses; no coupled stability or physical admission claim."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
from joint_record_transfer_probe import fixture
from printed_equation_jets_symbol_probe import engine
from cw_fullsystem_domain_probe import D,FACTORS,add,scale
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def ck(name,b):
    assert b,name
    checks.append(name)
n=fixture(ROOT)
e=engine(D)
seed={(64,128):s.Integer(1),(128,64):s.Integer(-1)}
def P(f,T):return e.Phi(e.wedge({(1<<i,0):s.I*v for i,v in f.items() if v},T))
def mode(f):return add(scale(12,seed),scale(-1,P(f,seed)))
def cs(c,A):return {m:s.simplify(c*v) for m,v in A.items() if s.simplify(c*v)!=0}
def os(c,A):return {ab:cs(c,v) for ab,v in A.items() if cs(c,v)}
N={a:n['qinv'](n['qraw'](a)) for a in range(14)}
roots=[s.sqrt(abs(d)) for d in n['signs']]
def vertex(T):
    rho={}
    for(form,blade),v in T.items():
        assert form.bit_count()==1
        a=form.bit_length()-1
        rho.setdefault(a,{})[blade]=s.simplify(v*roots[a]/s.prod(roots[b] for b in range(14) if blade>>b&1))
    out={}
    for a,v in rho.items():out=n['qoadd'](out,os(-1,n['qcomp'](N[a],{(j,j):v for j in range(15)})))
    return os(1,out)
xis=[{0:1,1:1,2:2,10:2,4:6},{0:1,1:1,2:-2,10:2,4:-6}]
records=[]
for j,xi in enumerate(xis):
    T=mode(xi)
    q=sum(D[a]*v*v for a,v in xi.items());rsp=q+xi[0]**2
    ck(f'mode{j} native equation',not add(scale(12,T),P(xi,T)))
    ck(f'mode{j} spacetime square',q==36)
    ck(f'mode{j} strict CW spatial margin',rsp-36==1)
    ck(f'mode{j} all19 temporal squares',all(rsp+36/s.Integer(a)>0 for a in FACTORS))
    conj={k:s.conjugate(v) for k,v in T.items()}
    neg={k:-v for k,v in xi.items()}
    ck(f'mode{j} conjugate mode',mode(neg)==conj)
    ck(f'mode{j} conjugate equation',not add(scale(12,conj),P(neg,conj)))
    ck(f'mode{j} real part grade1',all(blade.bit_count()==1 for (_,blade),c in T.items() if s.re(c)!=0))
    ck(f'mode{j} imaginary part grade2',all(blade.bit_count()==2 for (_,blade),c in T.items() if s.im(c)!=0))
    sharp={key:s.conjugate(c)*(-1)**(key[1].bit_count()*(key[1].bit_count()+1)//2) for key,c in T.items()}
    ck(f'mode{j} primary-minus Fourier reality',sharp==scale(-1,conj))
    V=vertex(T);Vc=vertex(conj)
    ck(f'mode{j} full vertex nonzero',bool(V))
    ck(f'mode{j} conjugate vertex nonzero',bool(Vc))
    ck(f'mode{j} real quadrature fixed', {k:s.re(v) for k,v in T.items() if s.re(v)}==scale(12,seed))
    FV=n['qcomp'](n['Fop'],V);ck(f'mode{j} named receiver witnesses vertex',bool(FV))
    ab=next(iter(sorted(V)));blade=next(iter(sorted(V[ab])))
    records.append({'xi':{str(a):v for a,v in xi.items()},'q':str(q),'spatial_square':str(rsp),'vertex_blocks':len(V),'vertex_witness':{'block':list(ab),'blade':blade,'coefficient':str(V[ab][blade])}})
# Orthonormal spatial shift sum; normalize ambient N by sqrt(abs(raw metric)).
v={a:xis[0].get(a,0)+xis[1].get(a,0) for a in range(1,14)}
qv=sum(D[a]*v[a]**2 for a in v)
ck('combined spatial shift square',qv==-12)
Nv={}
for a,c in v.items():
    if c:Nv=n['qoadd'](Nv,os(c*roots[a],N[a]))
IE={(j,j):n['qI'] for j in range(15)}
ck('native full-carrier sum symbol square',n['qcomp'](Nv,Nv)==os(-12,IE))
# Arbitrary translated frequency orbit, not just sample points.
k1,k10,krest,m=s.symbols('k1 k10 krest m',real=True)
qorbit=s.expand((k1+2*m)**2-(k10+4*m)**2+krest)
ck('orbit quadratic leading coefficient',qorbit.coeff(m,2)==-12)
ck('orbit linear coefficient',qorbit.coeff(m,1)==4*k1-8*k10)
ck('base-only shift square positive',v[1]**2+v[2]**2+v[3]**2==4)
# Abstract polarized escape control: no support closure if vertex annihilates allowed input.
V=s.Matrix([[1,0],[0,0]]);pol=s.Matrix([0,1])
ck('nonzero vertex can annihilate polarized data',V!=s.zeros(2) and V*pol==s.zeros(2,1))
ck('zero vertex imposes no shift',s.zeros(2)*s.Matrix([1,1])==s.zeros(2,1))
# Full-polarization closure does not assert one trajectory populates an entire orbit.
Z=s.Matrix([[0,1],[0,0]])
ck('nonzero nilpotent shift control',Z!=s.zeros(2) and Z*Z==s.zeros(2))
ck('independent rational square',F(2)**2-F(4)**2==-12)
owners=['explorations/conditional-build/native-john-real-form-2026-12-03.md','tests/program-focus/john_view_transfer_probe.py','tests/program-focus/printed_equation_jets_symbol_probe.py','tests/program-focus/cw_fullsystem_domain_probe.py','tests/program-focus/joint_record_transfer_probe.py','tests/program-focus/source_action_deep_algebra.py']
report={'status':'PASS','count':len(checks),'checks':checks,'modes':records,'combined_spatial_shift':{str(a):v for a,v in v.items() if v},'combined_square':str(qv),'scope':'Exact native coefficient/shift controls plus written measurable-domain theorem; no coupled backreaction spectrum, physical norm, full nonlinear John solution or actual orbit-excitation claim.','dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in owners}}
out=ROOT/'lab/process/john-support-orbits-certificates.json'
if '--verify' in sys.argv:assert json.loads(out.read_text())==report
else:out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'modes':records,'sum_square':str(qv)}))
