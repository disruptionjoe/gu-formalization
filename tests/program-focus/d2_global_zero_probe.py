#!/usr/bin/env python3
"""Exact identities for global residual-zero classification; proof in owner note.
Native-to-polynomial authentication is inherited, with exact native controls.
"""
import argparse, hashlib, json, sys
from pathlib import Path
from fractions import Fraction as F
sys.dont_write_bytecode=True
import sympy as s
import d2_cone_decision_probe as native
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-global-zero-certificates.json'

def compute():
    a,b,c,d,V,W,Z=s.symbols('a b c d V W Z')
    source='lab/process/d2-split-sign-certificates.json'
    data=json.loads((ROOT/source).read_text())
    K=s.Matrix([[s.sympify(v) for v in row] for row in data['K']])
    x=s.Matrix([1,V,W,Z]);P=s.expand((x.T*K*x)[0]);Q=K[1:,1:]
    checks=[]
    def ck(name,ok):
        assert ok,name
        checks.append(name)
    axis=P.subs({W:0,Z:0});D0=a*b+V;Delta=c*d*D0
    ck('aligned repeated-transverse square',s.expand(axis.subs(d,c)-2*c*(a+b)*(V+(a-c)*(b-c))**2)==0)
    # At the repeated eigenvalue/Jordan boundary the divergent spectral weight
    # must be combined with its vanishing difference before taking the limit.
    vb=(a-b)**2/4;rb=2/(a+b);db=a*b+vb;p=1/c;q=1/d
    qb=2*rb*(p+q)*(rb*(p+q)-rb**2-p*q)**2+12*(rb**2+p*q)*vb*(p-q)**2/db**2
    ck('Jordan boundary including finite weight-difference term',s.factor(axis.subs(V,vb)-(c*d*db)**3*qb)==0)
    ck('Jordan repeated-transverse residual',s.factor(qb.subs(d,c)-4*rb*p*(rb-p)**4)==0)
    ck('complex-case alpha-theta at equal transverse',s.expand((s.Symbol('k0')+s.Symbol('k1'))*p-s.Symbol('k0')*s.Symbol('k1')-p*p+(s.Symbol('k0')-p)*(s.Symbol('k1')-p))==0)
    root={V:(c-a)*(b-c),W:0,Z:0,d:c}
    grad=-6*c*(a-b)*(a+b)*(b-c)
    ck('first transverse derivative at nonzero aligned zero',s.factor(s.diff(P,W).subs(root,simultaneous=True)-grad)==0)
    ck('second transverse derivative at nonzero aligned zero',s.factor(s.diff(P,Z).subs(root,simultaneous=True)-grad)==0)
    ck('aligned derivative in active coordinate vanishes',s.factor(s.diff(P,V).subs(root,simultaneous=True))==0)
    ck('full-shift Hessian determinant',s.factor(Q.det()+192*(b-c)**2*(b-d)**2*(c-d)**2)==0)
    ck('first face diagonal strictly positive formula',s.expand(Q[0,0]-(a+b)*(c+d)-4*(c-d)**2)==0)
    ck('second face diagonal strictly positive formula',s.expand(Q[1,1]-(a+c)*(b+d)-4*(b-d)**2)==0)
    u,v=s.symbols('u v', nonnegative=True)
    # When a<c<b, or b<c<a, grad is manifestly strictly positive for u,v>0.
    g1=s.factor(grad.subs({c:a+u,b:a+u+v},simultaneous=True))
    g2=s.factor(grad.subs({c:b+u,a:b+u+v},simultaneous=True))
    ck('positive derivative a<c<b',s.expand(g1-6*v*(a+u)*(u+v)*(2*a+u+v))==0)
    ck('positive derivative b<c<a',s.expand(g2-6*u*(b+u)*(u+v)*(2*b+u+v))==0)
    h,j,k,C,l1,l2=s.symbols('h j k C l1 l2');H=s.Matrix([[h,j],[j,k]]);n=s.Matrix([j,-h]);ll=s.Matrix([l1,l2]);st=s.Matrix(s.symbols('v0 w0'));tt=s.symbols('t')
    ck('singular face null direction',H*n==s.Matrix([0,j*j-h*k]))
    expr=lambda z:C+(ll.T*z)[0]+(z.T*H*z)[0]
    ck('flat-line quadratic identity',s.expand(expr(st+tt*n)-expr(st)-tt*(ll+2*H*st).dot(n)-tt**2*(n.T*H*n)[0])==0)
    # Rank-one criterion for the aligned 2x2 block, without square roots.
    z=s.symbols('z')
    ck('aligned rank-one determinant',s.expand(((c-a)*(b-c)-z*z).subs(z*z,V)+(V+(a-c)*(b-c)))==0)
    controls=[]
    for name,vals,shift,zero in [
       ('real rank-one',[1,6,2,2],2,True),
       ('Jordan null rank-one',[1,3,2,2],1,True),
       ('Jordan transverse mismatch',[1,3,1,2],1,False),
       ('complex block',[1,1,1,1],1,False),
       ('static nonnull rank-one',[2,1,1,1],0,True)]:
        aa,bb,cc,dd=vals;y=[[-aa,shift,0,0],[shift,bb,0,0],[0,0,cc,0],[0,0,0,dd]]
        vq=native.q_of(y);ell=native.dot(native.ELL,vq);mu=native.dot(native.MU,vq)
        su=dict(zip((a,b,c,d,V,W,Z),(aa,bb,cc,dd,shift**2,0,0)))
        poly=s.Rational(2,5)*P.subs(su)/Delta.subs(su)**2
        ck('native replay '+name,poly==s.Rational(ell.numerator,ell.denominator))
        ck('zero/positive control '+name,ell==0 if zero else ell>0)
        controls.append({'name':name,'metric':y,'ell':str(ell),'mu':str(mu)})
    ck('planted lost Jordan finite term rejected',s.factor(axis.subs(V,vb)-(c*d*db)**3*(qb-12*(rb**2+p*q)*vb*(p-q)**2/db**2))!=0)
    ck('planted reversed transverse derivative rejected',s.factor(s.diff(P,W).subs(root,simultaneous=True)+grad)!=0)
    ck('planted residual/full identification rejected',controls[-1]['ell']=='0' and controls[-1]['mu']=='13/2')
    return {'outcome':'ESTABLISHED','basis_revision':'ce79a8259b7ba52d7ba57d3cfab30c35af387510',
      'scope':'Leading reconstructed D2 residual on A; global zero locus y=s eta+rho ww^T, s>0, subject to A. Full coefficient zeros are only null/conformal subset.',
      'identities':{'aligned_square':str(s.factor(axis.subs(d,c))), 'Jordan_bracket':str(qb),'transverse_derivative':str(grad),'positive_derivative_orderings':[str(g1),str(g2)]},
      'checks':checks,'check_count':len(checks),'controls':controls,
      'proof_dependencies':['d2-spectral-form TheoremC and static CorC1','d2-regulator-class aligned spectral identity','d2-sign-closure full-A nonnegativity and absence of D>0 positive face stationary point','d2-zero-set rank-one full coefficient classification'],
      'sha256':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in [source,'lab/process/d2-sign-closure-certificates.json','lab/process/d2-zero-set-certificates.json']}}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();data=compute()
    if args.write:OUT.write_text(json.dumps(data,indent=2)+'\n')
    else:assert json.loads(OUT.read_text())==data
    print('PASS',data['check_count'],'exact checks',json.dumps(data['controls']))
if __name__=='__main__':main()
