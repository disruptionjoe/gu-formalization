#!/usr/bin/env python3
"""Exact retarded homogeneous tensor transfer, fixed initial data, no new action."""
from pathlib import Path
import argparse,hashlib,json,sys
import sympy as s
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/cosmology-retarded-transfer-certificates.json'

def run():
    checks=[]
    def ck(name,e):
        z=s.factor(s.simplify(e));assert z==0,(name,z);checks.append(name)
    def yes(name,b):assert b,name;checks.append(name)
    x,g,P,F,q,r,p,m=s.symbols('x g P F q r p m',positive=True)
    tau=s.symbols('tau',nonnegative=True)
    u=g*P**2*(x**(-2*g)-x**(-1))/(8*F*(1-2*g))
    w=2*q*u/x**2
    ck('normalization u at initial slice',u.subs(x,1))
    ck('normalized Hamiltonian background row',u+x*s.diff(u,x)-g*P**2*x**(-2*g)/(8*F))
    ck('normalized Raychaudhuri background row',x*s.diff(u,x,2)+2*s.diff(u,x)+g**2*P**2*x**(-2*g-1)/(4*F))
    ur=P**2*s.log(x)/(16*F*x);wr=2*q*ur/x**2
    ck('regular g half background limit',s.limit(u,g,s.Rational(1,2))-ur)
    ck('regular g half Q limit',s.limit(w,g,s.Rational(1,2))-wr)
    def L(h,Q):return s.diff(h,x,4)-Q*s.diff(h,x,2)-s.diff(Q,x)*s.diff(h,x)
    ck('de Sitter constant seed',L(s.Integer(1),q/x**2))
    ck('de Sitter decaying seed',L(x**3,q/x**2))
    ck('Euler indicial polynomial',s.expand(L(x**m,q/x**2)*x**(4-m)-m*(m-3)*((m-1)*(m-2)-q)))
    eps=s.symbols('eps',real=True)
    variation=s.diff(L(x**3,q/x**2+eps*w),eps)
    ck('complete Q derivative term retained',variation+6*x*w+3*x**2*s.diff(w,x))
    source=-x**4*variation
    K=q*g*P**2/(4*F*(1-2*g));A=3*q*g*P**2/(4*F)
    ck('source powers from full row',source-K*(3*x**2-6*g*x**(3-2*g)))
    ck('finite initial forcing',source.subs(x,1)-A)
    ck('constant waveform control under arbitrary Q',s.diff(L(s.Integer(1),q/x**2+eps*w),eps))
    ck('zero scalar control',source.subs(P,0))
    sr=x**4*(6*x*wr+3*x**2*s.diff(wr,x))
    ck('resonant source',sr-3*q*P**2*x**2*(1-s.log(x))/(8*F))
    ck('resonant source is normalized smooth limit',s.limit(source,g,s.Rational(1,2))-sr)
    d=3-2*g
    Slap=K*(3/(p+2)-6*g/(p+d))
    ck('forcing Laplace cancellation',Slap-A*(p+3)/((p+2)*(p+d)))
    poly=p*(p+3)*(p*p+3*p+2-q)
    ck('tau characteristic polynomial',poly-(-p)*(-p-3)*((-p-1)*(-p-2)-q))
    qr=r*r+3*r+2
    ck('tensor factor root dictionary',poly.subs(q,qr)-p*(p+3)*(p-r)*(p+r+3))
    Hlap=A/(p*(p+2)*(p+d)*(p-r)*(p+r+3))
    ck('full retarded transfer rational form',(Slap/poly).subs(q,qr)-Hlap.subs(q,qr))
    C=A/(r*(r+2)*(r+d)*(2*r+3))
    ck('growing residue',s.limit((p-r)*Hlap,p,r)-C)
    ck('original unsimplified residue',(K*(3/(r+2)-6*g/(r+d)))/(r*(r+3)*(2*r+3))-C)
    ck('resonant Laplace double pole',s.limit(Hlap,g,s.Rational(1,2))-3*q*P**2/(8*F*p*(p+2)**2*(p-r)*(p+r+3)))
    ck('resonant growing residue',s.limit(C,g,s.Rational(1,2))-3*q*P**2/(8*F*r*(r+2)**2*(2*r+3)))
    z=s.symbols('z');series=s.series(Hlap.subs(p,1/z),z,0,7).removeO().expand()
    for j in range(1,5):ck('zero initial derivative '+str(j-1),series.coeff(z,j))
    ck('fourth initial derivative equals source',series.coeff(z,5)-A)
    # Independent state-space realization: sequential retarded first-order filters.
    rates=[0,-2,-d,r,-r-3];B=s.zeros(5)
    for i,rate in enumerate(rates):B[i,i]=rate
    for i in range(1,5):B[i,i-1]=1
    vec=s.eye(5)[:,0];out=s.eye(5)[4,:]
    for j in range(4):ck('filter zero initial derivative '+str(j),(out*B**j*vec)[0])
    ck('filter fourth derivative',(out*B**4*vec)[0]-1)
    ck('filter characteristic determinant',(p*s.eye(5)-B).det()-p*(p+2)*(p+d)*(p-r)*(p+r+3))
    ck('independent filter resolvent numerator',(out*(p*s.eye(5)-B).adjugate()*vec)[0]-1)
    # Native moment range controls; not a fitted q/r relation.
    qnative=68-17*g*(g+3)
    ck('native tensor gap over twice scalar rate',(qnative-2)-2*g*(2*g+3)-(66-57*g-21*g*g))
    ck('gap endpoint positive',(66-57*g-21*g*g).subs(g,s.Rational(6,7))-s.Rational(12,7))
    ck('gap monotonic comparison',(66-57*g-21*g*g)-s.Rational(12,7)-(s.Rational(6,7)-g)*(21*g+75))
    yes('native scalar upper bound',s.Rational(13068,3995)<s.Rational(162,49))
    ck('native q moment lower bound',68-17*s.Rational(13068,3995)-s.Rational(2912,235))
    yes('native q moment bound exceeds12',s.Rational(2912,235)>12)
    ck('normalization derivative at initial slice',s.diff(w,x).subs(x,1)-q*g*P**2/(4*F))
    # Coefficient of an independently changed origin mode is retained as robustness, not tuned away.
    M=s.symbols('M',real=True)
    ck('origin-mode forcing control',x**4*(6*x*(M/x**3)+3*x*x*s.diff(M/x**3,x))-(-3*M*x**2))
    deps=['explorations/conditional-build/bet-cosmology-admission-roll-2026-12-03.md','explorations/conditional-build/bet-cosmology-clock-constraint-2026-12-03.md','explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md','tests/program-focus/cosmology_admission_roll_probe.py']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'data':{'q':'68-17*g*(g+3)','range':'0<g<6/7, q>12, r>2*g>0, r*(r+3)=q-2','fixed_initial_data':'u(1)=0; h2(0)=h2_prime(0)=h2_second(0)=h2_third(0)=0 in tau=-log x','transfer':'3*q*g*P^2/[4*F0*p*(p+2)*(p+3-2*g)*(p-r)*(p+r+3)]','growing_coefficient':'3*q*g*P^2/[4*F0*r*(r+2)*(r+3-2*g)*(2*r+3)]','resonance':'g=1/2: double pole p=-2, finite positive growing residue','constant_tensor_control':'exact zero response for all Q','higher_order_scope':'order epsilon² scalar and linear tensor on compact regular intervals; coefficient asymptotic only'},'scope':'Retarded response coefficient in owned leading reduced model; not physical energy, detector, uniform nonlinear instability, or SOURCE verdict.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--verify',action='store_true');args=a.parse_args();result=run();enc=json.dumps(result,indent=2)+'\n'
    if args.verify:assert OUT.read_text()==enc,'certificate drift'
    else:OUT.write_text(enc)
    print('PASS',result['checks'],'exact checks')
