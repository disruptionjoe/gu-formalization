"""Exact native current reduction and graded finite controls; no dense 1920 matrices."""
import argparse, ast, hashlib, json
from fractions import Fraction
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[2]

def run(root):
    owner=root/'tests/program-focus/joint_view_cover_probe.py'
    tree=ast.parse(owner.read_text());ns={'Fraction':Fraction,'Path':Path,'ast':ast,'REPO':root}
    funcs=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in {'native_fixture','checks'}]
    exec(compile(ast.Module(body=funcs,type_ignores=[]),str(owner),'exec'),ns)
    n=ns['checks'](root)
    I,g,comp,add,scale,qs,qm=[n[k] for k in ['qI','qg','qcomp','qoadd','qos','qs','qm']]
    F=Fraction;O,J=n['O'],n['J'];checks={}
    def ok(name,b):
        checks[name]=bool(b)
        assert b,name
    IE={(i,i):I for i in range(15)};IV={(i,i):I for i in range(3)}
    P=add(IE,scale(comp(J,O),-1))
    ok('native time symbol invertible',n['qinv'](n['qraw'](0))==IE)
    T=qs(qm(g[4],g[5]),F(1,4))
    C={a:comp(n['qinv'](n['qraw'](a)),{(i,i):T for i in range(15)})for a in [4,5,6]}
    K={a:comp(comp(O,C[a]),J)for a in [4,5]}
    ok('record split exact',comp(O,J)==IV)
    for a in [4,5]:
        ok(f'current factors for all independent reduced bars leg{a}',comp(O,C[a])==comp(K[a],O))
        ok(f'dual annihilator preserved leg{a}',not comp(comp(O,C[a]),P))
    W={(4,0):qs(I,F(1,2)),(5,0):qs(qm(g[4],g[5]),F(-1,4))}
    target={(0,2):qs(I,F(1,2))}
    ok('current defect witness is discarded',not comp(O,W))
    ok('leg6 current defect nonzero',comp(comp(comp(target,O),C[6]),W)=={(0,0):qs(g[6],F(3,16))})
    ok('current defect rank128 exact inverse',qm(qs(g[6],F(3,16)),qs(g[6],F(8,3)))==I)
    K2=comp(K[4],K[4]);K4=comp(K2,K2)
    ok('native reduced fourth power',K4==scale(IV,F(1,64)))
    Eplus=scale(add(IV,scale(K2,8)),F(1,2))
    Eminus=add(IV,scale(Eplus,-1))
    ok('positive square spectral projector idempotent',comp(Eplus,Eplus)==Eplus)
    ok('positive square projector nonzero',bool(Eplus))
    ok('positive square eigenvalue',comp(K2,Eplus)==scale(Eplus,F(1,8)))
    ok('negative square projector nonzero',bool(Eminus))
    ok('negative square eigenvalue',comp(K2,Eminus)==scale(Eminus,F(-1,8)))
    # Universal graded odd-coordinate calculation in a free exterior algebra.
    def wedge(a,b):
        out={}
        for x,c in a.items():
            for y,d in b.items():
                if set(x)&set(y):continue
                z=tuple(sorted(x+y));sg=(-1)**sum(i>j for i in x for j in y)
                out[z]=s.expand(out.get(z,0)+sg*c*d)
        return {k:s.expand(v)for k,v in out.items()if s.expand(v)!=0}
    def ga(*terms):
        out={}
        for a in terms:
            for k,v in a.items():out[k]=s.expand(out.get(k,0)+v)
        return {k:v for k,v in out.items()if v!=0}
    def gs(a,c):return {k:s.expand(c*v)for k,v in a.items()if s.expand(c*v)!=0}
    # x0,x1,p0,p1 are odd. Even directional variation has ordinary Leibniz.
    x=[{(0,):1},{(1,):1}];p=[{(2,):1},{(3,):1}]
    A=s.Matrix(2,2,s.symbols('a:4'));B=s.Matrix(2,2,s.symbols('b:4'))
    def h(A):return ga(*(gs(wedge(p[i],x[j]),A[i,j])for i in range(2)for j in range(2)))
    def vary_h(A,B):
        dx=[ga(*(gs(x[j],B[i,j])for j in range(2)))for i in range(2)]
        dp=[ga(*(gs(p[j],-B[j,i])for j in range(2)))for i in range(2)]
        return ga(*(gs(ga(wedge(dp[i],x[j]),wedge(p[i],dx[j])),A[i,j])for i in range(2)for j in range(2)))
    ok('graded cotangent moment variation',vary_h(A,B)==h(A*B-B*A))
    ok('odd variables anticommute',ga(wedge(x[0],p[0]),wedge(p[0],x[0]))=={})
    # Cotangent gluing coefficients, no same-pairing/bar graph assumption.
    f,a,b,df,da,db,ap,am,bp,bm=s.symbols('f a b df da db ap am bp bm')
    theta=ap*df+bp*(da+db)+am*df+bm*(da-db)
    ok('two-view canonical one-form glues',s.expand(theta-((ap+am)*df+(bp+bm)*da+(bp-bm)*db))==0)
    z=s.symbols('z');ok('overlap dual splitting is characteristic',s.expand(theta.subs({ap:ap+z,am:am-z},simultaneous=True)-theta)==0)
    # Small canonical quotient and its failure control.
    Q=s.Matrix([[1,0]]);Cgood=s.diag(2,3);Cbad=s.Matrix([[2,1],[0,3]]);lam,u,v=s.symbols('lam u v')
    xx=s.Matrix([u,v]);pp=s.Matrix([[lam,0]])
    ok('quotient current positive control',(pp*Cgood*xx)[0]==2*lam*u)
    ok('quotient current negative control',s.diff((pp*Cbad*xx)[0],v)==lam)
    # Time-dependent positive reality: norm can move while bare current is not Hermitian.
    t,omega=s.symbols('t omega',real=True);M=s.diag(1,-1);G=s.diag(s.exp(-2*t),s.exp(2*t))
    ok('moving graph transport',s.simplify(s.diff(G,t)+M.H*G+G*M)==s.zeros(2))
    ok('bare current not Hermitian despite positive metric',s.simplify((s.I*G*M).H-s.I*G*M)!=s.zeros(2))
    H=s.diag(omega,-omega);Md=-s.I*H
    ok('ordinary Dirac mode metric conservation',Md.H+Md==s.zeros(2))
    ok('ordinary Dirac mode physical current Hermitian',(s.I*Md).H==s.I*Md)
    # Reality-graph reduction is a separate condition from canonical descent.
    Gpos=s.diag(2,3);Br=Q*Gpos.inv()*Q.H
    ok('positive graph reduced metric',Br.inv()==s.Matrix([[2]]))
    Gkrein=s.Matrix([[0,1],[1,0]])
    ok('indefinite graph can fail reduction',Q*Gkrein.inv()*Q.H==s.zeros(1))
    ok('indefinite graph forces retained coordinate zero',(s.I*xx.T*Gkrein)[1]==s.I*u)
    deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py','tests/program-focus/joint_record_transfer_probe.py']
    return {'status':'PASS','checks_passed':len(checks),'checks':checks,'scope':'Independent-bar coefficient reduction and finite graded controls on held K95 reference; no physical state selection, source gauge, quantization or full PDE claim.','dependencies_sha256':{p:hashlib.sha256((root/p).read_bytes()).hexdigest()for p in deps},'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=ROOT);ap.add_argument('--verify',action='store_true');ap.add_argument('--output',type=Path);args=ap.parse_args()
    out=run(args.repo.resolve());data=json.dumps(out,indent=2)+'\n';dest=args.output or args.repo/'lab/process/fermion-canonical-view-certificates.json'
    if args.verify:assert dest.read_text()==data,'certificate drift'
    else:dest.write_text(data)
    print('PASS',out['checks_passed'],'exact current/canonical/graded/positivity controls')
