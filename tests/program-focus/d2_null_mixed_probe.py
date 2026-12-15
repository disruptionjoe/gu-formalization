"""Native mixed Euler contraction at one fixed null-coefficient metric."""
from pathlib import Path
import sys,json,hashlib
sys.dont_write_bytecode=True
import sympy as s
from fractions import Fraction as Q
from itertools import combinations
import d2_principal_order_probe as n
import d2_cone_decision_probe as cone
from shiab_graded_derivation_probe import prod,add,scale,wedge
ROOT=Path(__file__).resolve().parents[2];FULL=(1<<14)-1;checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
def frame(y):
 # Rational indefinite Gram-Schmidt, fixed coordinate order. All pivots checked nonzero.
 vs=[]
 for i in range(4):
  v=s.eye(4)[:,i]
  for q in vs:v-=q*((q.T*y*v)[0]/(q.T*y*q)[0])
  assert (v.T*y*v)[0]!=0
  vs.append(v)
 L=s.Matrix.hstack(*vs);D=L.T*y*L;Li=L.inv();cols=[]
 for z in [(1,-1,0,0),(1,1,-2,0),(1,1,1,-3),(1,1,1,1)]:
  H=s.diag(*[D[i,i]*z[i]for i in range(4)]);h=Li.T*H*Li;cols.append(s.Matrix([h[i,j]for i,j in n.PAIRS]))
 for i,j in [(i,j)for i,j in n.PAIRS if i!=j]:
  H=s.zeros(4);H[i,j]=H[j,i]=1;h=Li.T*H*Li;cols.append(s.Matrix([h[i,j]for i,j in n.PAIRS]))
 return s.diag(L,s.Matrix.hstack(*cols))
def mixed(p,xi,y,P):
 K,G=n.geometry(y);om,*_=n.native(p,xi,y,K,G);mi=P.T*G*P;assert mi.is_diagonal();m=list(mi.diagonal());Pi=P.inv();b={}
 for a in range(14):
  wa=Pi*sum((P[I,a]*om[I]for I in range(14)),s.zeros(14))*P;low=mi*wa
  assert low+low.T==s.zeros(14)
  for i,j in combinations(range(14),2):
   c=low[i,j]/(2*m[i]*m[j])
   if c:b[(1<<a,(1<<i)|(1<<j))]=Q(c)
 H={}
 for inds in combinations(range(14),3):
  mask=sum(1<<i for i in inds);comp=FULL^mask;co,_=wedge(mask,comp)
  for i in inds:co/=m[i]
  H[(comp,mask)]=Q(co)
 xx=P.T*s.Matrix(list(xi)+[0]*10);xf={(1<<i,0):Q(xx[i])for i in range(14)if xx[i]};curv=prod(xf,b,m)
 res=scale(add(prod(H,curv,m),prod(curv,H,m)),-1)
 return res,m,b,H,curv
xi=(1,0,0,0);w=s.Matrix([1,1,0,0]);y=n.ETA+w*w.T/16;P=frame(y)
ck('fixed point Lorentz inertia',cone.signature([[Q(z)for z in row]for row in y.tolist()])==(3,1))
X=y.inv()*n.ETA;tau=s.trace(X)/4;A=X/tau-s.eye(4);ck('inside certified tube',tau>0 and sum(z*z for z in A)<s.Rational(1,16))
rows=[];ms=[]
for p in n.BASIS:
 r,m,*_=mixed(p,xi,y,P);rows.append(r);ms=m
keys=sorted(set().union(*(set(r)for r in rows)));M=s.Matrix([[r.get(k,0)for r in rows]for k in keys]);rank=M.rank();piv=M.rref()[1];rowpiv=M[:,list(piv)].T.rref()[1];minor=M.extract(list(rowpiv),list(piv)).det()
gauge=s.Matrix.hstack(*[s.Matrix([xi[i]*int(j==a)+xi[j]*int(i==a)for i,j in n.PAIRS])for a in range(4)])
ck('four gauge symbol directions',gauge.rank()==4 and M*gauge==s.zeros(M.rows,4))
ck('exact rank minor',minor!=0 and len(piv)==rank)
ck('mixed output grade one',all(c.bit_count()==1 for _,c in keys))
ck('nonnull mixed output',rank>0)
# Full leading metric4 coefficient, not merely its invariant projection.
f=cone.Form([[Q(z)for z in row]for row in y.tolist()]);curvs=[cone.riem_from_C(cone.C_basis(i))for i in range(20)];As=[f.A(r)for r in curvs]
ck('all210 full leading coefficient entries zero',all(f.bil(As[i],As[j])==0 for i in range(20)for j in range(i,20)))
# Generalized frame reduces exactly to inherited diagonal convention, all ten amplitudes.
for name,yy in [('section',n.ETA),('diagonal',s.diag(-2,3,5,7))]:
 PP=frame(yy)
 for j,p in enumerate(n.BASIS):
  got,*_=mixed(p,xi,yy,PP);ref,*_=n.mixed_native_symbol(p,xi,yy)
  ck(name+' inherited normalization '+str(j),got==ref)
  if name=='section':ck('section zero '+str(j),not got)
# Rescale one orthogonal frame leg; vanishing and rank unchanged (volume convention factored out).
P2=P*s.diag(2,*([1]*13));rows2=[mixed(p,xi,y,P2)[0]for p in n.BASIS];keys2=sorted(set().union(*(set(r)for r in rows2)));M2=s.Matrix([[r.get(k,0)for r in rows2]for k in keys2]);ck('rational frame rescaling preserves rank',M2.rank()==rank)
for j,(r1,r2) in enumerate(zip(rows,rows2)):
 expected={k:v*Q(2)**(int(bool(k[0]&1))-int(bool(k[1]&1))-1) for k,v in r1.items()}
 ck('componentwise frame rescaling '+str(j),r2==expected)
res,m,b,H,curv=mixed(n.BASIS[n.PAIRS.index((1,1))],xi,y,P)
ck('fixed p11 witness nonzero',bool(res));ck('Riemann commutator is wrong Euler row',not add(prod(H,curv,m),scale(prod(curv,H,m),-1)))
r2,*_=mixed(n.BASIS[n.PAIRS.index((1,1))],(2,0,0,0),y,P);ck('cubic covector scaling',r2=={k:8*v for k,v in res.items()})
# Select first nonzero output of the predeclared p11 test for an exact dual pairing.
k=sorted(res)[0];form,cl=k;test={(FULL^form,cl):Q(1)};pair=prod(test,res,m).get((FULL,0),Q());ck('nonzero real grade1 dual pairing',pair!=0)
ck('certified rank six',rank==6)
ck('certified minor value',minor==-s.Rational(4913,322486272000000000))
ck('certified p11 pairing value',pair==Q(1,480))
deps=['lab/process/d2-null-mixed-preregistration-2026-12-15.json','tests/program-focus/d2_principal_order_probe.py','tests/program-focus/d2_cone_decision_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/d2_null_mixed_probe.py']
out={'status':'ESTABLISHED','rank':rank,'kernel_dimension':10-rank,'minor':str(minor),'minor_rows':list(rowpiv),'minor_cols':list(piv),'output_keys':[list(k)for k in keys],'matrix':[[str(z)for z in row]for row in M.tolist()],'frame':[[str(z)for z in row]for row in P.tolist()],'frame_metric':list(map(str,ms)),'p11_dual_test':[list(k),str(pair)],'p11_output':[[a,b,str(c)]for(a,b),c in sorted(res.items())],'tube_norm_squared':str(sum(z*z for z in A)),'checks':checks,'check_count':len(checks),'sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in deps},'ceiling':'Pointwise primitive symbol; no integrated/domain/canonical/physical mode conclusion.'}
dest=ROOT/'lab/process/d2-null-mixed-certificates.json'
if '--verify' in sys.argv:assert json.loads(dest.read_text())==out,'certificate mismatch'
else:dest.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'rank',rank,'minor',minor,'pair',pair)
