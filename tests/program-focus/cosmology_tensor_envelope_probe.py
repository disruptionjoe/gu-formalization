#!/usr/bin/env python3
"""Exact shortwave identities; no numerical WKB accuracy or physical norm claim."""
import sympy as s

def main():
    t,k,Q0,w=s.symbols('t k Q0 w', real=True, nonzero=True)
    a=s.Function('a')(t);Q=s.Function('Q')(t);p=s.Function('p')(t)
    checks=[]
    def ck(label, expr):
        assert s.simplify(s.expand(expr.rewrite(s.exp)))==0,label
        checks.append(label)
    h=s.exp(s.I*k*t)*a
    op=lambda z:s.diff(z,t,4)+(2*k*k-Q)*s.diff(z,t,2)-s.diff(Q,t)*s.diff(z,t)+(k**4-Q*k*k)*z
    env=s.diff(a,t,4)+4*s.I*k*s.diff(a,t,3)-(4*k*k+Q)*s.diff(a,t,2)-(2*s.I*k*Q+s.diff(Q,t))*s.diff(a,t)-s.I*k*s.diff(Q,t)*a
    ck('full modulation',s.exp(-s.I*k*t)*op(h)-env)
    ck('k squared envelope',s.expand(env).coeff(k,2)+4*s.diff(a,t,2))
    ck('GR modulation',s.exp(-s.I*k*t)*(s.diff(h,t,2)+p*s.diff(h,t)+k*k*h)-(s.diff(a,t,2)+(2*s.I*k+p)*s.diff(a,t)+s.I*k*p*a))
    z=s.symbols('z');poly=z*z+(2*k*k-Q0)*z+k**4-Q0*k*k
    ck('frozen factor',poly-(z+k*k)*(z+k*k-Q0))
    ck('second frequency',poly.subs(z,-w*w).subs(Q0,k*k-w*w))
    ck('gap rationalization',((k-w)*(k+w)-(k*k-w*w)))
    delta=s.symbols('delta',positive=True)
    ck('beat identity',s.exp(s.I*delta*t)-1-2*s.I*s.exp(s.I*delta*t/2)*s.sin(delta*t/2))
    ck('secular limit',s.limit((s.exp(s.I*(k+delta)*t)-s.exp(s.I*k*t))/delta,delta,0)-s.I*t*s.exp(s.I*k*t))
    ck('Jordan control',op(t*s.exp(s.I*k*t)).subs(Q,0).doit())
    ck('opposite frozen residues',1/((z+k*k)*(z+k*k-Q0))-(1/Q0)*(1/(z+k*k-Q0)-1/(z+k*k)))
    u=s.symbols('u',positive=True)
    ck('small ratio gap series',s.series(1-s.sqrt(1-u),u,0,3).removeO()-u/2-u*u/8)
    # A non-GR envelope is not inferred solely from a principal null cone.
    ck('constant Q exact plane wave',op(s.exp(s.I*k*t)).subs(Q,Q0).doit())
    print('PASS',len(checks),'exact symbolic identities')
if __name__=='__main__':main()
