#!/usr/bin/env python3
"""Small exact variable-coefficient controls; native transfer is the reviewed proof."""
from pathlib import Path
import argparse, hashlib, json
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'lab/process/d2-variable-jets-certificates.json'
DEPS=['explorations/conditional-build/d2-reduced-symbol-2026-12-16.md',
'explorations/conditional-build/d2-schur-current-2026-12-19.md',
'explorations/conditional-build/wedge-coupled-sector-2026-11-28.md',
'explorations/conditional-build/d2-stationary-conjugation-2026-12-19.md',
'explorations/conditional-build/d2-frozen-trace-2026-12-19.md',
'lab/process/d2-variable-jets-preregistration-2026-12-19.json']

def compute():
    checks=[]
    def ck(name, condition):
        assert bool(condition),name
        checks.append(name)
    t,x=s.symbols('t x',real=True)
    N=4
    c=1+t+x; a=1+t+x; b=2+t*x
    C=1/c
    def K(v): return -c*s.diff(v[1],x)
    def H(v): return s.Matrix([(-s.diff(K(v),x)-b*v[1])/(1+t),a*v[0]])
    def coeff(expr,n): return s.expand(s.series(expr,t,0,n+1).removeO()).coeff(t,n)
    jets=[s.Matrix([x*x,1+x**3])]
    for n in range(N):
        R=sum((t**j*v for j,v in enumerate(jets)),s.zeros(2,1))
        rhs=H(R)
        jets.append(s.Matrix([s.factor(coeff(z,n)/(n+1)) for z in rhs]))
    R=sum((t**j*v for j,v in enumerate(jets)),s.zeros(2,1))
    q=K(R)
    kernel=s.cancel(C*q+s.diff(R[1],x))
    residual=s.Matrix([(1+t)*s.diff(R[0],t)+s.diff(q,x)+b*R[1],s.diff(R[1],t)-a*R[0]])
    ck('kernel row exactly zero for finite truncation',kernel==0)
    for n in range(N):
        for row in range(2): ck(f'image row {row} coefficient {n}',s.simplify(coeff(residual[row],n))==0)
    ck('arbitrary declared image value retained',R.subs(t,0)==jets[0])
    ck('kernel initial value reconstructed',s.simplify(q.subs(t,0)+(1+x)*s.diff(jets[0][1],x))==0)
    ck('inverse derivative contributes at initial face',s.simplify(s.diff(q,x).subs(t,0)+(1+x)*s.diff(jets[0][1],x,2))==-3*x*x)
    frozen_rhs=s.Matrix([(1+x)*s.diff(jets[0][1],x,2)-2*jets[0][1],(1+x)*jets[0][0]])
    ck('planted omission inverse derivative rejected',s.simplify(jets[1][0]-frozen_rhs[0])==3*x*x)
    ck('planted inconsistent prescribed first jet rejected',s.simplify(jets[1][0]+1-H(jets[0])[0].subs(t,0))==1)
    # Freeze all normal coefficients: first jet agrees, second generally does not.
    H0=lambda v:s.simplify(H(v).subs(t,0))
    ck('normal coefficient freezing detected at second jet',s.simplify(2*jets[2]-H0(jets[1]))!=s.zeros(2,1))
    ck('reconstructed q first jet includes coefficient derivative',s.simplify(coeff(q,1)+(1+x)*s.diff(jets[1][1],x)+s.diff(jets[0][1],x))==0)
    ck('finite image residual not identically zero',any(s.expand(z)!=0 for z in residual))
    leading=coeff(residual[1],N)
    ck('finite residual leading order is nonzero',s.simplify(leading)!=0)
    ck('differentiated residual loses one order',s.simplify(coeff(s.diff(residual[1],t),N-1)-N*leading)==0)
    ck('mismatched coefficient germs alter next jet',s.simplify((H(jets[0])[1]+jets[0][0]).subs(t,0)-jets[1][1])==x*x)
    # Known heat control: formal analyticity is not convergence.
    n=s.symbols('n',integer=True,nonnegative=True)
    ratio=s.factor(s.factorial(2*n+2)*s.factorial(n)/(s.factorial(n+1)*s.factorial(2*n)))
    ck('heat formal coefficient ratio',s.simplify(ratio-(4*n+2))==0)
    for j in range(4):
        ck(f'heat derivative control {j}',s.diff(1/(1-x),x,2*j).subs(x,0)/s.factorial(j)==s.factorial(2*j)/s.factorial(j))
    ck('heat ratios unbounded',s.limit(4*n+2,n,s.oo)==s.oo)
    return {'id':'d2-variable-jets-2026-12-19','checks_passed':len(checks),'checks':checks,
            'normal_truncation_degree':N,'control_initial_data':[str(v) for v in jets[0]],
            'control_first_jet':[str(v) for v in jets[1]],'control_second_coefficient':[str(v) for v in jets[2]],
            'independent_image_residual_order':N,'kernel_residual':'identically zero',
            'heat_control_scope':'Not native D2: rejects formal-to-convergent inference only.',
            'native_scope':'Actual variable-coefficient formal normal jets; invariant proof, not control substitution.',
            'owner_hashes':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in DEPS}}

if __name__=='__main__':
    ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--verify',action='store_true');args=ap.parse_args()
    d=compute()
    if args.write:OUT.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
    else:assert d==json.loads(OUT.read_text()),'certificate mismatch'
    print(f"{d['checks_passed']} exact variable-jet controls PASS")
