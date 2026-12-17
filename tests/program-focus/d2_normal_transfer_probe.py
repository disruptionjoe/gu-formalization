"""Exact general-normal controls for D2 H=-B/8; analytic proof lives in the owner.
No full-action, finite-coupling or null-normal assertion is made.
"""
from pathlib import Path
import ast,sys,json,hashlib
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import sympy as s
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
import d2_principal_order_probe as n
import d2_cone_decision_probe as cone
from shiab_graded_derivation_probe import cmul
checks=[]
def ck(name,ok):
 assert ok,name
 checks.append(name)
# Load only the inherited pure projector functions, never its executable census.
p=ROOT/'tests/program-focus/d2_fourth_normal_probe.py'
tr=ast.parse(p.read_text())
exec(compile(ast.Module(body=[x for x in tr.body if isinstance(x,ast.FunctionDef) and x.name in ['clean','block','project_and_act','pair']],type_ignores=[]),str(p),'exec'),globals())

def frame(y,xi):
 vs=[y.inv()*s.Matrix(xi)]
 ck('normal nonnull',(vs[0].T*y*vs[0])[0]!=0)
 candidates=[s.eye(4)[:,i]for i in range(4)]+[s.eye(4)[:,i]+s.eye(4)[:,j]for i,j in combinations(range(4),2)]
 for v in candidates:
  if len(vs)==4:break
  for q in vs:v-=q*((q.T*y*v)[0]/(q.T*y*q)[0])
  if (v.T*y*v)[0]!=0:vs.append(v)
 ck('complete orthogonal base frame',len(vs)==4)
 L=s.Matrix.hstack(*vs);D=L.T*y*L;Li=L.inv();cols=[]
 for z in [(1,-1,0,0),(1,1,-2,0),(1,1,1,-3),(1,1,1,1)]:
  h=Li.T*s.diag(*[D[i,i]*z[i]for i in range(4)])*Li
  cols.append(s.Matrix([h[i,j]for i,j in n.PAIRS]))
 for i,j in [(i,j)for i,j in n.PAIRS if i!=j]:
  H=s.zeros(4);H[i,j]=H[j,i]=1;h=Li.T*H*Li
  cols.append(s.Matrix([h[i,j]for i,j in n.PAIRS]))
 P=s.diag(L,s.Matrix.hstack(*cols));K,G=n.geometry(y);diag=P.T*G*P
 ck('full orthogonal frame',diag.is_diagonal() and diag.det()!=0)
 xx=P.T*s.Matrix(list(xi)+[0]*10)
 ck('normal aligned',all(xx[i]==0 for i in range(1,14)))
 return P,K,G,tuple(diag.diagonal())

def source(p,xi,y,P,K,G,m):
 om,*_=n.native(p,xi,y,K,G);Pi=P.inv();mi=s.diag(*m);b={}
 for a in range(14):
  low=mi*Pi*sum((P[I,a]*om[I]for I in range(14)),s.zeros(14))*P
  assert low+low.T==s.zeros(14)
  for i,j in combinations(range(14),2):
   c=low[i,j]/(2*m[i]*m[j])
   if c:b[a,(1<<i)|(1<<j)]=c
 return b

def run():
 w=s.Matrix([1,1,0,0]);off=s.Matrix([[-2,1,0,0],[1,3,0,0],[0,0,5,0],[0,0,0,7]])
 cases=[('off-axis',off,(1,0,0,0)),('off-oblique',off,(1,1,0,0)),('section',n.ETA,(1,0,0,0)),('diagonal',s.diag(-2,3,5,7),(1,0,0,0)),('null-rank-one',n.ETA+w*w.T/16,(1,0,0,0))]
 rows=[]
 for name,y,xi in cases:
  P,K,G,m=frame(y,xi);bs=[source(p,xi,y,P,K,G,m)for p in n.BASIS];qs=[project_and_act(b,m,0)[0]for b in bs]
  ck(name+' transverse image',all(q=={k:v for k,v in b.items()if k[0]!=0}for q,b in zip(qs,bs)))
  H=s.Matrix(10,10,lambda i,j:pair(bs[i],qs[j],m))
  form=cone.Form(y.tolist());As=[form.A(cone.lin_curv(p.tolist(),xi))for p in n.BASIS]
  B=s.Matrix(10,10,lambda i,j:form.bil(As[i],As[j]))
  ck(name+' complete bilinear identity',H==-B/8)
  ck(name+' symmetry',H==H.T)
  rows.append(dict(name=name,y=[[str(v)for v in row]for row in y.tolist()],xi=list(xi),normal_squared=str((s.Matrix(xi).T*y.inv()*s.Matrix(xi))[0]),H=[[str(v)for v in row]for row in H.tolist()],B=[[str(v)for v in row]for row in B.tolist()],rank=H.rank()))
 # Universal symbolic three-leg Gram; nonzero formal metric entries.
 m0,mj,ma=s.symbols('m0 mj ma',nonzero=True)
 gram=(-m0*ma)/(16*m0**2*mj)+(-m0*mj)*ma**2/(16*m0**2*mj**2*ma)
 ck('symbolic pair Gram',s.cancel(gram+ma/(8*m0*mj))==0)
 # Test all abstract transverse pairs and explicit range preimages on the oblique frame.
 P,K,G,m=frame(off,(1,1,0,0))
 for j in range(1,4):
  for a in range(4,14):
   b={(j,1|(1<<a)):1/(4*m[0]),(a,1|(1<<j)):m[a]/(4*m[0]*m[j])}
   x={(j,1<<a):-s.Rational(1,8),(a,1<<j):-m[a]/(8*m[j])}
   _,px=project_and_act(x,m,0)
   ck('range preimage '+str((j,a)),px==b)
 hh=s.Matrix(rows[0]['H']);bb=s.Matrix(rows[0]['B'])
 ck('wrong sign rejected',hh!=bb/8)
 ck('omitting factor8 rejected',hh!=-bb)
 rejected=False
 try:frame(n.ETA,(1,1,0,0))
 except AssertionError as err:rejected=str(err)=='normal nonnull'
 ck('null-normal control rejected',rejected)
 deps=['tests/program-focus/d2_fourth_normal_probe.py','tests/program-focus/d2_principal_order_probe.py','tests/program-focus/d2_cone_decision_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','lab/process/d2-normal-transfer-preregistration-2026-12-17.json']
 return dict(outcome='ESTABLISHED',basis_revision='2c8b83a1f29a6c3d1918d3c2a531517c1598d1f9',statement='H_y,xi=-B_y,xi/8 for nonnull base normals; universal proof in owner, finite controls here.',controls=rows,checks=checks,check_count=len(checks),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':
 result=run();out=ROOT/'lab/process/d2-normal-transfer-certificates.json'
 if '--write' in sys.argv:out.write_text(json.dumps(result,indent=2)+'\n')
 if '--verify' in sys.argv:assert json.loads(out.read_text())==result
 print('PASS',result['check_count'],'exact checks',[(x['name'],x['rank'])for x in result['controls']])
