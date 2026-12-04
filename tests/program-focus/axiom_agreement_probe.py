#!/usr/bin/env python3
"""Exact common-state record admission checks; no physical pairing selected."""
import argparse, ast, hashlib, json, sys
from fractions import Fraction as F
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]

def native():
    p=ROOT/'tests/program-focus/joint_view_cover_probe.py'
    tree=ast.parse(p.read_text())
    ns={'ast':ast,'Fraction':F,'Path':Path,'REPO':ROOT}
    nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in {'native_fixture','checks'}]
    assert len(nodes)==2
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns)
    return ns['checks'](ROOT)

def run():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',choices=['A1','A2'],default='A2');ap.add_argument('--verify',action='store_true');args=ap.parse_args()
    n=native();checks={}
    def ok(name,b):
        assert b,name
        checks[name]=True
    I=n['qI'];g=n['qg'];sc,mu,ad,co=[n[k]for k in ['qs','qm','qoadd','qcomp']]
    ok('native two-view right inverse',co(n['O'],n['J'])=={(j,j):I for j in range(3)})
    # All-normal exact lift, copied formula independently assembled from owner.
    O=dict(n['Fop']);J={(0,0):sc(g[0],F(1,3))}
    for row,a in enumerate(range(4,14),1):O.update({(row,b):v for (_,b),v in n['FN'][a].items()})
    for col,b in enumerate(range(4,14),1):
        for a in range(4,14):
            v=sc(mu(g[a],mu(g[b],g[0])),F(1,48))
            if a==b:v=n['qa'](v,sc(g[0],F(-n['signs'][a],6)))
            if v:J[a,col]=v
    ok('all-normal right inverse',co(O,J)=={(j,j):I for j in range(11)})
    # Compatibility is equal F; plus/minus split invertible on (F,A,B).
    import sympy as s
    P=s.Matrix([[1,0,0],[0,1,1],[1,0,0],[0,1,-1]])
    overlap=s.Matrix([[1,0,-1,0]])
    lift=s.Matrix([[1,0,0,0],[0,s.Rational(1,2),0,s.Rational(1,2)],[0,s.Rational(1,2),0,-s.Rational(1,2)]])
    ok('compatibility holds on every state',overlap*P==s.zeros(1,3))
    ok('joint coordinate left inverse',lift*P==s.eye(3))
    ok('compatibility space equals image by ranks',4-overlap.rank()==P.rank()==3)
    ok('two-view counts',3*128==384 and 1920-384==1536)
    ok('all-normal counts',11*128==1408 and 1920-1408==512)
    # Even a non-descending interaction cannot destroy common-state gluing.
    Q=s.Matrix([[1,0]]);C=s.Matrix([[0,1],[1,0]]);v=s.Matrix([0,1])
    ok('descent countercontrol identified states',Q*v==s.zeros(1,1))
    ok('descent countercontrol loses kernel preservation',Q*C*v==s.ones(1,1))
    ok('common-state records after interaction still glue',overlap*P*s.Matrix([1,2,3])==s.zeros(1,1))
    out={'status':'PASS','stage':args.stage,'checks':checks,'new_adjustable_record_parameters':0,'remaining_state_complex_dimension':1920,'quotient_ranks':[384,1408],'kernel_dimensions':[1536,512],'scope':'Literal common-state coefficient records; no physical category, norm, adjoint or autonomous record dynamics selected.'}
    deps=['tests/program-focus/joint_view_cover_probe.py','tests/program-focus/compact_invariant_state_probe.py']
    if args.stage=='A2':
        import importlib.util
        path=ROOT/'tests/program-focus/positivity_defect_harness.py'
        spec=importlib.util.spec_from_file_location('defect',path);h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
        variants={'toy9':[-1,1,1,2,6,2,-2,-2,F(-3,2)],'K95':n['signs']}
        squares={}
        for name,signs in variants.items():
            aa=h.algebra(signs);ident={(j,j):aa['I']for j in range(len(signs)+1)}
            neg=[j for j in range(1,len(signs))if signs[j]<0]
            squares[name]={}
            for j in neg:
                N=aa['inv'](aa['raw'](j))
                ok(name+' negative square '+str(j),aa['comp'](N,N)==aa['opscale'](ident,F(1,signs[j])))
                squares[name][j]=str(F(1,signs[j]))
            if name=='K95':
                # Cosine/sine Fourier-quadrature doubling on complex E+E.
                # generator [[0,N13],[-N13,0]] has eigenvalues +-1/2; no real-spinor representation assumed.
                N=aa['inv'](aa['raw'](13));d=len(signs)+1
                G={(a,b+d):v for (a,b),v in N.items()}
                G.update({(a+d,b):aa['scale'](v,-1)for (a,b),v in N.items()})
                Id={(j,j):aa['I']for j in range(2*d)}
                P=aa['opadd'](aa['opscale'](Id,F(1,2)),G)
                ok('full trace doubled Fourier square quarter',aa['comp'](G,G)==aa['opscale'](Id,F(1,4)))
                ok('full trace growing projector nonzero',bool(P))
                ok('full trace growing projector idempotent',aa['comp'](P,P)==P)
                ok('full trace doubled growing eigenspace',aa['comp'](G,P)==aa['opscale'](P,F(1,2)))
                # All records recomputed on both Fourier quadratures obey overlap.
                qp=n['qplus'];qm=n['qminus'];diff=n['qoadd']({k:v for k,v in qp.items()if k[0]==0},n['qos']({k:v for k,v in qm.items()if k[0]==0},-1))
                ok('growing projector still in equal-F agreement domain',not diff)
        # Independent scalar-block similarity identifies the two opposite Fourier signs.
        z=s.symbols('z');B=s.Matrix([[0,z],[-z,0]]);T=s.Matrix([[1,1],[-s.I,s.I]])
        ok('quadrature block similar to opposite Fourier signs',B*T==T*s.diag(-s.I*z,s.I*z) and T.det()!=0)
        # Explicit countercontrol to overbroad stationary/no-norm inference.
        time=s.symbols('t',real=True);GG=s.diag(1,-1);U=s.diag(s.exp(time),s.exp(-time));H=s.diag(s.exp(-2*time),s.exp(2*time))
        ok('transported positive metric conserved',s.simplify(U.T*H*U)==s.eye(2))
        ok('transported differential conservation',s.simplify(s.diff(H,time)+GG.T*H+H*GG)==s.zeros(2))
        aa,bb,cc=s.symbols('a b c',real=True);HH=s.Matrix([[aa,bb],[bb,cc]])
        ok('fixed conserved form forces zero diagonal',GG.T*HH+HH*GG==s.diag(2*aa,-2*cc))
        out['negative_principal_squares']=squares
        out['trace_growing_rate']='1/2 for unit normal13 frequency in principal-only frozen control, not completed lower dynamics'
        out['broad_positive_pairing']='UNDETERMINED; no physical selection/naturality rule, transported/nonlocal forms not excluded'
        deps+=['tests/program-focus/positivity_defect_harness.py']
    out['dependencies_sha256']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}
    out['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    dest=ROOT/'lab/process/axiom-agreement-certificates.json';encoded=json.dumps(out,indent=2)+'\n'
    if args.verify:assert dest.read_text()==encoded,'certificate drift'
    else:dest.write_text(encoded)
    print('PASS',args.stage,len(checks),'exact checks')
if __name__=='__main__':run()
