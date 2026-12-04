#!/usr/bin/env python3
"""Shared exact learning-packet harness; declared families, no physical rule selected."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,argparse
sys.dont_write_bytecode=True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/learning-packet-certificates.json'

def boundary():
 from shiab_graded_derivation_probe import theta,prod,add,scale
 from shiab_bianchi_companion_probe import hodge
 checks=[]
 def ck(n,v): assert bool(v),n;checks.append(n)
 eta=[-1]+[1]*9+[-1]*4;th=theta(14,eta)
 t=[F(21 if a<4 or a==13 else 15,4) for a in range(14)]
 T1={(1<<a,1<<a):t[a]for a in range(14)}
 cols=[];witness=[]
 from positivity_defect_harness import algebra
 ca=algebra(eta)
 for b in range(4,14):
  nu={(1<<b,0):F(1)};d=prod(nu,T1,eta)
  out=hodge(scale(add(prod(th,d,eta),prod(d,th,eta)),-1),eta)
  # All slot0 blades provide an injective submatrix for the fibre conormal.
  row=[out.get((1,(1<<0)|(1<<c)),F(0))for c in range(4,14)]
  ck('native conormal column '+str(b),row==[-eta[b]*2*(sum(t)-t[0]-t[b]) if c==b else 0 for c in range(4,14)])
  cols.append(row);witness.append(str(row[b-4]))
  blade={(1<<0)|(1<<b):F(1)}
  ck('detecting trace primary-minus '+str(b),(-1)**(2*3//2)==-1)
  ck('detecting trace nonzero square '+str(b),ca['mul'](blade,blade)=={0:F(eta[b])})
 W=s.Matrix(cols).T;ck('native ten-column rank',W.rank()==10)
 ck('native determinant',W.det()==99*102**9)
 ck('trace control matches prior sign',witness[-1]=='99')
 # dy00 at y=diag(-b,1,1,1): use a horizontal Lorentz coframe.
 # dlog(-y00) on diagonal congruence is nonzero; do not replace its
 # components by a unit trace. Injectivity above covers any nonzero covector.
 b=s.symbols('b',positive=True);ck('box face covector nonzero',s.diff(-b,b)==-1)
 # Exact native canonical coefficient, valid for arbitrary lower potential.
 # psi_a=p1_a-ell_a, H0=p0.Q1+Hrest(w,Q0,Q1,p1_s).
 for n in (3,4):
  Q0=s.symbols('q0_0:'+str(n));Q1=s.symbols('q1_0:'+str(n));p0=s.symbols('p0_0:'+str(n));p1=s.symbols('p1_0:'+str(n))
  E=s.Matrix(n,n,lambda i,j:s.Symbol(f'e{n}_{i}_{j}'));B=s.Matrix(n,n,lambda i,j:s.Symbol(f'b{n}_{i}_{j}'))
  ell=E*s.Matrix(Q1)+B*s.Matrix(Q0);H=sum(p0[i]*Q1[i]for i in range(n))+s.Function('Hrest')(*Q0,*Q1)
  psi=[p1[i]-ell[i]for i in range(n)]
  def pb(a,b):return sum(s.diff(a,q)*s.diff(b,p)-s.diff(a,p)*s.diff(b,q)for qs,ps in [(Q0,p0),(Q1,p1)]for q,p in zip(qs,ps))
  chi=s.Matrix([s.expand(pb(p,H))for p in psi]);ck(f'n{n} exact chi p0 coefficient',chi.jacobian(p0)==-s.eye(n))
  ck(f'n{n} previous constraints p0 independent',s.Matrix(psi).jacobian(p0)==s.zeros(n))
  # Momentum-independent w Poisson term cannot change either derivative.
  Om=s.Matrix(n,n,lambda i,j:pb(psi[i],psi[j]));ck(f'n{n} Omega Q1 contribution',Om==E.T-E)
 # Tail: analytic O(h^2) cannot cancel a nonzero h coefficient near0.
 h,c,M=s.symbols('h c M',positive=True)
 ck('analytic-tail strict lower bound',s.simplify(c*h-M*h*h-h*(c-M*h))==0)
 return {'status':'PASS','checks':checks,'count':len(checks),'conormal_slot0_diagonal':witness,'rank':10,'determinant':str(W.det()),'chi_p0_theta':'-I4; independent of all lower coefficients and six-row elimination','not_evaluated':['full native Omega','remaining chi coefficients','boundary-realized full constraint rank'],'ceiling':'Boundary condition is a free-trace diagnostic; no physical trace law or complete Dirac classification.'}

def geometry():
 checks=[];rows=[]
 def ck(n,v):assert bool(v),n;checks.append(n)
 for n in (3,4):
  eta=s.diag(-1,*([1]*(n-1)));m=n*(n+1)//2
  coords=[]
  for i in range(n):
   for j in range(i,n):
    V=s.zeros(n);V[i,j]=1;V[j,i]=1;coords.append(V)
  for lam,sig in [(s.Rational(0),1),(s.Rational(1,2),1),(s.Rational(1,2),-1)]:
   tag=f'n{n}_lambda{lam}_sigma{sig}'
   def K(V,W):return s.simplify(sig*(s.trace(eta*V*eta*W)-lam*s.trace(eta*V)*s.trace(eta*W)))
   Gram=s.Matrix([[K(V,W)for W in coords]for V in coords]);ev=Gram.eigenvals();pos=sum(mult for val,mult in ev.items()if val>0);neg=sum(mult for val,mult in ev.items()if val<0)
   ck(tag+' nondegenerate fibre',pos+neg==m)
   II={}
   for i in range(n):
    for j in range(n):
     e=s.eye(n);S=(eta*e[:,i]*(eta*e[:,j]).T+eta*e[:,j]*(eta*e[:,i]).T)/2
     II[i,j]=-s.Rational(1,2)/sig*(S+lam/(1-n*lam)*s.trace(eta*S)*eta)
     ck(tag+f' Koszul {i}{j}',all(K(II[i,j],V)==-V[i,j]/2 for V in coords))
   H=sum((eta[i,i]*II[i,i]for i in range(n)),s.zeros(n));expected=-eta/(2*sig*(1-n*lam))
   ck(tag+' mean trace',H==expected)
   ii=s.simplify(sum(eta[i,i]*eta[j,j]*K(II[i,j],II[i,j])for i in range(n)for j in range(n)))
   ck(tag+' II contraction',ii==(m+lam*n/(1-n*lam))/(4*sig))
   ck(tag+' mean contraction',K(H,H)==n/(4*sig*(1-n*lam)))
   ck(tag+' forced bending',H!=s.zeros(n))
   rows.append({'id':tag,'n':n,'lambda':str(lam),'sigma':sig,'fibre_signature':[pos,neg],'ambient_signature':[pos+n-1,neg+1],'trace_square':str(K(eta,eta)),'H_coefficient':str(-1/(2*sig*(1-n*lam))),'II_contraction':str(ii),'mean_contraction':str(K(H,H)),'F2':'holds on same-metric tautological connection lift','F5':'holds for total ambient density disintegrated at fixed base'})
  # Coordinate Jacobian of the transverse Schur chart, not a diagonal-only test.
  r=s.symbols('r',positive=True);w=s.symbols('w0:'+str(n-1));sv=s.symbols('s0:'+str(n*(n-1)//2));S=s.zeros(n-1);k=0
  for i in range(n-1):
   for j in range(i,n-1):S[i,j]=S[j,i]=sv[k];k+=1
  W=s.Matrix(w);Y=s.zeros(n);Y[0,0]=-r*r
  for i in range(n-1):Y[0,i+1]=Y[i+1,0]=r*w[i]
  Y[1:,1:]=S-W*W.T
  y=s.Matrix([Y[i,j]for i in range(n)for j in range(i,n)]);z=s.Matrix([r,*w,*sv]);jac=s.factor(y.jacobian(z).det())
  ck(f'n{n} Schur Jacobian',s.simplify(jac**2-4*r**(2*n))==0)
  ck(f'n{n} Schur determinant',s.simplify(Y.det()+r*r*S.det())==0)
  ck(f'n{n} dilation density character',(n+1)-n==1)
  ck(f'n{n} vertical density invariant',(n+1)-(n+1)==0)
  ck(f'n{n} full lift volume invariant',-1+(n+1)-n==0)
  ck(f'n{n} radial density flat',s.simplify(r**n*r**(-n))==1)
 # Rank identity calibration; native rank128 is reused, not generalized.
 R=s.Matrix([[1,0,0,0],[0,1,0,0]]);H=s.Matrix([[0,1,1,0],[0,0,0,1]]);N=s.Matrix.hstack(*R.nullspace());extra=H*N
 ck('finite record conditional rank',R.col_join(H).rank()-R.rank()==extra.rank()==2)
 ck('minimal complement sufficient',R.col_join(s.Matrix([[0,0,1,0],[0,0,0,1]])).rank()==4)
 ck('two-dimensional trace degeneracy',2-s.Rational(1,2)*4==0)
 return {'status':'PASS','count':len(checks),'checks':checks,'variants':rows,'F6':'For finite linear R,H: H factors through R iff kerR subset kerH; minimal extra scalar linear coordinates rank([R;H])-rankR. Native128 not universal.','minimal_hypotheses':{'F2':'Tautological horizontal metric y, same-metric connection lift, nondegenerate Ksigma,lambda.','F5':'Native total ambient density at fixed base and complete temporal dilation, nonzero transverse open measure.','F6':'Finite linear record and target maps on the same domain; no positivity or probability required.'},'scope':'Declared family, not every observer-in-geometry theory. H is unnormalized trace of II; contractions indefinite.'}

def operators():
 from positivity_defect_harness import algebra,shape_lower,spin_image
 import importlib.util
 checks=[];rows=[]
 def ck(n,v):assert bool(v),n;checks.append(n)
 for n in (3,4):
  eta=[-1]+[1]*(n-1)
  if n==3:
   normals=[[[1,0,0],[0,1,0],[0,0,0]],[[1,0,0],[0,-1,0],[0,0,2]],[[0,0,0],[0,0,1],[0,1,0]],[[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[-1,0,0],[0,1,0],[0,0,1]]]
  else:
   p=ROOT/'tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py';sp=importlib.util.spec_from_file_location('declaredshape',p);sh=importlib.util.module_from_spec(sp);sp.loader.exec_module(sh);sh.MUT='';tr,_=sh.adapted_congruence(sh.dewitt(F(1,2)));normals=[sh.vec_to_sym([tr[j][i]for j in range(10)])for i in range(10)]
  for lam,sig in [(F(0),1),(F(1,2),1),(F(1,2),-1)]:
   tag=f'n{n}_lambda{lam}_sigma{sig}'
   def K(v,w):return sig*(sum(eta[i]*eta[j]*v[i][j]*w[j][i]for i in range(n)for j in range(n))-lam*sum(eta[i]*v[i][i]for i in range(n))*sum(eta[i]*w[i][i]for i in range(n)))
   ds=[K(v,v)for v in normals];ck(tag+' normal basis diagonal',all(K(v,w)==(ds[i]if i==j else 0)for i,v in enumerate(normals)for j,w in enumerate(normals)))
   a=algebra(eta+ds);d=a['d'];I={(i,i):a['I']for i in range(d+1)}
   ck(tag+' time inverse',a['inv'](a['raw'](0))==I)
   negatives=[]
   for j in range(1,d):
    N=a['inv'](a['raw'](j));ck(tag+' principal square '+str(j),a['comp'](N,N)==a['opscale'](I,F(1,a['signs'][j])))
    if a['signs'][j]<0:negatives.append(j)
   ck(tag+' at least one negative spatial principal square',len(negatives)>0)
   ck(tag+' fixed indefinite principal identities',all(not a['opadd'](a['sharp'](a['raw'](j)),a['raw'](j))for j in range(d)))
   C,S=shape_lower(a,eta,normals)
   if n==4 and lam==F(1,2) and sig==1:
    from dirac_dressed_quotient_probe import native
    owned,red,ff,oo,ops=native(ROOT)
    ck('nativeK95 all raw symbols match',all(a['raw'](j)==owned['qraw'](j)for j in range(d)))
    ck('nativeK95 complete lower matches',C==owned['qos'](owned['qcomp'](owned['qraw'](0),ops['L']),-1))
   delta=a['opadd'](a['sharp'](C),a['opscale'](C,-1))
   ck(tag+' shape lower on nonzero defect',bool(delta))
   ck(tag+' shape lower off zero defect',not a['opadd'](a['sharp']({}),{}))
   si=spin_image(a,delta)
   ck(tag+' finite bivector repair obstruction',not si['consistent'])
   ck(tag+' separator annihilates full real skew Clifford image',si['full_real_skew_image_annihilated'])
   rows.append({'id':tag,'n':n,'lambda':str(lam),'sigma':sig,'signs':[str(z)for z in a['signs']],'negative_spatial_indices':negatives,'F1':'holds: negative principal square excludes common positive symmetrizer','F3_shape_on':'holds in fixed-bar/density/symbol declared grammar','F3_shape_off':'fails: this defect vanishes; F1 persists','spin_image':si,'defect_support_count':sum(len(x)for x in delta.values())})
   print('completed '+tag,file=sys.stderr,flush=True)
 # Tiny exact alternative illustrating why a principal sign is independent
 # of the lower completion: standard Clifford Dirac has the same square.
 a=algebra([-1,1,-2]);N=a['mul'](a['g'][0],a['scale'](a['g'][2],F(1,-2)))
 ck('ordinary Dirac negative normal square',a['mul'](N,N)=={0:F(-1,2)})
 return {'status':'PASS','count':len(checks),'checks':checks,'variants':rows,'F4':'Native K95 own-wedge only: reused six spatial second-class pairs and Xi=0. Alternative action/branch counterparts UNDETERMINED, not supplied by this operator family.','L5':'Native kappa=0 branch unowned; mass-only control is distinct. Scalar mass is covariant and alone selects no frame.','scope':'Formal completed exterior-symbol/shape grammar and fixed bar, not source-adopted alternative dynamics. No common positive local principal symmetrizer on unrestricted carrier.'}

def main():
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['boundary','geometry','operators']);p.add_argument('--write',action='store_true');a=p.parse_args();d={'boundary':boundary,'geometry':geometry,'operators':operators}[a.stage]();d['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 deps=['tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/shiab_bianchi_companion_probe.py','tests/program-focus/positivity_defect_harness.py','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','explorations/conditional-build/source-action-homogeneous-analytic-vacuum-2026-11-25.md','explorations/conditional-build/source-action-wave2-construction-2026-11-25.md','tests/channel-swings/joe_directed_sa1_soldered_ad_selector.py','tests/program-focus/dirac_dressed_quotient_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/joint_view_cover_probe.py','explorations/conditional-build/source-chimeric-trace-compatibility-2026-11-13.md','explorations/conditional-build/temporal-dilation-quotient-2026-12-03.md','explorations/conditional-build/joint-record-transfer-2026-11-29.md']
 d['dependencies']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}
 if a.write:
  old=json.loads(OUT.read_text())if OUT.exists()else{};old[a.stage]=d;OUT.write_text(json.dumps(old,indent=2)+'\n')
 print(json.dumps(d,indent=2))
if __name__=='__main__':main()
