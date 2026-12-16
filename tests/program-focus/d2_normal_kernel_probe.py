"""Exact graph similarity and zero-sem simplicity for the owned nonnull normal symbol."""
from pathlib import Path
import sys,ast,json,hashlib,math
sys.dont_write_bytecode=True
import sympy as s
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
# Reuse the exact owned Clifford block producer, without running its unrelated graph tests.
source=ROOT/'tests/program-focus/boundary_admission_wave_probe.py';tree=ast.parse(source.read_text());fn=next(n for n in ast.walk(tree)if isinstance(n,ast.FunctionDef)and n.name=='block');ns={'s':s,'cmul':cmul};exec(compile(ast.Module(body=[fn],type_ignores=[]),str(source),'exec'),ns);block=ns['block']
n=14;eta=[-1]+[1]*9+[-1]*4;rows=[]
for tau in [0,1]:
 trans=[i for i in range(n)if i!=tau];totalrank=0;totalnull=0
 for p in range(n):
  S=sum(1<<i for i in trans[:p]);P,keys=block(n,eta,tau,S)
  co=[]
  for eps in [0,1]:
   for b in trans:
    c,M=cmul(1<<b,S,eta)
    if eps:z,M=cmul(M,1<<tau,eta);c*=z
    assert keys[len(co)]==(b,M)
    co.append(c)
  Q=s.diag(*co);A=s.Matrix(13,13,lambda i,j:0 if i==j else -((-1)**p+(-1)**(int(bool(S&(1<<trans[i])))+int(bool(S&(1<<trans[j]))))))
  Z=s.zeros(13);F=Z.row_join(A).col_join((eta[tau]*A).row_join(Z));label=f'tau{tau}/p{p}'
  ck(label+' exact Clifford-to-graph similarity',Q.inv()*P*Q==F)
  ck(label+' graph symmetric',A==A.T)
  ck(label+' squared graph formula',F*F==s.diag(eta[tau]*A*A,eta[tau]*A*A))
  r=P.rank();ck(label+' no zero Jordan chain',(P*P).rank()==r)
  null=P.nullspace();ck(label+' direct sum kernel and image',s.Matrix.hstack(*(null+P.columnspace())).rank()==26)
  k=26-r;mult=math.comb(13,p);totalrank+=mult*r;totalnull+=mult*k
  rows.append({'normal':tau,'normal_sign':eta[tau],'subset_size':p,'rank':r,'zero_multiplicity':k,'multiplicity':mult})
 ck(f'tau{tau} inherited tangential rank',totalrank==122850)
 ck(f'tau{tau} inherited tangential nullity',totalnull==90142)
 ck(f'tau{tau} including normal oneform slot',totalrank+totalnull+2**14==14*2**14)
# Rank alone does not imply the new result.
N=s.Matrix([[0,1],[0,0]]);ck('nilpotent chain countercontrol',N.rank()==1 and (N*N).rank()==0)
# Range-compatible forcing and mass-only normal diagnostic, not native lower completion.
P=s.Matrix([[0,0,0],[0,0,2],[0,-2,0]]);Pi=s.diag(1,0,0);b=s.Matrix([[3,5],[7,11],[13,17]]);C=P*b
ck('kernel projection of compatible source',Pi*C==s.zeros(3,2))
ck('arbitrary source need not be compatible',Pi*b!=s.zeros(3,2))
k=s.symbols('k',nonzero=True);z=s.Matrix(s.symbols('z0:3'));zd=s.Matrix(s.symbols('v0:3'));f=s.Matrix(s.symbols('f0:3'))
ck('mass-only kernel projection is algebraic',Pi*(P*zd+k*z+C*s.Matrix(s.symbols('a0:2'))-f)==k*Pi*z-Pi*f)
files=['lab/process/d2-normal-kernel-preregistration-2026-12-16.json','tests/program-focus/boundary_admission_wave_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','explorations/conditional-build/d2-principal-order-2026-12-13.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','tests/program-focus/d2_normal_kernel_probe.py']
out={'status':'ESTABLISHED','zero_semisimple':True,'tangential_rank':122850,'tangential_kernel':90142,'including_normal_kernel':106526,'blocks':rows,'checks':checks,'check_count':len(checks),'proof':'In product basis P=[[0,A],[eta_tau A,0]] with real symmetric graph A. Therefore kerP²=kerP. Native C3=Kxi b2 implies W^-1C3=P b2 and its kernel projection vanishes.','scope':'Nonnull frozen normal principal operator only. No full Dirac constraints or adopted lower model.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest()for f in files}}
p=ROOT/'lab/process/d2-normal-kernel-certificates.json'
if '--verify' in sys.argv:assert json.loads(p.read_text())==out
else:p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'zero semisimple, total kernel106526 including normal slot')
