#!/usr/bin/env python3
"""Same-action growing-scalar backreaction and full local-factor jet controls.
No selected physical domain, new stress, norm, or global cosmology theorem.
"""
from pathlib import Path
import argparse, hashlib, json, sys
sys.dont_write_bytecode = True
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/cosmology-admission-roll-certificates.json'

def run():
    checks=[]
    def ck(name, expr):
        residual=s.simplify(expr)
        assert residual==0,(name,residual)
        checks.append(name)
    def yes(name, condition):
        assert condition,name
        checks.append(name)
    x,H,F,P,g=s.symbols('x H F P g',positive=True)
    q,d,A,B,K,n,L,M=s.symbols('q d A B K n L M',real=True)
    eps=s.symbols('eps',real=True)
    mu2=H**2*g*(g+3)
    psi=P*x**(-g)
    ck('growing scalar satisfies full homogeneous linear KG',H**2*(x*x*s.diff(psi,x,2)-2*x*s.diff(psi,x))-mu2*psi)
    psidot=-H*x*s.diff(psi,x)
    rho=(psidot**2-mu2*psi**2)/2
    ck('second order scalar energy from same action',rho+3*H**2*g*P**2*x**(-2*g)/2)
    deltaH=rho/(12*F*H)
    ck('constraint determines H correction',deltaH+H*g*P**2*x**(-2*g)/(8*F))
    ck('Raychaudhuri consistent with Hamiltonian and KG',-H*x*s.diff(deltaH,x)+psidot**2/(4*F))
    u=s.Function('u')(x);ell=(1+eps**2*u)/(H*x)
    HE=-s.diff(ell,x)/ell**2
    coeff=s.diff(HE,eps,2).subs(eps,0)/2
    ck('fixed conformal time H variation',coeff+H*(u+x*s.diff(u,x)))
    ug=g*P**2*x**(-2*g)/(8*F*(1-2*g))
    ck('nonresonant Hamiltonian correction',ug+x*s.diff(ug,x)-g*P**2*x**(-2*g)/(8*F))
    ck('nonresonant Raychaudhuri correction',x*s.diff(ug,x,2)+2*s.diff(ug,x)+g**2*P**2*x**(-2*g-1)/(4*F))
    ur=P**2*s.log(x)/(16*F*x)
    ck('resonant Hamiltonian correction',ur+x*s.diff(ur,x)-P**2/(16*F*x))
    ck('resonant Raychaudhuri correction',x*s.diff(ur,x,2)+2*s.diff(ur,x)+P**2/(16*F*x**2))
    ck('resonance is finite part after origin mode',s.limit(g*P**2*(x**(-2*g)-x**(-1))/(8*F*(1-2*g)),g,s.Rational(1,2))-ur)
    ck('origin homogeneous correction',M/x+x*s.diff(M/x,x))
    ck('constant u fixed by constraint',L+x*s.diff(L,x)-L)
    ck('same-action Q correction',2*q*ug/x**2-q*g*P**2*x**(-2-2*g)/(4*F*(1-2*g)))
    ck('native q relation',68-17*mu2/H**2-(68-17*g*(g+3)))
    # Differentiate the complete factor identities, not just the principal terms.
    p0=2/x;Q0=q/x**2
    w=s.Function('w')(x);v=s.Function('v')(x);j=s.Function('j')(x)
    Dop=lambda z:-s.diff(z,x)
    def ids(p,r,Q):return [2*Dop(p)-p*p,2*(Dop(r)-p*r)-p*Q+Dop(Q),Dop(Dop(r))-p*Dop(r)-(Q+r)*r]
    for name,dv in [('massless',s.Integer(0)),('massive',2-q)]:
        r0=dv/x**2
        for i,val in enumerate(ids(p0,r0,Q0)):ck(name+' deS full factor '+str(i),val)
        var=[s.diff(val,eps).subs(eps,0) for val in ids(p0+eps*v,r0+eps*j,Q0+eps*w)]
        vv=A/x**2;jj=B/x**2+A*(q+2*dv)/(2*x**3)-w/2
        subs={v:vv,j:jj}
        for i in [0,1]:ck(name+' arbitrary smooth first rows '+str(i),var[i].subs(subs).doit())
        R=A*q*(6-q)/(2*x**5)+B*(2-q-2*dv)/x**4-(s.diff(w,x,2)+2*s.diff(w,x)/x-q*w/x**2)/2
        ck(name+' full linearized scalar residual',var[2].subs(subs).doit()-R)
        ck(name+' first order zero Q residual',R.subs(w,0).doit()-A*q*(6-q)/(2*x**5)-B*(2-q-2*dv)/x**4)
        wn=K*x**n+L/x**2+M/x**3
        expect=A*q*(6-q)/(2*x**5)+B*(2-q-2*dv)/x**4-K*(n*(n+1)-q)*x**(n-2)/2-L*(2-q)/(2*x**4)-M*(6-q)/(2*x**5)
        ck(name+' nonresonant forced coefficient',R.subs(w,wn).doit()-expect)
        logw=K*s.log(x)/x**3+M/x**3+L/x**2
        expectlog=A*q*(6-q)/(2*x**5)+B*(2-q-2*dv)/x**4-K*((6-q)*s.log(x)-5)/(2*x**5)-M*(6-q)/(2*x**5)-L*(2-q)/(2*x**4)
        ck(name+' resonant full residual',R.subs(w,logw).doit()-expectlog)
        ck(name+' arbitrary q countercontrol',R.subs({w:K*x**n,A:0,B:0}).doit().subs(q,n*(n+1)))
        ck(name+' zero scalar control',R.subs({w:0,A:0,B:0}).doit())
    mismatch=(n*(n+1)-q).subs({n:-2-2*g,q:68-17*g*(g+3)})
    ck('native mismatch polynomial',mismatch-3*(7*g*g+19*g-22))
    ck('strict native growth upper comparison',s.Rational(162,49)-s.Rational(13068,3995)-s.Rational(6858,195755))
    ck('upper exponent polynomial endpoint',(7*g*g+19*g-22).subs(g,s.Rational(6,7))+s.Rational(4,7))
    ck('monotone polynomial difference identity',(-s.Rational(4,7))-(7*g*g+19*g-22)-(s.Rational(6,7)-g)*(7*g+25))
    z=s.symbols('z',real=True)
    ck('resonant native moment',(s.Rational(13068,3995)*z).subs(z,s.Rational(27965,52272))-s.Rational(7,4))
    yes('resonant moment interior',0<s.Rational(27965,52272)<1)
    ck('resonant q',(68-17*g*(g+3)).subs(g,s.Rational(1,2))-s.Rational(153,4))
    ck('resonant log coefficient',6-s.Rational(153,4)+s.Rational(129,4))
    # At x=1 the Wronskians of the obstructing profiles prove independence.
    powers=[x**(-4),x**(-5),x**(-4-2*g)]
    W=s.det(s.Matrix([[s.diff(f,x,k).subs(x,1)for f in powers]for k in range(3)]))
    ck('nonresonant power independence determinant',W+2*g*(2*g-1))
    logpowers=[x**(-4),x**(-5),x**(-5)*s.log(x)]
    Wlog=s.det(s.Matrix([[s.diff(f,x,k).subs(x,1)for f in logpowers]for k in range(3)]))
    ck('resonant log independence determinant',Wlog-1)
    # A deliberately omitted backreaction would trivially pass at old de Sitter.
    yes('backreaction coefficient is not identically zero',s.simplify(q*g*P**2/(4*F*(1-2*g)))!=0)
    deps=['explorations/conditional-build/bet-cosmology-gr-sector-2026-12-03.md','explorations/conditional-build/bet-cosmology-onshell-massive-2026-12-03.md','explorations/conditional-build/wedge-scalaron-tensor-coupling-2026-11-28.md','explorations/conditional-build/bet-cosmology-nonlinear-roll-2026-11-28.md']
    return {'status':'PASS','checks':len(checks),'check_names':checks,'data':{'q':'68-17*g*(g+3)','native_g_upper':'6/7 (strict)','mismatch':'3*(7*g^2+19*g-22) < -12/7','resonance_g':'1/2','resonance_q':'153/4','resonance_z':'27965/52272','first_nonzero_metric_order':2},'scope':'Exact background and factor-jet algebra. Local smooth-family exclusion is reviewed prose; no physical selection, source or global nonlinear theorem.','probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependencies':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--verify',action='store_true');args=ap.parse_args();result=run()
    if args.write:OUT.write_text(json.dumps(result,indent=2)+'\n')
    if args.verify:assert result==json.loads(OUT.read_text())
    print('PASS',result['checks'],'exact checks')
