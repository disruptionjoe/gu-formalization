#!/usr/bin/env python3
"""Formal first-variation controls; no missing GU metric vertex is assigned."""
from pathlib import Path
import sympy as s
import itertools,json,hashlib,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'lab/process/metric-vertex-certificates.json'
checks=[]
def ck(name,v):
 assert v,name
 checks.append(name)
def sign(seq):return (-1)**sum(seq[i]>seq[j]for i in range(len(seq))for j in range(i+1,len(seq)))
def star(g,k):
 n=g.rows;I=list(itertools.combinations(range(n),k));J=list(itertools.combinations(range(n),n-k));inv=g.inv();vol=s.sqrt(-g.det());M=s.zeros(len(J),len(I))
 for a,ii in enumerate(I):
  for jj in I:
   comp=tuple(i for i in range(n)if i not in jj)
   M[J.index(comp),a]=sign(jj+comp)*vol*inv.extract(jj,ii).det()
 return M

def induced(H,k):
 I=list(itertools.combinations(range(H.rows),k));M=s.zeros(len(I))
 for col,ii in enumerate(I):
  for a,old in enumerate(ii):
   for j in range(H.rows):
    out=list(ii);out[a]=j
    if len(set(out))==len(out):M[I.index(tuple(sorted(out))),col]+=sign(out)*H[old,j]
 return M

def run():
 t=s.symbols('t',real=True);hodge=[]
 for n in [3,4]:
  g=s.diag(-1,*([1]*(n-1)));h=s.diag(*range(1,n+1));h[0,1]=h[1,0]=s.Rational(1,3);h[1,2]=h[2,1]=s.Rational(2,5);H=g.inv()*h
  for k in range(n+1):
   st=star(g+t*h,k);delta=st.diff(t).subs(t,0);X=s.trace(H)/2*s.eye(s.binomial(n,k))-induced(H,k)
   ck(f'Hodge variation Lorentz{n} degree{k}',s.simplify(delta-star(g,k)*X)==s.zeros(*delta.shape))
   ck(f'conformal Hodge weight {n}:{k}',induced(2*s.eye(n),k)==2*k*s.eye(s.binomial(n,k)))
   hodge.append({'n':n,'k':k,'conformal_weight':n-2*k})
 # Formal adjoint matrix control, indefinite and noncommuting Gram variations.
 G0=s.diag(-1,1);G1=s.diag(-1,1,1);H0=s.Matrix([[2,1],[1,3]]);H1=s.Matrix([[1,2,0],[2,3,1],[0,1,4]]);d=s.Matrix([[1,2],[3,4],[5,6]])
 ds=G0.inv()*d.T*G1;dst=(G0+t*H0).inv()*d.T*(G1+t*H1)
 ck('formal adjoint variation with both Gram terms',s.simplify(dst.diff(t).subs(t,0)-ds*G1.inv()*H1+G0.inv()*H0*ds)==s.zeros(2,3))
 # Source eq9.16 formal block grammar: lower starred bars are separate typed operators.
 names=['S','a','b','c','e','d','ba','bb','bc','be','ds'];v=s.symbols(' '.join(names),commutative=False);dv=s.symbols(' '.join('dot_'+n for n in names),commutative=False);S,a,b,c,e,d,ba,bb,bc,be,ds=v
 K=s.Matrix([[S*a,S*(d+b),a,d+b],[S*(d+c),S*e,d+c,e],[-ba,-ds-bb,0,0],[-ds-bc,-be,0,0]])
 f=dict(zip(v,[x+t*y for x,y in zip(v,dv)]));dK=K.xreplace(f).diff(t).subs(t,0).applyfunc(s.expand);dotS,da,db,dc,de,dd,dba,dbb,dbc,dbe,dds=dv
 expected=s.Matrix([[dotS*a+S*da,dotS*(d+b)+S*(dd+db),da,dd+db],[dotS*(d+c)+S*(dd+dc),dotS*e+S*de,dd+dc,de],[-dba,-dds-dbb,0,0],[-dds-dbc,-dbe,0,0]])
 for i in range(4):
  for j in range(4):ck(f'source block derivative {i+1}{j+1}',s.expand(dK[i,j]-expected[i,j])==0)
 # Tangent to left/right reidentifications and on-shell restriction; finite diagnostic only.
 D=s.diag(0,0,1,2);cols=[]
 for side in ['left','right']:
  for i in range(4):
   for j in range(4):
    E=s.zeros(4);E[i,j]=1;W=E*D if side=='left'else D*E;cols.append(s.Matrix(16,1,list(W)))
 T=s.Matrix.hstack(*cols);ck('factorization tangent rank12',T.rank()==12)
 ck('all factorization tangents vanish on two-sided kernel',all(T[4*i+j,k]==0 for i in range(2)for j in range(2)for k in range(32)))
 V=s.diag(1,0,0,0);ck('same frozen operator does not fix intrinsic jet',s.Matrix.hstack(T,s.Matrix(16,1,list(V))).rank()==13)
 ck('finite intrinsic quotient dimension4',16-T.rank()==4)
 # Time-dependent field frame gives a bulk total derivative, not a zero endpoint.
 L=s.diag(s.Rational(1,2),-s.Rational(1,2));U=s.diag(s.exp(t/2),s.exp(-t/2));X=s.Matrix([[t,t],[1,-t]]);eta=s.symbols('eta');F=s.eye(2)+eta*X;Lt=F.inv()*L*F-F.inv()*F.diff(t)
 dL=Lt.diff(eta).subs(eta,0);Vframe=-dL
 ck('time dependent field-frame jet',s.simplify(Vframe-X.diff(t)-X*L+L*X)==s.zeros(2))
 Q=U.inv()*X*U;J=U.inv()*Vframe*U
 ck('dual frame insertion is exact derivative',s.simplify(J-Q.diff(t))==s.zeros(2))
 b=s.symbols('b',positive=True);Int=J.applyfunc(lambda z:s.integrate(z,(t,0,b)));end=Q.subs(t,b)-Q.subs(t,0)
 ck('retained endpoint term',s.simplify(Int-end)==s.zeros(2))
 ck('endpoint term can be nonzero',end[0,0]==b)
 ck('CTP generator insertion has opposite endpoint',s.simplify(U.inv()*dL*U+Q.diff(t))==s.zeros(2) and -end[0,0]==-b)
 # Density-left multiplication vanishes only on shell; generic V does not.
 r1,r2=s.symbols('r1 r2');u=s.Matrix([r1,r2,0,0]);B=s.Matrix([[1,2,3,4]]);R=s.ones(4)
 ck('left density factor on shell',B*R*D*u==s.zeros(1,1))
 ck('intrinsic jet can contribute on shell',(B*V*u)[0]==r1)
 return {'status':'PASS','checks':len(checks),'check_names':checks,'hodge_controls':hodge,'source_block_derivative':[[str(dK[i,j])for j in range(4)]for i in range(4)],'finite_tangent_rank':12,'finite_quotient_dimension':4,'endpoint_control':str(end),'native_vertex_status':'UNDETERMINED: source grammar and fixed completed coefficients do not supply common metric family/domain','scope':'Generic exact differential/algebra controls and differentiated source grammar, not native stress or a GU freedom count.'}
if __name__=='__main__':
 result=run();result['producer_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();result['source_extraction_sha256']=hashlib.sha256((ROOT/'lab/sources/gu-2021-draft-s9-fermionic-operator-extraction-2026-08-04.md').read_bytes()).hexdigest()
 if '--verify'in sys.argv:assert json.loads(OUT.read_text())==result
 else:OUT.write_text(json.dumps(result,indent=2)+'\n')
 print('PASS',result['checks'])
