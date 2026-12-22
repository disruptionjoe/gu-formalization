"""Complete fixed-view conserved covariance family; exact coefficient comparator."""
from pathlib import Path
from fractions import Fraction as F
import ast,sys,json,hashlib,argparse
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
def run():
 checks=[]
 def ck(name,ok):
  assert bool(ok),name
  checks.append(name)
 src=ROOT/'tests/program-focus/joint_view_cover_probe.py'
 ns={'Fraction':F,'Path':Path,'ast':ast,'REPO':ROOT};tree=ast.parse(src.read_text())
 exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['native_fixture','checks']],type_ignores=[]),str(src),'exec'),ns)
 n=ns['checks'](ROOT);comp,add,scale=n['qcomp'],n['qoadd'],n['qos'];qm,qs=n['qm'],n['qs'];I=n['qI'];gam=n['qg']
 def dag(A):
  out={}
  for (i,j),v in A.items():
   z={mask:c*(-1)**(mask.bit_count()*(mask.bit_count()-1)//2+sum(1 for k in range(14) if mask>>k&1 and qm(gam[k],gam[k])[0]<0)) for mask,c in v.items()}
   if z:out[j,i]=z
  return out
 def unpack(A):return {(i,j):{m:F(c)for m,c in v}for i,j,v in A}
 cert=json.loads((ROOT/'lab/process/lc-predictive-merge-certificates.json').read_text());M=unpack(cert['natural_four_view_symbol'])
 ck('inherited fixture hashes',all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in cert['sha256'].items()))
 D=qs(qm(gam[0],gam[6]),F(-1,2));U=[qs(qm(gam[0],gam[j]),F(1,2))for j in [4,5]];V=[qm(u,D)for u in U]
 Md={(0,3):I,(1,0):V[0],(1,1):D,(1,3):U[0],(2,0):V[1],(2,2):D,(2,3):U[1],(3,0):qs(I,F(1,2))}
 ck('exact owned M coefficients',M==Md)
 ck('D Hermitian square half',dag({(0,0):D})=={(0,0):D} and qm(D,D)==qs(I,F(1,2)))
 ck('invertible U4 exchanges D eigenspaces',qm(U[0],U[0])==qs(I,F(1,2)) and qm(U[0],D)==qs(qm(D,U[0]),-1))
 def plus(a,b):return add({(0,0):a},{(0,0):b}).get((0,0),{})
 def fam(A,K,X):
  Y=[plus(v,qm(u,X))for u,v in zip(U,V)]
  C={(0,0):I,(0,3):X,(3,0):X,(1,1):A,(2,2):plus(I,qs(A,-1)),(3,3):qs(I,F(1,2))}
  if K:C[1,2]=K;C[2,1]=qs(K,-1)
  for j,y in enumerate(Y,1):
   if y:C[j,3]=y;C.update(dag({(j,3):y}))
  return {k:v for k,v in C.items()if v}
 Qp={(0,0):I,(1,1):I,(1,2):I};Qm={(0,0):I,(1,1):I,(1,2):qs(I,-1)};E2={(i,i):I for i in range(2)}
 inherited=json.loads((ROOT/'lab/process/lc-conserved-merge-certificates.json').read_text())
 C0=fam(qs(I,F(1,2)),{},qs(D,F(-1,2)))
 ck('old t=one-half witness recovered exactly',C0==unpack(inherited['witness_covariance']))
 for name,A,K,X in [('scalar',qs(I,F(1,2)),{},qs(D,F(-3,4))),('noncommuting_X',qs(I,F(1,2)),{},plus(qs(D,F(-1,2)),qs(U[0],F(1,100)))),('unequal_A',plus(qs(I,F(1,2)),qs(D,F(1,100))),{},qs(D,F(-1,2))),('skew_K',qs(I,F(1,2)),qs(qm(U[0],U[1]),F(1,100)),qs(D,F(-1,2)))]:
  C=fam(A,K,X)
  ck(name+' Hermitian',dag(C)==C)
  ck(name+' exact conservation',comp(M,C)==comp(C,dag(M)))
  ck(name+' both fixed view norms',comp(comp(Qp,C),dag(Qp))==E2 and comp(comp(Qm,C),dag(Qm))==E2)
 # Small complex representation control, unrestricted Hermitian variables.
 # General dimension comes from the written block proof, not this finite example.
 import sympy as s
 d=s.sqrt(2)/2;ds=s.diag(d,-d);us=[s.Matrix([[0,d],[d,0]]),s.Matrix([[0,-s.I*d],[s.I*d,0]])];vs=[u*ds for u in us];z=s.zeros(2);ii=s.eye(2)
 def block(rows):return s.BlockMatrix(rows).as_explicit()
 ms=block([[z,z,z,ii],[vs[0],ds,z,us[0]],[vs[1],z,ds,us[1]],[ii/2,z,z,z]])
 qp=block([[ii,z,z,z],[z,ii,ii,z]]);qn=block([[ii,z,z,z],[z,ii,-ii,z]])
 def herm_basis(n):
  for i in range(n):
   a=s.zeros(n);a[i,i]=1;yield a
  for i in range(n):
   for j in range(i+1,n):
    a=s.zeros(n);a[i,j]=a[j,i]=1;yield a
    a=s.zeros(n);a[i,j]=s.I;a[j,i]=-s.I;yield a
 def realvec(mats):
  return s.Matrix([v for mat in mats for x in mat for v in [s.expand_complex(x).as_real_imag()[0],s.expand_complex(x).as_real_imag()[1]]])
 cols=[realvec([ms*h-h*ms.conjugate().T,qp*h*qp.conjugate().T,qn*h*qn.conjugate().T])for h in herm_basis(8)]
 rank=s.Matrix.hstack(*cols).rank()
 ck('unrestricted complex Hermitian small-model nullity eight',64-rank==8)
 def sf(A,K,X):
  Y=[v+u*X for u,v in zip(us,vs)]
  return block([[ii,z,z,X],[z,A,K,Y[0]],[z,-K,ii-A,Y[1]],[X,Y[0].conjugate().T,Y[1].conjugate().T,ii/2]])
 c=sf(ii/2,z,-ds/2);ck('small-model witness positive by exact principal minors',all(s.simplify(c[:j,:j].det())>0 for j in range(1,9)))
 x=s.Matrix([[s.Rational(1,7),s.Rational(1,11)+s.I/13],[s.Rational(1,11)-s.I/13,s.Rational(1,17)]])-ds/2
 a=s.diag(s.Rational(2,5),s.Rational(3,5));k=s.I*s.diag(s.Rational(1,19),s.Rational(-1,23));cc=sf(a,k,x)
 ck('arbitrary complex example conservation',s.simplify(ms*cc-cc*ms.conjugate().T)==s.zeros(8))
 y=cc[2:,0:2];t=block([[ii,-cc[:2,2:]],[s.zeros(6,2),s.eye(6)]])
 sch=cc[2:,2:]-cc[2:,:2]*cc[:2,2:]
 ck('full Schur congruence',s.simplify(t.conjugate().T*cc*t-s.diag(ii,sch))==s.zeros(8))
 # Independent homogeneous parameter rank in full real coordinates.
 pars=[]
 for h in herm_basis(2):pars.append(sf(ii/2,z,h-ds/2)-c)
 for h in [s.diag(1,0),s.diag(0,1)]:pars.append(sf(ii/2+h,z,-ds/2)-c)
 for h in [s.diag(s.I,0),s.diag(0,s.I)]:pars.append(sf(ii/2,h,-ds/2)-c)
 ck('eight independent parameter directions exhaust small-model kernel',s.Matrix.hstack(*[realvec([h])for h in pars]).rank()==8)
 ck('complex parameters not restricted to old line',len(pars)>1 and x*ds!=ds*x)
 bad=sf(s.Matrix([[s.Rational(1,2),s.Rational(1,10)],[s.Rational(1,10),s.Rational(1,2)]]),z,-ds/2)
 ck('noncommuting A fails conservation but keeps costs',ms*bad!=bad*ms.conjugate().T and qp*bad*qp.conjugate().T==s.eye(4) and qn*bad*qn.conjugate().T==s.eye(4))
 bad=s.MutableDenseMatrix(sf(ii/2,z,-ds/2));bad[2,4]=s.Rational(1,10);bad[4,2]=s.Rational(1,10)
 ck('Hermitian instead of skew cross block breaks both costs',qp*bad*qp.conjugate().T!=s.eye(4) and qn*bad*qn.conjugate().T!=s.eye(4))
 ck('identity covariance is not a fixed-cost conserved solution',ms!=ms.conjugate().T and qp*qp.conjugate().T!=s.eye(4))
 # Old line Schur positivity interval is inherited exactly.
 tt=s.symbols('t',real=True);cl=sf(ii/2,z,-tt*ds);A=cl[:6,:6];B=cl[:6,6:]
 ck('old line positivity boundary recovered',s.simplify(cl[6:,6:]-B.conjugate().T*A.inv()*B-(1-tt)*(3*tt-1)*ii/2)==z)
 deps=['lab/process/lc-merge-family-preregistration-2026-12-21.json','lab/process/lc-predictive-merge-certificates.json','lab/process/lc-conserved-merge-certificates.json','tests/program-focus/joint_view_cover_probe.py','tests/program-focus/lc_merge_family_probe.py']
 return dict(outcome='ESTABLISHED',scope='SPECULATIVE full arbitrary complex covariance family on owned principal-only rank512 quotient; no lower-term or native transfer',checks=checks,check_count=len(checks),spinor_complex_dimension=128,D_eigenspace_dimensions=[64,64],real_affine_dimension=32768,parameter_dimensions={'X_Hermitian':16384,'A_Hermitian_commuting_D':8192,'K_skew_Hermitian_commuting_D':8192},small_model={'spinor_dimension':2,'unrestricted_real_variables':64,'constraint_rank':rank,'nullity':64-rank},positive_condition='Three-by-three Schur block >0, as displayed in owner; strictly positive locus relatively open and nonempty',sha256={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=run();p=ROOT/'lab/process/lc-merge-family-certificates.json'
 if a.write:p.write_text(json.dumps(r,indent=2)+'\n')
 if a.verify:assert json.loads(p.read_text())==r,'certificate drift'
 print(json.dumps({k:r[k]for k in ['outcome','check_count','real_affine_dimension','small_model']}))
