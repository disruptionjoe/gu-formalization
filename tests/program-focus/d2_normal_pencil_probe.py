"""Exact native Clifford parity controls for the formal normal Schur coefficient."""
from pathlib import Path
import ast,sys,json,hashlib
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,b):
 assert b,name
 checks.append(name)
source=ROOT/'tests/program-focus/boundary_admission_wave_probe.py';tree=ast.parse(source.read_text());fn=next(x for x in ast.walk(tree) if isinstance(x,ast.FunctionDef) and x.name=='block');ns={'s':s,'cmul':cmul};exec(compile(ast.Module(body=[fn],type_ignores=[]),str(source),'exec'),ns);block=ns['block']
eta=(-1,)+(1,)*9+(-1,)*4;records=[];counter=None
for tau in (0,1):
 trans=[j for j in range(14) if j!=tau]
 for p in range(14):
  S=sum(1<<j for j in trans[:p]);P,keys=block(14,eta,tau,S);d=P.rows
  Gamma=s.diag(*[(-1)**M.bit_count() for a,M in keys]);W=s.diag(*[eta[a]*cmul(M,M,eta)[0] for a,M in keys])
  nul=P.nullspace();ran=P.columnspace();U=s.Matrix.hstack(*(nul+ran));Pi=U*s.diag(*([1]*len(nul)+[0]*len(ran)))*U.inv();Q=s.eye(d)-Pi
  G=(P+Pi).inv()-Pi
  ck(f'odd native symbol tau{tau} size{p}',Gamma*P+P*Gamma==s.zeros(d))
  ck(f'even native trace tau{tau} size{p}',Gamma.T*W*Gamma==W)
  ck(f'native skew tau{tau} size{p}',P.T*W+W*P==s.zeros(d))
  ck(f'even kernel projection tau{tau} size{p}',Gamma*Pi==Pi*Gamma)
  ck(f'image inverse tau{tau} size{p}',P*G==G*P==Q and G*Pi==s.zeros(d))
  ck(f'odd image inverse tau{tau} size{p}',Gamma*G+G*Gamma==s.zeros(d))
  ids=[i for i,(a,M) in enumerate(keys) if M.bit_count()%2==0];B=s.eye(d)[:,ids];M=P*B;K=M.T*W*G*M
  ck(f'complete even-source degree5 zero tau{tau} size{p}',K==s.zeros(len(ids)))
  ck(f'reference-response direct formula tau{tau} size{p}',K==-B.T*W*P*B)
  if counter is None and P.rank():
   for i in range(d):
    for j in range(i+1,d):
     if (W*P)[i,j]:
      Bmix=s.eye(d)[:,[i,j]];Mm=P*Bmix;Km=Mm.T*W*G*Mm
      if Km!=s.zeros(2):counter={'normal':tau,'size':p,'columns':[list(keys[i]),list(keys[j])],'matrix':[[str(v)for v in Km.row(r)]for r in range(2)]};break
    if counter:break
  records.append({'normal':tau,'subset_size':p,'even_columns':len(ids),'image_dimension':len(ran),'fifth_order_zero':True})
ck('mixed-parity countercontrol exists',counter is not None)
C=s.Matrix([[s.Rational(v) for v in row]for row in counter['matrix']]);ck('skewness alone only zeros diagonal',C.T==-C and C[0,0]==C[1,1]==0 and C!=s.zeros(2))
# Exact 2x2 formal-inverse control, not native dynamics.
l,k=s.symbols('l k',nonzero=True);P=s.Matrix([[0,1],[-1,0]]);I=s.eye(2);Inv=(l*P+k*I).inv();B=s.Matrix([1,0]);M=l**3*P*B;N=-l**3*(P*B).T;eff=-N*Inv*M
ck('exact image inverse control',s.simplify((l*P+k*I)*Inv)==I)
ck('even-source effective scalar',s.simplify(eff[0]-k*l**6/(k*k+l*l))==0)
ck('degree5 limit zero',s.limit(eff[0]/l**5,l,s.oo)==0)
ck('degree4 need not vanish',s.limit(eff[0]/l**4,l,s.oo)==k)
Mmix=l**3*P;Nmix=-l**3*P.T;effmix=-Nmix*Inv*Mmix
ck('mixed-parity degree5 survives',effmix.applyfunc(lambda z:s.limit(z/l**5,l,s.oo))==-P)
# Pointwise even/odd trace identity makes any fixed scalar weighted integral zero.
y=s.symbols('y');Be=s.Matrix([[1,y],[0,0]]);zero=Be.T*P*Be
ck('variable even coefficient pointwise zero',zero==s.zeros(2))
ck('fixed weighted integration preserves zero',zero.applyfunc(lambda z:s.integrate((1+y*y)*z,(y,-1,1)))==s.zeros(2))
files=['lab/process/d2-normal-pencil-preregistration-2026-12-16.json','explorations/conditional-build/d2-reduced-symbol-2026-12-16.md','explorations/conditional-build/d2-principal-order-2026-12-13.md','explorations/conditional-build/d2-normal-kernel-2026-12-16.md','tests/program-focus/boundary_admission_wave_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/d2_normal_pencil_probe.py']
out={'outcome':'ESTABLISHED','check_count':len(checks),'checks':checks,'native_blocks':records,'mixed_parity_countercontrol':counter,'remaining_order4_control':str(eff[0]),'ceiling':'Formal normal leading coefficient only; no resolvent, full characteristic determinant, degree4 cancellation or physical reduction.','sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in files}}
p=ROOT/'lab/process/d2-normal-pencil-certificates.json'
if '--verify' in sys.argv:assert json.loads(p.read_text())==out
else:p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'checks; mixed parity',counter)
