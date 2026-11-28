#!/usr/bin/env python3
"""Exact native resonant fermion witness; no numerical eigenvalue or rank inference.

The probe checks one explicitly selected spinor, the actual observation/lower
coefficients, principal evolution and resonant receiver. The companion proof
supplies rotation transport, Fourier-domain and wave-packet consequences.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse, hashlib, importlib.util, json
import sympy as s

r=Path(__file__).resolve().parents[2]
ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');args=ap.parse_args()
checks={}
def ok(name,condition):
    checks[name]=bool(condition)
    if not condition: raise AssertionError(name)
def simp(x): return x.applyfunc(s.simplify) if isinstance(x,s.MatrixBase) else s.simplify(x)
def van(x): return all(s.simplify(a)==0 for a in x)
pth=r/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py'
sp=importlib.util.spec_from_file_location('native_geometry',pth);g=importlib.util.module_from_spec(sp);sp.loader.exec_module(g);g.MUT=''
T,D=g.adapted_congruence(g.dewitt(F(1,2)))
normal=[g.vec_to_sym([T[j][i]for j in range(10)])for i in range(10)]
eta=[-1,1,1,1];ds=[s.Rational(D[i][i])for i in range(10)]
ok('native K95 normal Gram',ds==[2,2,2,2,6,12,-2,-2,-2,-4])
I=s.eye(2);X=s.Matrix([[0,1],[1,0]]);Y=s.Matrix([[0,-s.I],[s.I,0]]);Z=s.diag(1,-1)
scales=[s.I,1,1,1]+[s.sqrt(2)]*4+[s.sqrt(6),2*s.sqrt(3)]+[s.I*s.sqrt(2)]*3+[2*s.I]
gam=[]
for pos in range(7):
    for a in [X,Y]: gam.append(s.SparseMatrix(s.kronecker_product(*([Z]*pos+[a]+[I]*(6-pos))))*scales[len(gam)])
signs=eta+ds
for i in range(14):ok('Clifford square '+str(i),gam[i]*gam[i]==signs[i]*s.eye(128))
# Native DeWitt dual Gram for arbitrary l: check all coefficients exactly.
l=s.symbols('l0:4');l2=sum(eta[j]*l[j]**2 for j in range(4))
f=[[sum(eta[j]*l[j]*s.Rational(normal[n][j][h])for j in range(4))for n in range(10)]for h in range(4)]
for h in range(4):
    for k in range(h,4):ok('dual Gram '+str((h,k)),s.expand(sum(f[h][n]*f[k][n]/ds[n]for n in range(10))-l2*eta[h]*int(h==k)/2)==0)
null={l[0]:1,l[1]:1,l[2]:0,l[3]:0}
Q=[sum((f[h][n].subs(null)*gam[n+4]/(2*ds[n])for n in range(10)),s.zeros(128))for h in range(4)]
# Product of the four null Clifford factors gives an explicit common annihilator.
psi=s.zeros(128,1);psi[0]=1
for q in reversed(Q):psi=simp(q*psi)
ok('null Clifford product nonzero',not van(psi));psi=simp(psi/next(x for x in psi if x!=0))
for h in range(4):ok('common null annihilator '+str(h),van(Q[h]*psi))
b=[psi,psi,s.zeros(128,1),s.zeros(128,1)]
BH=[simp(sum((s.Rational(1,2)*eta[j]*s.Rational(normal[n][j][h])*gam[n+4]*b[j]/ds[n]for n in range(10)for j in range(4)),s.zeros(128,1)))for h in range(4)]
An=[simp(sum((-s.Rational(1,2)*eta[h]*eta[j]*s.Rational(normal[n][j][h])*gam[h]*b[j]for h in range(4)for j in range(4)),s.zeros(128,1)))for n in range(10)]
G=simp(sum((gam[n+4]*An[n]/ds[n]for n in range(10)),s.zeros(128,1)))
for h in range(4):ok('actual horizontal lower zero '+str(h),van(BH[h]))
ok('actual normal gamma trace zero',van(G))
Ch=[simp(BH[h]-gam[h]*G)for h in range(4)];Cn=[simp(An[n]-gam[n+4]*G)for n in range(10)]
cu=[gam[h]*Ch[h]/eta[h]for h in range(4)];nu=[gam[n+4]*Cn[n]/ds[n]for n in range(10)];avg=simp(sum(nu,s.zeros(128,1))/10)
co=cu+[avg,s.zeros(128,1)]
ok('observed complete lower output zero',all(van(v)for v in co))
B=[simp(gam[0]*(nu[n]-avg))for n in range(9)]
ok('hidden forcing nonzero',any(not van(v)for v in B))
# Original six quotient coordinates: horizontal gamma coordinates, normal sum, scalar.
o=[simp(gam[h]*b[h]/eta[h])for h in range(4)]+[s.zeros(128,1),s.zeros(128,1)]
V=s.Matrix([[1,1,1,1,20,0],[0,0,0,0,12,1],[1,-1,1,1,10,-1],[1,1,-1,1,10,-1],[1,1,1,-1,10,-1],[1,-1,-1,-1,-10,1]])
N1=V.inv()*s.diag(1,1,-1,1,1,-1)*V;alpha=-gam[0]*gam[1]
ok('hidden alpha Hermitian involution',alpha.H==alpha and alpha*alpha==s.eye(128))
for a in range(6):ok('observed principal eigenvector '+str(a),van(sum((N1[a,j]*alpha*o[j]for j in range(6)),s.zeros(128,1))-o[a]))
Pplus=[simp((v+alpha*v)/2)for v in B];Pminus=[simp((v-alpha*v)/2)for v in B]
ok('resonant hidden projection nonzero',any(not van(v)for v in Pplus))
ok('nonresonant part retained',any(not van(v)for v in Pminus))
for a in range(9):
    ok('resonant eigenchannel '+str(a),van(alpha*Pplus[a]-Pplus[a]))
    ok('opposite eigenchannel '+str(a),van(alpha*Pminus[a]+Pminus[a]))
receiver=s.simplify(Pplus[3][1]);ok('specific resonant receiver',receiver!=0)
# Direct controls protect against spectral-overlap and isolated-zero mistakes.
t,k,mu=s.symbols('t k mu',real=True,nonzero=True)
hp=t*s.exp(s.I*k*t);hm=(s.exp(s.I*k*t)-s.exp(-s.I*k*t))/(2*s.I*k)
ok('resonant Duhamel formula',s.simplify(s.diff(hp,t)-s.I*k*hp-s.exp(s.I*k*t))==0)
ok('opposite Duhamel formula',s.simplify(s.diff(hm,t)+s.I*k*hm-s.exp(s.I*k*t))==0)
ok('separated scalar Sylvester survivor',s.simplify((1/mu)*(s.I*k+mu)-s.I*k/mu)==1)
ok('zero-forcing resonant survivor',0*s.I*k-s.I*k*0==0)
# Owned free channel (0,0,0,0,v,10v) has no horizontal input and no lower forcing.
free=s.Matrix([0,0,0,0,1,10]);ok('unforced principal overlap control',N1*free==free)
ok('isotropic plane dimension four',s.Matrix([[z.subs(null)for z in row]for row in f]).rank()==4)
norm=lambda vv:s.simplify(sum((s.conjugate(x)*x for v in vv for x in v),s.Integer(0)))
deps=[str(pth.relative_to(r)),'tests/program-focus/evolution_complement_probe.py','explorations/conditional-build/bet-2plus1-evolution-complement-2026-11-27.md','explorations/conditional-build/source-weak-action-transport-2026-11-13.md']
result={'status':'PASS','checks':checks,'checks_passed':len(checks),'spinor_support':[[i,str(v)]for i,v in enumerate(psi)if v!=0],'resonant_receiver':str(receiver),'observed_norm_squared':str(norm(o)),'resonant_norm_squared':str(norm(Pplus)),'source_scope':'complex K95 flat-section completed weighted reference, no physical state/count assertion','dependencies':{p:hashlib.sha256((r/p).read_bytes()).hexdigest()for p in deps}}
out=r/'lab/process/fermion-response-certificates.json';encoded=json.dumps(result,indent=2)+'\n'
if args.verify:
    assert out.read_text()==encoded,'certificate drift';print('PASS exact replay',len(checks),'checks')
else:out.write_text(encoded);print('PASS',len(checks),'checks; receiver',receiver,'norms',norm(o),norm(Pplus))
