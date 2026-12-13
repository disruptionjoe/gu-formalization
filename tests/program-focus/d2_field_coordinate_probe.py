#!/usr/bin/env python3
"""Exact differential-coordinate controls; toy matrices are not D2 spectra."""
import sys
sys.dont_write_bytecode = True
import argparse, hashlib, json
from pathlib import Path
import sympy as s
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'lab/process/d2-field-coordinate-certificates.json'
OWNERS = ['explorations/conditional-build/d2-primitive-blocks-2026-12-12.md',
          'explorations/conditional-build/d2-principal-order-2026-12-13.md',
          'explorations/conditional-build/wedge-shiab-dynamics-2026-11-27.md']
def run():
    checks = []
    def check(name, value):
        assert value, name
        checks.append(name)
    g, a = s.symbols('g a', real=True)
    T = a-g*g
    J = s.Matrix([[1,0],[-2*g,1]])
    H = s.hessian((g*g+T*T)/2,(g,a))
    C = s.diag(-2*T,0)
    check('nonlinear off-shell second chain', s.simplify(H-J.T*J-C)==s.zeros(2))
    check('nonlinear correction survives off shell', (H-J.T*J).subs({g:1,a:3})==s.diag(-4,0))
    check('connection-shell correction zero', s.simplify((H-J.T*J).subs(a,g*g))==s.zeros(2))
    x=s.symbols('x',real=True);u=x**4+2*x;f=x**3-x+1
    beta=lambda z:x*s.diff(z,x,2)
    adj=lambda z:s.diff(x*z,x,2)
    flux=x*f*s.diff(u,x)-s.diff(x*f,x)*u
    check('variable coefficient Green identity', s.expand(f*beta(u)-adj(f)*u-s.diff(flux,x))==0)
    check('coefficient-derivative countercontrol', s.expand(adj(f)-beta(f))!=0)
    check('boundary term need not vanish', flux.subs(x,1)-flux.subs(x,0)!=0)
    check('bulk zero does not kill boundary acceleration', ((-x*x)*(2*x*x)).subs(x,1)-((-x*x)*(2*x*x)).subs(x,0)==-2)
    d=s.symbols('d');I=s.eye(2);Q=s.Matrix([[1,0],[d*d,1]]);Qi=s.Matrix([[1,0],[-d*d,1]])
    new=s.diag(-d*d,1);old=s.expand(Q.T*new*Q)
    check('polynomial inverse',Q*Qi==I and Qi*Q==I)
    check('unit determinant',Q.det()==1 and Qi.det()==1)
    check('fourth-order entry in same toy',old==s.Matrix([[d**4-d**2,d**2],[d**2,1]]))
    check('full determinant unchanged',s.expand(old.det())==-d*d and old.det()==new.det())
    check('transformed full Hessian',s.simplify(Qi.T*old*Qi)==new)
    schur=s.expand(old[0,0]-old[0,1]*old[1,0])
    check('effective block unchanged',schur==-d*d)
    check('isolated metric false roots',old[0,0].subs(d,1)==0 and old.det().subs(d,1)!=0)
    check('kernel bijection at true root',old.subs(d,0).nullspace()==new.subs(d,0).nullspace())
    # General noncommuting 2x2 block Schur control; all choices frozen here.
    M=s.Matrix([[2,3],[3,5]]);N=s.Matrix([[1,2],[4,1]]);K=s.Matrix([[2,1],[1,3]]);b=s.Matrix([[1,2],[0,1]])
    full=M.row_join(N).col_join(N.T.row_join(K))
    F=s.eye(2).row_join(s.zeros(2)).col_join((-b).row_join(s.eye(2)))
    h=F.T*full*F
    check('matrix mixed blocks',h[:2,2:]==N-b.T*K and h[2:,:2]==N.T-K*b)
    check('noncommuting Schur identity',h[:2,:2]-h[:2,2:]*K.inv()*h[2:,:2]==M-N*K.inv()*N.T)
    check('matrix invertibility preserved',F.det()==1 and h.det()==full.det())
    return {'checks':checks,'check_count':len(checks),'countercontrols':[
        'Omitting off-shell second chain fails at g=1,A=3.',
        'Bulk-zero boundary-only functional has nonzero acceleration pairing.',
        'Replacing formal adjoint of x D^2 by x D^2 fails.',
        'Discarding Green boundary flux fails on the fixed polynomial test.',
        'Metric entry has root d=1 while full coupled determinant does not.'],
        'toy_old_hessian':str(old),'toy_new_hessian':str(new),'toy_determinant':str(s.expand(old.det())),
        'claim_ceiling':'Exact controls plus analytic identity in owner; no D2 inverse, determinant or global domain computed.',
        'sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in OWNERS+[str(Path(__file__).relative_to(ROOT))]}}
def main():
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args();r=run()
    if args.write: OUT.write_text(json.dumps(r,indent=2)+'\n')
    if args.verify: assert json.loads(OUT.read_text())==r,'certificate differs'
    print('PASS',r['check_count'],'exact checks; 5 false-premise countercontrols')
if __name__=='__main__':main()
