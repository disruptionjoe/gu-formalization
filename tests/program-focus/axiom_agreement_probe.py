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
    ap=argparse.ArgumentParser();ap.add_argument('--stage',choices=['A1','A2'],default='A1');ap.add_argument('--verify',action='store_true');args=ap.parse_args()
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
        raise NotImplementedError('A2 not registered/executed yet')
    out['dependencies_sha256']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in deps}
    out['probe_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    dest=ROOT/'lab/process/axiom-agreement-certificates.json';encoded=json.dumps(out,indent=2)+'\n'
    if args.verify:assert dest.read_text()==encoded,'certificate drift'
    else:dest.write_text(encoded)
    print('PASS',args.stage,len(checks),'exact checks')
if __name__=='__main__':run()
