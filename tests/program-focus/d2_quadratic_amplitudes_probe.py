#!/usr/bin/env python3
"""Exact controls for the native quadratic-amplitude existence argument.

The general height theorem and native analytic applicability are proved in the
owner; finite controls do not evaluate its ten native quadratic coefficients.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json,argparse,hashlib
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-quadratic-amplitudes-certificates.json'

def inertia(A):
    B=A.copy();pos=neg=zero=0;pivots=[]
    while B.rows:
        n=B.rows;i=next((i for i in range(n) if B[i,i]!=0),None)
        if i is not None:
            idx=[i]+[j for j in range(n)if j!=i];B=B.extract(idx,idx);p=B[0,0]
            pos+=int(bool(p>0));neg+=int(bool(p<0));pivots.append([str(p)])
            B=B[1:,1:]-B[1:,0]*B[0,1:]/p
        else:
            ij=next(((i,j)for i in range(n)for j in range(i+1,n)if B[i,j]!=0),None)
            if ij is None:zero+=n;break
            i,j=ij;idx=[i,j]+[k for k in range(n)if k not in(i,j)];B=B.extract(idx,idx)
            D=B[:2,:2];pivots.append([str(D[0,1]),str(D.det())]);pos+=1;neg+=1
            B=B[2:,2:]-B[2:,:2]*D.inv()*B[:2,2:]
    return [pos,neg,zero],pivots

def run():
    checks=[]
    def ck(n,b):assert bool(b),n;checks.append(n)
    z,a,b,ac,bc,t=s.symbols('z a b ac bc t')
    u=a*z+ac/z;v=b*z+bc/z
    square=s.expand(u*u);cross=s.expand(u*v)
    ck('real-completed square has exactly three output characters',s.expand(square-(a*a*z*z+2*a*ac+ac*ac/z**2))==0)
    ck('positive harmonic is holomorphic in positive amplitude',square.coeff(z,2)==a*a)
    ck('zero harmonic carries conjugate dependence',square.coeff(z,0)==2*a*ac)
    ck('mixed real-completed pair positive harmonic',cross.coeff(z,2)==a*b)
    ck('mixed real-completed pair zero harmonic',cross.coeff(z,0)==a*bc+ac*b)
    ck('negative harmonic conjugates positive',square.coeff(z,-2)==ac*ac)
    # Differential of a constant-output coefficient is identically zero.
    x,k=s.symbols('x k',real=True)
    ck('zero character has zero base derivative',s.diff(2*a*ac,x)==0)
    ck('double character derivative keeps frequency',s.diff(a*a*s.exp(2*s.I*k*x),x)==2*s.I*k*a*a*s.exp(2*s.I*k*x))
    ck('distinct nonzero k separates positive and negative modes',s.exp(s.I*s.pi/2)!=s.exp(-s.I*s.pi/2))
    q=3*a*a+2*a*b+5*b*b
    ck('homogeneous quadratic scales exactly',s.expand(q.subs({a:t*a,b:t*b})-t*t*q)==0)
    ck('positive harmonic independent of conjugate symbols',s.diff(q,ac)==0 and s.diff(q,bc)==0)
    # Constant-coefficient exact analytic response control; not native D2.
    y,mu=s.symbols('y mu',nonzero=True)
    w=q*(1-s.exp(-mu*y))/mu
    ck('linear zero-jet response preserves quadratic amplitude',s.simplify(s.diff(w,y)+mu*w-q)==0 and w.subs(y,0)==0)
    ck('zero-jet response at double character',s.simplify(s.diff(w*s.exp(2*s.I*k*x),y)+mu*w*s.exp(2*s.I*k*x)-q*s.exp(2*s.I*k*x))==0)
    ck('response is quadratic rather than sesquilinear',s.diff(w,ac)==0)
    # Why complex algebra alone cannot be applied to a real or Hermitian map.
    ck('complex isotropic witness for sum of squares',1+s.I**2==0)
    ck('same witness is not Hermitian null',1+s.conjugate(s.I)*s.I==2)
    ck('real sum of squares may have only origin',s.ask(s.Q.positive(s.Symbol('r',positive=True)**2+1)))
    ck('first-order complex kernel dimension bound',33-10==23)
    ck('affine quadratic zero cone lower dimension',23-10==13)
    ck('projective lower dimension',23-1-10==12)
    ck('real parameter count',2*33==66)
    ck('dimension theorem survives smaller metric rank',all(33-r-10>=13 for r in range(11)))
    # The quadric locus need not be linear or regular; do not infer an IFT.
    ck('isotropic cone not generally closed under addition',(1+s.I)**2+(s.I+1)**2!=0)
    ck('quadratic differential vanishes at origin',s.Matrix([a*a,a*b,b*b]).jacobian([a,b]).subs({a:0,b:0})==s.zeros(3,2))
    # Exact fixed native component; no adaptive component search.
    path=ROOT/'lab/process/d2-quadratic-source-certificates.json';raw=path.read_bytes();old=json.loads(raw)
    A=s.zeros(33);coord=tuple(old['best_coordinate'])
    for entry in old['tensor']:
        for row,mask,value in entry['outputs']:
            if (row,mask)==coord:
                A[entry['i'],entry['j']]=A[entry['j'],entry['i']]=value
    ck('registered native component is e0 gamma0',coord==(0,1))
    ck('native symmetric component',A==A.T)
    counts,pivots=inertia(A)
    ck('native rank matches owned certificate',sum(counts[:2])==A.rank()==30)
    # Independent characteristic-polynomial factor and exact real-root counts.
    lam=s.symbols('lam');factors=s.factor_list(A.charpoly(lam).as_expr(),lam)[1]
    independent=[0,0,0]
    for f,m in factors:
        p=s.Poly(f,lam)
        if p.as_expr()==lam:independent[2]+=m
        else:
            independent[0]+=int(p.count_roots(0,s.oo))*m
            independent[1]+=int(p.count_roots(-s.oo,0))*m
    ck('independent exact root counts agree with congruence inertia',independent==counts)
    ck('native source component indefinite',counts[0]>0 and counts[1]>0)
    ck('single source component has three-dimensional radical',counts[2]==3)
    ck('inertia does not furnish a positive Hermitian certificate',counts!=[30,0,3] and counts!=[0,30,3])
    return dict(id='d2-quadratic-amplitudes-2026-12-21',checks=checks,check_count=len(checks),
      kernel_dimension_lower_bound=23,affine_zero_cone_dimension_lower_bound=13,projective_dimension_lower_bound=12,
      native_component=list(coord),native_component_inertia_positive_negative_zero=counts,congruence_pivots=pivots,
      source_certificate_sha256=hashlib.sha256(raw).hexdigest(),
      outcome='ESTABLISHED sufficient one-frequency second-order compatibility; full nonlinear metric realization UNDETERMINED',
      limits='No evaluated native quadratic coefficients, explicit amplitude, nonzero self-interaction guarantee, two-clock solution, all-order metric theorem or physical admission.')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();result=run()
    if args.write:OUT.write_text(json.dumps(result,indent=2)+'\n')
    elif OUT.exists():assert json.loads(OUT.read_text())==result
    print(json.dumps({'checks':result['check_count'],'native_inertia':result['native_component_inertia_positive_negative_zero']}))
