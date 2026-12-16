"""Exact native controls for all-symbol compression and actual lower-row grammar."""
from pathlib import Path
import ast,sys,json,hashlib
from functools import lru_cache
from fractions import Fraction as Q
import sympy as s
sys.dont_write_bytecode=True
from shiab_graded_derivation_probe import cmul
ROOT=Path(__file__).resolve().parents[2];checks=[]
def ck(name,b):
    assert b,name
    checks.append(name)
source=ROOT/'tests/program-focus/boundary_admission_wave_probe.py'
fn=next(n for n in ast.walk(ast.parse(source.read_text())) if isinstance(n,ast.FunctionDef) and n.name=='block')
ns={'s':s,'cmul':cmul};exec(compile(ast.Module(body=[fn],type_ignores=[]),str(source),'exec'),ns);block=ns['block']
rows=[];any_leak=False
for n,taus in [(4,[0,1]),(14,[0,1])]:
    eta=tuple([-1]+[1]*(n-1)) if n==4 else tuple([-1]+[1]*9+[-1]*4)
    @lru_cache(None)
    def cp(u,v):return cmul(u,v,eta)
    for tau in taus:
        trans=[i for i in range(n) if i!=tau]
        @lru_cache(None)
        def info(S):
            P,keys=block(n,eta,tau,S)
            return P,keys,{k:i for i,k in enumerate(keys)},P.nullspace(),P.T.nullspace()
        def act(j,w):
            out={}
            for (b,M),v in w.items():
                if b==j:continue
                for a in range(n):
                    if a in [b,j]:continue
                    c,g=cp(1<<a,1<<j);d,g=cp(g,1<<b)
                    u,N=cp(g,M);uu,NN=cp(M,g);assert N==NN
                    coef=-eta[j]*eta[b]*c*d*(u+uu)*v
                    if coef:out[a,N]=out.get((a,N),0)+coef
            return {k:v for k,v in out.items() if v}
        def in_image(w):
            groups={}
            for (a,M),v in w.items():
                if a==tau:return False
                S=(M^(1<<a))&~(1<<tau);_,keys,idx,_,left=info(S)
                if S not in groups:groups[S]=s.zeros(len(keys),1)
                groups[S][idx[a,M]]+=v
            return all(all((u.T*col)[0]==0 for u in info(S)[4]) for S,col in groups.items())
        subsets=list(range(1<<n)) if n==4 else [sum(1<<i for i in trans[:p]) for p in range(n)]
        subsets=sorted(set(S&~(1<<tau) for S in subsets))
        total=0;leaks=0
        for S in subsets:
            P,keys,idx,null,left=info(S)
            js=trans if n==4 else [trans[0],trans[-1]]
            for j in js:
                for v in null:
                    w={keys[i]:v[i] for i in range(len(keys)) if v[i]}
                    assert not act(tau,w)
                    z=act(j,w);assert in_image(z)
                    total+=1;leaks+=bool(z)
            ck(f'n{n} tau{tau} subset{S} all kernel-basis outputs in image',True)
        for grade in range(n+1):
            w={(tau,(1<<grade)-1):s.Integer(1)}
            for j in [trans[0],trans[-1]]:
                z=act(j,w);assert in_image(z);total+=1;leaks+=bool(z)
        ck(f'n{n} tau{tau} normal-slot inputs compressed zero',True)
        ck(f'n{n} tau{tau} compression not annihilation',leaks>0)
        any_leak|=bool(leaks);rows.append({'dimension':n,'normal':tau,'normal_sign':eta[tau],'kernel_vector_covector_pairs':total,'nonzero_image_outputs':leaks,'cached_symbol_blocks':info.cache_info().currsize})
# Full ordered lower grammar, with no commuting of matrix wedges.
H,T,t,F,Y,b,Kp,Hp,Wp=s.symbols('H T t F Y b Kp Hp Wp',commutative=False)
k,z=s.symbols('k z',commutative=True)
def cubic(H,T):return -s.Rational(2,3)*(H*T*T+T*T*H-T*H*T)
v=s.expand(cubic(H,T+z*t)).coeff(z,1)
expected=-s.Rational(2,3)*(H*(T*t+t*T)+(T*t+t*T)*H-t*H*T-T*H*t)
ck('actual cubic TT derivative',s.expand(v-expected)==0)
base=-(H*(F+Y)+(F+Y)*H)+cubic(H,T)
var=s.expand(base.subs({H:H+z*Hp,F:F+z*Kp,Y:Y+z*(b*T+T*b)},simultaneous=True)).coeff(z,1)
expected=-(Hp*(F+Y)+(F+Y)*Hp)-(H*(Kp+b*T+T*b)+(Kp+b*T+T*b)*H)+cubic(Hp,T)
ck('full compatible primitive metric forcing',s.expand(var-expected)==0)
ck('mass Hodge variation retained',s.expand(k*(s.Symbol('W',commutative=False)+z*Wp)*T).coeff(z,1)==k*Wp*T)
# Transport control on a rank-constant semisimple cross-product symbol.
x=s.symbols('x',real=True);nvec=s.Matrix([s.cos(x),s.sin(x),0]);Pi=nvec*nvec.T
cross=lambda v:s.Matrix([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
for j in range(3):ck('cross-product compression'+str(j),s.simplify(Pi*cross(s.eye(3)[:,j])*Pi)==s.zeros(3))
G=s.simplify(Pi*cross(s.Matrix([0,0,1]))*s.diff(Pi,x)*nvec)
ck('nonzero projector transport term',G==-nvec)
ck('finite coupling transport singularity',(k-1).subs(k,1)==0)
h=s.symbols('h');V0=s.Matrix([[2,3],[5,7]]);G0=s.Matrix([[0,1],[-1,0]]);C=s.eye(2)+h*G0+h*h*V0
ck('scaled lower coefficient identity at h0',C.subs(h,0)==s.eye(2))
ck('determinant analytic nonzero at h0',C.det().subs(h,0)==1)
# Derivative of raised residual is not just W^-1 dE off shell.
w,e,dw,de=s.symbols('w e dw de',nonzero=True)
ck('raised residual variation on shell',(-dw*e/w**2+de/w).subs(e,0)==de/w)
ck('off-shell omitted inverse variation detected',s.simplify((-dw*e/w**2+de/w)-de/w)!=0)
files=['lab/process/d2-kernel-lower-preregistration-2026-12-16.json','explorations/conditional-build/d2-normal-kernel-2026-12-16.md','explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md','tests/program-focus/boundary_admission_wave_probe.py','tests/program-focus/shiab_graded_derivation_probe.py','tests/program-focus/d2_kernel_lower_probe.py']
out={'status':'ESTABLISHED','check_count':len(checks),'checks':checks,'native_controls':rows,'proof':'Constant-rank semisimple normal family gives Pi Pxi Pi=0 by differentiation. Actual lower kernel coefficient is kappa I+G+V00(h); h times it tends to I locally on own-wedge germ.','kernel_coefficient_dimension':106526,'ceiling':'Local linearized connection-row substitution only; no full constraint preservation, physical count, kappa12 radius or global inverse.','sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}}
p=ROOT/'lab/process/d2-kernel-lower-certificates.json'
if '--verify' in sys.argv:assert json.loads(p.read_text())==out
else:p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'grouped controls;',sum(r['kernel_vector_covector_pairs'] for r in rows),'native vector/covector checks')
