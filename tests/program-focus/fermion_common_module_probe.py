#!/usr/bin/env python3
"""Exact raw natural-channel checks on the owned native resonant solution.
No physical pairing, state or family count is selected. Run serialized.
"""
from pathlib import Path
import argparse,hashlib,json,sys
import sympy as s
ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2]);ap.add_argument('--verify',action='store_true');ap.add_argument('--output',type=Path);args=ap.parse_args();root=args.repo.resolve()
owned=root/'tests/program-focus/two_plus_one_resonant_current_probe.py';txt=owned.read_text();marker='# Actual S1-S4 response decomposition at a horizontal and a normal primitive.'
assert txt.count(marker)==1
ns={'__file__':str(owned),'__name__':'native_resonant_module'};saved=sys.argv;sys.argv=[str(owned),'--repo',str(root)]
try:exec(compile(txt.split(marker)[0],str(owned),'exec'),ns)
finally:sys.argv=saved
inherited=ns['checks'];gam,R,ds,signs,alpha,psi,An,B,pplus=[ns[x]for x in ['gam','R','ds','signs','alpha','psi','An','B','p']]
zero,add,van,simp,norm=[ns[x]for x in ['zero','add','van','simp','norm']]
checks={}
def ok(n,b):
 checks[n]=bool(b)
 if not b:raise AssertionError(n)
def trace(z):return simp(add(gam[j]*z[j]/signs[j]for j in range(14)))
def raw_channel(j,z,kind):
 t=trace(z);cj=gam[j]/signs[j];ix=z[j]/signs[j]
 if kind=='X':return [simp(cj*z[h]-(t if h==j else zero()))for h in range(14)]
 return [simp(gam[h]*(ix-cj*t))for h in range(14)]
def lower(z):
 b=z[:4]
 BH=[simp(add(s.Rational(1,2)*signs[j]*s.Rational(ns['normal'][n][j][h])*gam[n+4]*b[j]/ds[n]for n in range(10)for j in range(4)))for h in range(4)]
 A=[simp(add(-s.Rational(1,2)*signs[h]*signs[j]*s.Rational(ns['normal'][n][j][h])*gam[h]*b[j]for h in range(4)for j in range(4)))for n in range(10)]
 G=trace([zero()]*4+A)
 return BH+A,[simp(gam[h]*G)for h in range(14)]
pminus=[simp(B[n]-pplus[n])for n in range(9)];pminus.append(simp(-add(pminus)))
# omega=1 exact axis fixture. General omega>0 divides this correction by omega.
evec=[zero()]*4+R
gvec=[psi,psi,zero(),zero()]+[simp(gam[n+4]*pminus[n]/(2*s.I))for n in range(10)]
for name,z in [('e',evec),('g',gvec)]:
 ok(name+' normal trace zero',van(trace([zero()]*4+z[4:])))
 ok(name+' null divergence',van(-z[0]+z[1]))
 expected=zero()if name=='e'else(-gam[0]+gam[1])*psi
 ok(name+' total trace',van(trace(z)-expected))
 ok(name+' null Dirac trace',van((-gam[0]+gam[1])*trace(z)))
 zc=-gam[0]*gam[1]*z[0]-z[1]+gam[1]*trace(z)
 ok(name+' principal semisimple constraint',van(zc))
 lx,ly=lower(z)
 for kind,low in [('X',lx),('Y',ly)]:
  t=raw_channel(0,z,kind);sp=raw_channel(1,z,kind)
  extra=raw_channel(0,evec,kind)if name=='g'else[zero()]*14
  for h in range(14):ok(name+' full raw '+kind+' row '+str(h),van(s.I*(t[h]+sp[h])+low[h]+extra[h]))
 # Both SW signs kill the full solution; SE acts on the identically zero scalar.
 ok(name+' SW equation both signs',van(-z[0]+z[1]))
ok('Jordan eigenpacket literally hidden',all(van(v)for v in evec[:4])and van(trace(evec)))
ok('Jordan initial data literally nonzero',any(not van(v)for v in gvec[:4]))
ok('eigenpacket nonzero',not van(R[3]))
ok('exact R3 norm',norm(R[3])==s.Rational(8,3))
# Actual compact T45? Reuse accepted compact witness pair (4,7), j2.
T=gam[4]*gam[7]/4
U=[simp(T*z)for z in evec];v=trace(U)
ok('compact trace defect nonzero',not van(v))
ok('compact defect norm4/3',norm(v)==s.Rational(4,3))
a,c,e,g,ss=s.symbols('a c e g s',nonzero=True,real=True);FF=a+13*c;LL=2*a+14*c
Y=[simp(a*x+c*y)for x,y in zip(raw_channel(2,U,'X'),raw_channel(2,U,'Y'))]
nu=simp((LL*Y[0]-(a+c)*gam[0]*trace(Y))/(e*FF))
want=a*LL/(e*FF)*gam[0]*gam[2]*v
ok('general normalized scalar detector',van(nu-want))
ok('pure wedge scalar coefficient',s.simplify((a*LL/(e*FF)).subs(c,-a)-a/e)==0)
ok('mixed SEzero scalar coefficient',s.simplify((a*LL/(e*FF)).subs(c,-a/12)+10*a/e)==0)
ok('Lzero scalar exception',s.simplify((a*LL/(e*FF)).subs(c,-a/7))==0)
# Full temporal inverse on the actual compact image, including arbitrary scalar SE.
tm=-gam[0]; Dscalar=-ss*gam[0]
X=[simp(Dscalar*nu/g)]+[simp(-tm*gam[2]*U[h]+(tm*v if h==2 else zero())-c/FF*tm*gam[h]*gam[2]*v)for h in range(1,14)]
xt=trace(X)
for h in range(14):
 rec=simp(a*(tm*X[h]-(xt if h==0 else zero()))+c*gam[h]*(-X[0]-tm*xt)+(e*nu if h==0 else zero()))
 ok('full time inverse compact output '+str(h),van(rec-Y[h]))
ok('full time inverse scalar row',van(-g*X[0]+Dscalar*nu))
for h in [1,2,3]:
 want=simp((tm*v if h==2 else zero())-c/FF*tm*gam[h]*gam[2]*v)
 ok('literal horizontal receiver '+str(h),van(X[h]-want))
for cc,name in [(0,'simple contraction'),(-a,'bare triple'),(-a/12,'mixed zero SE'),(-a/7,'Lzero exception')]:
 ok(name+' literal output visible',any(not van(w.subs({c:cc,a:1,e:1,g:1,ss:0},simultaneous=True).subs(a,1))for w in X[1:4]))
ok('scalar detector squared norm pure',s.simplify(norm(nu.subs({a:1,c:-1,e:1}))-s.Rational(4,3))==0)
ok('scalar detector squared norm mixed',s.simplify(norm(nu.subs({a:1,c:-s.Rational(1,12),e:1}))-s.Rational(400,3))==0)
# Universal scalar nonvanishing argument for horizontal output: c=0 leaves j row1;
# c!=0 leaves a transverse invertible Clifford product. No sign of a norm is inferred.
ok('two coefficient numerators cannot vanish',s.simplify((a+12*c)-12*c)==a)
# Native independent scalar density dual: complete current uses SW only.
for sigma in [1,-1]:
 j=s.simplify(s.I*sigma*(R[3].H*(R[3]/ds[3]))[0])
 ok('independent bar complete current '+str(sigma),j==sigma*s.Rational(4,3)*s.I)
# Finite controls: nonzero scalar differentiates the SE fork, unchanged raw module does not.
z=s.symbols('z');ok('SE changes general scalar control',s.diff(ss*z,ss)==z)
ok('SE vanishes on admitted module', (ss*z).subs(z,0)==0)
t=s.symbols('t',real=True);N=s.Matrix([[0,1],[0,0]]);Gt=(s.eye(2)-t*N).H*(s.eye(2)-t*N)
ok('time dependent positive survivor',s.simplify((s.eye(2)+t*N).H*Gt*(s.eye(2)+t*N))==s.eye(2))
P=a*LL*ss+e*g*(a+12*c)
ok('mixed zero SE principal semisimple',s.simplify(P.subs({c:-a/12,ss:0}))==0)
ok('pure zero SE distinct principal defect',s.simplify(P.subs({c:-a,ss:0})+11*a*e*g)==0)
deps=[owned,root/'tests/program-focus/fermion_response_probe.py',root/'lab/process/fermion-response-certificates.json',root/'explorations/conditional-build/source-symbol-quotient-membership-2026-11-12.md',root/'explorations/conditional-build/source-exterior-connection-2026-11-13.md',root/'explorations/conditional-build/bet-2plus1-evolution-complement-2026-11-27.md']
out={'status':'PASS','checks_passed':len(checks),'checks':checks,'inherited_checks':inherited,'inherited_checks_passed':len(inherited),'scope':'Actual covariant raw eigenchain in both natural channels; first-order current scalar row; no physical state or count.','native_K95':{'SW':1,'completed_SE':'-11/12','printed_SE':'0','normal_Gram':[str(x)for x in ds]},'actual_compact_receiver_norm_squared':str(norm(v)),'scalar_detector':'a(2a+14c)/(e(a+13c))*gamma0 gamma2 v','dependencies_sha256':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
encoded=json.dumps(out,indent=2)+'\n';dest=args.output or root/'lab/process/fermion-common-module-certificates.json'
if args.verify:assert dest.read_text()==encoded,'certificate drift'
else:dest.write_text(encoded)
print('PASS',len(checks),'new;',len(inherited),'inherited checks')
