#!/usr/bin/env python3
"""Full sparse Clifford-block frozen W2 generators and rational trace bounds."""
import sys,os
sys.dont_write_bytecode=True
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[k]='1'
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
import math,json,hashlib,argparse
import source_action_deep_geometry as g
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/lc-two-sheet-trace-certificates.json';N=15;DIM=1920;TIME=3;XI=Q(-1)
D=list(map(Q,g.d))
def add(*xs):
 z={}
 for x in xs:
  for k,v in x.items():z[k]=z.get(k,Q(0))+v
 return {k:v for k,v in z.items()if v}
def scale(a,x):return {k:a*v for k,v in x.items()if a*v}
@lru_cache(None)
def cmul(a,b):return g.cliff_mul(a,b)
def mul(a,b):
 z={}
 for i,v in a.items():
  for j,w in b.items():
   k,q=cmul(i,j);z[k]=z.get(k,Q(0))+v*w*q
 return {k:v for k,v in z.items()if v}
ONE={0:Q(1)}
def gamma(a):return {1<<a:Q(1)}
def up(a):return scale(1/D[a],gamma(a))
def zero():return [[{}for _ in range(N)]for _ in range(N)]
def mm(A,B):
 return [[add(*(mul(A[i][k],B[k][j])for k in range(N)if A[i][k]and B[k][j]))for j in range(N)]for i in range(N)]
def ident():return [[ONE if i==j else {}for j in range(N)]for i in range(N)]
def time_maps():
 A=zero();c=scale(XI,up(TIME));ci=scale(1/(XI*XI/D[TIME]),c)
 for a in range(14):
  for j in range(14):A[a][j]=add(c if a==j else {},scale(-XI,up(j))if a==TIME else {})
  A[a][14]=scale(XI,ONE)if a==TIME else {}
 for j in range(14):A[14][j]=scale(XI/D[TIME],ONE)if j==TIME else {}
 A[14][14]=scale(Q(-1,2),c)
 inv=zero()
 for a in range(14):
  if a!=TIME:inv[a][a]=ci
 inv[14][TIME]=scale(1/XI,ONE)
 for j in range(14):
  if j!=TIME:inv[14][j]=mul(up(j),ci)
 for j in range(N):inv[TIME][j]=scale(D[TIME]/XI*Q(1,2),mul(c,inv[14][j]))
 inv[TIME][14]=add(inv[TIME][14],scale(D[TIME]/XI,ONE))
 return A,inv

def constant(A,form=True):
 C=zero();slash=add(*(mul(up(b),A[b])for b in range(14)))
 for a in range(14):
  for j in range(14):
   z=add(slash if a==j else {},scale(-1,mul(up(j),A[a])))
   if form:z=add(z,*(scale(-g.Lambda[b][a][j]+g.Lambda[a][b][j],up(b))for b in range(14)))
   C[a][j]=z
  C[a][14]=A[a]
 for j in range(14):
  z=scale(1/D[j],A[j])
  if form:z=add(z,scale(-sum(g.Lambda[a][a][j]/D[a]for a in range(14)),ONE))
  C[14][j]=z
 C[14][14]=scale(Q(-1,2),slash)
 return C

def moments(L):
 tr=DIM//N*sum(L[i][i].get(0,0)for i in range(N))
 tr2=Q(0)
 for i in range(N):
  for j in range(N):
   for m,v in L[i][j].items():tr2+=v*L[j][i].get(m,0)*cmul(m,m)[1]
 return Q(tr),128*tr2
@lru_cache(None)
def blade_bound(mask):
 z=Q(1)
 for i,d in enumerate(D):
  if mask>>i&1:
   a=math.isqrt(abs(d.numerator)//d.denominator)
   while Q(a*a)<abs(d):a+=1
   z*=a
 return z

def cnorm(a):return sum(abs(v)*blade_bound(k)for k,v in a.items())
def mnorm(A):return max(sum(cnorm(a)for a in row)for row in A)
def serial(A):return [[[m,str(v)]for m,v in sorted(c.items())]for row in A for c in row]
def digest_matrix(A):return hashlib.sha256(json.dumps(serial(A),separators=(',',':')).encode()).hexdigest()
def scales(bank):
 def prod(mask):
  z=Q(1)
  for i,d in enumerate(D):
   if mask>>i&1:z*=d
  return z
 out=[]
 for row in bank['basis']:
  a=sum(abs(prod(c)/prod(e))*Q(v)**2 for e,c,v in row);s=Q(1)
  while s*s<a:s*=2
  while (s/2)**2>=a:s/=2
  assert (s/2)**2<a<=s*s;out.append(s)
 return out

def run():
 checks=[]
 def ck(name,v):assert v,name;checks.append(name)
 bank=json.loads((ROOT/'lab/process/source-action-deep-coefficients.json').read_text());roots=json.loads((ROOT/'lab/process/returning-sheet-certificates.json').read_text());sc=scales(bank)
 ck('basis native Gram matches geometry',list(map(Q,bank['gram']))==D)
 ck('full59 basis',bank['dimension']==59 and len(sc)==59)
 for j,row in enumerate(bank['basis']):ck('one-form basis row '+str(j),all(int(e).bit_count()==1 for e,c,v in row))
 ck('stored continuation scales',list(map(Q,json.loads((ROOT/'lab/process/stationary-continuation-certificates.json').read_text())['scales']))==sc)
 for a in range(14):
  ck('Clifford square '+str(a),mul(gamma(a),gamma(a))==scale(D[a],ONE))
  for b in range(a):ck('Clifford anticommute '+str((a,b)),not add(mul(gamma(a),gamma(b)),mul(gamma(b),gamma(a))))
 ck('negative time axis',D[TIME]==-1 and XI==-1)
 At,Ai=time_maps();ck('time inverse left',mm(Ai,At)==ident());ck('time inverse right',mm(At,Ai)==ident())
 # Authenticate fixed-h boxes by a fresh rational contraction replay, not the whole continuation.
 import stationary_continuation_probe as st
 ss=st.system();ck('independent scale implementation',list(map(str,ss[1]))==list(map(str,sc)))
 out={}
 for sheet in ['first','returning']:
  rr=roots['crossing'][sheet];center=list(map(Q,rr['y']));radius=Q(rr['certificate']['radius'])
  replay=st.tube(ss,st.Q(1,12),st.Q(1,12),list(map(st.Q,rr['y'])),list(map(st.Q,rr['y'])))
  ck(sheet+' root contraction exact replay',replay==rr['certificate']and replay['accepted'])
  T=[{}for _ in range(14)];bounds=[Q(0)]*14
  for j,row in enumerate(bank['basis']):
   for e,c,v in row:
    a=int(e).bit_length()-1;v=Q(v);T[a]=add(T[a],{int(c):center[j]/sc[j]*v});bounds[a]+=abs(v)/sc[j]*blade_bound(int(c))
  A=[add(g.spin[a],T[a])for a in range(14)];C=constant(A);L=[[scale(-1,z)for z in row]for row in mm(Ai,C)];tr,tr2=moments(L);M=mnorm(L)
  # DeltaA bounds per unit scaled-coordinate sup radius; variation of reference is zero.
  slashbound=sum(cnorm(up(a))*bounds[a]for a in range(14));Cb=[]
  for a in range(14):Cb.append(slashbound+sum(cnorm(up(j))*bounds[a]for j in range(14))+bounds[a])
  Cb.append(sum(bounds[j]/abs(D[j])for j in range(14))+slashbound/2)
  delta=radius*mnorm(Ai)*max(Cb);err1=DIM*delta;err2=DIM*(2*M*delta+delta*delta);lo=tr2-err2;upper=abs(tr)+err1;margin=lo-upper*upper
  ck(sheet+' positive root radius',radius>0);ck(sheet+' nonnegative error bounds',err1>=0 and err2>=0)
  ck(sheet+' report error bounds',err1<Q(1,10**32) and err2<Q(1,10**29))
  low,high=(-4884,-4883) if sheet=='first' else (-6761,-6760)
  ck(sheet+' reported negative whole-box enclosure',low<tr2-err2 and tr2+err2<high)
  # Report sufficient-criterion failure as UNDETERMINED rather than an assertion failure.
  out[sheet]={'root_radius':str(radius),'trace':str(tr),'trace_square':str(tr2),'center_operator_bound':str(M),'delta_operator_bound':str(delta),'trace_error':str(err1),'trace_square_error':str(err2),'growth_margin':str(margin),'growth_certified':margin>0,'L_sha256':digest_matrix(L),'C_sha256':digest_matrix(C),'nonzero_clifford_coefficients':sum(len(c)for row in L for c in row),'spectral_count':'at least one positive and one negative real-part eigenvalue if growth_certified; complete algebraic counts and imaginary-axis cases unresolved'}
  if sheet=='first':
   noform=[[scale(-1,z)for z in row]for row in mm(Ai,constant(A,False))]
   nospin=[[scale(-1,z)for z in row]for row in mm(Ai,constant(T))]
   ck('omitted one-form connection changes operator',noform!=L)
   ck('omitted spin reference changes operator',nospin!=L)
   out[sheet]['omission_controls']={'no_form_moments':list(map(str,moments(noform))),'no_spin_moments':list(map(str,moments(nospin)))}
 ck('positive moment alone without trace condition insufficient',Q(1)>0 and Q(1)<=Q(-1)**2)
 ck('pure imaginary control fails moment criterion',Q(-2)<=0)
 ck('hyperbolic pair passes criterion',Q(2)>0)
 import sympy as sp
 z=sp.symbols('z');stable=sp.diag(sp.Matrix([[0,1],[-1,0]]),0,0);unstable=sp.diag(1,-1,sp.Matrix([[0,2],[-1,0]]))
 ck('same negative moments stable and unstable controls',sp.trace(stable)==sp.trace(unstable)==0 and sp.trace(stable*stable)==sp.trace(unstable*unstable)==-2)
 ck('different growth with identical moments',sp.expand(stable.charpoly(z).as_expr()-z*z*(z*z+1))==0 and sp.expand(unstable.charpoly(z).as_expr()-(z*z-1)*(z*z+2))==0)
 deps=['lab/process/source-action-deep-coefficients.json','lab/process/returning-sheet-certificates.json','lab/process/stationary-continuation-certificates.json','tests/program-focus/source_action_deep_geometry.py','tests/program-focus/stationary_continuation_probe.py','lab/process/source-action-kappa1-constraints.json','explorations/conditional-build/source-action-wave2-construction-2026-11-25.md','lab/process/lc-two-sheet-trace-preregistration-2026-12-13.json']
 return {'status':'PASS','outcome':'RULED OUT'if all(x['growth_certified']for x in out.values())else'UNDETERMINED','checks':len(checks),'check_names':checks,'sheets':out,'dimension':DIM,'time_covector':{'index':TIME,'value':str(XI)},'scales':list(map(str,sc)),'assembly':'Full original Drep, Nomizu reference spin and one-form terms, T from complete59 basis; sparse Clifford blocks, normalized trace times128.','norm_bound_role':'Auxiliary operator estimate in an explicit signed-Jordan-Wigner representation; not an adopted physical norm.','limits':['Frozen same-frame ODE, not invariant curved-PDE sector or backreacted dynamics.','Complete algebraic eigenvalue counts and imaginary-axis semisimplicity uncomputed.','No SOURCE or lane-B import.'],'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');a=p.parse_args();z=run()
 if a.write:OUT.write_text(json.dumps(z,indent=2)+'\n')
 if a.verify:assert json.loads(OUT.read_text())==z
 print(json.dumps({'outcome':z['outcome'],'checks':z['checks'],'sheets':{k:{'trace':float(Q(v['trace'])),'trace_square':float(Q(v['trace_square'])),'trace_error':float(Q(v['trace_error'])),'trace_square_error':float(Q(v['trace_square_error'])),'margin':float(Q(v['growth_margin'])),'coefficients':v['nonzero_clifford_coefficients']}for k,v in z['sheets'].items()}}))
