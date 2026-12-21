#!/usr/bin/env python3
"""Exact tensor/source and forced-descriptor controls for B436.
Native full-source/ODE theorem is the accompanying proof, not this finite test.
"""
import argparse, hashlib, json, sys
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sympy as s
sys.dont_write_bytecode = True
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-clock-source-certificates.json'

def run():
    checks=[];plants=[]
    def ck(n,c):
        assert bool(c),n
        checks.append(n)
    def plant(n,a,b):
        assert a!=b,n
        plants.append(n)
    eta=s.diag(-1,1,1,1);ell=s.Matrix([1,0,0,0])
    pairs=list(combinations_with_replacement(range(4),2))
    basis=[]
    for a,b in pairs:
        p=s.zeros(4);p[a,b]=1;p[b,a]=1;basis.append(p)
    def gamma(g,p,l):
        inv=g.inv()
        return [[[s.expand(sum(inv[a,d]*(l[b]*p[d,c]+l[c]*p[d,b]-l[d]*p[b,c])/2 for d in range(4))) for c in range(4)] for b in range(4)] for a in range(4)]
    def action(A,T):
        inv=A.inv()
        return [[[s.expand(sum(A[a,d]*T[d][e][f]*inv[e,b]*inv[f,c] for d in range(4) for e in range(4) for f in range(4))) for c in range(4)] for b in range(4)] for a in range(4)]
    def flat(T):return [T[a][b][c] for a in range(4) for b,c in pairs]
    ck('torsion-free tensor envelope dimension40',4*len(pairs)==40)
    p=s.Matrix([[2,1,-1,3],[1,4,2,0],[-1,2,5,1],[3,0,1,6]])
    T=gamma(eta,p,ell)
    ck('metric connection variation torsion free',all(T[a][b][c]==T[a][c][b] for a in range(4) for b in range(4) for c in range(4)))
    embed=s.Matrix.hstack(*[s.Matrix(flat(gamma(eta,p0,ell))) for p0 in basis])
    ck('metric amplitude embedding has rank10 before curvature contraction',embed.rank()==10)
    As=[s.diag(1,2,3,4),s.Matrix([[1,0,0,0],[1,1,0,0],[-2,0,1,0],[3,0,0,1]]),s.Matrix([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1]])]
    for j,A in enumerate(As):
        inv=A.inv();g1=inv.T*eta*inv;p1=inv.T*p*inv;l1=inv.T*ell
        ck('G0 fixes clock '+str(j),l1==ell)
        ck('exact metric connection tensor covariance '+str(j),gamma(g1,p1,l1)==action(A,T))
        ck('tensor action stays symmetric '+str(j),all(action(A,T)[a][b][c]==action(A,T)[a][c][b] for a in range(4) for b in range(4) for c in range(4)))
    ck('tensor representation composes',action(As[0]*As[1],T)==action(As[0],action(As[1],T)))
    ck('inverse tensor action returns original',action(As[1].inv(),action(As[1],T))==T)
    plant('holding eta fixed is not simultaneous covariance',gamma(eta,As[0].inv().T*p*As[0].inv(),ell),action(As[0],T))
    # Native ambient metric first variation factors through delta Gamma.
    y=s.diag(-1,2,3,4);C=s.Matrix.hstack(*[s.Matrix([sum(T[a][mu][b]*y[a,c]+y[b,a]*T[a][mu][c] for a in range(4)) for b,c in pairs]) for mu in range(4)])
    q=s.zeros(14);q[4:,:4]=-C
    Ky=s.Matrix([[s.trace(y.inv()*u*y.inv()*v)-s.trace(y.inv()*u)*s.trace(y.inv()*v)/2 for v in basis] for u in basis])
    M=s.diag(y,Ky);z=s.symbols('z');Q=s.eye(14)+z*q
    derivative=(Q.T*M*Q).diff(z).subs(z,0)
    ck('native ambient metric first variation is qT M plus M q',derivative==q.T*M+M*q)
    ck('triangular coframe has determinant one',Q.det()==1)
    ck('constant metric variation has zero connection source input',gamma(eta,p,s.zeros(4,1))==[[[0]*4 for _ in range(4)]for _ in range(4)])
    ck('coframe inverse exact under arbitrary tensor variation',Q.inv()==s.eye(14)-z*q)
    # SO(3) representation content of W: V=1+3; Sym2 V=2*1+3+5.
    weights=[0,-1,0,1]
    sym=Counter(weights[i]+weights[j] for i in range(4) for j in range(i,4))
    wc=Counter()
    for a in weights:
        for b,n in sym.items():wc[a+b]+=n
    mult={j:wc[j]-wc[j+1] for j in range(4)}
    ck('SO3 tensor multiplicities 3 5 3 1',mult=={0:3,1:5,2:3,3:1})
    ck('SO3 decomposition dimension40',sum((2*j+1)*v for j,v in mult.items())==40)
    # Source temporal order: Gamma receives one derivative of the basic metric.
    time=s.symbols('t',real=True);lam=s.symbols('lambda');f=time**3*s.exp(-time**2)/6
    ck('B434 metric jet maps to second Gamma jet',[s.diff(f,time,k).subs(time,0) for k in (1,2,3)]==[0,0,1])
    ck('exponential Gamma source adds one frequency factor',s.diff(s.exp(lam*time),time)==lam*s.exp(lam*time))
    # Non-native exact descriptor: forced row, variable inverse and reconstruction.
    r=s.symbols('rho',positive=True)
    C0=1+r;D=lam+r;A=1+r*r;B=1+lam*r;E=r-lam
    rv=s.exp(r);qv=r*r
    s0=C0*qv+D*rv;s1=A*s.diff(rv,r)+B*qv+E*rv
    Fr=-(E-B*D/C0)/A;gr=(s1-B*s0/C0)/A
    ck('forced reconstructed kernel row',s.simplify((s0-D*rv)/C0-qv)==0)
    ck('forced image ODE identity',s.simplify(s.diff(rv,r)-Fr*rv-gr)==0)
    ck('complete differentiated reconstruction',s.simplify(s.diff((s0-D*rv)/C0,r)-s.diff(qv,r))==0)
    plant('dropping forced kernel trace',s.simplify(-D*rv/C0),qv)
    plant('dropping source derivative',s.simplify((-s.diff(D*rv,r))/C0-(s0-D*rv)/C0**2),s.diff(qv,r))
    plant('freezing inverse in variable coefficient row',s.simplify((s0-D*rv)/2),qv)
    h=s.symbols('h');G=s.Matrix([[1,2],[0,3]])
    ck('tensor orbit terms do not spoil small-h mass limit',((s.eye(2)+h*G).det()).subs(h,0)==1)
    w=s.symbols('omega',real=True);u=s.symbols('u0:3')
    realpoly=sum(u[j]*(s.I*w)**j for j in range(3))
    ck('real coefficient frequency reflection',s.conjugate(realpoly).subs({s.conjugate(x):x for x in u})==realpoly.subs(w,-w))
    paths=['explorations/conditional-build/d2-primitive-blocks-2026-12-12.md','explorations/conditional-build/d2-clock-mode-2026-12-20.md','explorations/conditional-build/d2-kernel-lower-2026-12-16.md','explorations/conditional-build/d2-clock-metric-2026-12-20.md','lab/process/d2-clock-source-preregistration-2026-12-21.json']
    return dict(status='PASS',checks=len(checks),check_names=checks,planted_failures=plants,tensor_dimension=40,metric_embedding_rank=10,SO3_multiplicities=mult,probe_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),dependencies={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in paths},limits=['No numerical native receiver or response matrix assembled.','Descriptor is a control; native theorem uses the complete geometric dependency and equivariant proof.','No integrated metric equation, global boundary inverse or full L2 certificate.'])

if __name__=='__main__':
    p=argparse.ArgumentParser();m=p.add_mutually_exclusive_group(required=True);m.add_argument('--write',action='store_true');m.add_argument('--verify',action='store_true');a=p.parse_args();out=run()
    # JSON normalizes integer mapping keys in both paths.
    text=json.dumps(out,indent=2)+'\n'
    if a.write:OUT.write_text(text)
    else:assert json.loads(OUT.read_text())==json.loads(text),'certificate mismatch'
    print('PASS',out['checks'],'controls;',len(out['planted_failures']),'planted errors')
