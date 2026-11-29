#!/usr/bin/env python3
"""Actual normalized compact receiver; finite same-pairing quotient controls."""
from pathlib import Path
import argparse,hashlib,json,sys
import sympy as s
ap=argparse.ArgumentParser();ap.add_argument('--repo',default=str(Path(__file__).resolve().parents[2]));ap.add_argument('--output');args=ap.parse_args();root=Path(args.repo).resolve()
owned=root/'tests/program-focus/two_plus_one_resonant_current_probe.py';text=owned.read_text();marker='# Actual S1-S4 response decomposition at a horizontal and a normal primitive.';assert text.count(marker)==1
ns={'__file__':str(owned),'__name__':'paired_current_native_witness'};saved=sys.argv;sys.argv=[str(owned),'--repo',str(root)]
try:exec(compile(text.split(marker)[0],str(owned),'exec'),ns)
finally:sys.argv=saved
gam,R,ds,signs=[ns[k]for k in ['gam','R','ds','signs']];zero,add,simp,van,norm=[ns[k]for k in ['zero','add','simp','van','norm']];Id=s.SparseMatrix(s.eye(128));checks={}
def ok(k,v):
 checks[k]=bool(v)
 if not v:raise AssertionError(k)
def gamma(z):return simp(add(gam[a]*z[a]/signs[a]for a in range(14)))
def qzero(z,nu):return van(nu)and all(van(z[a])for a in range(4))and van(gamma(z))
def raw_time(z,nu):
 tr=gamma(z);ct=-gam[0];it=-z[0]
 out=[simp(ct*z[a]-(tr if a==0 else zero())+gam[a]*(ct*tr-it)+(nu if a==0 else zero()))for a in range(14)]
 return out,simp(it+ct*(-s.Rational(11,12))*nu)
def time_inverse(y,ys):
 # Exact sparse vector inverse for this unit-weight native port; no1920-square inversion.
 nu=y[0];z0=simp(s.Rational(11,12)*gam[0]*nu-ys)
 K=simp(add(gam[a]*gam[0]*y[a]/signs[a]for a in range(1,14)))
 z=[z0]+[simp(gam[0]*y[a]-gam[a]*K/12)for a in range(1,14)]
 return z,nu
def vertex_from_normal(z,xi):
 tz=[zero()]*4+z;tr=gamma(tz);cx=gam[xi]/signs[xi];ix=tz[xi]/signs[xi]
 return [simp(cx*tz[a]-(tr if a==xi else zero())+gam[a]*(cx*tr-ix))for a in range(14)],simp(ix)
fullR=[zero()]*4+R
ok('actual R literal hidden',qzero(fullR,zero()))
# All14 block columns of the temporal NW row cancel exactly, independently of W.
for b in range(14):
 block=-gam[0]*(Id if b==0 else s.zeros(128))-gam[b]/signs[b]+gam[0]*(-gam[0]*gam[b]/signs[b]+(Id if b==0 else s.zeros(128)))
 ok('temporal NW block zero '+str(b),van(block))
ok('temporal NE identity',raw_time([zero()]*14,ns['psi'])[0][0]==ns['psi'])
a,b=0,3;T=s.SparseMatrix(gam[a+4]*gam[b+4]/(2*s.sqrt(abs(ds[a]*ds[b]))))
ok('compact generator antiHermitian',van(T.H+T))
v=simp(add(gam[n+4]*T*R[n]/ds[n]for n in range(10)))
ok('compact defect norm4over3',norm(v)==s.Rational(4,3))
y,ys=vertex_from_normal([simp(T*x)for x in R],2);z,nu=time_inverse(y,ys)
yp,ysp=raw_time(z,nu)
ok('complete inverse alloneform rows',all(van(yp[j]-y[j])for j in range(14)))
ok('complete inverse scalar row',van(ysp-ys))
ok('raw scalar vertex zero',van(ys))
ok('normalized scalar equals temporal raw row',van(nu-y[0]))
ok('actual normalized scalar receiver',van(nu-gam[0]*gam[2]*v))
ok('normalized receiver norm4over3',norm(nu)==s.Rational(4,3))
ok('normalized receiver visible',not qzero(z,nu))
# The inverse also reconstructs arbitrary independent test components.
zt=[simp((j+1)*ns['psi'])for j in range(14)];nt=simp((2+s.I)*ns['psi']);yt,st=raw_time(zt,nt);zi,ni=time_inverse(yt,st)
ok('sparse inverse independent data',all(van(zi[j]-zt[j])for j in range(14))and van(ni-nt))
omega=s.SparseMatrix(s.kronecker_product(*([s.diag(1,-1)]*7)))
wp,wm=s.symbols('wp wm',real=True,nonzero=True);W=(wp*(Id+omega)+wm*(Id-omega))/2;Ws=(wm*(Id+omega)+wp*(Id-omega))/2
ok('allweight invertible product',van(W*Ws-wp*wm*Id))
ok('compact even weight commutation',van(T*W-W*T))
vw=simp(add(gam[n+4]*T*W*R[n]/ds[n]for n in range(10)))
ok('allweight receiver identity',van(vw-Ws*v))
# Changed connection controls: central horizontal and geometric form compensation.
yc,sc=vertex_from_normal([s.I*x for x in R],2);zc,nc=time_inverse(yc,sc)
ok('central normalized control hidden',qzero(zc,nc))
zg=[simp(T*x)for x in R];den=s.sqrt(abs(ds[a]*ds[b]));zg[a]=simp(zg[a]+ds[a]*R[b]/den);zg[b]=simp(zg[b]-ds[b]*R[a]/den)
yg,sg=vertex_from_normal(zg,2);zgg,ng=time_inverse(yg,sg)
ok('geometric compensated input trace0',van(add(gam[n+4]*zg[n]/ds[n]for n in range(10))))
ok('geometric normalized control hidden',qzero(zgg,ng))
# Exact 2D same-pairing current: no independent barred detector is used.
t=s.symbols('t',real=True);N=s.Matrix([[0,1],[0,0]]);U=s.eye(2)+t*N;G=s.diag(0,1);r=s.Matrix([1,0]);q=s.Matrix([[0,1]]);C=s.Matrix([[0,0],[1,0]]);w=C*r
ok('Jordan conservation control',simp(U.H*G*U-G)==s.zeros(2))
ok('radical and literal hidden',G*r==s.zeros(2,1)and q*r==s.zeros(1,1))
ok('samepairing current nonzero',(w.H*G*C*r)[0]==1)
u,v=s.symbols('u v',real=True);phase=u+s.I*v;x=phase*w
def current(a):return s.simplify(s.re(phase*(a.H*G*C*a)[0]))
ok('real diagonal representative dependence',s.simplify(current(x+r)-current(x)-(u*u+v*v))==0)
ok('Hermitian current part also fails',((G*C+C.H*G)/2)*r!=s.zeros(2,1))
Cgood=s.diag(0,1)
ok('changed current quotient control',G*Cgood*r==s.zeros(2,1))
ok('samepairing Hermitian compatibility criterion',G*Cgood==Cgood.H*G)
# A narrower domain genuinely evades image admission: e,g admitted but C e outside.
G3=s.diag(0,1,1);r3=s.Matrix([1,0,0]);g3=s.Matrix([0,1,0]);C3=s.Matrix([[0,0,0],[0,0,0],[1,0,0]])
ok('restricted domain misses image',(C3*r3)[2]==1 and r3[2]==g3[2]==0)
ok('restricted domain current invisible',(g3.H*G3*C3*r3)[0]==0)
# Constant-coefficient dual identification requires normalized, not raw, current.
A=s.Matrix([[2,1],[0,3]]);M=s.Matrix([[s.I,0],[0,-s.I]]);G2=s.eye(2);V=A*Cgood
ok('adjoint conservation identity',M.H*G2+G2*M==s.zeros(2))
ell=g3[:2,0].T*G2*A.inv()
ok('dual time normalization',ell*A==g3[:2,0].T*G2)
ok('current time normalization',ell*V==g3[:2,0].T*G2*Cgood)
deps=['tests/program-focus/two_plus_one_resonant_current_probe.py','tests/program-focus/compact_current_probe.py','lab/process/fermion-response-certificates.json','explorations/conditional-build/bet-2plus1-positive-current-2026-11-28.md','explorations/conditional-build/bet-2plus1-compact-current-2026-11-28.md']
out={'status':'PASS','new_checks':len(checks),'checks':checks,'reused_checks':len(ns['checks']),'witness':{'compact_normal_pair':[a,b],'horizontal_leg':2,'raw_scalar_receiver':'0','normalized_scalar_norm2':str(norm(nu)),'normalized_scalar_support':[[i,str(x)]for i,x in enumerate(nu)if x!=0]},'dependencies':{p:hashlib.sha256((root/p).read_bytes()).hexdigest()for p in deps},'scope':'Actual native normalized receiver; finite same-pairing quotient/current controls. General domains, packet/current and source transfer remain reviewed prose.'}
encoded=json.dumps(out,indent=2)+'\n'
if args.output:Path(args.output).write_text(encoded)
print(encoded)
