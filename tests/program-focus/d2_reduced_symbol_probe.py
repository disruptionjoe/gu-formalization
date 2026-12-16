"""Exact D2 kernel Schur-symbol controls; sparse Clifford basis, no full matrix."""
from pathlib import Path
import ast,sys,json,hashlib
from functools import lru_cache
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,ok):
    assert ok,name
    checks.append(name)
source=ROOT/'tests/program-focus/boundary_admission_wave_probe.py'
fn=next(x for x in ast.walk(ast.parse(source.read_text())) if isinstance(x,ast.FunctionDef) and x.name=='block')
ns={'s':s,'cmul':cmul};exec(compile(ast.Module(body=[fn],type_ignores=[]),str(source),'exec'),ns);block=ns['block']
n=14;eta=(-1,)+(1,)*9+(-1,)*4
@lru_cache(None)
def cp(u,v):return cmul(u,v,eta)
def act(j,w):
    out={}
    for (b,M),v in w.items():
        if b==j:continue
        for a in range(n):
            if a in (b,j):continue
            c,g=cp(1<<a,1<<j);d,g=cp(g,1<<b)
            u,N=cp(g,M);uu,NN=cp(M,g);assert N==NN
            z=-eta[j]*eta[b]*c*d*(u+uu)*v
            if z:out[a,N]=out.get((a,N),0)+z
    return {k:s.simplify(v) for k,v in out.items() if v}
@lru_cache(None)
def info(tau,S):
    P,keys=block(n,eta,tau,S);N=P.nullspace();R=P.columnspace();U=s.Matrix.hstack(*(N+R));D=s.diag(*([1]*len(N)+[0]*len(R)));Pi=U*D*U.inv()
    ck(f'projector tau{tau} S{S}',Pi*Pi==Pi and P*Pi==s.zeros(P.rows) and Pi*P==s.zeros(P.rows))
    W=s.diag(*[eta[a]*cp(M,M)[0] for a,M in keys])
    ck(f'native mass skew tau{tau} S{S}',W*P+P.T*W==s.zeros(P.rows))
    ck(f'native projector dual tau{tau} S{S}',Pi.T*W==W*Pi)
    return keys,{k:i for i,k in enumerate(keys)},Pi

def proj(tau,w):
    out={k:v for k,v in w.items() if k[0]==tau};groups={}
    for (a,M),v in w.items():
        if a==tau:continue
        S=(M^(1<<a))&~(1<<tau);keys,idx,Pi=info(tau,S)
        groups.setdefault(S,s.zeros(len(keys),1))[idx[a,M]]+=v
    for S,col in groups.items():
        keys,idx,Pi=info(tau,S);z=Pi*col
        out.update({keys[i]:z[i] for i in range(len(keys)) if z[i]})
    return out

def serial(w):return [[a,M,str(v)] for (a,M),v in sorted(w.items()) if v]
rows=[]
# Fixed input enumeration, stop at first witness for each normal sign.
for tau,j in ((0,1),(1,2)):
    found=None
    for b in range(n):
        for M in [0]+[1<<i for i in range(n)]:
            r=act(tau,{(b,M):s.Integer(1)})
            if not r:continue
            q=proj(tau,act(j,r));z=act(j,q)
            if z:
                found=(b,M,r,q,z);break
        if found:break
    ck('native induced quadratic witness normal'+str(tau),found is not None)
    b,M,r,q,z=found
    ck('input in normal image'+str(tau),not proj(tau,r))
    ck('compressed derivative zero'+str(tau),not proj(tau,act(j,q)))
    ck('quadratic output in image'+str(tau),not proj(tau,z))
    ck('normal-left correction zero'+str(tau),not act(tau,q))
    ck('normal-right correction zero'+str(tau),not proj(tau,act(tau,r)))
    rows.append({'normal':tau,'tangent':j,'seed':[b,M],'input_r':serial(r),'kernel_intermediate':serial(q),'Pj_Pi_Pj_r':serial(z)})
# Exact differential substitution with variable coefficients and sources.
x=s.symbols('x',real=True);u=s.Function('r')(x);p=s.Function('p')(x);f=s.Function('f')(x)
C=1+x*x;D=lambda z:s.diff(z,x)+x*z;B=lambda z:2*s.diff(z,x)+(1+x)*z
A=lambda z:s.diff(z,x)+3*z;M=lambda z:s.diff(z,x,3)+z
N=lambda z:s.diff(z,x,3)+2*z;H=lambda z:s.diff(z,x,4)
q=(f-D(u)-M(p))/C
ck('kernel row reconstruction',s.simplify(C*q+D(u)+M(p)-f)==0)
S=A(u)-B(D(u)/C);T=M(p)-B(M(p)/C)
ck('image differential Schur identity',s.simplify(A(u)+B(q)+M(p)-(S+T+B(f/C)))==0)
ck('metric differential Schur identity',s.simplify(H(p)+N(u)+N(q)-(H(p)-N(M(p)/C)+N(u)-N(D(u)/C)+N(f/C)))==0)
ck('inverse derivative cannot be frozen',s.simplify(s.diff(f/C,x)-s.diff(f,x)/C)!=0)
ck('second derivative coefficient',s.expand(S).coeff(s.diff(u,x,2))==-2/C)
# Finite-frequency Schur reconstruction and derivative-count control.
a,b,c,d,lam,h,k=s.symbols('a b c d lam h k',nonzero=True)
Full=s.Matrix([[c,d*k],[b*k,a+lam]])
ck('determinant Schur identity',s.expand(Full.det()-c*(a+lam-b*d*k*k/c))==0)
ck('small h is not high-frequency small',(h*k*k).subs(k,1/h)==1/h)
# Constant-rank differentiated identity forbids the normal mixed correction,
# not the tangential square. Cross-product control gives a nonzero square.
P0=s.Matrix([[0,0,0],[0,0,-1],[0,1,0]]);P1=s.Matrix([[0,0,1],[0,0,0],[-1,0,0]]);Pi=s.diag(1,0,0)
ck('cross control compression',Pi*P1*Pi==s.zeros(3))
ck('cross control quadratic',P1*Pi*P1==s.diag(0,0,-1))
files=['lab/process/d2-reduced-symbol-preregistration-2026-12-16.json','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','explorations/conditional-build/d2-principal-order-2026-12-13.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','tests/program-focus/boundary_admission_wave_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/d2_reduced_symbol_probe.py']
out={'status':'ESTABLISHED','check_count':len(checks),'checks':checks,'native_witnesses':rows,'scope':'Exact local differential substitution and small-h nonzero tangential quadratic coefficient; no physical signature or evolution theorem.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}}
path=ROOT/'lab/process/d2-reduced-symbol-certificates.json'
if '--verify' in sys.argv:assert json.loads(path.read_text())==out
else:path.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'checks');print(json.dumps(rows,indent=2))
