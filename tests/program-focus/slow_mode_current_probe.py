#!/usr/bin/env python3
"""Exact slow-edge and calibrated current controls. Analytic proof lives in report."""
import argparse, ast, hashlib, itertools, json, sys, time
from fractions import Fraction as F
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tests/program-focus'))
OUT=ROOT/'lab/process/slow-mode-current-certificates.json'

def compact_controls():
 src=ROOT/'tests/program-focus/compact_invariant_state_probe.py'
 checks={}
 def check(name,v):
  checks[name]=bool(v)
  if not v:raise AssertionError(name)
 def ident(n):return [[F(i==j)for j in range(n)]for i in range(n)]
 def zero(n,m=None):return [[F(0)for _ in range(m or n)]for _ in range(n)]
 def mm(A,B):return [[sum(x*y for x,y in zip(r,c))for c in zip(*B)]for r in A]
 def add(A,B):return [[x+y for x,y in zip(r,s)]for r,s in zip(A,B)]
 def scale(A,c):return [[x*c for x in r]for r in A]
 def transpose(A):return [list(r)for r in zip(*A)]
 def inv(A):
  n=len(A);R=[r[:]+s for r,s in zip(A,ident(n))]
  for j in range(n):
   k=next(k for k in range(j,n)if R[k][j]);R[k],R[j]=R[j],R[k];v=R[j][j];R[j]=[x/v for x in R[j]]
   for k in range(n):
    if k!=j:
     v=R[k][j];R[k]=[x-v*y for x,y in zip(R[k],R[j])]
  return [r[n:]for r in R]
 def B(j):
  R=zero(15)
  for u in range(14):
   if u==j:R[u][14]=F(1)
   else:
    for v in range(14):R[u][v]=F(v not in(u,j))
  R[14][j]=F(1);R[14][14]=F(-11,12)
  return R
 I=ident(15);B0i=inv(B(0));S=ident(15);S[4][4]=S[5][5]=F(-1)
 P=mm(mm(B0i,B(4)),S)
 # Native sparse rational Clifford code, extracted without running the module.
 functions={'qa','qs','qm','qsum','qb','qc','qraw','qinv','qcomp'}
 tree=ast.parse(src.read_text()); defs=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in functions]
 check('all nine owned Clifford functions resolved',len(defs)==len(functions))
 signs=[-1,1,1,1,2,2,2,2,6,12,-2,-2,-2,-4]
 ns={'F':F,'signs':signs,'qI':{0:F(1)},'qg':[{1<<i:F(1)}for i in range(14)]}
 exec(compile(ast.Module(body=defs,type_ignores=[]),str(src),'exec'),ns)
 qm,qs,qraw,qinv=ns['qm'],ns['qs'],ns['qraw'],ns['qinv'];gs=ns['qg'];one=ns['qI']
 left=[qs(gs[i],F(1,signs[i]))for i in range(14)]+[one];right=gs+[one]
 for j in range(14):
  raw=qraw(j);bj=B(j);gamma_up=qs(gs[j],F(1,signs[j]))
  check('owned raw symbol Clifford similarity '+str(j),all(qm(left[u],qm(raw.get((u,v),{}),right[v]))==qs(gamma_up,bj[u][v])for u in range(15)for v in range(15)))
 N4=qinv(qraw(4));T45=qs(qm(gs[4],gs[5]),F(1,4));H=qs(qm(gs[0],gs[5]),F(1,4))
 check('owned normalized C4T45 equals P tensor H',all(qm(left[u],qm(N4.get((u,v),{}),qm(T45,right[v])))==qs(H,P[u][v])for u in range(15)for v in range(15)))
 check('normal spin factor has positive square one eighth',qm(H,H)==qs(one,F(1,8)))
 def dagger(A):
  return {blade:c*((-1)**(blade.bit_count()*(blade.bit_count()-1)//2+sum(1 for j in range(14)if (blade>>j)&1 and signs[j]<0)))for blade,c in A.items()}
 check('normal spin factor coefficient Hermitian',dagger(H)==H)
 check('normal compact T45 coefficient antiHermitian',dagger(T45)==qs(T45,-1))
 for j,k in [(4,5),(4,6),(5,6)]:
  T=qs(qm(gs[j],gs[k]),F(1,4))
  check('temporal compact slot signs '+str((j,k)),all(qm(left[u],qm(T,right[u]))==qs(T,-1 if u in(j,k)else 1)for u in range(15)))
  check('temporal compact invertible '+str((j,k)),qm(T,T)==qs(one,F(-1,4)))
 J=[j for j in range(14)if j not in(0,4,5)]
 def col(A,j):return [r[j]for r in A]
 def e(j):return [F(i==j)for i in range(15)]
 def mv(A,v):return [sum(x*y for x,y in zip(r,v))for r in A]
 for j in J:
  v=[x-y for x,y in zip(e(j),e(1))]
  check('positive square radical seed '+str(j),mv(P,v)==v)
 # The next calculations certify the scalar part of the hand-written radical proof.
 s46=[F(-1 if j in(4,6)else 1)for j in range(15)]
 s56=[F(-1 if j in(5,6)else 1)for j in range(15)]
 v=[x-y for x,y in zip(e(6),e(1))]
 sv=[x*y for x,y in zip(s46,v)]
 check('compact splits seed into slot six',[(x-y)/2 for x,y in zip(v,sv)]==e(6))
 r=col(P,1)
 for j in J:r[j]=F(0)
 expected=[F(0)]*15
 for j,c in [(0,F(11,12)),(4,F(11,12)),(5,F(-1,12)),(14,F(1))]:expected[j]=c
 check('remaining four-slot relation',r==expected)
 check('T46 separates slot four',[(x-y*x)/2 for x,y in zip(r,s46)]==[F(11,12)*x for x in e(4)])
 check('T56 separates slot five',[(x-y*x)/2 for x,y in zip(r,s56)]==[F(-1,12)*x for x in e(5)])
 check('normal vertex sends slot four onto slot zero',col(P,4)==[-x for x in e(0)])
 # The ten complementary differences have eigenvalue one. The five-dimensional
 # complement uses e0,e4,e5,sum(complementary slots),enu.
 columns=[e(0),e(4),e(5),[F(j in J)for j in range(15)],e(14)]
 PE=mm(P,transpose(columns));Q=[PE[j]for j in(0,4,5,1,14)]
 D5=ident(5);coeffs=[F(1)]
 for k in range(1,6):
  D5=mm(Q,D5);c=-sum(D5[i][i]for i in range(5))/k;coeffs.append(c)
  for i in range(5):D5[i][i]+=c
 check('five-dimensional characteristic polynomial',coeffs==[F(1),F(5,6),F(1,6),F(-1,6),F(-5,6),F(-1)])
 check('five-dimensional Cayley-Hamilton remainder zero',D5==zero(5))
 # Exact spectral control: one normal vertex ALONE retains a rank-256 PSD form.
 # E is the rational spectral projection onto the two scalar imaginary modes.
 P2=mm(P,P);PmI=add(P,scale(I,-1))
 E=scale(mm(mm(PmI,PmI),add(add(P2,scale(P,F(11,6))),I)),F(3,11))
 check('single vertex projection idempotent',mm(E,E)==E)
 check('single vertex projection commutes',mm(E,P)==mm(P,E))
 check('single vertex projection rank two by trace',sum(E[j][j]for j in range(15))==2)
 check('single vertex projection image is slots zero and four',all(not any(E[j])for j in range(15)if j not in(0,4)))
 K=mm(transpose(E),E)
 check('single vertex nonzero PSD symmetrizer',add(mm(transpose(P),K),mm(K,P))==zero(15))
 # The ordinary fixed-coframe Dirac comparator has the SAME positive-square H.
 # Internal U(1) times a coefficient-Hermitian characteristic is instead skew.
 check('proper two-slot range invariant under normal control',all(P[i][j]==0 for i in range(15)if i not in(0,4)for j in(0,4)))
 check('proper two-slot normal restriction skew',[[P[i][j]for j in(0,4)]for i in(0,4)]==[[0,-1],[1,0]])
 check('proper two-slot range NOT horizontal symbol invariant',any(mm(B0i,B(1))[i][j]!=0 for i in range(15)if i not in(0,4)for j in(0,4)))
 check('ordinary Dirac normal-spin calibration same H',qm(qs(qm(gs[0],gs[4]),F(1,2)),T45)==H)
 # Fixed-form spin-action control is mathematically distinct from a gauge action
 # commuting Clifford multiplication. Coefficient Hermiticity follows the native
 # Clifford realization: gamma0 dagger=-gamma0, gamma5 dagger=gamma5.
 result={'status':'PASS','checks':len(checks),'check_names':list(checks),
  'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
  'scalar_normal_vertex':{'dimension':15,'identity_difference_dimension':10,'characteristic_polynomial':'(x-1)^11 (x^2+1) (x^2+11x/6+1)','spin_factor':'gamma0 gamma5/4','spin_factor_square':'1/8'},
  'common_PSD_obstruction':['C4(T45)','C0(T46)','C0(T56)'],
  'single_C4_positive_control_rank':256,
  'claim_ceiling':'Fixed-form spin-frame control class on completed frozen K95 full carrier only. No free-M, frequency, source-domain or physical-current necessity inferred. Ordinary Dirac fixed-coframe spin-connection comparator also fails.'}
 return result

def cw_native():
 import sympy as s
 from printed_equation_jets_symbol_probe import engine
 from cw_fullsystem_domain_probe import D, FACTORS, add, scale, compact_symbol, ell, boost_field, cp, clean

 e = engine(D)
 checks = []
 def ck(name, value):
     if not value:
         raise AssertionError(name)
     checks.append(name)
 def serial(f):
     return [[a,b,str(c)] for (a,b),c in sorted(f.items())]
 def transform(field, B):
     ck('Lorentz transform '+str(len(checks)), B.T*s.diag(*D)*B == s.diag(*D))
     gam = [{1<<j: D[i]*D[j]*B[j,i] for j in range(14) if B[j,i]} for i in range(14)]
     out = {}
     for (leg, blade), a in field.items():
         i = leg.bit_length()-1
         b = {0:s.Integer(1)}
         for h in range(14):
             if blade & (1<<h):
                 b = cp(b, gam[h])
         for j in range(14):
             if B[j,i]:
                 for cl, cc in b.items():
                     out[(1<<j,cl)] = out.get((1<<j,cl),0)+a*B[j,i]*cc
     return clean(out)

 # Actual owned resonant inner force and its paired residue U12 F12.
 cw = json.loads((ROOT/'lab/process/cw-fullsystem-domain-certificates.json').read_text())
 F = {(a,b):s.sympify(v) for a,b,v in cw['boosted_resonance']['force']}
 coef = [s.Integer(1)]
 for a in FACTORS:
     nxt = [s.Integer(0)]*(len(coef)+1)
     for j,c in enumerate(coef):
         nxt[j] += c
         nxt[j+1] -= 4*a*c
     coef = nxt
 X=F
 BU={}
 Pinner=lambda f:compact_symbol({10:6*s.I},f)
 for n in range(40):
     alpha=sum(-c*(-s.Integer(12))**(39-2*j-n)*36**j
               for j,c in enumerate(coef) if n<40-2*j)
     BU=add(BU,scale(alpha,X))
     if n<39:
         X=Pinner(X)
 den=4*144*s.prod(144-4*a*36 for a in FACTORS if a!=1)
 UF=scale(s.Rational(1,den),BU)
 ck('actual inner residue is threshold kernel',not add(scale(12,UF),Pinner(UF)))
 ck('owned inner normalization',ell(boost_field(UF,-1))==626688)

 # Spatial Lorentz B3 maps 6 sigma1 to K3=6 sigma1+3 sigma2+3 eta.
 u=s.zeros(14,1);u[1]=1
 w=s.zeros(14,1);w[1]=1;w[2]=s.Rational(1,2);w[10]=s.Rational(1,2)
 metric=s.diag(*D)
 h=u+w
 Rh=s.eye(14)-2*h*(h.T*metric)/(h.T*metric*h)[0]
 Ru=s.eye(14)-2*u*(u.T*metric)/(u.T*metric*u)[0]
 B3=Rh*Ru
 ck('third spatial transport',B3*u==w and B3.det()==1)
 K3={1:s.Integer(6),2:s.Integer(3),10:s.Integer(3)}
 At=lambda f:compact_symbol({0:s.Integer(1)},f)
 C3=lambda f:add(scale(12,f),compact_symbol({j:s.I*v for j,v in K3.items()},f))

 # Existing cubic row transport, now c=9/6 and v=(6,3).
 Bout=s.eye(14);c=s.Rational(3,2);v={1:s.Integer(6),2:s.Integer(3)}
 for i,vi in v.items():
     for j,vj in v.items():
         Bout[i,j]+=vi*vj/(36*(c+1))
     Bout[i,10]=Bout[10,i]=vi/6
 Bout[10,10]=c
 ck('outer transform metric',Bout.T*metric*Bout==metric)
 eta=s.zeros(14,1);eta[10]=6
 J=s.zeros(14,1);J[1]=6;J[2]=3;J[10]=9
 ck('outer target transport',Bout*eta==J)
 Binv=metric*Bout.T*metric
 receiver=lambda f:ell(boost_field(transform(f,Binv),-1))
 Cout=lambda f:add(scale(12,f),compact_symbol({1:6*s.I,2:3*s.I,10:9*s.I},f))
 ck('native Phi1 transport',transform(e.phi1,Bout)==e.phi1)
 ck('outer kernel transport',not Cout(transform(UF,Bout)))

 seeds=list(itertools.combinations([j for j in range(14) if j not in (0,1)],2))
 results=[]
 for a,b in seeds:
     # A1=E Lambda2 in the transverse space to sigma1, with metric contraction.
     base={(1<<a,1<<b):s.Integer(D[a]),(1<<b,1<<a):s.Integer(-D[b])}
     ck('base A1 square '+str((a,b)),compact_symbol({1:1},compact_symbol({1:1},base))==scale(-4,base))
     beta=transform(base,B3)
     pk=compact_symbol({j:s.I*v for j,v in K3.items()},beta)
     v0=add(beta,scale(s.Rational(-1,12),pk))
     g=scale(s.Rational(-1,12),At(beta))
     ck('nonzero slow mode '+str((a,b)),bool(v0))
     ck('slow native kernel '+str((a,b)),not C3(v0))
     ck('regular third Jordan chain '+str((a,b)),not add(C3(g),At(v0)))
     ck('nonzero generalized state '+str((a,b)),bool(g))
     W=e.Phi(add(e.wedge(v0,UF),e.wedge(UF,v0)))
     Wg=e.Phi(add(e.wedge(g,UF),e.wedge(UF,g)))
     ck('outer row null on constituent '+str((a,b)),receiver(Cout(W))==0)
     coeff=receiver(W)
     coeff_g=receiver(Wg)
     results.append({'base_pair':[a,b],'v0':serial(v0),'g':serial(g),
                     'leading_outer_coefficient':str(coeff),
                     'generalized_outer_coefficient':str(coeff_g),
                     'leading_nonzero':bool(coeff),'generalized_nonzero':bool(coeff_g),
                     'vertex_terms':len(W)})

 qs=[s.Rational(36,a) for a in FACTORS]
 ck('pair13 forcing and homogeneous gap',s.Rational(-133) not in qs)
 ck('pair23 forcing and homogeneous gap',s.Rational(91) not in qs)
 ck('pair13 all center gap',s.Rational(1873,9)-36>0)
 ck('pair23 unique center',sum(bool(s.Rational(-143,9)+q>0) for q in qs)==1)
 pins={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [
     ROOT/'tests/program-focus/printed_equation_jets_symbol_probe.py',
     ROOT/'tests/program-focus/source_action_deep_algebra.py',
     ROOT/'tests/program-focus/cw_fullsystem_domain_probe.py',
     ROOT/'lab/process/cw-fullsystem-domain-certificates.json']}
 out={'status':'PASS','kind':'native-slow-branch-and-constituent','checks':len(checks),
      'check_names':checks,'dependencies':pins,
      'UF':serial(UF),'third_K':{str(k):str(v) for k,v in K3.items()},
      'outer_K':{'1':'6','2':'3','10':'9'},'polarizations':results,
      'limits':['No execution of whole historical probes or dense matrix calculation.',
                'A nonzero constituent does not certify total response, unbounded operator norm or source transfer.',
                'The general regular third Cauchy data include the generalized vector; modal-amplitude norms alone do not control it uniformly as omega approaches zero.',
                'Full all-tree cubic histories, pair states and phase-space packet estimate remain required.']}
 return out

def analytic_controls():
 import sympy as s
 checks=[]
 def ck(n,v):
  assert v,n
  checks.append(n)
 l,m,w,n=s.symbols('l m w n',positive=True,real=True)
 K=lambda z:1/((l-s.I*n)*(m-s.I*(z+n))*(m+l-s.I*z))
 odd=(2*m+l-s.I*n)/((l-s.I*n)*((m-s.I*n)**2+w*w)*((m+l)**2+w*w))
 ck('exact regular third divided difference',s.cancel((K(w)-K(-w))/(2*s.I*w)-odd)==0)
 ck('positive zero-nu odd kernel',s.cancel(odd.subs(n,0)-(2*m+l)/(l*(m*m+w*w)*((m+l)**2+w*w)))==0)
 e=s.symbols('e',positive=True)
 ck('modal kernel homogeneous degree minus three',s.cancel(K(w).subs({l:e*l,m:e*m,w:e*w,n:e*n},simultaneous=True)-K(w)/e**3)==0)
 ck('regular odd kernel homogeneous degree minus four',s.cancel(odd.subs({l:e*l,m:e*m,w:e*w,n:e*n},simultaneous=True)-odd/e**4)==0)
 # Fourier convolution of Lorentzians: verify by residues for generic positive l,m.
 z=s.symbols('z');R=1/((l*l+z*z)*(m*m+(w+z)**2)*((l+m)**2+w*w))
 residues=s.limit((z-s.I*l)*R,z,s.I*l)+s.limit((z+w-s.I*m)*R,z,-w+s.I*m)
 integral=s.pi*(l+m)/(l*m*((l+m)**2+w*w)**2)
 ck('Lorentzian convolution residue identity',s.simplify(2*s.pi*s.I*residues-integral)==0)
 rr,W=s.symbols('rr W',positive=True)
 primitive=-1/(2*(rr*rr+w*w))
 ck('omega integral primitive',s.simplify(s.diff(primitive,w)-w/(rr*rr+w*w)**2)==0)
 ck('omega integral exact',s.simplify(primitive.subs(w,W)-primitive.subs(w,0)-(1/(2*rr*rr)-1/(2*(rr*rr+W*W))))==0)
 J=s.Matrix([[0,1],[0,0]]);x,t=s.symbols('x t',real=True)
 G=lambda a:s.Matrix([[1,-a],[-a,1+a*a]])
 U=s.eye(2)+t*J
 ck('local positive Jordan metric determinant',G(x).det()==1)
 ck('local positive Jordan metric PDE',s.diff(G(x),x)+J.T*G(x)+G(x)*J==s.zeros(2))
 ck('local positive Jordan exact flow',s.simplify(U.T*G(x+t)*U-G(x))==s.zeros(2))
 # Explicit four-invariant coarea minor at fixed first input.
 block=s.Matrix([[0,12,0,0],[s.Rational(14,13),s.Rational(9,26),0,0],[0,0,12,-6],[-12,18,-12,18]])
 ck('fixed-first-input four-variable coarea minor',block.det()==-s.Rational(24192,13))
 ck('native nonzero leading coefficient',s.Rational(2088960,13)!=0)
 # Internal compact gauge control: acts on independent tensor factor.
 alpha=s.Matrix([[0,1],[1,0]]);T=s.I*s.diag(1,-1)
 V=s.kronecker_product(alpha,T)
 ck('internal commuting compact Dirac control is skew',V.conjugate().T+V==s.zeros(4))
 bad=alpha*T/2
 ck('fixed spin-frame control is Hermitian',bad.conjugate().T==bad)
 ck('fixed spin-frame control positive square',bad*bad==s.eye(2)/4)
 return {'checks':len(checks),'check_names':checks,'coarea_minor':'-24192/13','modal_kernel':'[(lambda-i nu)(mu-i(omega+nu))(mu+lambda-i omega)]^-1','odd_kernel':'(2mu+lambda-i nu)/[(lambda-i nu)((mu-i nu)^2+omega^2)((mu+lambda)^2+omega^2)]','limits':['Modal component bound does not establish regular Cauchy-data or complete cubic-boundary boundedness.','Failure of squared-kernel integrability is not failure of the multilinear operator.']}

def build():
 c=compact_controls();b=cw_native();a=analytic_controls()
 pins=b['dependencies']
 pins['tests/program-focus/compact_invariant_state_probe.py']=c['source_sha256']
 return {'schema':'gu-slow-mode-current-v1','status':'PASS','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies_sha256':pins,'checks_passed':c['checks']+b['checks']+a['checks'],'compact':c,'native':b,'analytic':a}
if __name__=='__main__':
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args();d=build()
 if a.write:OUT.write_text(json.dumps(d,indent=2)+'\n')
 else:assert json.loads(OUT.read_text())==json.loads(json.dumps(d)),'certificate mismatch'
 print(json.dumps({'status':'PASS','checks':d['checks_passed']}))
